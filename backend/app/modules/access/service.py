from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from hashlib import sha256
from threading import BoundedSemaphore
from uuid import UUID, uuid4

from sqlalchemy import select, text, update

from app.core.errors import ApiProblem, ErrorCode
from app.core.security import USERNAME, fresh_token, session_digest
from app.modules.access.models import Session, User
from app.modules.access.passwords import Passwords
from app.modules.operations.service import write_audit


@dataclass(frozen=True)
class Principal:
    user_id: UUID
    username: str
    role: str
    session_id: UUID


def require_role(principal, *roles):
    if principal.role not in roles:
        raise ApiProblem(403, ErrorCode.FORBIDDEN, "Technical role not allowed")


def auth_required():
    return ApiProblem(401, ErrorCode.AUTH_REQUIRED, "Authentication required")


def invalid_credentials():
    return ApiProblem(401, ErrorCode.INVALID_CREDENTIALS, "Invalid credentials")


def lock_accounts(tx, *account_ids):
    # A transaction-scoped advisory lock avoids granting the runtime UPDATE on
    # users. Every session/account writer in this module takes the same keys in
    # signed numeric order, then reads current state and writes session rows.
    locks = {
        int.from_bytes(sha256(b"resistmap:account:v1\x00" + account.bytes).digest()[:8], "big", signed=True)
        for account in account_ids
    }
    for key in sorted(locks):
        tx.execute(text("SELECT pg_advisory_xact_lock(CAST(:key AS bigint))"), {"key": key})


def _active_session(tx, predicate, now):
    return tx.execute(
        select(Session, User).join(User, User.id == Session.user_id).where(
            predicate, User.is_active.is_(True), Session.revoked_at.is_(None), Session.expires_at > now,
        )
    ).one_or_none()


def _principal(session, user):
    return Principal(user.id, user.username, user.role, session.id)


class Access:
    def __init__(self, database):
        self.database = database
        self.passwords = Passwords()
        self.password_slots = BoundedSemaphore(4)

    def current(self, token):
        digest = session_digest(token)
        if digest is None:
            raise auth_required()
        with self.database.transaction() as tx:
            result = _active_session(tx, Session.token_hash == digest, datetime.now(UTC))
            if result is None:
                raise auth_required()
            return _principal(*result)

    def verify_for_write(self, tx, principal):
        lock_accounts(tx, principal.user_id)
        return self.revalidate_principal(tx, principal)

    def revalidate_principal(self, tx, principal):
        """Read the active session and user within the caller's authorization boundary."""
        result = _active_session(
            tx, (Session.id == principal.session_id) & (Session.user_id == principal.user_id),
            datetime.now(UTC),
        )
        if result is None:
            raise auth_required()
        session, user = result
        return session, _principal(session, user)

    def login(self, username, password, previous, request_id):
        if not self.password_slots.acquire(blocking=False):
            raise ApiProblem(429, ErrorCode.RATE_LIMITED, "Password verification capacity exceeded")
        try:
            snapshot = None
            if USERNAME.fullmatch(username):
                with self.database.transaction() as tx:
                    snapshot = tx.execute(
                        select(User.id, User.password_hash, User.is_active, User.role)
                        .where(User.username == username)
                    ).one_or_none()
            matched = self.passwords.verify(snapshot.password_hash if snapshot else None, password)
        finally:
            self.password_slots.release()
        if not matched or snapshot is None or not snapshot.is_active:
            raise invalid_credentials()

        prior_digest = session_digest(previous)
        token = fresh_token()
        with self.database.transaction() as tx:
            prior_owner = (
                tx.scalar(select(Session.user_id).where(Session.token_hash == prior_digest))
                if prior_digest is not None else None
            )
            lock_accounts(tx, snapshot.id, *((prior_owner,) if prior_owner is not None else ()))
            user = tx.get(User, snapshot.id)
            if (
                user is None or not user.is_active or user.username != username
                or user.password_hash != snapshot.password_hash or user.role != snapshot.role
            ):
                raise invalid_credentials()
            now = datetime.now(UTC)
            if prior_owner is not None:
                prior = _active_session(
                    tx, (Session.token_hash == prior_digest) & (Session.user_id == prior_owner), now,
                )
                if prior is not None:
                    prior[0].revoked_at = now
            session = Session(
                id=uuid4(), user_id=user.id, token_hash=session_digest(token),
                created_at=now, expires_at=now + timedelta(seconds=28800),
            )
            tx.add(session)
            tx.flush()
            write_audit(tx, action="login", outcome="success", actor_id=user.id, request_id=request_id)
            principal = _principal(session, user)
        return token, principal

    def logout(self, principal, request_id):
        with self.database.transaction() as tx:
            session, active = self.verify_for_write(tx, principal)
            session.revoked_at = datetime.now(UTC)
            tx.flush()
            write_audit(tx, action="logout", outcome="success", actor_id=active.user_id, request_id=request_id)


def revoke_sessions(tx, account_id):
    tx.execute(
        update(Session).where(Session.user_id == account_id, Session.revoked_at.is_(None))
        .values(revoked_at=datetime.now(UTC))
    )


def active_user(tx, user_id):
    """Resolve only an exact technical account under the caller's account lock."""
    return tx.scalar(select(User.id).where(User.id == user_id, User.is_active.is_(True))) is not None
