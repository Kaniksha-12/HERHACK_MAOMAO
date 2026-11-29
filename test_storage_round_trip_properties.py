"""Round-trip properties for events with varying JSON payloads."""
from pathlib import Path
from tempfile import TemporaryDirectory

from hashchain import EventLog
from storage import load_log, save_log


def test_round_trip_keeps_mixed_json_payloads_and_verifies():
    with TemporaryDirectory() as directory:
        path = Path(directory) / "events.jsonl"
        log = EventLog()
        log.add({"kind": "detection", "confidence": 0.0, "tags": ["gate", "night"]})
        log.add({"kind": "review", "approved": False, "meta": {"count": 2}})
        save_log(log, path)
        restored = load_log(path)
        assert restored.entries == log.entries
        assert restored.verify()
