"""Launch the research workspace using the existing app and isolated model runtime."""
import argparse
from pathlib import Path

import uvicorn
from sqlalchemy.engine import make_url

from app.cli.cluster import Cluster
from app.core.config import DATABASES, Settings, load_settings
from app.main import create_app


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--model-python', required=True)
    parser.add_argument('--enable-ml', action='store_true', help='Enable the trusted case prediction runtime in this development process')
    args = parser.parse_args()
    executable = Path(args.model_python)
    if not executable.is_absolute() or not executable.is_file():
        raise SystemExit('Provide an existing absolute ML Python executable path')
    cluster = Cluster()
    settings = load_settings(cluster.runtime / 'runtime-dev.env')
    if (make_url(settings.database_url.get_secret_value()).database != DATABASES['dev']
            or settings.db_system_identifier != cluster.local_identity()):
        raise SystemExit('Runtime configuration does not match the dedicated development database')
    settings = Settings.model_validate({**settings.model_dump(), 'api_port': 8002,
        'allowed_origins': tuple(dict.fromkeys((*settings.allowed_origins, 'http://127.0.0.1:5176'))),
        'synthetic_model_python': str(executable),
        'ml_enabled': settings.ml_enabled or args.enable_ml,
        'ml_python': str(executable) if args.enable_ml else settings.ml_python})
    uvicorn.run(create_app(settings), host='127.0.0.1', port=8002, workers=1,
                proxy_headers=False, access_log=False)


if __name__ == '__main__':
    main()
