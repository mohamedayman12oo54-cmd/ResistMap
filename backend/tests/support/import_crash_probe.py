"""Disposable test process that pauses the real importer after staging rows."""
import sys
from time import sleep
from uuid import UUID

from app.cli._evidence_db import engine_for
from app.modules.evidence import importer


def main():
    original = importer.publish_rows

    def pause(*args, **kwargs):
        original(*args, **kwargs)
        print("STAGED_BEFORE_COMMIT", flush=True)
        sleep(20)

    importer.publish_rows = pause
    actor, request = sys.argv[1:3]
    with engine_for("test", "import") as engine:
        importer.import_fixture(engine, "crosswalk", actor, UUID(request))


if __name__ == "__main__":
    main()
