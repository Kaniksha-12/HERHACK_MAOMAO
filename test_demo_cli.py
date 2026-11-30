"""CLI regression tests for custom event input."""
import json
import subprocess
import sys
from pathlib import Path


def run_demo(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(Path(__file__).with_name("demo.py")), *args],
        capture_output=True,
        text=True,
        check=False,
    )


def test_event_json_appends_the_supplied_object(tmp_path: Path) -> None:
    log_path = tmp_path / "events.jsonl"
    event = {"kind": "detection", "camera": "loading-bay", "confidence": 0.7}

    result = run_demo("--log", str(log_path), "--event-json", json.dumps(event))

    assert result.returncode == 0, result.stderr
    record = json.loads(log_path.read_text(encoding="utf-8"))
    assert record["event"] == event
    assert result.stdout.endswith(f"Saved 1 entries to {log_path}\n")


def test_invalid_event_json_fails_without_creating_log(tmp_path: Path) -> None:
    log_path = tmp_path / "events.jsonl"

    result = run_demo("--log", str(log_path), "--event-json", "{")

    assert result.returncode == 2
    assert "--event-json must be valid JSON" in result.stderr
    assert not log_path.exists()


def test_non_object_event_json_fails_without_creating_log(tmp_path: Path) -> None:
    log_path = tmp_path / "events.jsonl"

    result = run_demo("--log", str(log_path), "--event-json", "[1, 2]")

    assert result.returncode == 2
    assert "--event-json must contain a JSON object" in result.stderr
    assert not log_path.exists()
