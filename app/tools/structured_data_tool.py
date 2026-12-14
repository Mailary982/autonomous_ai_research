from typing import Any

from pydantic import BaseModel

from app.tools.base import ToolContext, ToolPolicyError, execute_tracked_tool

ALLOWLISTED_DATASETS: dict[str, list[dict[str, Any]]] = {
    "ai_orchestration_platforms": [
        {
            "platform": "LangGraph",
            "orchestration_model": "Stateful directed graph",
            "checkpointing": True,
            "parallel_execution": True,
            "human_in_loop": True,
            "license": "MIT",
        },
        {
            "platform": "CrewAI",
            "orchestration_model": "Role-based sequential/hierarchical",
            "checkpointing": False,
            "parallel_execution": True,
            "human_in_loop": True,
            "license": "MIT",
        },
    ],
    "acme_financials": [
        {"fiscal_year": 2024, "revenue_musd": 760, "gross_margin_pct": 71.0},
        {"fiscal_year": 2025, "revenue_musd": 980, "gross_margin_pct": 72.5},
        {"fiscal_year": 2026, "revenue_musd": 1240, "gross_margin_pct": 74.0},
    ],
}


class StructuredDataResult(BaseModel):
    dataset: str
    rows: list[dict[str, Any]]


class StructuredDataTool:
    name = "structured_data"

    def run(
        self,
        ctx: ToolContext,
        dataset: str,
        filter_key: str | None = None,
        filter_value: str | None = None,
    ) -> StructuredDataResult:
        def _exec() -> StructuredDataResult:
            if dataset not in ALLOWLISTED_DATASETS:
                raise ToolPolicyError(f"Dataset '{dataset}' is not in read-only allowlist")
            rows = ALLOWLISTED_DATASETS[dataset]
            if filter_key and filter_value is not None:
                rows = [
                    r for r in rows if str(r.get(filter_key, "")).lower() == filter_value.lower()
                ]
            return StructuredDataResult(dataset=dataset, rows=rows)

        res: StructuredDataResult = execute_tracked_tool(
            ctx,
            self.name,
            {"dataset": dataset, "filter_key": filter_key, "filter_value": filter_value},
            _exec,
        )
        return res
