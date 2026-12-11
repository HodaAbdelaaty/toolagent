import json
from pathlib import Path

from toolagent.logging_utils import TraceLogger


def test_log_writes_one_json_line_per_event(tmp_path: Path) -> None:
    path = tmp_path / "trace.jsonl"
    logger = TraceLogger(path=path, run_id="abc123")

    logger.log("api_call", model="test-model", input_tokens=5)
    logger.log("final_answer", text="hi")

    lines = path.read_text(encoding="utf-8").splitlines()
    assert len(lines) == 2

    first = json.loads(lines[0])
    assert first["event"] == "api_call"
    assert first["run_id"] == "abc123"
    assert first["input_tokens"] == 5
    assert "ts" in first

    assert json.loads(lines[1])["event"] == "final_answer"


def test_log_handles_non_json_values(tmp_path: Path) -> None:
    path = tmp_path / "trace.jsonl"
    logger = TraceLogger(path=path)

    logger.log("weird", where=Path("some/folder"))

    record = json.loads(path.read_text(encoding="utf-8"))
    assert "some" in record["where"]
