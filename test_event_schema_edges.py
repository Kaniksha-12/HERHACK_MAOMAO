"""Edge cases for the detection event validator."""
import pytest
from event_schema import validate_detection


def event():
    return {"kind": "detection", "camera": "north", "label": "person", "confidence": 0.5}


@pytest.mark.parametrize("confidence", [0, 1, 0.0, 1.0])
def test_confidence_boundaries_are_valid(confidence):
    candidate = event()
    candidate["confidence"] = confidence
    assert validate_detection(candidate) is None


@pytest.mark.parametrize("value", [None, [], "not-an-object"])
def test_non_mapping_event_is_rejected(value):
    with pytest.raises(ValueError, match="event must be an object"):
        validate_detection(value)


@pytest.mark.parametrize("field", ["camera", "label"])
def test_blank_text_is_rejected(field):
    candidate = event()
    candidate[field] = "   "
    with pytest.raises(ValueError, match=field):
        validate_detection(candidate)
