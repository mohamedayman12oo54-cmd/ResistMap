from alembic import context

connection = context.config.attributes.get("connection")
if connection is None:
    raise RuntimeError("Use the guarded dedicated-cluster migration command")

context.configure(connection=connection, version_table_schema="public")
with context.begin_transaction():
    context.run_migrations()
