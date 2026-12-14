import time

from app.agents.contracts import AgentMetrics, ResearcherInput, ResearcherOutput
from app.agents.llm import LLMGateway
from app.tools.base import ToolContext
from app.tools.fetch_tool import FetchSourceInput, FetchSourceTool
from app.tools.search_tool import SearchTool
from app.tools.structured_data_tool import ALLOWLISTED_DATASETS, StructuredDataTool


class ResearcherAgent:
    agent_type = "researcher"

    def __init__(self, llm: LLMGateway | None = None) -> None:
        self.llm = llm or LLMGateway()
        self.search_tool = SearchTool()
        self.fetch_tool = FetchSourceTool()
        self.structured_tool = StructuredDataTool()

    def run(
        self,
        ctx: ToolContext,
        inp: ResearcherInput,
    ) -> tuple[ResearcherOutput, AgentMetrics]:
        start = time.perf_counter()
        hits = self.search_tool.run(ctx, query=inp.query, max_results=inp.max_results)

        ingested = 0
        deduped = 0
        ev_created = 0
        uris: list[str] = []
        warnings: list[str] = []

        for idx, hit in enumerate(hits):
            should_fail = inp.simulate_transient_failure and idx == 0
            res = self.fetch_tool.run(
                ctx,
                FetchSourceInput(
                    uri=hit.uri,
                    title=hit.title,
                    publisher=hit.publisher,
                    source_type=hit.source_type,
                    published_at=hit.published_at,
                    authority_override=hit.authority_score,
                    inline_content=hit.inline_content,
                    simulate_failure=should_fail,
                ),
            )
            uris.append(res.uri)
            if res.deduplicated:
                deduped += 1
            else:
                ingested += 1
                ev_created += res.evidence_count
            if res.injection_flags:
                warnings.extend(res.injection_flags)

        # Also check structured datasets if relevant keywords appear
        q_lower = inp.query.lower()
        if any(k in q_lower for k in ("langgraph", "crewai", "platform", "orchestration")):
            if "ai_orchestration_platforms" in ALLOWLISTED_DATASETS:
                sd = self.structured_tool.run(ctx, dataset="ai_orchestration_platforms")
                if sd.rows and not ctx.seed_sources:
                    pass  # Tracked structured lookup

        if "acme" in q_lower and "acme_financials" in ALLOWLISTED_DATASETS and not ctx.seed_sources:
            self.structured_tool.run(ctx, dataset="acme_financials")

        latency_ms = int((time.perf_counter() - start) * 1000)
        summary = (
            f"Searched '{inp.query[:80]}'; ingested {ingested} new sources "
            f"({deduped} deduplicated), captured {ev_created} evidence records."
        )
        output = ResearcherOutput(
            task_key=inp.task_key,
            sources_ingested=ingested,
            sources_deduplicated=deduped,
            evidence_created=ev_created,
            source_uris=uris,
            injection_warnings=sorted(set(warnings)),
            summary=summary,
        )
        tokens = self.llm.estimate_tokens(inp.query + summary)
        metrics = AgentMetrics(
            model=ctx.settings.fast_model_name,
            tokens=tokens,
            prompt_tokens=tokens // 2,
            completion_tokens=tokens - tokens // 2,
            cost_units=max(1, tokens // 200),
            latency_ms=latency_ms,
        )
        return output, metrics
