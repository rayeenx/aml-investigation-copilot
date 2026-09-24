"""List the chat models currently available on your Groq account (to pick GROQ_MODEL)."""

from __future__ import annotations

import sys

from src.config import get_settings


def main() -> int:
    settings = get_settings()
    if not settings.groq_api_key:
        print("GROQ_API_KEY is not set in .env")
        return 1
    from groq import Groq

    for model in sorted(Groq(api_key=settings.groq_api_key).models.list().data, key=lambda m: m.id):
        print(f"{model.id:45s} context={getattr(model, 'context_window', '?')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
