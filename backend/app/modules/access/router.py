from contextlib import contextmanager
from typing import Annotated

from fastapi import APIRouter, Depends, Request, Response
from sqlalchemy.exc import SQLAlchemyError

from app.core.contract import operation_metadata
from app.core.database import DatabaseTargetError
from app.core.errors import ApiProblem
from app.core.security import cookie_token, csrf_token, normalized_username, peer_key, require_csrf, require_origin
from app.modules.access.schemas import Login, Session, User
from app.modules.access.service import Principal
from app.modules.operations.rejection_audit import audit_rejected_write

router = APIRouter(tags=["access"])


def current_principal(request: Request) -> Principal:
    state = request.app.state
    principal = state.access.current(cookie_token(request))
    state.rate_limiter.check(("user", principal.user_id.hex, state.settings.auth_requests_per_user_per_60s))
    return principal


CurrentPrincipal = Annotated[Principal, Depends(current_principal)]


def write_principal(request: Request, principal: CurrentPrincipal) -> Principal:
    require_origin(request)
    require_csrf(request, principal.session_id)
    return principal


WritePrincipal = Annotated[Principal, Depends(write_principal)]


@contextmanager
def write_guard(request, action):
    # The handler is entered only after transport and DTO validation. Audit
    # security denials and dependency failures after the mutation rolls back.
    try:
        require_origin(request)
        principal = current_principal(request)
        require_csrf(request, principal.session_id)
        yield principal
    except ApiProblem as error:
        if error.status in {401, 403, 404}:
            audit_rejected_write(request, action=action)
        elif error.status == 503:
            audit_rejected_write(request, action=action, outcome="failed")
        raise
    except (SQLAlchemyError, DatabaseTargetError):
        audit_rejected_write(request, action=action, outcome="failed")
        raise


def _session_response(settings, principal):
    return Session(
        user=User(id=principal.user_id, username=principal.username, role=principal.role),
        csrf_token=csrf_token(settings, principal.session_id),
    )


def _cookie_options(request):
    settings = request.app.state.settings
    return {
        "key": settings.cookie_name, "path": settings.cookie_path, "httponly": True,
        "secure": request.url.scheme == "https" or settings.cookie_secure, "samesite": "lax",
    }


@contextmanager
def _audit_rejection(request, action):
    try:
        yield
    except ApiProblem as error:
        if error.status in (401, 403):
            audit_rejected_write(request, action=action)
        elif error.status == 503:
            audit_rejected_write(request, action=action, outcome="failed")
        raise
    except (SQLAlchemyError, DatabaseTargetError):
        audit_rejected_write(request, action=action, outcome="failed")
        raise


@router.post("/auth/login", operation_id="login", **operation_metadata("/auth/login", "post", model=Session))
def login(payload: Login, request: Request, response: Response):
    state = request.app.state
    settings = state.settings
    with _audit_rejection(request, "login"):
        require_origin(request)
        username = normalized_username(payload.username)
        state.rate_limiter.check(
            ("name", username, settings.login_attempts_per_username_per_60s),
            ("peer", peer_key(request.client), settings.login_attempts_per_ip_per_60s),
        )
        token, principal = state.access.login(
            username, payload.password.get_secret_value(), cookie_token(request), request.state.request_id,
        )
    response.set_cookie(value=token, max_age=settings.session_ttl_seconds, **_cookie_options(request))
    return _session_response(settings, principal)


@router.get("/auth/me", operation_id="me", **operation_metadata("/auth/me", model=Session))
def me(request: Request, principal: CurrentPrincipal):
    return _session_response(request.app.state.settings, principal)


@router.post("/auth/logout", operation_id="logout", status_code=204,
             **operation_metadata("/auth/logout", "post"))
def logout(request: Request):
    with _audit_rejection(request, "logout"):
        require_origin(request)
        principal = current_principal(request)
        require_csrf(request, principal.session_id)
        request.app.state.access.logout(principal, request.state.request_id)
    response = Response(status_code=204)
    response.delete_cookie(**_cookie_options(request))
    return response
