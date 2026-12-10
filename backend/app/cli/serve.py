import argparse
import logging

import uvicorn
from sqlalchemy.engine import make_url

from app.cli.cluster import Cluster
from app.core.config import DATABASES, load_settings
from app.core.logging import logger
from app.main import create_app


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--profile", choices=("dev", "test"), default="dev")
    args = parser.parse_args()
    cluster = Cluster()
    settings = load_settings(cluster.runtime / f"runtime-{args.profile}.env")
    database = make_url(settings.database_url.get_secret_value()).database
    if database != DATABASES[args.profile] or settings.db_system_identifier != cluster.local_identity():
        raise SystemExit("Runtime settings do not match the selected dedicated database and cluster")
    logger.setLevel(settings.log_level)
    # Application request logging never includes raw Uvicorn access paths or headers.
    logging.basicConfig(format="%(message)s")
    uvicorn.run(
        create_app(settings), host=settings.api_bind_host,
        port=settings.api_port, workers=1, proxy_headers=False, access_log=False,
        log_level=settings.log_level.lower(),
    )


if __name__ == "__main__":
    main()
