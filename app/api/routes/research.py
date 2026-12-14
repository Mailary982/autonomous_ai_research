import uuid

from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session, sessionmaker

from app.db.session import get_db, get_session_factory
from app.models.research_run import ResearchRun
from app.schemas.research import (
    AgentExecutionResponse,
    AuditEventResponse,
    ClaimResponse,
    ConflictResponse,
    EvidenceResponse,
    FeedbackCreate,
    FeedbackResponse,
    PaginatedResponse,
    ReportResponse,
    ResearchRunCreate,
    ResearchRunDetailResponse,
    ResearchRunResponse,
    ResearchTaskResponse,
    RunTraceResponse,
    ToolExecutionResponse,
)
from app.security.auth import verify_api_key
from app.services.research_service import ResearchService, run_research_background

router = APIRouter(
    prefix="/research/runs",
    tags=["research"],
)


def _require_run(service: ResearchService, run_id: uuid.UUID) -> ResearchRun:
    run = service.get_run(run_id)
    if run is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Research run not found",
        )
    return run


@router.post(
    "",
    response_model=ResearchRunResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_research_run(
    request: ResearchRunCreate,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
    session_factory: sessionmaker[Session] = Depends(get_session_factory),
    actor: str = Depends(verify_api_key),
) -> ResearchRunResponse:
    service = ResearchService(db)
    if not request.execute_immediately:
        run = service.create_run(request, actor=actor)
        if request.enqueue_background:
            background_tasks.add_task(
                run_research_background,
                run.id,
                request.seed_sources,
                session_factory,
            )
        return ResearchRunResponse.model_validate(run)

    run = service.create_run(request, actor=actor)
    return ResearchRunResponse.model_validate(run)


@router.get(
    "",
    response_model=PaginatedResponse,
)
def list_research_runs(
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    user_id: str | None = Query(default=None),
    db: Session = Depends(get_db),
    _actor: str = Depends(verify_api_key),
) -> PaginatedResponse:
    service = ResearchService(db)
    items, total = service.list_runs(limit=limit, offset=offset, user_id=user_id)
    return PaginatedResponse(
        items=[ResearchRunResponse.model_validate(r) for r in items],
        total=total,
        limit=limit,
        offset=offset,
    )


@router.get(
    "/{run_id}",
    response_model=ResearchRunDetailResponse,
)
def get_research_run(
    run_id: uuid.UUID,
    db: Session = Depends(get_db),
    _actor: str = Depends(verify_api_key),
) -> ResearchRunDetailResponse:
    service = ResearchService(db)
    run = _require_run(service, run_id)
    return ResearchRunDetailResponse.model_validate(run)


@router.post(
    "/{run_id}/cancel",
    response_model=ResearchRunResponse,
)
def cancel_research_run(
    run_id: uuid.UUID,
    db: Session = Depends(get_db),
    actor: str = Depends(verify_api_key),
) -> ResearchRunResponse:
    service = ResearchService(db)
    run = service.cancel_run(run_id, actor=actor)
    if run is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Research run not found",
        )
    return ResearchRunResponse.model_validate(run)


@router.post(
    "/{run_id}/resume",
    response_model=ResearchRunResponse,
)
def resume_research_run(
    run_id: uuid.UUID,
    db: Session = Depends(get_db),
    actor: str = Depends(verify_api_key),
) -> ResearchRunResponse:
    service = ResearchService(db)
    run = service.resume_run(run_id, actor=actor)
    if run is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Research run not found",
        )
    return ResearchRunResponse.model_validate(run)


@router.get(
    "/{run_id}/tasks",
    response_model=list[ResearchTaskResponse],
)
def get_research_tasks(
    run_id: uuid.UUID,
    limit: int = Query(default=100, ge=1, le=200),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
    _actor: str = Depends(verify_api_key),
) -> list[ResearchTaskResponse]:
    service = ResearchService(db)
    _require_run(service, run_id)
    tasks = service.get_tasks(run_id, limit=limit, offset=offset)
    return [ResearchTaskResponse.model_validate(task) for task in tasks]


@router.get(
    "/{run_id}/evidence",
    response_model=PaginatedResponse,
)
def get_research_evidence(
    run_id: uuid.UUID,
    limit: int = Query(default=50, ge=1, le=200),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
    _actor: str = Depends(verify_api_key),
) -> PaginatedResponse:
    service = ResearchService(db)
    _require_run(service, run_id)
    items, total = service.get_evidence(run_id, limit=limit, offset=offset)
    return PaginatedResponse(
        items=[EvidenceResponse.model_validate(ev) for ev in items],
        total=total,
        limit=limit,
        offset=offset,
    )


@router.get(
    "/{run_id}/claims",
    response_model=PaginatedResponse,
)
def get_research_claims(
    run_id: uuid.UUID,
    limit: int = Query(default=50, ge=1, le=200),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
    _actor: str = Depends(verify_api_key),
) -> PaginatedResponse:
    service = ResearchService(db)
    _require_run(service, run_id)
    items, total = service.get_claims(run_id, limit=limit, offset=offset)
    return PaginatedResponse(
        items=[ClaimResponse.model_validate(c) for c in items],
        total=total,
        limit=limit,
        offset=offset,
    )


@router.get(
    "/{run_id}/conflicts",
    response_model=list[ConflictResponse],
)
def get_research_conflicts(
    run_id: uuid.UUID,
    db: Session = Depends(get_db),
    _actor: str = Depends(verify_api_key),
) -> list[ConflictResponse]:
    service = ResearchService(db)
    _require_run(service, run_id)
    conflicts = service.get_conflicts(run_id)
    return [ConflictResponse.model_validate(c) for c in conflicts]


@router.get(
    "/{run_id}/report",
    response_model=ReportResponse,
)
def get_research_report(
    run_id: uuid.UUID,
    db: Session = Depends(get_db),
    _actor: str = Depends(verify_api_key),
) -> ReportResponse:
    service = ResearchService(db)
    _require_run(service, run_id)
    report = service.get_report(run_id)
    if report is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Report not generated yet",
        )
    return ReportResponse.model_validate(report)


@router.get(
    "/{run_id}/trace",
    response_model=RunTraceResponse,
)
def get_research_trace(
    run_id: uuid.UUID,
    db: Session = Depends(get_db),
    _actor: str = Depends(verify_api_key),
) -> RunTraceResponse:
    service = ResearchService(db)
    run = _require_run(service, run_id)
    agents, tools, audits = service.get_trace(run_id)
    return RunTraceResponse(
        run=ResearchRunResponse.model_validate(run),
        agent_executions=[AgentExecutionResponse.model_validate(a) for a in agents],
        tool_executions=[ToolExecutionResponse.model_validate(t) for t in tools],
        audit_events=[AuditEventResponse.model_validate(e) for e in audits],
    )


@router.post(
    "/{run_id}/feedback",
    response_model=FeedbackResponse,
    status_code=status.HTTP_201_CREATED,
)
def submit_research_feedback(
    run_id: uuid.UUID,
    payload: FeedbackCreate,
    db: Session = Depends(get_db),
    actor: str = Depends(verify_api_key),
) -> FeedbackResponse:
    service = ResearchService(db)
    _require_run(service, run_id)
    fb = service.submit_feedback(run_id, payload, actor=actor)
    return FeedbackResponse.model_validate(fb)
