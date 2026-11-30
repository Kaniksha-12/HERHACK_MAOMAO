"""Boundary cases for detection schema field types and values."""
import pytest

from event_schema import validate_detection


@pytest.mark.parametrize("value", [True, "0.5", None])
def test_confidence_rejects_non_numeric_values(value) -> None:
    event = {"kind": "detection", "camera": "north", "label": "person", "confidence": value}

    with pytest.raises(ValueError, match="confidence must be a number"):
        validate_detection(event)


@pytest.mark.parametrize("field", ["camera", "label"])
def test_text_fields_reject_whitespace_only(field: str) -> None:
    event = {"kind": "detection", "camera": "north", "label": "person", "confidence": 0.5}
    event[field] = " \t "

    with pytest.raises(ValueError, match=f"{field} must be a non-empty string"):
        validate_detection(event)
