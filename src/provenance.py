"""Version information recorded with every result (evaluation files, audit log, reports)."""

from __future__ import annotations

import subprocess

from src.config import PROJECT_ROOT


def git_commit() -> str | None:
    try:
        return subprocess.run(
            ["git", "rev-parse", "--short", "HEAD"], cwd=PROJECT_ROOT, capture_output=True, text=True, check=True
        ).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return None
