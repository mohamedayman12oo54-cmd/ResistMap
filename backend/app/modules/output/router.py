"""Internal research drafts and disclosure-policy receipts."""
from fastapi import APIRouter, Depends, Request, Response

from app.core.contract import operation_metadata
from app.core.errors import ApiProblem, ErrorCode
from app.core.transport import Limit, Offset, UUIDInput, expected_version
from app.modules.access.router import CurrentPrincipal, write_guard
from app.modules.output import service
from app.modules.output.schemas import Disclosure, DisclosureInput, Report, ReportPage
from app.modules.research.router import PAGE_KEYS, strict_query

router = APIRouter(tags=["output"])
REPORTS = "/cases/{case_id}/reports"
REPORT = REPORTS + "/{report_id}"
ASSESS = REPORT + "/disclosure-assessments"


async def bodyless(request: Request):
    if await request.body():
        raise ApiProblem(422, ErrorCode.VALIDATION_FAILED, "This operation requires an empty request body")


@router.post(REPORTS, operation_id="createReport", status_code=201,
             dependencies=[strict_query(REPORTS), Depends(bodyless)],
             **operation_metadata(REPORTS, "post", model=Report))
def create_report(case_id: UUIDInput, request: Request, response: Response):
    state = request.app.state
    with write_guard(request, "report_create") as principal:
        report = service.create_report(
            state.database, state.access, principal, case_id, expected_version(request), request.state.request_id,
        )
    response.headers["ETag"] = f'"{report.case_version}"'
    return report


@router.get(REPORTS, operation_id="reports", dependencies=[strict_query(REPORTS, PAGE_KEYS)],
            **operation_metadata(REPORTS, model=ReportPage))
def reports(case_id: UUIDInput, request: Request, principal: CurrentPrincipal,
            limit: Limit = 50, offset: Offset = 0):
    state = request.app.state
    return service.list_reports(state.database, state.access, principal, case_id, limit, offset)


@router.get(REPORT, operation_id="report", dependencies=[strict_query(REPORT)],
            **operation_metadata(REPORT, model=Report))
def report(case_id: UUIDInput, report_id: UUIDInput, request: Request, principal: CurrentPrincipal):
    state = request.app.state
    return service.report_detail(state.database, state.access, principal, case_id, report_id)


@router.post(ASSESS, operation_id="assessDisclosure", status_code=201,
             dependencies=[strict_query(ASSESS)], **operation_metadata(ASSESS, "post", model=Disclosure))
def assess(case_id: UUIDInput, report_id: UUIDInput, payload: DisclosureInput, request: Request):
    state = request.app.state
    with write_guard(request, "disclosure_assess") as principal:
        return service.assess(
            state.database, state.access, principal, case_id, report_id, payload, request.state.request_id,
        )
