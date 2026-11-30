"""Tests for the exact persisted JSONL envelope."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import pytest

from hashchain import EventLog
from storage import load_log, save_log


@pytest.mark.parametrize("extra", [{"debug": True}, {"debug": None}])
def test_loader_rejects_unhashed_extra_fields(extra):
    with TemporaryDirectory() as directory:
        path = Path(directory) / "events.jsonl"
        log = EventLog()
        entry = log.add({"kind": "detection", "camera": "north"})
        entry.update(extra)
        path.write_text(json.dumps(entry) + "\n", encoding="utf-8")
        with pytest.raises(ValueError, match="exactly ts, event, prev, and hash"):
            load_log(path)


def test_loader_accepts_exact_envelope_written_by_saver():
    with TemporaryDirectory() as directory:
        path = Path(directory) / "events.jsonl"
        original = EventLog()
        original.add({"kind": "detection", "camera": "north"})
        save_log(original, path)
        loaded = load_log(path)
        assert loaded.entries == original.entries
        assert loaded.verify()
