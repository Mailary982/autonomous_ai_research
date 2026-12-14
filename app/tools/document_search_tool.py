from pydantic import BaseModel

from app.evidence.store import EvidenceStore
from app.tools.base import ToolContext, execute_tracked_tool


class DocumentSearchHit(BaseModel):
    evidence_id: str
    source_id: str
    locator: str
    excerpt: str
    score: float


class DocumentSearchTool:
    name = "document_search"

    def run(
        self,
        ctx: ToolContext,
        query: str,
        top_k: int = 8,
        mode: str = "hybrid",
    ) -> list[DocumentSearchHit]:
        def _exec() -> list[DocumentSearchHit]:
            store = EvidenceStore(ctx.db)
            matches = store.search_evidence(
                run_id=ctx.run_id,
                query=query,
                top_k=top_k,
                mode=mode,
            )
            return [
                DocumentSearchHit(
                    evidence_id=str(ev.id),
                    source_id=str(ev.source_id),
                    locator=ev.locator,
                    excerpt=ev.excerpt,
                    score=score,
                )
                for ev, score in matches
            ]

        res: list[DocumentSearchHit] = execute_tracked_tool(
            ctx,
            self.name,
            {"query": query, "top_k": top_k, "mode": mode},
            _exec,
        )
        return res
