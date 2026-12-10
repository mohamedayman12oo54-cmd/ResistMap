from base64 import urlsafe_b64encode
from hashlib import sha256
import hmac
from ipaddress import ip_address
import re
import secrets
from unicodedata import normalize

from app.core.errors import ApiProblem, ErrorCode

USERNAME = re.compile(r"[a-z0-9][a-z0-9._-]{0,99}")
TOKEN = re.compile(r"[A-Za-z0-9_-]{43}")


def normalized_username(value: str) -> str:
    return normalize("NFKC", value).strip().casefold()


def peer_key(client) -> str:
    try:
        address = ip_address(client.host if client else "")
        if address.version == 6 and address.ipv4_mapped:
            address = address.ipv4_mapped
        return str(address)
    except ValueError:
        return "unknown"


def require_origin(request):
    values = request.headers.getlist("origin")
    if len(values) != 1 or values[0] not in request.app.state.settings.allowed_origins:
        raise ApiProblem(403, ErrorCode.FORBIDDEN, "Origin not allowed")


def _encoded(value: bytes) -> str:
    return urlsafe_b64encode(value).rstrip(b"=").decode("ascii")


def fresh_token() -> str:
    return _encoded(secrets.token_bytes(32))


def session_digest(token: str | None) -> str | None:
    if token is None or not TOKEN.fullmatch(token):
        return None
    return sha256(token.encode("ascii")).hexdigest()


def cookie_token(request) -> str | None:
    # An ambiguous cookie is invalid even if the duplicate values are identical.
    # The session token is unquoted base64url and requires no decoding.
    name = request.app.state.settings.cookie_name
    matches = []
    for value in request.headers.getlist("cookie"):
        for part in value.split(";"):
            key, equals, token = part.strip().partition("=")
            if key.strip() == name:
                matches.append(token if equals else "")
    return matches[0] if len(matches) == 1 else None


def csrf_token(settings, session_id) -> str:
    key = bytes.fromhex(settings.csrf_hmac_key.get_secret_value())
    return _encoded(hmac.digest(key, b"resistmap:csrf:v1\x00" + session_id.bytes, "sha256"))


def require_csrf(request, session_id):
    values = request.headers.getlist("x-csrf-token")
    if (
        len(values) != 1 or not TOKEN.fullmatch(values[0])
        or not hmac.compare_digest(values[0], csrf_token(request.app.state.settings, session_id))
    ):
        raise ApiProblem(403, ErrorCode.CSRF_INVALID, "CSRF validation failed")
