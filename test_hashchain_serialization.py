"""Hash-chain digest expectations for the current JSON encoding."""
import hashlib
import json

from hashchain import EventLog


def test_entry_digest_covers_timestamp_event_and_previous_hash():
    log = EventLog()
    entry = log.add({"kind": "review", "status": "confirmed"})
    body = {"ts": entry["ts"], "event": entry["event"], "prev": "0" * 64}
    expected = hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest()
    assert entry["hash"] == expected


def test_nested_payload_change_invalidates_chain():
    log = EventLog()
    log.add({"kind": "detection", "metadata": {"zone": "north"}})
    log.entries[0]["event"]["metadata"]["zone"] = "south"
    assert log.verify() is False
