from typing import Any

from pydantic import BaseModel, Field

from app.models.claim import ClaimStatus
from app.models.report import ReportValidationStatus


class AgentMetrics(BaseModel):
    model: str
    tokens: int = 0
    prompt_tokens: int = 0
    completion_tokens: int = 0
    cost_units: int = 0
    latency_ms: int = 0


class PlannerTaskSpec(BaseModel):
    task_key: str
    task_type: str
    description: str
    expected_output: str
    dependencies: list[str] = Field(default_factory=list)


class PlannerInput(BaseModel):
    objective: str
    constraints: str | None = None
    source_policy: str = "public_web_safe"
    max_tasks: int = 10


class PlannerOutput(BaseModel):
    research_goal: str
    assumptions: list[str]
    research_questions: list[str]
    tasks: list[PlannerTaskSpec]
    dependencies: dict[str, list[str]]
    source_policy: str
    completion_criteria: list[str]
    risk_flags: list[str]


class ResearcherInput(BaseModel):
    task_key: str
    task_type: str
    description: str
    query: str
    max_results: int = 4
    simulate_transient_failure: bool = False


class ResearcherOutput(BaseModel):
    task_key: str
    sources_ingested: int
    sources_deduplicated: int
    evidence_created: int
    source_uris: list[str]
    injection_warnings: list[str] = Field(default_factory=list)
    summary: str


class AnalystInput(BaseModel):
    objective: str
    research_questions: list[str]
    retrieval_mode: str = "hybrid"


class CandidateClaim(BaseModel):
    statement: str
    evidence_ids: list[str]
    importance: int = Field(default=2, ge=1, le=3)
    topic_key: str = "general"
    numeric_values: list[float] = Field(default_factory=list)


class AnalystOutput(BaseModel):
    claims: list[CandidateClaim]
    comparisons: list[dict[str, Any]] = Field(default_factory=list)
    evidence_count: int


class VerifierInput(BaseModel):
    objective: str
    claim_ids: list[str] | None = None


class VerifiedClaimResult(BaseModel):
    claim_id: str
    statement: str
    status: ClaimStatus
    confidence: float
    rationale: str
    reason: str


class VerifierOutput(BaseModel):
    verified_claims: list[VerifiedClaimResult]
    supported_count: int
    unsupported_count: int
    outdated_count: int


class ConflictResolverInput(BaseModel):
    objective: str


class ConflictItem(BaseModel):
    claim_ids: list[str]
    description: str
    uncertainty_note: str


class ConflictResolverOutput(BaseModel):
    conflicts: list[ConflictItem]
    conflicts_detected: int


class SynthesizerInput(BaseModel):
    objective: str
    constraints: str | None = None
    source_policy: str
    research_questions: list[str]
    output_format: str = "markdown"


class DraftReport(BaseModel):
    executive_summary: str
    research_question_and_scope: str
    methodology_and_source_policy: str
    key_findings: list[dict[str, Any]]
    evidence_backed_analysis: str
    comparisons_matrix: list[dict[str, Any]]
    risks_and_counterarguments: list[str]
    conflicting_evidence_and_uncertainty: list[str]
    recommendations: list[str]
    open_questions_and_gaps: list[str]
    sources: list[dict[str, Any]]
    cited_evidence_ids: list[str]
    cited_claim_ids: list[str]


class SynthesizerOutput(BaseModel):
    draft: DraftReport
    markdown: str


class CitationValidatorInput(BaseModel):
    markdown: str
    cited_evidence_ids: list[str]
    cited_claim_ids: list[str]


class ValidationIssue(BaseModel):
    severity: str
    message: str
    claim_id: str | None = None


class CitationValidatorOutput(BaseModel):
    validation_status: ReportValidationStatus
    issues: list[ValidationIssue]
    citation_correctness_rate: float
    citation_completeness_rate: float
