import uuid
from datetime import UTC, datetime

from sqlalchemy.orm import Session, sessionmaker

from app.config.settings import get_settings
from app.db.session import SessionLocal
from app.graph.orchestrator import OrchestratorConfig, ResearchOrchestrator
from app.models.audit_event import AuditEvent
from app.models.claim import Claim
from app.models.conflict import Conflict
from app.models.evidence import Evidence
from app.models.execution import AgentExecution, ToolExecution
from app.models.feedback import Feedback
from app.models.report import Report
from app.models.research_run import ResearchRun, ResearchRunStatus
from app.models.research_task import ResearchTask, ResearchTaskStatus
from app.observability.metrics import metrics_registry
from app.repositories.research_repository import ResearchRepository
from app.schemas.research import FeedbackCreate, ResearchRunCreate


def run_research_background(
    run_id: uuid.UUID,
    seed_sources: list[dict[str, object]] | None = None,
    session_factory: sessionmaker[Session] = SessionLocal,
) -> None:
    """Background worker entrypoint using a dedicated DB session."""
    db = session_factory()
    try:
        cfg = OrchestratorConfig(seed_sources=seed_sources or [])
        orchestrator = ResearchOrchestrator(db, config=cfg)
        orchestrator.execute_run(run_id)
    finally:
        db.close()


class ResearchService:
    def __init__(self, db: Session) -> None:
        self.repository = ResearchRepository(db)
        self.db = db
        self.settings = get_settings()

    def create_run(
        self,
        request: ResearchRunCreate,
        *,
        actor: str = "api",
    ) -> ResearchRun:
        run = ResearchRun(
            user_id=request.user_id,
            objective=request.objective,
            constraints=request.constraints,
            output_format=request.output_format,
            workflow_mode=request.workflow_mode,
            source_policy=request.source_policy,
            config_version=self.settings.app_version,
            model_name=self.settings.model_name,
            prompt_version=self.settings.prompt_version,
        )
        self.repository.create_run(run)
        self.repository.create_audit_event(
            AuditEvent(
                run_id=run.id,
                actor=actor,
                event_type="run_created",
                outcome="success",
                details_json={"workflow_mode": run.workflow_mode.value},
            )
        )
        self.db.commit()
        self.db.refresh(run)
        metrics_registry.inc_run_created()

        if request.execute_immediately:
            cfg = OrchestratorConfig(seed_sources=request.seed_sources or [])
            orchestrator = ResearchOrchestrator(self.db, settings=self.settings, config=cfg)
            run = orchestrator.execute_run(run.id)

        return run

    def get_run(self, run_id: uuid.UUID) -> ResearchRun | None:
        return self.repository.get_run(run_id)

    def list_runs(
        self,
        *,
        limit: int = 20,
        offset: int = 0,
        user_id: str | None = None,
    ) -> tuple[list[ResearchRun], int]:
        return self.repository.list_runs(limit=limit, offset=offset, user_id=user_id)

    def cancel_run(self, run_id: uuid.UUID, *, actor: str = "api") -> ResearchRun | None:
        run = self.repository.get_run(run_id)
        if run is None:
            return None
        if run.status in {ResearchRunStatus.COMPLETED, ResearchRunStatus.CANCELLED}:
            return run

        run.status = ResearchRunStatus.CANCELLED
        run.completed_at = datetime.now(UTC)
        run.error_message = "Cancelled by user request"
        for task in self.repository.get_tasks_for_run(run.id):
            if task.status not in {ResearchTaskStatus.COMPLETE, ResearchTaskStatus.FAILED}:
                task.status = ResearchTaskStatus.CANCELLED
        self.repository.create_audit_event(
            AuditEvent(
                run_id=run.id,
                actor=actor,
                event_type="run_cancelled",
                outcome="cancelled",
            )
        )
        self.db.commit()
        self.db.refresh(run)
        return run

    def resume_run(self, run_id: uuid.UUID, *, actor: str = "api") -> ResearchRun | None:
        run = self.repository.get_run(run_id)
        if run is None:
            return None

        if run.status == ResearchRunStatus.COMPLETED:
            return run

        # Reset recoverable failed/cancelled tasks so orchestrator can resume safely
        tasks = self.repository.get_tasks_for_run(run.id)
        for task in tasks:
            if task.status in {ResearchTaskStatus.FAILED, ResearchTaskStatus.CANCELLED}:
                task.status = ResearchTaskStatus.RETRY_PENDING
                task.error_message = None

        run.status = ResearchRunStatus.RUNNING
        run.error_message = None
        run.completed_at = None
        self.repository.create_audit_event(
            AuditEvent(
                run_id=run.id,
                actor=actor,
                event_type="run_resumed",
                outcome="success",
            )
        )
        self.db.commit()

        orchestrator = ResearchOrchestrator(self.db, settings=self.settings)
        return orchestrator.execute_run(run.id)

    def get_tasks(
        self,
        run_id: uuid.UUID,
        *,
        limit: int = 100,
        offset: int = 0,
    ) -> list[ResearchTask]:
        return self.repository.get_tasks_for_run(run_id, limit=limit, offset=offset)

    def get_evidence(
        self,
        run_id: uuid.UUID,
        *,
        limit: int = 50,
        offset: int = 0,
    ) -> tuple[list[Evidence], int]:
        return self.repository.get_evidence_for_run(run_id, limit=limit, offset=offset)

    def get_claims(
        self,
        run_id: uuid.UUID,
        *,
        limit: int = 50,
        offset: int = 0,
    ) -> tuple[list[Claim], int]:
        return self.repository.get_claims_for_run(run_id, limit=limit, offset=offset)

    def get_conflicts(self, run_id: uuid.UUID) -> list[Conflict]:
        return self.repository.get_conflicts_for_run(run_id)

    def get_report(self, run_id: uuid.UUID) -> Report | None:
        return self.repository.get_latest_report_for_run(run_id)

    def get_trace(
        self,
        run_id: uuid.UUID,
    ) -> tuple[list[AgentExecution], list[ToolExecution], list[AuditEvent]]:
        return (
            self.repository.get_agent_executions_for_run(run_id),
            self.repository.get_tool_executions_for_run(run_id),
            self.repository.get_audit_events_for_run(run_id),
        )

    def submit_feedback(
        self,
        run_id: uuid.UUID,
        payload: FeedbackCreate,
        *,
        actor: str = "api",
    ) -> Feedback:
        fb = Feedback(
            run_id=run_id,
            rating=payload.rating,
            reason=payload.reason,
            useful_evidence=payload.useful_evidence,
        )
        self.repository.create_feedback(fb)
        self.repository.create_audit_event(
            AuditEvent(
                run_id=run_id,
                actor=actor,
                event_type="feedback_submitted",
                outcome="success",
                details_json={"rating": payload.rating},
            )
        )
        self.db.commit()
        self.db.refresh(fb)
        return fb
