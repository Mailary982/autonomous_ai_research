from app.sources.curated_kb import CURATED_CORPUS, CuratedDocument, search_curated_corpus
from app.sources.normalizer import (
    NormalizedChunk,
    NormalizedSource,
    classify_authority,
    compute_content_hash,
    normalize_source_content,
)

__all__ = [
    "CURATED_CORPUS",
    "CuratedDocument",
    "NormalizedChunk",
    "NormalizedSource",
    "classify_authority",
    "compute_content_hash",
    "normalize_source_content",
    "search_curated_corpus",
]
