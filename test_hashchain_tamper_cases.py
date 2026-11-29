"""Additional mutation tests for hash-chain integrity checks."""
from hashchain import EventLog


def test_timestamp_mutation_breaks_verification() -> None:
    log = EventLog()
    log.add({"kind": "detection", "camera": "north"})

    log.entries[0]["ts"] += 1

    assert not log.verify()


def test_previous_digest_mutation_breaks_verification() -> None:
    log = EventLog()
    log.add({"kind": "detection", "camera": "north"})

    log.entries[0]["prev"] = "f" * 64

    assert not log.verify()


def test_second_entry_mutation_breaks_verification() -> None:
    log = EventLog()
    log.add({"kind": "detection", "camera": "north"})
    log.add({"kind": "review", "status": "confirmed"})

    log.entries[1]["event"]["status"] = "rejected"

    assert not log.verify()
