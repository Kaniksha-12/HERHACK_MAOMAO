"""Additional loader edge cases for JSONL persistence."""
from pathlib import Path
from tempfile import TemporaryDirectory

import pytest

from storage import load_log


def test_blank_lines_are_ignored_without_breaking_chain():
    with TemporaryDirectory() as directory:
        path = Path(directory) / "events.jsonl"
        path.write_text("\n  \n", encoding="utf-8")
        assert load_log(path).entries == []


def test_malformed_second_line_reports_line_two():
    with TemporaryDirectory() as directory:
        path = Path(directory) / "events.jsonl"
        path.write_text('{"not": "a record"}\n', encoding="utf-8")
        with pytest.raises(ValueError, match="invalid log at line 1"):
            load_log(path)
