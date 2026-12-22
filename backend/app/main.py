from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from sqlalchemy.exc import DBAPIError, TimeoutError
from starlette.exceptions import HTTPException

from app.core.config import Settings, load_settings
from app.core.contract import add_security_and_disabled_schemas
from app.core.database import Database, DatabaseTargetError, is_dependency_failure
from app.core.errors import ApiProblem, ErrorCode, failure
from app.core.rate_limit import RateLimiter
from app.core.request_context import RequestBoundary
from app.modules.access.router import router as access_router
from app.modules.access.service import Access
from app.modules.analytics.router import router as analytics_router
from app.modules.evidence.router import router as evidence_router
from app.modules.identity.router import router as identity_router
from app.modules.ml.router import router as disabled_ml_router
from app.modules.ml.synthetic import router as synthetic_test_router
from app.modules.ml.evaluation import router as evaluation_router
from app.modules.ml.runtime import MlRuntime
from app.modules.operations.rejection_audit import REJECTION_ACTIONS
from app.modules.operations.router import router
from app.modules.output.router import router as output_router
from app.modules.research.router import router as research_router
from app.modules.review.router import router as review_router


def disabled_comparison_predictions(_case_id, _attachments, capabilities):
    return capabilities.ml, [], False


def create_app(settings: Settings | None = None):
    settings = settings if settings is not None else load_settings()

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        app.state.database = Database(settings)
        app.state.settings = settings
        try:
            app.state.access = Access(app.state.database)
            app.state.rate_limiter = RateLimiter(settings.rate_limit_max_keys)
            app.state.rejection_audit_limiter = RateLimiter(len(REJECTION_ACTIONS))
            app.state.ml = MlRuntime(settings)
            app.state.read_comparison_predictions = disabled_comparison_predictions
            yield
        finally:
            runtime = getattr(app.state, 'ml', None)
            if runtime is not None:
                runtime.close()
            app.state.database.engine.dispose()

    app = FastAPI(
        title="ResistMap", version="0.5.0", lifespan=lifespan,
        openapi_url=None, docs_url=None, redoc_url=None,
    )
    app.add_middleware(RequestBoundary, settings=settings)
    app.include_router(router, prefix="/api/v1")
    app.include_router(access_router, prefix="/api/v1")
    app.include_router(evidence_router, prefix="/api/v1")
    app.include_router(identity_router, prefix="/api/v1")
    app.include_router(research_router, prefix="/api/v1")
    app.include_router(review_router, prefix="/api/v1")
    app.include_router(output_router, prefix="/api/v1")
    app.include_router(analytics_router, prefix="/api/v1")
    app.include_router(disabled_ml_router, prefix="/api/v1")
    if settings.synthetic_model_python:
        app.include_router(synthetic_test_router, prefix="/api/v1")
    if settings.ml_enabled or settings.synthetic_model_python:
        # The AI Lab Performance page reads this whenever case predictions are enabled.
        app.include_router(evaluation_router, prefix="/api/v1")

    generate = app.openapi

    def openapi():
        document = generate()
        add_security_and_disabled_schemas(document)
        return document

    app.openapi = openapi

    @app.exception_handler(ApiProblem)
    async def api_problem(request: Request, error):
        request.state.safe_error_code = error.code
        return failure(
            error.status, error.code, error.message, request.state.request_id, retry_after=error.retry_after,
        )

    @app.exception_handler(DBAPIError)
    @app.exception_handler(TimeoutError)
    @app.exception_handler(DatabaseTargetError)
    async def database_error(request: Request, error):
        request_id = request.state.request_id
        if is_dependency_failure(error):
            request.state.safe_error_code = ErrorCode.DEPENDENCY_UNAVAILABLE
            return failure(503, ErrorCode.DEPENDENCY_UNAVAILABLE, "Core dependency unavailable", request_id)
        request.state.safe_error_code = ErrorCode.INTERNAL_ERROR
        return failure(500, ErrorCode.INTERNAL_ERROR, "Unexpected application failure", request_id)

    @app.exception_handler(RequestValidationError)
    async def validation_error(request: Request, error):
        if any(item["type"] == "json_invalid" for item in error.errors()):
            request.state.safe_error_code = ErrorCode.INVALID_REQUEST
            return failure(400, ErrorCode.INVALID_REQUEST, "Malformed JSON", request.state.request_id)
        request.state.safe_error_code = ErrorCode.VALIDATION_FAILED
        return failure(422, ErrorCode.VALIDATION_FAILED, "Invalid request fields", request.state.request_id)

    @app.exception_handler(HTTPException)
    async def http_error(request: Request, error):
        if error.status_code == 404:
            request.state.safe_error_code = ErrorCode.NOT_FOUND
            return failure(404, ErrorCode.NOT_FOUND, "Resource unavailable", request.state.request_id)
        request.state.safe_error_code = ErrorCode.INVALID_REQUEST
        return failure(error.status_code, ErrorCode.INVALID_REQUEST, "Request rejected", request.state.request_id)

    return app
