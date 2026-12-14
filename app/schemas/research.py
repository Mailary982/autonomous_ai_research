import uuid
from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict, Field

from app.models.claim import ClaimEvidenceRelationship, ClaimStatus
from app.models.conflict import ConflictResolutionStatus
from app.models.report import ReportValidationStatus
from app.models.research_run import ResearchRunStatus, WorkflowMode
from app.models.research_task import ResearchTaskStatus


class ResearchRunCreate(BaseModel):
    objective: str = Field(min_length=10, max_length=10_000)
    user_id: str | None = Field(default=None, max_length=255)
    constraints: str | None = Field(default=None, max_length=10_000)
    output_format: str = Field(default="markdown", max_length=50)
    workflow_mode: WorkflowMode = Field(default=WorkflowMode.MULTI_AGENT)
    source_policy: str = Field(default="public_web_safe", max_length=100)
    execute_immediately: bool = Field(default=True)
    enqueue_background: bool = Field(default=True)
    seed_sources: list[dict[str, Any]] | None = Field(default=None)


class ResearchTaskResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    run_id: uuid.UUID
    parent_id: uuid.UUID | None
    task_key: str
    task_type: str
    description: str
    expected_output: str | None
    dependencies: str | None
    status: ResearchTaskStatus
    retry_count: int
    max_retries: int
    output_summary: str | None
    error_message: str | None
    started_at: datetime | None
    completed_at: datetime | None
    created_at: datetime
    updated_at: datetime


class SourceResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    run_id: uuid.UUID
    uri: str
    title: str
    publisher: str
    source_type: str
    published_at: datetime | None
    retrieved_at: datetime
    content_hash: str
    authority_score: float
    created_at: datetime


class EvidenceResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    run_id: uuid.UUID
    source_id: uuid.UUID
    task_id: uuid.UUID | None
    locator: str
    excerpt: str
    normalized_value: str | None
    quality_score: float
    captured_at: datetime
    created_at: datetime
    source: SourceResponse | None = None


class ClaimEvidenceLinkResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    claim_id: uuid.UUID
    evidence_id: uuid.UUID
    relationship_type: ClaimEvidenceRelationship
    weight: float


class ClaimResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    run_id: uuid.UUID
    statement: str
    status: ClaimStatus
    confidence: float
    confidence_rationale: str | None
    verification_reason: str | None
    importance: int
    created_by: str
    created_at: datetime
    updated_at: datetime
    evidence_links: list[ClaimEvidenceLinkResponse] = Field(default_factory=list)


class ConflictResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    run_id: uuid.UUID
    claim_ids: list[str]
    description: str
    resolution_status: ConflictResolutionStatus
    uncertainty_note: str | None
    created_at: datetime


class ReportResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    run_id: uuid.UUID
    version: int
    format: str
    content_uri: str | None
    content_markdown: str
    content_json: dict[str, Any] | None
    validation_status: ReportValidationStatus
    validation_findings: list[dict[str, Any]] | None
    created_at: datetime


class AgentExecutionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    run_id: uuid.UUID
    task_id: uuid.UUID | None
    agent_type: str
    model: str
    input_hash: str
    status: str
    latency_ms: int
    tokens: int
    prompt_tokens: int
    completion_tokens: int
    cost_units: int
    error_message: str | None
    created_at: datetime


class ToolExecutionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    run_id: uuid.UUID
    task_id: uuid.UUID | None
    tool_name: str
    status: str
    latency_ms: int
    input_hash: str
    output_summary: str | None
    error_message: str | None
    created_at: datetime


class AuditEventResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    run_id: uuid.UUID | None
    actor: str
    event_type: str
    outcome: str
    details_json: dict[str, Any] | None
    timestamp: datetime


class FeedbackCreate(BaseModel):
    rating: int = Field(ge=1, le=5)
    reason: str | None = Field(default=None, max_length=2000)
    useful_evidence: bool | None = Field(default=None)


class FeedbackResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    run_id: uuid.UUID
    rating: int
    reason: str | None
    useful_evidence: bool | None
    created_at: datetime


class ResearchRunResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    user_id: str | None
    objective: str
    constraints: str | None
    output_format: str
    workflow_mode: WorkflowMode
    source_policy: str
    status: ResearchRunStatus
    config_version: str
    model_name: str
    prompt_version: str
    error_message: str | None
    cost: int
    total_tokens: int
    total_tool_calls: int
    started_at: datetime | None
    completed_at: datetime | None
    created_at: datetime
    updated_at: datetime


class ResearchRunDetailResponse(ResearchRunResponse):
    plan_json: dict[str, Any] | None = None
    tasks: list[ResearchTaskResponse] = Field(default_factory=list)


class RunTraceResponse(BaseModel):
    run: ResearchRunResponse
    agent_executions: list[AgentExecutionResponse]
    tool_executions: list[ToolExecutionResponse]
    audit_events: list[AuditEventResponse]


class PaginatedResponse(BaseModel):
    items: list[Any]
    total: int
    limit: int
    offset: int
