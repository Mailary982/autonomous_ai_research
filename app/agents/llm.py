import hashlib
import json
import time
from typing import Any

import httpx

from app.config.settings import Settings, get_settings


class LLMGateway:
    """Thin abstraction over configured LLM provider with deterministic offline fallback."""

    def __init__(self, settings: Settings | None = None) -> None:
        self.settings = settings or get_settings()

    def estimate_tokens(self, text: str) -> int:
        return max(1, len(text) // 4)

    def complete_json(
        self,
        *,
        system_prompt: str,
        user_prompt: str,
        fallback_payload: dict[str, Any],
        fast: bool = False,
    ) -> tuple[dict[str, Any], dict[str, int | str]]:
        start = time.perf_counter()
        model = self.settings.fast_model_name if fast else self.settings.model_name
        p_tokens = self.estimate_tokens(system_prompt + "\n" + user_prompt)

        if self.settings.llm_provider == "openai" and self.settings.llm_api_key:
            base_url = (self.settings.llm_base_url or "https://api.openai.com/v1").rstrip("/")
            try:
                resp = httpx.post(
                    f"{base_url}/chat/completions",
                    headers={
                        "Authorization": f"Bearer {self.settings.llm_api_key}",
                        "Content-Type": "application/json",
                    },
                    json={
                        "model": model,
                        "messages": [
                            {"role": "system", "content": system_prompt},
                            {"role": "user", "content": user_prompt},
                        ],
                        "response_format": {"type": "json_object"},
                        "temperature": 0.1,
                    },
                    timeout=30.0,
                )
                resp.raise_for_status()
                body = resp.json()
                raw_text = body["choices"][0]["message"]["content"]
                parsed = json.loads(raw_text)
                usage = body.get("usage", {})
                prompt_toks = int(usage.get("prompt_tokens", p_tokens))
                comp_toks = int(usage.get("completion_tokens", self.estimate_tokens(raw_text)))
                tot_toks = prompt_toks + comp_toks
                latency = int((time.perf_counter() - start) * 1000)
                return parsed, {
                    "model": model,
                    "prompt_tokens": prompt_toks,
                    "completion_tokens": comp_toks,
                    "tokens": tot_toks,
                    "cost_units": max(1, tot_toks // 100),
                    "latency_ms": latency,
                }
            except Exception:
                pass

        # Deterministic offline mode (reproducible, zero external API failures)
        c_tokens = self.estimate_tokens(json.dumps(fallback_payload, default=str))
        tot_toks = p_tokens + c_tokens
        latency = int((time.perf_counter() - start) * 1000)
        return fallback_payload, {
            "model": model,
            "prompt_tokens": p_tokens,
            "completion_tokens": c_tokens,
            "tokens": tot_toks,
            "cost_units": max(1, tot_toks // 200),
            "latency_ms": latency,
        }

    @staticmethod
    def hash_payload(payload: Any) -> str:
        raw = json.dumps(payload, sort_keys=True, default=str)
        return hashlib.sha256(raw.encode("utf-8")).hexdigest()
