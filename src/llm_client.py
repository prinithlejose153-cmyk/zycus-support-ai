"""Small provider abstraction for deterministic tests and a real LLM path.

The application never requires a network call to run its tests. When a provider
key is configured, the same interface can call a Groq OpenAI-compatible
endpoint. Structured JSON is parsed and validated by the task modules.
"""
from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from dataclasses import dataclass

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

PROMPT_VERSIONS = {
    "triage.v2": "2026-08-26 — structured triage with KB grounding and prompt-injection defense",
    "tam_brief.v2": "2026-08-26 — evidence-first deterministic account synthesis",
    "eval_judge.v1": "2026-08-26 — relevance judge",
}


@dataclass(frozen=True)
class LLMResponse:
    text: str
    model: str
    prompt_version: str
    backend: str


class BaseLLM:
    backend_name = "base"

    def complete(self, *, system: str, user: str, prompt_version: str, temperature: float = 0.0) -> LLMResponse:
        raise NotImplementedError


class DeterministicLLM(BaseLLM):
    """No-network backend used for tests and local fallback behavior.

    Task modules still perform their deterministic evidence/rule logic when this
    backend is active; this class exists so the provider boundary is explicit.
    """

    backend_name = "deterministic-fallback"

    def complete(self, *, system: str, user: str, prompt_version: str, temperature: float = 0.0) -> LLMResponse:
        return LLMResponse(text="", model="deterministic-fallback-v1", prompt_version=prompt_version, backend=self.backend_name)


class GroqLLM(BaseLLM):
    backend_name = "groq"

    def __init__(self, api_key: str, model: str, timeout_seconds: float = 20.0):
        self.api_key = api_key
        self.model = model
        self.timeout_seconds = timeout_seconds
        self.endpoint = "https://api.groq.com/openai/v1/chat/completions"

    def complete(self, *, system: str, user: str, prompt_version: str, temperature: float = 0.0) -> LLMResponse:
        payload = {
            "model": self.model,
            "temperature": temperature,
            "seed": 42,
            "response_format": {"type": "json_object"},
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
        }
        request = urllib.request.Request(
            self.endpoint,
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=self.timeout_seconds) as response:
                body = json.loads(response.read().decode("utf-8"))
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, KeyError) as exc:
            raise RuntimeError(f"LLM request failed: {exc}") from exc

        text = body["choices"][0]["message"]["content"]
        return LLMResponse(text=text, model=self.model, prompt_version=prompt_version, backend=self.backend_name)


def get_llm() -> BaseLLM:
    api_key = os.getenv("GROQ_API_KEY", "").strip()
    if not api_key:
        return DeterministicLLM()
    return GroqLLM(
        api_key=api_key,
        model=os.getenv("GROQ_MODEL", "llama-3.1-8b-instant"),
        timeout_seconds=float(os.getenv("LLM_TIMEOUT_SECONDS", "20")),
    )
