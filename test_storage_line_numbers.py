"""Tests that storage errors identify the malformed record line."""
import json
from pathlib import Path

import pytest

from storage import load_log


def test_non_object_record_reports_its_line_number(tmp_path: Path) -> None:
    path = tmp_path / "events.jsonl"
    path.write_text('{}\n[]\n', encoding="utf-8")

    with pytest.raises(ValueError, match="invalid log at line 2: record must be a JSON object"):
        load_log(path)


def test_incomplete_record_reports_its_line_number(tmp_path: Path) -> None:
    path = tmp_path / "events.jsonl"
    path.write_text('{}\n' + json.dumps({"ts": 1.0, "event": {"kind": "review"}}) + '\n', encoding="utf-8")

    with pytest.raises(ValueError, match="invalid log at line 2: record must contain exactly"):
        load_log(path)
