"""Edge cases for verifying an in-memory hash chain."""
from hashchain import EventLog


def test_empty_log_verifies() -> None:
    assert EventLog().verify()


def test_appending_after_tampering_does_not_repair_chain() -> None:
    log = EventLog()
    log.add({"kind": "detection", "camera": "east"})
    log.entries[0]["event"]["camera"] = "changed"

    log.add({"kind": "review", "status": "checked"})

    assert not log.verify()


def test_later_entry_detects_prior_hash_mutation() -> None:
    log = EventLog()
    log.add({"kind": "detection", "camera": "east"})
    log.add({"kind": "review", "status": "checked"})
    original_second_prev = log.entries[1]["prev"]

    log.entries[0]["hash"] = "f" * 64

    assert log.entries[1]["prev"] == original_second_prev
    assert not log.verify()
