import hashlib
import json
import time
import uuid
from dataclasses import dataclass, field
from typing import Any

from sqlalchemy.orm import Session

from app.config.settings import Settings, get_settings
from app.models.audit_event import AuditEvent
from app.models.execution import ToolExecution
from app.observability.metrics import metrics_registry
from app.repositories.research_repository import ResearchRepository
from app.security.sanitizer import redact_secrets


class ToolPolicyError(PermissionError):
    """Raised when a tool call violates domain, URL, schema, or access policy."""


class ToolBudgetExceededError(RuntimeError):
    """Raised when tool-call or step budget for a run is exceeded."""


@dataclass
class ToolContext:
    db: Session
    run_id: uuid.UUID
    task_id: uuid.UUID | None = None
    source_policy: str = "public_web_safe"
    max_tool_calls: int = 50
    tool_calls_used: int = 0
    seed_sources: list[dict[str, Any]] = field(default_factory=list)
    settings: Settings = field(default_factory=get_settings)

    def check_and_increment_budget(self) -> None:
        if self.tool_calls_used >= self.max_tool_calls:
            raise ToolBudgetExceededError(
                f"Tool call budget exceeded ({self.tool_calls_used}/{self.max_tool_calls})"
            )
        self.tool_calls_used += 1


def hash_input(payload: Any) -> str:
    serialized = json.dumps(payload, sort_keys=True, default=str)
    return hashlib.sha256(serialized.encode("utf-8")).hexdigest()


def execute_tracked_tool(
    ctx: ToolContext,
    tool_name: str,
    tool_input: dict[str, Any],
    fn: Any,
) -> Any:
    ctx.check_and_increment_budget()
    repo = ResearchRepository(ctx.db)
    in_hash = hash_input(tool_input)
    start = time.perf_counter()

    try:
        result = fn()
        latency_ms = int((time.perf_counter() - start) * 1000)
        summary = redact_secrets(str(result))[:300]
        repo.create_tool_execution(
            ToolExecution(
                run_id=ctx.run_id,
                task_id=ctx.task_id,
                tool_name=tool_name,
                status="success",
                latency_ms=latency_ms,
                input_hash=in_hash,
                output_summary=summary,
            )
        )
        metrics_registry.record_tool_call(failed=False)
        return result
    except Exception as exc:
        latency_ms = int((time.perf_counter() - start) * 1000)
        err_msg = redact_secrets(str(exc))[:500]
        repo.create_tool_execution(
            ToolExecution(
                run_id=ctx.run_id,
                task_id=ctx.task_id,
                tool_name=tool_name,
                status="blocked" if isinstance(exc, ToolPolicyError) else "failed",
                latency_ms=latency_ms,
                input_hash=in_hash,
                error_message=err_msg,
            )
        )
        if isinstance(exc, ToolPolicyError):
            repo.create_audit_event(
                AuditEvent(
                    run_id=ctx.run_id,
                    actor="tool_layer",
                    event_type="tool_policy_violation",
                    outcome="blocked",
                    details_json={"tool": tool_name, "reason": err_msg},
                )
            )
        metrics_registry.record_tool_call(failed=True)
        raise
