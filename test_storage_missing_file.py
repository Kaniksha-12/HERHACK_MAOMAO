"""Tests for a log path that has not been created yet."""
from pathlib import Path

from storage import load_log


def test_missing_log_path_starts_as_an_empty_log(tmp_path: Path) -> None:
    path = tmp_path / "not-created.jsonl"

    log = load_log(path)

    assert not path.exists()
    assert log.entries == []
    assert log.verify()
