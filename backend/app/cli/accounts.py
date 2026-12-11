"""Provision or invalidate local accounts using the guarded migration identity."""
import argparse
from getpass import GetPassWarning, getpass
from hmac import compare_digest
import sys
from uuid import uuid4
import warnings

from argon2.exceptions import HashingError
from sqlalchemy import create_engine, select
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy.orm import Session
from sqlalchemy.pool import NullPool

from app.cli.cluster import Cluster, ClusterError
from app.core.config import DATABASES
from app.core.database import DatabaseTargetError, verify_target
from app.core.logging import logger
from app.core.security import USERNAME, normalized_username
from app.modules.access.models import User
from app.modules.access.passwords import Passwords
from app.modules.access.service import lock_accounts, revoke_sessions
from app.modules.operations.service import write_audit


def change_account(tx, action, username, *, request_id, role=None, password_hash=None):
    username = normalized_username(username)
    if not USERNAME.fullmatch(username):
        raise ValueError("Invalid normalized username")
    if action in {"provision", "role"} and role not in {"admin", "researcher"}:
        raise ValueError("Invalid technical role")
    if action in {"provision", "reset"} and not password_hash:
        raise ValueError("A password hash is required")
    if action == "provision":
        account = User(username=username, password_hash=password_hash, role=role)
        tx.add(account)
        tx.flush()
    else:
        account_id = tx.scalar(select(User.id).where(User.username == username))
        if account_id is None:
            raise ValueError("Account unavailable")
        lock_accounts(tx, account_id)
        account = tx.get(User, account_id)
        if account is None or account.username != username:
            raise ValueError("Account unavailable")
        if action == "reset":
            account.password_hash = password_hash
        elif action == "deactivate":
            account.is_active = False
        elif action == "role":
            account.role = role
        else:
            raise ValueError("Invalid account operation")
        revoke_sessions(tx, account.id)
    write_audit(
        tx, action=f"account_{action}", outcome="success", resource_id=account.id, request_id=request_id,
    )
    return account.id


def prompt_password():
    with warnings.catch_warnings():
        warnings.simplefilter("error", GetPassWarning)
        password = getpass("New password: ")
        confirmation = getpass("Confirm password: ")
    if not compare_digest(password.encode(), confirmation.encode()):
        raise ValueError("Passwords did not match")
    return Passwords(dummy=False).hash(password)


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--profile", choices=tuple(DATABASES), default="dev")
    actions = parser.add_subparsers(required=True, dest="action")
    for action in ("provision", "reset", "deactivate", "role"):
        command = actions.add_parser(action)
        command.add_argument("username")
        if action in {"provision", "role"}:
            command.add_argument("--role", required=True, choices=("admin", "researcher"))
    args = parser.parse_args(argv)
    request_id = str(uuid4())
    engine = None
    try:
        cluster = Cluster()
        identifier = cluster.verify_live()
        db, user = DATABASES[args.profile], f"rm_{args.profile}_migration"
        username = normalized_username(args.username)
        if not USERNAME.fullmatch(username):
            raise ValueError("Invalid normalized username")
        # Prompt and hash before a database session is opened.
        hashed = prompt_password() if args.action in {"provision", "reset"} else None

        def connect():
            conn = cluster.connect(db, user)
            try:
                verify_target(conn, database=db, role=user, system_identifier=identifier)
                conn.rollback()
                return conn
            except BaseException:
                conn.close()
                raise

        engine = create_engine("postgresql+psycopg://", creator=connect, poolclass=NullPool, hide_parameters=True)
        with Session(engine) as session, session.begin():
            change_account(
                session, args.action, username, request_id=request_id,
                role=getattr(args, "role", None), password_hash=hashed,
            )
    except (ClusterError, DatabaseTargetError, SQLAlchemyError, HashingError,
            ValueError, GetPassWarning, EOFError, OSError) as error:
        if engine is not None:
            try:
                with Session(engine) as session, session.begin():
                    write_audit(
                        session, action=f"account_{args.action}", request_id=request_id,
                        outcome="denied" if isinstance(error, (ValueError, IntegrityError)) else "failed",
                    )
            except (SQLAlchemyError, ClusterError, DatabaseTargetError, OSError):
                logger.warning('{"event":"account_audit_unavailable"}')
        sys.exit(f"Account operation failed. Request ID {request_id}")
    finally:
        if engine is not None:
            engine.dispose()
    print(f"Account operation committed. Request ID {request_id}")


if __name__ == "__main__":
    main()
