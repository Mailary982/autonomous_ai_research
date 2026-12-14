from datetime import datetime

import httpx
from pydantic import BaseModel, Field

from app.evidence.store import EvidenceStore
from app.models.audit_event import AuditEvent
from app.repositories.research_repository import ResearchRepository
from app.security.sanitizer import validate_url_policy
from app.sources.curated_kb import CURATED_CORPUS
from app.tools.base import ToolContext, ToolPolicyError, execute_tracked_tool


class FetchSourceInput(BaseModel):
    uri: str = Field(min_length=4, max_length=2048)
    title: str | None = None
    publisher: str | None = None
    source_type: str = "web"
    published_at: datetime | None = None
    authority_override: float | None = None
    inline_content: str | None = None
    simulate_failure: bool = False


class FetchResult(BaseModel):
    source_id: str
    uri: str
    title: str
    deduplicated: bool
    evidence_count: int
    injection_flags: list[str]


class FetchSourceTool:
    name = "fetch_source"

    def run(self, ctx: ToolContext, payload: FetchSourceInput) -> FetchResult:
        def _exec() -> FetchResult:
            if payload.simulate_failure:
                raise RuntimeError(f"Simulated transient fetch timeout for {payload.uri}")

            allowed, reason = validate_url_policy(
                payload.uri,
                policy_mode=ctx.source_policy,
                allowlist=ctx.settings.domain_allowlist,
            )
            if not allowed:
                raise ToolPolicyError(reason)

            raw_content = payload.inline_content
            title = payload.title
            publisher = payload.publisher
            source_type = payload.source_type
            published_at = payload.published_at
            authority_override = payload.authority_override

            if raw_content is None and payload.uri.startswith("kb://"):
                for doc in CURATED_CORPUS:
                    if doc.uri == payload.uri:
                        raw_content = doc.content
                        title = title or doc.title
                        publisher = publisher or doc.publisher
                        source_type = doc.source_type
                        published_at = published_at or doc.published_at
                        authority_override = authority_override or doc.authority_score
                        break

            if raw_content is None and payload.uri.startswith("seed://"):
                for seed in ctx.seed_sources:
                    if seed.get("uri") == payload.uri:
                        raw_content = str(seed.get("content", ""))
                        title = title or seed.get("title")
                        publisher = publisher or seed.get("publisher")
                        authority_override = authority_override or seed.get("authority_score")
                        break

            if raw_content is None:
                with httpx.Client(
                    timeout=ctx.settings.fetch_timeout_seconds,
                    follow_redirects=False,
                ) as client:
                    resp = client.get(
                        payload.uri,
                        headers={"User-Agent": "AutonomousAIResearchBot/0.2"},
                    )
                    resp.raise_for_status()
                    content_bytes = resp.content[: ctx.settings.max_source_bytes]
                    raw_content = content_bytes.decode("utf-8", errors="replace")

            store = EvidenceStore(ctx.db)
            source, ev_items, dedup, injection_flags = store.ingest_source(
                run_id=ctx.run_id,
                task_id=ctx.task_id,
                uri=payload.uri,
                raw_content=raw_content,
                title=title,
                publisher=publisher,
                source_type=source_type,
                published_at=published_at,
                authority_override=authority_override,
            )

            if injection_flags:
                repo = ResearchRepository(ctx.db)
                repo.create_audit_event(
                    AuditEvent(
                        run_id=ctx.run_id,
                        actor="fetch_source",
                        event_type="prompt_injection_detected",
                        outcome="sanitized",
                        details_json={"uri": payload.uri, "patterns": injection_flags},
                    )
                )

            return FetchResult(
                source_id=str(source.id),
                uri=source.uri,
                title=source.title,
                deduplicated=dedup,
                evidence_count=len(ev_items),
                injection_flags=injection_flags,
            )

        res: FetchResult = execute_tracked_tool(
            ctx,
            self.name,
            {"uri": payload.uri, "simulate_failure": payload.simulate_failure},
            _exec,
        )
        return res
