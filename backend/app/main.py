from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from sqlalchemy.exc import DBAPIError, TimeoutError
from starlette.exceptions import HTTPException

from app.core.config import Settings, load_settings
from app.core.database import Database, DatabaseTargetError, is_dependency_failure
from app.core.errors import ErrorCode, failure
from app.core.request_context import RequestBoundary
from app.modules.operations.router import router


def create_app(settings: Settings | None = None):
    settings = settings if settings is not None else load_settings()

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        app.state.database = Database(settings)
        try:
            yield
        finally:
            app.state.database.engine.dispose()

    app = FastAPI(
        title="ResistMap", version="0.5.0", lifespan=lifespan,
        openapi_url=None, docs_url=None, redoc_url=None,
    )
    app.add_middleware(RequestBoundary, settings=settings)
    app.include_router(router, prefix="/api/v1")

    @app.exception_handler(DBAPIError)
    @app.exception_handler(TimeoutError)
    @app.exception_handler(DatabaseTargetError)
    async def database_error(request: Request, error):
        request_id = request.state.request_id
        if is_dependency_failure(error):
            request.state.database_error_code = ErrorCode.DEPENDENCY_UNAVAILABLE
            return failure(503, ErrorCode.DEPENDENCY_UNAVAILABLE, "Core dependency unavailable", request_id)
        request.state.database_error_code = ErrorCode.INTERNAL_ERROR
        return failure(500, ErrorCode.INTERNAL_ERROR, "Unexpected application failure", request_id)

    @app.exception_handler(RequestValidationError)
    async def validation_error(request: Request, _error):
        return failure(422, ErrorCode.VALIDATION_FAILED, "Invalid request fields", request.state.request_id)

    @app.exception_handler(HTTPException)
    async def http_error(request: Request, error):
        if error.status_code == 404:
            return failure(404, ErrorCode.NOT_FOUND, "Resource unavailable", request.state.request_id)
        return failure(error.status_code, ErrorCode.INVALID_REQUEST, "Request rejected", request.state.request_id)

    return app
