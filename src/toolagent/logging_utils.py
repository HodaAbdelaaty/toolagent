"""JSONL trace logging: one JSON object per line, one line per event."""

from __future__ import annotations

import json
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

DEFAULT_TRACE_DIR = Path("traces")


class TraceLogger:
    """Appends structured events to a .jsonl file.

    Every record gets a timestamp, the run id, and an event name,
    plus whatever extra fields the caller passes in.
    """

    def __init__(self, path: Path | None = None, run_id: str | None = None) -> None:
        self.run_id = run_id or uuid.uuid4().hex[:8]
        self.path = path or DEFAULT_TRACE_DIR / f"{self.run_id}.jsonl"
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def log(self, event: str, **fields: Any) -> None:
        record = {
            "ts": datetime.now(timezone.utc).isoformat(),
            "run_id": self.run_id,
            "event": event,
            **fields,
        }
        # default=str means odd objects (Path, datetime) become strings
        # instead of crashing the logger.
        with self.path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(record, default=str) + "\n")
