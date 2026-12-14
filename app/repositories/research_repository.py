import uuid

from sqlalchemy import func, select
from sqlalchemy.orm import Session, selectinload

from app.models.audit_event import AuditEvent
from app.models.claim import Claim, ClaimEvidence
from app.models.conflict import Conflict
from app.models.evidence import Evidence
from app.models.execution import AgentExecution, ToolExecution
from app.models.feedback import Feedback
from app.models.report import Report
from app.models.research_run import ResearchRun
from app.models.research_task import ResearchTask
from app.models.source import Source


class ResearchRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def create_run(self, run: ResearchRun) -> ResearchRun:
        self.db.add(run)
        self.db.flush()
        self.db.refresh(run)
        return run

    def get_run(self, run_id: uuid.UUID) -> ResearchRun | None:
        statement = (
            select(ResearchRun)
            .where(ResearchRun.id == run_id)
            .execution_options(populate_existing=True)
        )
        return self.db.execute(statement).scalar_one_or_none()

    def list_runs(
        self,
        *,
        limit: int = 20,
        offset: int = 0,
        user_id: str | None = None,
    ) -> tuple[list[ResearchRun], int]:
        base = select(ResearchRun)
        count_stmt = select(func.count(ResearchRun.id))
        if user_id:
            base = base.where(ResearchRun.user_id == user_id)
            count_stmt = count_stmt.where(ResearchRun.user_id == user_id)
        total = int(self.db.execute(count_stmt).scalar_one() or 0)
        stmt = base.order_by(ResearchRun.created_at.desc()).limit(limit).offset(offset)
        items = list(self.db.execute(stmt).scalars().all())
        return items, total

    def create_task(self, task: ResearchTask) -> ResearchTask:
        self.db.add(task)
        self.db.flush()
        self.db.refresh(task)
        return task

    def get_tasks_for_run(
        self,
        run_id: uuid.UUID,
        *,
        limit: int = 100,
        offset: int = 0,
    ) -> list[ResearchTask]:
        statement = (
            select(ResearchTask)
            .where(ResearchTask.run_id == run_id)
            .order_by(ResearchTask.created_at.asc())
            .limit(limit)
            .offset(offset)
        )
        return list(self.db.execute(statement).scalars().all())

    def create_source(self, source: Source) -> Source:
        self.db.add(source)
        self.db.flush()
        self.db.refresh(source)
        return source

    def get_source_by_hash(self, run_id: uuid.UUID, content_hash: str) -> Source | None:
        stmt = select(Source).where(
            Source.run_id == run_id,
            Source.content_hash == content_hash,
        )
        return self.db.execute(stmt).scalar_one_or_none()

    def get_sources_for_run(self, run_id: uuid.UUID) -> list[Source]:
        stmt = select(Source).where(Source.run_id == run_id).order_by(Source.created_at.asc())
        return list(self.db.execute(stmt).scalars().all())

    def create_evidence(self, evidence: Evidence) -> Evidence:
        self.db.add(evidence)
        self.db.flush()
        self.db.refresh(evidence)
        return evidence

    def get_evidence_for_run(
        self,
        run_id: uuid.UUID,
        *,
        limit: int = 100,
        offset: int = 0,
    ) -> tuple[list[Evidence], int]:
        total = int(
            self.db.execute(
                select(func.count(Evidence.id)).where(Evidence.run_id == run_id)
            ).scalar_one()
            or 0
        )
        stmt = (
            select(Evidence)
            .options(selectinload(Evidence.source))
            .where(Evidence.run_id == run_id)
            .order_by(Evidence.quality_score.desc(), Evidence.created_at.asc())
            .limit(limit)
            .offset(offset)
            .execution_options(populate_existing=True)
        )
        items = list(self.db.execute(stmt).scalars().all())
        return items, total

    def create_claim(self, claim: Claim) -> Claim:
        self.db.add(claim)
        self.db.flush()
        self.db.refresh(claim)
        return claim

    def create_claim_evidence(self, link: ClaimEvidence) -> ClaimEvidence:
        self.db.add(link)
        self.db.flush()
        self.db.refresh(link)
        return link

    def get_claims_for_run(
        self,
        run_id: uuid.UUID,
        *,
        limit: int = 100,
        offset: int = 0,
    ) -> tuple[list[Claim], int]:
        total = int(
            self.db.execute(select(func.count(Claim.id)).where(Claim.run_id == run_id)).scalar_one()
            or 0
        )
        stmt = (
            select(Claim)
            .options(selectinload(Claim.evidence_links))
            .where(Claim.run_id == run_id)
            .order_by(Claim.importance.desc(), Claim.confidence.desc())
            .limit(limit)
            .offset(offset)
            .execution_options(populate_existing=True)
        )
        items = list(self.db.execute(stmt).scalars().all())
        return items, total

    def create_conflict(self, conflict: Conflict) -> Conflict:
        self.db.add(conflict)
        self.db.flush()
        self.db.refresh(conflict)
        return conflict

    def get_conflicts_for_run(self, run_id: uuid.UUID) -> list[Conflict]:
        stmt = select(Conflict).where(Conflict.run_id == run_id).order_by(Conflict.created_at.asc())
        return list(self.db.execute(stmt).scalars().all())

    def create_agent_execution(self, exec_record: AgentExecution) -> AgentExecution:
        self.db.add(exec_record)
        self.db.flush()
        return exec_record

    def get_agent_executions_for_run(self, run_id: uuid.UUID) -> list[AgentExecution]:
        stmt = (
            select(AgentExecution)
            .where(AgentExecution.run_id == run_id)
            .order_by(AgentExecution.created_at.asc())
        )
        return list(self.db.execute(stmt).scalars().all())

    def create_tool_execution(self, exec_record: ToolExecution) -> ToolExecution:
        self.db.add(exec_record)
        self.db.flush()
        return exec_record

    def get_tool_executions_for_run(self, run_id: uuid.UUID) -> list[ToolExecution]:
        stmt = (
            select(ToolExecution)
            .where(ToolExecution.run_id == run_id)
            .order_by(ToolExecution.created_at.asc())
        )
        return list(self.db.execute(stmt).scalars().all())

    def create_report(self, report: Report) -> Report:
        self.db.add(report)
        self.db.flush()
        self.db.refresh(report)
        return report

    def get_latest_report_for_run(self, run_id: uuid.UUID) -> Report | None:
        stmt = (
            select(Report)
            .where(Report.run_id == run_id)
            .order_by(Report.version.desc(), Report.created_at.desc())
            .limit(1)
        )
        return self.db.execute(stmt).scalar_one_or_none()

    def create_feedback(self, feedback: Feedback) -> Feedback:
        self.db.add(feedback)
        self.db.flush()
        self.db.refresh(feedback)
        return feedback

    def get_feedback_for_run(self, run_id: uuid.UUID) -> list[Feedback]:
        stmt = (
            select(Feedback).where(Feedback.run_id == run_id).order_by(Feedback.created_at.desc())
        )
        return list(self.db.execute(stmt).scalars().all())

    def create_audit_event(self, event: AuditEvent) -> AuditEvent:
        self.db.add(event)
        self.db.flush()
        return event

    def get_audit_events_for_run(self, run_id: uuid.UUID) -> list[AuditEvent]:
        stmt = (
            select(AuditEvent)
            .where(AuditEvent.run_id == run_id)
            .order_by(AuditEvent.timestamp.asc())
        )
        return list(self.db.execute(stmt).scalars().all())
