"""Central configuration: every tunable setting lives here."""

from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv

# Reads the .env file (if present) and puts its values into os.environ.
load_dotenv()

DEFAULT_MODEL = "claude-haiku-5-5"


@dataclass(frozen=True)
class Config:
    """Immutable settings object passed around instead of global variables."""

    api_key: str
    model: str = DEFAULT_MODEL
    max_tokens: int = 1024
    max_steps: int = 10


def load_config() -> Config:
    """Build a Config from environment variables, failing early and clearly."""
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key or api_key == "your-key-here":
        raise RuntimeError(
            "ANTHROPIC_API_KEY is not set. Copy .env.example to .env "
            "and paste your real key there."
        )
    return Config(
        api_key=api_key,
        model=os.environ.get("TOOLAGENT_MODEL", DEFAULT_MODEL),
    )
