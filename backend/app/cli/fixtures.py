import argparse
import json
import sys
from uuid import uuid4

from sqlalchemy.orm import Session

from app.cli._evidence_db import engine_for
from app.core.config import DATABASES
from app.modules.evidence.fixtures import OPERATIONS, EvidenceError
from app.modules.evidence.registration import change_rights, register


def main():
    parser = argparse.ArgumentParser(description="Manage approved project-authored synthetic fixtures")
    parser.add_argument("--profile", required=True, choices=tuple(DATABASES))
    parser.add_argument("--actor", required=True)
    actions = parser.add_subparsers(dest="command", required=True)
    actions.add_parser("register").add_argument("fixture")
    rights = actions.add_parser("rights")
    rights.add_argument("fixture")
    rights.add_argument("operation", choices=sorted(OPERATIONS))
    rights.add_argument("status", choices=["allowed", "denied"])
    args = parser.parse_args()
    request_id = uuid4()
    try:
        with engine_for(args.profile, "migration") as engine, Session(engine) as session, session.begin():
            if args.command == "register":
                release, created = register(session, args.fixture, args.actor, request_id)
                result = {"release_id": str(release), "created": created}
            else:
                change_rights(session, args.fixture, args.actor, args.operation, args.status, request_id)
                result = {"status": args.status}
    except EvidenceError as error:
        sys.exit(f"{error.code} request_id={request_id}")
    except Exception:
        sys.exit(f"REGISTRATION_FAILED request_id={request_id}")
    print(json.dumps({"request_id": str(request_id), **result}))


if __name__ == "__main__":
    main()
