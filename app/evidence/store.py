import hashlib
import math
import re
import uuid
from datetime import UTC, datetime

from sqlalchemy.orm import Session

from app.models.claim import ClaimStatus
from app.models.evidence import Evidence
from app.models.source import Source
from app.repositories.research_repository import ResearchRepository
from app.sources.normalizer import normalize_source_content

EMBEDDING_DIM = 128


def compute_embedding(text: str, dim: int = EMBEDDING_DIM) -> list[float]:
    """Deterministic normalized hash-projection embedding (token + 3-gram features)."""
    vec = [0.0] * dim
    cleaned = re.sub(r"[^a-z0-9\s]", " ", text.lower())
    tokens = [t for t in cleaned.split() if len(t) > 1]
    features: list[str] = list(tokens)
    for tok in tokens:
        if len(tok) >= 4:
            for i in range(len(tok) - 2):
                features.append(tok[i : i + 3])

    if not features:
        return vec

    for feat in features:
        digest = hashlib.blake2b(feat.encode("utf-8"), digest_size=8).digest()
        idx = int.from_bytes(digest[:4], "big") % dim
        sign = 1.0 if (digest[4] & 1) == 0 else -1.0
        vec[idx] += sign

    norm = math.sqrt(sum(v * v for v in vec))
    if norm > 0:
        vec = [round(v / norm, 6) for v in vec]
    return vec


def cosine_similarity(a: list[float] | None, b: list[float] | None) -> float:
    if not a or not b or len(a) != len(b):
        return 0.0
    dot = sum(x * y for x, y in zip(a, b, strict=True))
    return max(0.0, min(1.0, dot))


def lexical_overlap_score(query: str, text: str) -> float:
    q_tokens = {t for t in re.findall(r"[a-z0-9]{2,}", query.lower())}
    t_tokens = {t for t in re.findall(r"[a-z0-9]{2,}", text.lower())}
    if not q_tokens or not t_tokens:
        return 0.0
    overlap = len(q_tokens & t_tokens)
    return overlap / math.sqrt(len(q_tokens) * len(t_tokens))


def compute_claim_confidence(
    *,
    authority_scores: list[float],
    supporting_count: int,
    contradicting_count: int,
    recency_years: float | None,
    status: ClaimStatus,
) -> tuple[float, str]:
    """Documented deterministic confidence scoring model (Section 12.3).

    Formula:
      confidence = clamp(
          0.40 * avg_source_authority
          + 0.25 * evidence_agreement
          + 0.15 * recency_score
          + 0.20 * verification_factor
          - conflict_penalty,
          0.0,
          0.98,
      )
    """
    if not authority_scores or supporting_count == 0:
        return 0.12, "No supporting evidence records linked; assigned baseline low confidence."

    avg_auth = sum(authority_scores) / len(authority_scores)
    total_links = max(supporting_count + contradicting_count, 1)
    agreement = supporting_count / total_links

    if recency_years is None:
        recency_score = 0.70
    elif recency_years <= 1.5:
        recency_score = 1.0
    elif recency_years <= 3.0:
        recency_score = 0.75
    else:
        recency_score = 0.40

    verification_map = {
        ClaimStatus.SUPPORTED: 1.0,
        ClaimStatus.PARTIALLY_SUPPORTED: 0.65,
        ClaimStatus.CONFLICTED: 0.45,
        ClaimStatus.OUTDATED: 0.35,
        ClaimStatus.UNSUPPORTED: 0.0,
    }
    verification_factor = verification_map.get(status, 0.3)
    conflict_penalty = 0.22 if contradicting_count > 0 or status == ClaimStatus.CONFLICTED else 0.0

    raw = (
        0.40 * avg_auth
        + 0.25 * agreement
        + 0.15 * recency_score
        + 0.20 * verification_factor
        - conflict_penalty
    )
    score = round(max(0.05, min(0.98, raw)), 4)
    rationale = (
        f"authority={avg_auth:.2f} (w=0.40), agreement={agreement:.2f} (w=0.25), "
        f"recency={recency_score:.2f} (w=0.15), verification={verification_factor:.2f} (w=0.20), "
        f"conflict_penalty={conflict_penalty:.2f}"
    )
    return score, rationale


class EvidenceStore:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.repo = ResearchRepository(db)

    def ingest_source(
        self,
        *,
        run_id: uuid.UUID,
        task_id: uuid.UUID | None,
        uri: str,
        raw_content: str,
        title: str | None = None,
        publisher: str | None = None,
        source_type: str = "web",
        published_at: datetime | None = None,
        authority_override: float | None = None,
    ) -> tuple[Source, list[Evidence], bool, list[str]]:
        """Normalize, deduplicate by content_hash, and store Source + Evidence chunks.

        Returns (source, created_evidence, deduplicated, injection_flags).
        """
        norm = normalize_source_content(
            uri=uri,
            raw_content=raw_content,
            title=title,
            publisher=publisher,
            source_type=source_type,
            published_at=published_at,
            authority_override=authority_override,
        )

        existing = self.repo.get_source_by_hash(run_id, norm.content_hash)
        if existing is not None:
            existing_ev = [
                ev
                for ev in self.repo.get_evidence_for_run(run_id, limit=500)[0]
                if ev.source_id == existing.id
            ]
            return existing, existing_ev, True, norm.injection_flags

        source = Source(
            run_id=run_id,
            uri=norm.uri,
            title=norm.title,
            publisher=norm.publisher,
            source_type=norm.source_type,
            published_at=norm.published_at,
            retrieved_at=datetime.now(UTC),
            content_hash=norm.content_hash,
            authority_score=norm.authority_score,
            raw_text=norm.clean_text,
            metadata_json={"injection_flags": norm.injection_flags},
        )
        self.repo.create_source(source)

        created_evidence: list[Evidence] = []
        for chunk in norm.chunks:
            ev = Evidence(
                run_id=run_id,
                source_id=source.id,
                task_id=task_id,
                locator=chunk.locator,
                excerpt=chunk.excerpt,
                quality_score=chunk.quality_score,
                embedding=compute_embedding(chunk.excerpt),
                captured_at=datetime.now(UTC),
            )
            self.repo.create_evidence(ev)
            created_evidence.append(ev)

        return source, created_evidence, False, norm.injection_flags

    def search_evidence(
        self,
        *,
        run_id: uuid.UUID,
        query: str,
        top_k: int = 8,
        mode: str = "hybrid",
    ) -> list[tuple[Evidence, float]]:
        items, _ = self.repo.get_evidence_for_run(run_id, limit=500)
        if not items:
            return []

        q_emb = compute_embedding(query)
        scored: list[tuple[Evidence, float]] = []
        for ev in items:
            lex = lexical_overlap_score(query, ev.excerpt)
            if mode == "lexical":
                score = lex
            else:
                sem = cosine_similarity(q_emb, ev.embedding)
                score = 0.55 * lex + 0.35 * sem + 0.10 * ev.quality_score
            scored.append((ev, round(score, 4)))

        scored.sort(key=lambda pair: pair[1], reverse=True)
        return scored[:top_k]
