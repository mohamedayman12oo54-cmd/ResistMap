from fastapi import APIRouter, Depends, Request, Response

from app.core.contract import operation_metadata
from app.core.transport import Limit, Offset, UUIDInput, expected_version, validate_query
from app.modules.access.router import CurrentPrincipal, write_guard
from app.modules.research import service
from app.modules.research.schemas import Attach, Attachment, AttachmentPage, Case, CaseCreate, CasePage, CasePatch, Eligibility

router = APIRouter(tags=["research"])
CASES = "/cases"
DETAIL = "/cases/{case_id}"
EVIDENCE = "/cases/{case_id}/evidence"
ELIGIBILITY = "/cases/{case_id}/eligibility"
PAGE_KEYS = {"limit", "offset"}


def strict_query(path, allowed=()):
    def check(request: Request):
        validate_query(request, path, allowed)
    return Depends(check)


@router.get(CASES, operation_id="cases", dependencies=[strict_query(CASES, PAGE_KEYS)],
            **operation_metadata(CASES, model=CasePage))
def cases(request: Request, principal: CurrentPrincipal, limit: Limit = 50, offset: Offset = 0):
    state = request.app.state
    return service.list_cases(state.database, state.access, principal, limit, offset)


@router.post(CASES, operation_id="createCase", status_code=201, dependencies=[strict_query(CASES)],
             **operation_metadata(CASES, "post", model=Case))
def create_case(payload: CaseCreate, request: Request, response: Response):
    state = request.app.state
    with write_guard(request, "case_create") as principal:
        result = service.create_case(state.database, state.access, principal, payload, request.state.request_id)
    response.headers["ETag"] = f'"{result.version}"'
    return result


@router.get(DETAIL, operation_id="caseDetail", dependencies=[strict_query(DETAIL)],
            **operation_metadata(DETAIL, model=Case))
def case_detail(case_id: UUIDInput, request: Request, response: Response, principal: CurrentPrincipal):
    state = request.app.state
    result = service.case_detail(state.database, state.access, principal, case_id)
    response.headers["ETag"] = f'"{result.version}"'
    return result


@router.patch(DETAIL, operation_id="updateCase", dependencies=[strict_query(DETAIL)],
              **operation_metadata(DETAIL, "patch", model=Case))
def update_case(case_id: UUIDInput, payload: CasePatch, request: Request, response: Response):
    state = request.app.state
    with write_guard(request, "case_update") as principal:
        result = service.update_case(
            state.database, state.access, principal, case_id, payload,
            expected_version(request), request.state.request_id,
        )
    response.headers["ETag"] = f'"{result.version}"'
    return result


@router.get(ELIGIBILITY, operation_id="eligibility", dependencies=[strict_query(ELIGIBILITY)],
            **operation_metadata(ELIGIBILITY, model=Eligibility))
def eligibility(case_id: UUIDInput, request: Request, principal: CurrentPrincipal):
    state = request.app.state
    return service.eligibility(state.database, state.access, principal, case_id)


@router.post(EVIDENCE, operation_id="attach", status_code=201, dependencies=[strict_query(EVIDENCE)],
             **operation_metadata(EVIDENCE, "post", model=Attachment))
def attach(case_id: UUIDInput, payload: Attach, request: Request, response: Response):
    state = request.app.state
    with write_guard(request, "case_attach") as principal:
        result, version = service.attach(
            state.database, state.access, principal, case_id, payload.source_record_id,
            expected_version(request), request.state.request_id,
        )
    response.headers["ETag"] = f'"{version}"'
    return result


@router.get(EVIDENCE, operation_id="caseEvidence", dependencies=[strict_query(EVIDENCE, PAGE_KEYS)],
            **operation_metadata(EVIDENCE, model=AttachmentPage))
def case_evidence(case_id: UUIDInput, request: Request, principal: CurrentPrincipal,
                  limit: Limit = 50, offset: Offset = 0):
    state = request.app.state
    return service.list_attachments(state.database, state.access, principal, case_id, limit, offset)
