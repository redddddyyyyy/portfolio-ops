"""Runtime configuration.

Token handling rules (HERMES.md section 9): the token is read from the
environment only, never logged, never echoed, never written to reports.
"""

from __future__ import annotations

import os
from pathlib import Path

from pydantic import BaseModel

ENV_TOKEN_VAR = "GITHUB_TOKEN"  # noqa: S105 — env var *name*, not a credential

FIXTURES_DIR = Path(__file__).resolve().parents[2] / "tests" / "fixtures"


class Settings(BaseModel):
    """Resolved runtime settings. Construct via load_settings()."""

    offline: bool = False
    llm_enabled: bool = False
    out_dir: Path = Path("artifacts")
    cache_path: Path = Path(".portfolio_ops") / "cache.sqlite3"

    def token_present(self) -> bool:
        """Report whether a token exists without ever exposing its value."""
        return bool(os.environ.get(ENV_TOKEN_VAR))


def load_settings(offline: bool = False, llm_enabled: bool = False) -> Settings:
    return Settings(offline=offline, llm_enabled=llm_enabled)
