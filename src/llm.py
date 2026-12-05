"""Thin Groq client. The model id comes from GROQ_MODEL because Groq's catalogue changes."""

from __future__ import annotations

import logging
import time
from typing import Any, Protocol

from src.config import LLMConfig, Settings

logger = logging.getLogger(__name__)


class ChatClient(Protocol):
    def complete(self, messages: list[dict[str, Any]], *, json_mode: bool = False) -> str: ...


class GroqChat:
    """Groq chat completions.

    * ``json_mode`` asks the API for a single JSON object (the caller still validates it).
    * 429 / 5xx errors are retried by the SDK with exponential back-off (``max_retries``).
    * ``last_call`` keeps the model id, token usage and latency of the latest call for the audit log.
    """

    def __init__(self, settings: Settings, cfg: LLMConfig) -> None:
        if not settings.groq_api_key:
            raise RuntimeError("GROQ_API_KEY is not set (see .env.example)")
        if not settings.groq_model:
            raise RuntimeError("GROQ_MODEL is not set; list models with: python -m scripts.list_groq_models")
        from groq import Groq

        self.client = Groq(api_key=settings.groq_api_key, timeout=cfg.timeout_s, max_retries=cfg.max_retries)
        self.model = settings.groq_model
        self.cfg = cfg
        self.last_call: dict[str, Any] = {}

    def complete(self, messages: list[dict[str, Any]], *, json_mode: bool = False) -> str:
        kwargs: dict[str, Any] = {
            "model": self.model,
            "messages": messages,
            "temperature": self.cfg.temperature,
            "max_tokens": self.cfg.max_tokens,
        }
        if json_mode:
            kwargs["response_format"] = {"type": "json_object"}
        if self.cfg.reasoning_effort:
            kwargs["reasoning_effort"] = self.cfg.reasoning_effort
        start = time.perf_counter()
        resp = self.client.chat.completions.create(**kwargs)
        usage = resp.usage.model_dump() if resp.usage else {}
        self.last_call = {
            "model": resp.model or self.model,
            "latency_s": round(time.perf_counter() - start, 3),
            "usage": {k: usage.get(k) for k in ("prompt_tokens", "completion_tokens", "total_tokens")},
            "finish_reason": resp.choices[0].finish_reason,
        }
        logger.debug("groq %s", self.last_call)
        return resp.choices[0].message.content or ""
