from dataclasses import dataclass, field
from threading import Lock


@dataclass
class MetricsRegistry:
    _lock: Lock = field(default_factory=Lock)
    runs_created: int = 0
    runs_completed: int = 0
    runs_failed: int = 0
    runs_cancelled: int = 0
    runs_blocked: int = 0
    agent_calls_total: int = 0
    tool_calls_total: int = 0
    tool_failures_total: int = 0
    tokens_total: int = 0
    cost_units_total: int = 0
    latencies_ms: list[int] = field(default_factory=list)

    def inc_run_created(self) -> None:
        with self._lock:
            self.runs_created += 1

    def record_run_outcome(
        self, status: str, latency_ms: int, tokens: int, cost_units: int
    ) -> None:
        with self._lock:
            if status == "COMPLETED":
                self.runs_completed += 1
            elif status == "FAILED":
                self.runs_failed += 1
            elif status == "CANCELLED":
                self.runs_cancelled += 1
            elif status == "BLOCKED":
                self.runs_blocked += 1
            self.tokens_total += tokens
            self.cost_units_total += cost_units
            self.latencies_ms.append(latency_ms)
            if len(self.latencies_ms) > 1000:
                self.latencies_ms = self.latencies_ms[-1000:]

    def record_agent_call(self) -> None:
        with self._lock:
            self.agent_calls_total += 1

    def record_tool_call(self, failed: bool = False) -> None:
        with self._lock:
            self.tool_calls_total += 1
            if failed:
                self.tool_failures_total += 1

    def snapshot(self) -> dict[str, int | float]:
        with self._lock:
            sorted_lat = sorted(self.latencies_ms)
            p50 = sorted_lat[len(sorted_lat) // 2] if sorted_lat else 0
            p95 = sorted_lat[int(len(sorted_lat) * 0.95)] if sorted_lat else 0
            return {
                "runs_created": self.runs_created,
                "runs_completed": self.runs_completed,
                "runs_failed": self.runs_failed,
                "runs_cancelled": self.runs_cancelled,
                "runs_blocked": self.runs_blocked,
                "agent_calls_total": self.agent_calls_total,
                "tool_calls_total": self.tool_calls_total,
                "tool_failures_total": self.tool_failures_total,
                "tokens_total": self.tokens_total,
                "cost_units_total": self.cost_units_total,
                "run_latency_p50_ms": p50,
                "run_latency_p95_ms": p95,
            }

    def to_prometheus(self) -> str:
        snap = self.snapshot()
        lines = [f"research_{k} {v}" for k, v in snap.items()]
        return "\n".join(lines) + "\n"


metrics_registry = MetricsRegistry()
