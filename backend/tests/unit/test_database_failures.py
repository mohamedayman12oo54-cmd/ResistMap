import psycopg
import pytest
from sqlalchemy.exc import DBAPIError, TimeoutError

from app.core.database import DatabaseTargetError, is_dependency_failure


@pytest.mark.parametrize(("sqlstate", "temporary"), [
    ("08006", True), ("53300", True), ("55P03", True), ("57014", True),
    ("57P01", True), ("57P02", True), ("57P03", True),
    ("23503", False), ("23505", False), ("28P01", False),
    ("40001", False), ("42601", False), ("53100", False),
])
def test_classifies_postgresql_sqlstates(sqlstate, temporary):
    error = DBAPIError("bound statement", {}, psycopg.errors.lookup(sqlstate)("synthetic"))
    assert is_dependency_failure(error) is temporary


def test_only_state_free_operational_connect_failures_are_transient():
    original = psycopg.OperationalError("synthetic")
    assert is_dependency_failure(DBAPIError(None, None, original))
    assert is_dependency_failure(DBAPIError("bound statement", None, original, connection_invalidated=True))
    assert not is_dependency_failure(DBAPIError("bound statement", None, original))
    assert is_dependency_failure(TimeoutError("synthetic pool timeout"))
    assert is_dependency_failure(DatabaseTargetError("synthetic identity mismatch"))
    assert not is_dependency_failure(ValueError("synthetic programming error"))
