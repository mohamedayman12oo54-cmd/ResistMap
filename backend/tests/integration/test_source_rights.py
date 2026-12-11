from datetime import UTC, datetime, timedelta
from uuid import uuid4

import pytest
from sqlalchemy.orm import Session

from app.modules.evidence.fixtures import AUDIENCE, PURPOSE, EvidenceError, approved_fixture
from app.modules.evidence import importer
from app.modules.evidence.models import UsageDecision
from app.modules.evidence.registration import change_rights
from app.modules.evidence.rights import operator

pytestmark = pytest.mark.integration


@pytest.mark.parametrize("case", ["missing", "denied", "unknown", "expired", "conflict", "forged", "real"])
def test_denial_precedes_artifact_read(case, evidence_lab, monkeypatch):
    release = evidence_lab.register("crosswalk")
    fixture = approved_fixture("crosswalk")
    actor = evidence_lab.actor
    with Session(evidence_lab.migration) as session, session.begin():
        actor_id = operator(session, actor)
        if case == "denied":
            change_rights(session, "crosswalk", actor, "import", "denied", uuid4())
        else:
            from sqlalchemy import delete, select, update
            from app.modules.evidence.models import DatasetRelease

            where = (UsageDecision.release_id == release) & (UsageDecision.operation == "import")
            if case == "missing":
                session.execute(delete(UsageDecision).where(where))
            elif case == "real":
                session.execute(update(DatasetRelease).where(DatasetRelease.id == release).values(source_kind="real"))
            else:
                old = session.scalar(select(UsageDecision).where(where))
                session.add(UsageDecision(
                    id=uuid4(), release_id=release, recorded_by=actor_id, purpose=PURPOSE, audience=AUDIENCE,
                    operation="import", status="unknown" if case == "unknown" else "allowed",
                    basis_ref="unverified" if case == "forged" else fixture.basis,
                    authority_label=fixture.authority, supersedes_id=None if case == "conflict" else old.id,
                    expires_at=datetime.now(UTC) - timedelta(seconds=1) if case == "expired" else None,
                ))

    def read(_):
        pytest.fail("Denied operation reached the protected artifact opener")

    monkeypatch.setattr(importer, "read_artifact", read)
    with pytest.raises(EvidenceError, match="^RIGHTS_DENIED$"):
        evidence_lab.run("crosswalk")
    with evidence_lab.connect("backup") as connection:
        assert connection.execute("SELECT 1 FROM public.source_records WHERE release_id=%s", (release,)).fetchall() == []
        assert connection.execute("SELECT 1 FROM public.import_runs WHERE release_id=%s", (release,)).fetchall() == []


def test_revocation_blocks_replay_and_registration_does_not_restore_access(evidence_lab, monkeypatch):
    evidence_lab.register("crosswalk")
    receipt = evidence_lab.run("crosswalk")
    assert receipt.row_count == 4
    with Session(evidence_lab.migration) as session, session.begin():
        change_rights(session, "crosswalk", evidence_lab.actor, "import", "denied", uuid4())
    evidence_lab.register("crosswalk")

    def read(_):
        pytest.fail("Denied replay reached a protected file")

    monkeypatch.setattr(importer, "read_artifact", read)
    with pytest.raises(EvidenceError, match="^RIGHTS_DENIED$"):
        evidence_lab.run("crosswalk")
