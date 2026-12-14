import hashlib
import re
from dataclasses import dataclass
from datetime import UTC, datetime
from urllib.parse import urlparse

from bs4 import BeautifulSoup

from app.security.sanitizer import sanitize_untrusted_text

AUTHORITY_RULES: list[tuple[str, float, str]] = [
    (".gov", 0.92, "government"),
    (".edu", 0.88, "academic"),
    ("arxiv.org", 0.86, "preprint_academic"),
    ("sec.gov", 0.95, "regulatory_filing"),
    ("langchain.com", 0.84, "official_docs"),
    ("postgresql.org", 0.90, "official_docs"),
    ("aws.amazon.com", 0.85, "official_docs"),
    ("docs.python.org", 0.90, "official_docs"),
    ("nist.gov", 0.94, "standards_body"),
    ("github.com", 0.72, "code_repository"),
    ("wikipedia.org", 0.75, "encyclopedia"),
    ("kb://", 0.85, "curated_kb"),
    ("seed://", 0.80, "user_seed"),
]


@dataclass
class NormalizedChunk:
    locator: str
    excerpt: str
    quality_score: float


@dataclass
class NormalizedSource:
    uri: str
    title: str
    publisher: str
    source_type: str
    published_at: datetime | None
    content_hash: str
    authority_score: float
    clean_text: str
    chunks: list[NormalizedChunk]
    injection_flags: list[str]


def compute_content_hash(text: str) -> str:
    canonical = re.sub(r"\s+", " ", text.strip())
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def classify_authority(uri: str, source_type: str = "web") -> tuple[float, str]:
    lowered = uri.lower()
    for pattern, score, classified_type in AUTHORITY_RULES:
        if pattern in lowered:
            return score, classified_type
    parsed = urlparse(uri)
    host = (parsed.hostname or "").lower()
    if host.endswith(".org"):
        return 0.72, source_type
    if "blog" in host or "medium.com" in host or "forum" in host:
        return 0.45, "blog_or_forum"
    return 0.60, source_type


def extract_clean_text_from_html(html_or_text: str) -> tuple[str, str | None]:
    if (
        "<html" not in html_or_text.lower()
        and "<body" not in html_or_text.lower()
        and "<p" not in html_or_text.lower()
    ):
        return html_or_text.strip(), None

    soup = BeautifulSoup(html_or_text, "html.parser")
    for tag in soup(["script", "style", "noscript", "iframe", "svg"]):
        tag.decompose()
    title_tag = soup.find("title")
    extracted_title = title_tag.get_text(" ", strip=True) if title_tag else None
    text = soup.get_text("\n", strip=True)
    return text, extracted_title


def chunk_text_with_locators(
    clean_text: str,
    authority_score: float,
    max_chunk_chars: int = 420,
) -> list[NormalizedChunk]:
    paragraphs = [p.strip() for p in re.split(r"\n{2,}|\r?\n", clean_text) if p.strip()]
    if not paragraphs:
        return []

    chunks: list[NormalizedChunk] = []
    for idx, para in enumerate(paragraphs, start=1):
        if len(para) <= max_chunk_chars:
            chunks.append(
                NormalizedChunk(
                    locator=f"paragraph:{idx}",
                    excerpt=para,
                    quality_score=round(authority_score, 4),
                )
            )
        else:
            sentences = re.split(r"(?<=[.!?])\s+", para)
            buf = ""
            sub_idx = 1
            for sent in sentences:
                if len(buf) + len(sent) + 1 > max_chunk_chars and buf:
                    chunks.append(
                        NormalizedChunk(
                            locator=f"paragraph:{idx}.part:{sub_idx}",
                            excerpt=buf.strip(),
                            quality_score=round(authority_score, 4),
                        )
                    )
                    buf = sent
                    sub_idx += 1
                else:
                    buf = f"{buf} {sent}".strip()
            if buf:
                chunks.append(
                    NormalizedChunk(
                        locator=f"paragraph:{idx}.part:{sub_idx}",
                        excerpt=buf.strip(),
                        quality_score=round(authority_score, 4),
                    )
                )
    return chunks


def normalize_source_content(
    *,
    uri: str,
    raw_content: str,
    title: str | None = None,
    publisher: str | None = None,
    source_type: str = "web",
    published_at: datetime | None = None,
    authority_override: float | None = None,
) -> NormalizedSource:
    extracted_text, html_title = extract_clean_text_from_html(raw_content)
    sanitized_text, injection_flags = sanitize_untrusted_text(extracted_text)

    parsed = urlparse(uri)
    resolved_publisher = publisher or (parsed.hostname or "internal-kb")
    resolved_title = title or html_title or f"Source from {resolved_publisher}"
    inferred_authority, inferred_type = classify_authority(uri, source_type)
    authority = authority_override if authority_override is not None else inferred_authority

    resolved_pub_date = published_at
    if resolved_pub_date is not None and resolved_pub_date.tzinfo is None:
        resolved_pub_date = resolved_pub_date.replace(tzinfo=UTC)

    chunks = chunk_text_with_locators(sanitized_text, authority)
    content_hash = compute_content_hash(sanitized_text)

    return NormalizedSource(
        uri=uri,
        title=resolved_title[:512],
        publisher=resolved_publisher[:255],
        source_type=inferred_type[:64],
        published_at=resolved_pub_date,
        content_hash=content_hash,
        authority_score=round(min(max(authority, 0.0), 1.0), 4),
        clean_text=sanitized_text,
        chunks=chunks,
        injection_flags=injection_flags,
    )
