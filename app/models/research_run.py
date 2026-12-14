import enum
import uuid
from datetime import datetime
from typing import TYPE_CHECKING, Any

from sqlalchemy import JSON, DateTime, Enum, Integer, String, Text, Uuid, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base

if TYPE_CHECKING:
    from app.models.audit_event import AuditEvent
    from app.models.claim import Claim
    from app.models.conflict import Conflict
    from app.models.evidence import Evidence
    from app.models.execution import AgentExecution, ToolExecution
    from app.models.feedback import Feedback
    from app.models.report import Report
    from app.models.research_task import ResearchTask
    from app.models.source import Source


class ResearchRunStatus(enum.StrEnum):
    PENDING = "PENDING"
    PLANNING = "PLANNING"
    RUNNING = "RUNNING"
    VERIFYING = "VERIFYING"
    SYNTHESIZING = "SYNTHESIZING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    CANCELLED = "CANCELLED"
    BLOCKED = "BLOCKED"


class WorkflowMode(enum.StrEnum):
    MULTI_AGENT = "multi_agent"
    SINGLE_AGENT = "single_agent"


class ResearchRun(Base):
    __tablename__ = "research_runs"

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )
    user_id: Mapped[str | None] = mapped_column(String(255), nullable=True, index=True)
    objective: Mapped[str] = mapped_column(Text, nullable=False)
    constraints: Mapped[str | None] = mapped_column(Text, nullable=True)
    output_format: Mapped[str] = mapped_column(String(50), nullable=False, default="markdown")
    workflow_mode: Mapped[WorkflowMode] = mapped_column(
        Enum(WorkflowMode, name="workflow_mode"),
        nullable=False,
        default=WorkflowMode.MULTI_AGENT,
    )
    source_policy: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        default="public_web_safe",
    )
    status: Mapped[ResearchRunStatus] = mapped_column(
        Enum(ResearchRunStatus, name="research_run_status"),
        nullable=False,
        default=ResearchRunStatus.PENDING,
        index=True,
    )
    config_version: Mapped[str] = mapped_column(String(100), nullable=False, default="0.2.0")
    model_name: Mapped[str] = mapped_column(
        String(120), nullable=False, default="deterministic-research-v1"
    )
    prompt_version: Mapped[str] = mapped_column(String(50), nullable=False, default="v1.0")
    plan_json: Mapped[dict[str, Any] | None] = mapped_column(JSON, nullable=True)
    checkpoint_json: Mapped[dict[str, Any] | None] = mapped_column(JSON, nullable=True)
    error_message: Mapped[str | None] = mapped_column(Text, nullable=True)
    cost: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    total_tokens: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    total_tool_calls: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    started_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )

    tasks: Mapped[list["ResearchTask"]] = relationship(
        "ResearchTask",
        back_populates="run",
        cascade="all, delete-orphan",
        lazy="selectin",
    )
    sources: Mapped[list["Source"]] = relationship(
        "Source",
        back_populates="run",
        cascade="all, delete-orphan",
    )
    evidence_items: Mapped[list["Evidence"]] = relationship(
        "Evidence",
        back_populates="run",
        cascade="all, delete-orphan",
    )
    claims: Mapped[list["Claim"]] = relationship(
        "Claim",
        back_populates="run",
        cascade="all, delete-orphan",
    )
    conflicts: Mapped[list["Conflict"]] = relationship(
        "Conflict",
        back_populates="run",
        cascade="all, delete-orphan",
    )
    agent_executions: Mapped[list["AgentExecution"]] = relationship(
        "AgentExecution",
        back_populates="run",
        cascade="all, delete-orphan",
    )
    tool_executions: Mapped[list["ToolExecution"]] = relationship(
        "ToolExecution",
        back_populates="run",
        cascade="all, delete-orphan",
    )
    reports: Mapped[list["Report"]] = relationship(
        "Report",
        back_populates="run",
        cascade="all, delete-orphan",
    )
    feedback_items: Mapped[list["Feedback"]] = relationship(
        "Feedback",
        back_populates="run",
        cascade="all, delete-orphan",
    )
    audit_events: Mapped[list["AuditEvent"]] = relationship(
        "AuditEvent",
        back_populates="run",
        cascade="all, delete-orphan",
    )
