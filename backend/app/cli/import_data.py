import argparse
from dataclasses import asdict
import json
import sys
from uuid import UUID, uuid4

from sqlalchemy.orm import Session

from app.cli._evidence_db import engine_for
from app.core.config import DATABASES
from app.modules.evidence.corrections import register_correction
from app.modules.evidence.fixtures import EvidenceError
from app.modules.evidence.importer import import_fixture


def main():
    parser = argparse.ArgumentParser(description="Offline synthetic evidence import")
    parser.add_argument("--profile", required=True, choices=tuple(DATABASES))
    parser.add_argument("--actor", required=True)
    actions = parser.add_subparsers(dest="command", required=True)
    actions.add_parser("import").add_argument("fixture")
    correction = actions.add_parser("correction")
    correction.add_argument("--old", required=True)
    correction.add_argument("--new", required=True)
    args = parser.parse_args()
    request_id = uuid4()
    try:
        with engine_for(args.profile, "import") as engine:
            if args.command == "import":
                result = asdict(import_fixture(engine, args.fixture, args.actor, request_id))
            else:
                with Session(engine) as session, session.begin():
                    result = {"correction_id": register_correction(
                        session, args.actor, UUID(args.old), UUID(args.new), request_id,
                    ), "status": "candidate"}
    except EvidenceError as error:
        sys.exit(f"{error.code} request_id={request_id}")
    except Exception:
        sys.exit(f"OFFLINE_OPERATION_FAILED request_id={request_id}")
    print(json.dumps({"request_id": request_id, **result}, default=str))


if __name__ == "__main__":
    main()
