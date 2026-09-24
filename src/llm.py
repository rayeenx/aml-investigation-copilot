"""Thin Groq client. The model id comes from GROQ_MODEL because Groq's catalogue changes."""

from __future__ import annotations

import logging
from typing import Any, Protocol

from src.config import LLMConfig, Settings

logger = logging.getLogger(__name__)


class ChatClient(Protocol):
    def complete(self, messages: list[dict[str, Any]]) -> str: ...


class GroqChat:
    def __init__(self, settings: Settings, cfg: LLMConfig) -> None:
        if not settings.groq_api_key:
            raise RuntimeError("GROQ_API_KEY is not set (see .env.example)")
        if not settings.groq_model:
            raise RuntimeError("GROQ_MODEL is not set; list models with: python -m scripts.list_groq_models")
        from groq import Groq

        self.client = Groq(api_key=settings.groq_api_key, timeout=cfg.timeout_s)
        self.model = settings.groq_model
        self.cfg = cfg

    def complete(self, messages: list[dict[str, Any]]) -> str:
        resp = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=self.cfg.temperature,
            max_tokens=self.cfg.max_tokens,
        )
        return resp.choices[0].message.content or ""
