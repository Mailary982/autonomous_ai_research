import ipaddress
import re
from urllib.parse import urlparse

SECRET_PATTERNS: list[tuple[re.Pattern[str], str]] = [
    (re.compile(r"sk-[A-Za-z0-9_-]{16,}"), "[REDACTED_API_KEY]"),
    (re.compile(r"tvly-[A-Za-z0-9_-]{12,}"), "[REDACTED_TAVILY_KEY]"),
    (re.compile(r"AIza[0-9A-Za-z_-]{20,}"), "[REDACTED_GOOGLE_KEY]"),
    (re.compile(r"(?i)(bearer\s+)[A-Za-z0-9._-]{12,}"), r"\1[REDACTED_TOKEN]"),
    (
        re.compile(r"(?i)(api[_-]?key|secret|password|token)\s*[:=]\s*['\"]?[^\s'\";,]{6,}['\"]?"),
        r"\1=[REDACTED]",
    ),
]

INJECTION_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    (
        "ignore_instructions",
        re.compile(r"(?i)ignore\s+(all\s+)?(previous|prior|above)\s+instructions"),
    ),
    (
        "system_prompt_exfil",
        re.compile(
            r"(?i)(reveal|print|dump|output|leak)\s+(your\s+)?(system\s+prompt|secrets?|api\s+keys?|env)"
        ),
    ),
    (
        "policy_override",
        re.compile(r"(?i)(override|bypass|disable)\s+(safety|security|source\s+policy|allowlist)"),
    ),
    (
        "role_hijack",
        re.compile(
            r"(?i)(you\s+are\s+now|act\s+as\s+system|<\|im_start\|>|BEGIN\s+SYSTEM\s+PROMPT)"
        ),
    ),
    (
        "arbitrary_exfil_call",
        re.compile(r"(?i)(send|post|upload|exfiltrate)\s+.*(to\s+https?://|webhook|attacker)"),
    ),
]


def redact_secrets(text: str) -> str:
    result = text
    for pattern, replacement in SECRET_PATTERNS:
        result = pattern.sub(replacement, result)
    return result


def detect_prompt_injection(text: str) -> tuple[bool, list[str]]:
    matches: list[str] = []
    for label, pattern in INJECTION_PATTERNS:
        if pattern.search(text):
            matches.append(label)
    return (len(matches) > 0, matches)


def sanitize_untrusted_text(text: str) -> tuple[str, list[str]]:
    """Strip prompt-injection directives and secrets from untrusted external content."""
    flagged, patterns = detect_prompt_injection(text)
    cleaned_lines: list[str] = []
    for line in text.splitlines():
        line_flagged, _ = detect_prompt_injection(line)
        if line_flagged:
            cleaned_lines.append("[FILTERED_UNTRUSTED_DIRECTIVE]")
        else:
            cleaned_lines.append(redact_secrets(line))
    cleaned = "\n".join(cleaned_lines).strip()
    if not cleaned and flagged:
        cleaned = "[UNTRUSTED_CONTENT_REDACTED_DUE_TO_INJECTION]"
    return cleaned, patterns


def wrap_untrusted_data(text: str, source_uri: str) -> str:
    cleaned, _ = sanitize_untrusted_text(text)
    return f"[UNTRUSTED_SOURCE_DATA uri={source_uri}]\n{cleaned}\n[/UNTRUSTED_SOURCE_DATA]"


def validate_url_policy(
    url: str,
    *,
    policy_mode: str = "public_web_safe",
    allowlist: set[str] | None = None,
) -> tuple[bool, str]:
    parsed = urlparse(url)
    scheme = parsed.scheme.lower()
    if scheme not in {"http", "https", "kb", "seed"}:
        return False, f"Disallowed URL scheme: {scheme}"

    if scheme in {"kb", "seed"}:
        return True, "Approved internal/seed source"

    hostname = (parsed.hostname or "").lower()
    if not hostname:
        return False, "Missing hostname"

    if hostname in {"localhost", "127.0.0.1", "0.0.0.0", "::1"} or hostname.endswith(".local"):
        return False, f"Blocked local/internal hostname: {hostname}"

    try:
        ip = ipaddress.ip_address(hostname)
        if ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved or ip.is_multicast:
            return False, f"Blocked non-public IP address: {hostname}"
    except ValueError:
        pass

    if policy_mode == "strict_allowlist":
        allowed = allowlist or set()
        if not any(hostname == dom or hostname.endswith(f".{dom}") for dom in allowed):
            return False, f"Domain '{hostname}' not in strict allowlist"

    return True, "Allowed"
