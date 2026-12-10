from functools import lru_cache
import re
import secrets

from argon2 import PasswordHasher, Type
from argon2.exceptions import HashingError, InvalidHashError, VerificationError, VerifyMismatchError

from app.core.errors import ApiProblem, ErrorCode

HASHER = PasswordHasher(memory_cost=19456, time_cost=2, parallelism=1, type=Type.ID)
PROFILE = re.compile(r"\$argon2id\$v=19\$m=19456,t=2,p=1\$[A-Za-z0-9+/]{22}\$[A-Za-z0-9+/]{43}")


@lru_cache(maxsize=1)
def dummy_hash():
    return HASHER.hash(secrets.token_urlsafe(32))


class Passwords:
    def __init__(self, *, dummy=True):
        self.dummy = dummy_hash() if dummy else None

    def hash(self, password: str) -> str:
        if not 15 <= len(password) <= 1024:
            raise ValueError("A password must contain 15 to 1024 characters")
        return HASHER.hash(password)

    def verify(self, stored: str | None, password: str) -> bool:
        # Verify only the accepted Argon2id profile. Broken or unsupported hashes
        # take the bounded dummy path instead of controlling verification cost.
        supported = stored is not None and PROFILE.fullmatch(stored) is not None
        try:
            matches = HASHER.verify(stored if supported else self.dummy, password)
        except (VerifyMismatchError, InvalidHashError, UnicodeError):
            return False
        except (HashingError, VerificationError):
            raise ApiProblem(503, ErrorCode.DEPENDENCY_UNAVAILABLE, "Password verification unavailable") from None
        return supported and matches
