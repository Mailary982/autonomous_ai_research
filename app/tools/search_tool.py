from datetime import datetime

import httpx
from pydantic import BaseModel, Field

from app.security.sanitizer import validate_url_policy
from app.sources.curated_kb import search_curated_corpus
from app.tools.base import ToolContext, ToolPolicyError, execute_tracked_tool


class SearchQueryInput(BaseModel):
    query: str = Field(min_length=2, max_length=500)
    max_results: int = Field(default=5, ge=1, le=10)


class SearchHit(BaseModel):
    uri: str
    title: str
    publisher: str
    source_type: str
    snippet: str
    published_at: datetime | None = None
    authority_score: float = 0.7
    inline_content: str | None = None


class SearchTool:
    name = "search"

    def run(self, ctx: ToolContext, query: str, max_results: int = 5) -> list[SearchHit]:
        validated = SearchQueryInput(query=query, max_results=max_results)

        def _exec() -> list[SearchHit]:
            hits: list[SearchHit] = []

            # 1. Check run-scoped seed sources first (used by controlled evaluation / user uploads)
            q_terms = {t.lower() for t in validated.query.split() if len(t) > 2}
            for idx, seed in enumerate(ctx.seed_sources):
                uri = str(seed.get("uri") or f"seed://doc-{idx + 1}")
                allowed, reason = validate_url_policy(
                    uri,
                    policy_mode=ctx.source_policy,
                    allowlist=ctx.settings.domain_allowlist,
                )
                if not allowed:
                    raise ToolPolicyError(reason)
                title = str(seed.get("title") or f"Seed Source {idx + 1}")
                content = str(seed.get("content") or "")
                haystack = f"{title} {content}".lower()
                if not q_terms or any(term in haystack for term in q_terms):
                    pub_raw = seed.get("published_at")
                    pub_dt = datetime.fromisoformat(pub_raw) if isinstance(pub_raw, str) else None
                    hits.append(
                        SearchHit(
                            uri=uri,
                            title=title,
                            publisher=str(seed.get("publisher") or "seed"),
                            source_type=str(seed.get("source_type") or "seed"),
                            snippet=content[:260],
                            published_at=pub_dt,
                            authority_score=float(seed.get("authority_score") or 0.8),
                            inline_content=content,
                        )
                    )

            # 2. Optional live Tavily search if configured
            if ctx.settings.search_provider == "tavily" and ctx.settings.tavily_api_key:
                try:
                    resp = httpx.post(
                        "https://api.tavily.com/search",
                        json={
                            "api_key": ctx.settings.tavily_api_key,
                            "query": validated.query,
                            "max_results": validated.max_results,
                        },
                        timeout=ctx.settings.fetch_timeout_seconds,
                    )
                    resp.raise_for_status()
                    data = resp.json()
                    for item in data.get("results", []):
                        url = item.get("url", "")
                        allowed, _ = validate_url_policy(
                            url,
                            policy_mode=ctx.source_policy,
                            allowlist=ctx.settings.domain_allowlist,
                        )
                        if allowed:
                            hits.append(
                                SearchHit(
                                    uri=url,
                                    title=item.get("title", url),
                                    publisher="web",
                                    source_type="web",
                                    snippet=item.get("content", "")[:260],
                                    authority_score=0.65,
                                    inline_content=item.get("content"),
                                )
                            )
                except httpx.HTTPError:
                    pass

            # 3. Search curated local corpus (skip when seed_sources explicitly isolate an eval case)
            if not ctx.seed_sources and len(hits) < validated.max_results:
                for doc in search_curated_corpus(
                    validated.query, max_results=validated.max_results - len(hits)
                ):
                    hits.append(
                        SearchHit(
                            uri=doc.uri,
                            title=doc.title,
                            publisher=doc.publisher,
                            source_type=doc.source_type,
                            snippet=doc.content[:260],
                            published_at=doc.published_at,
                            authority_score=doc.authority_score,
                            inline_content=doc.content,
                        )
                    )

            return hits[: validated.max_results]

        res: list[SearchHit] = execute_tracked_tool(
            ctx,
            self.name,
            {"query": validated.query, "max_results": validated.max_results},
            _exec,
        )
        return res
