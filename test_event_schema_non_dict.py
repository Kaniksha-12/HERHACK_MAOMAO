"""Ensure the event validator rejects values that are not event objects."""
import pytest

from event_schema import validate_detection


@pytest.mark.parametrize("event", [None, [], "detection", 42])
def test_non_dictionary_event_is_rejected(event) -> None:
    with pytest.raises(ValueError, match="event must be an object"):
        validate_detection(event)
