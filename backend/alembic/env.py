from alembic import context

from app.core.models import Base
from app.modules.access import models as access_models
from app.modules.evidence import models as evidence_models
from app.modules.identity import models as identity_models
from app.modules.ml import models as ml_models
from app.modules.operations import models as operations_models
from app.modules.output import models as output_models
from app.modules.research import models as research_models
from app.modules.review import models as review_models

connection = context.config.attributes.get("connection")
if connection is None:
    raise RuntimeError("Use the guarded dedicated-cluster migration command")

context.configure(connection=connection, version_table_schema="public", target_metadata=Base.metadata)
with context.begin_transaction():
    context.run_migrations()
