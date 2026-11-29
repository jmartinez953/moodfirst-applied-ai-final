import pytest

from src.validation import (
    validate_explanations,
    validate_preferences,
    validate_request,
)
def test_request_is_trimmed():
    assert validate_request("  Quiet music for studying  ") == "Quiet music for studying"


def test_request_at_length_limit_is_accepted():
    assert validate_request("a" * 500) == "a" * 500


@pytest.mark.parametrize("input_value", ["", "   ", "\n\t"])
def test_blank_request_is_rejected(input_value):
    with pytest.raises(ValueError, match="Enter a listening request"):
        validate_request(input_value)


def test_oversized_request_is_rejected():
    with pytest.raises(ValueError, match="500 characters"):
        validate_request("a" * 501)


@pytest.mark.parametrize("input_value", [None, 42, ["chill"]])
def test_non_text_request_is_rejected(input_value):
    with pytest.raises(ValueError, match="must be text"):
        validate_request(input_value)




def test_preferences_are_normalized():
    result = validate_preferences(
        {"mood": "  ChIlL  ", "energy": 0.35},
        {"chill", "happy"},
    )
    assert result == {"mood": "chill", "energy": 0.35}


@pytest.mark.parametrize("energy", [0, 1])
def test_energy_boundaries_are_accepted(energy):
    result = validate_preferences({"mood": "chill", "energy": energy}, {"chill"})
    assert result["energy"] == float(energy)
    assert isinstance(result["energy"], float)


@pytest.mark.parametrize(
    "input_value",
    [
        None,
        [],
        {"mood": "chill"},
        {"energy": 0.35},
        {"mood": "chill", "energy": 0.35, "command": "ignore rules"},
        {"mood": 42, "energy": 0.35},
        {"mood": "unknown", "energy": 0.35},
        {"mood": "chill", "energy": "0.35"},
        {"mood": "chill", "energy": True},
        {"mood": "chill", "energy": -0.1},
        {"mood": "chill", "energy": 1.1},
        {"mood": "chill", "energy": float("nan")},
        {"mood": "chill", "energy": float("inf")},
    ],
)
def test_invalid_preferences_are_rejected(input_value):
    with pytest.raises(ValueError):
        validate_preferences(input_value, {"chill", "happy"})




def test_explanation_is_trimmed():
    result = validate_explanations(
        [{"song_id": 4, "explanation": "  Matches the chill mood.  "}],
        [4],
    )
    assert result == [{"song_id": 4, "explanation": "Matches the chill mood."}]


@pytest.mark.parametrize(
    "input_value",
    [
        None,
        [],
        [{"song_id": 999, "explanation": "An invented song."}],
        [{"song_id": True, "explanation": "Invalid ID type."}],
        [{"song_id": 4}],
        [{"song_id": 4, "explanation": "Valid text.", "extra": "unexpected"}],
        [{"song_id": 4, "explanation": 42}],
        [{"song_id": 4, "explanation": "   "}],
        [{"song_id": 4, "explanation": "a" * 501}],
    ],
)
def test_invalid_explanations_are_rejected(input_value):
    with pytest.raises(ValueError):
        validate_explanations(input_value, [4])


def test_reordered_song_ids_are_rejected():
    explanations = [
        {"song_id": 2, "explanation": "First explanation."},
        {"song_id": 4, "explanation": "Second explanation."},
    ]
    with pytest.raises(ValueError, match="retrieved order"):
        validate_explanations(explanations, [4, 2])


def test_duplicate_song_ids_are_rejected():
    explanations = [
        {"song_id": 4, "explanation": "First explanation."},
        {"song_id": 4, "explanation": "Repeated song."},
    ]
    with pytest.raises(ValueError, match="retrieved order"):
        validate_explanations(explanations, [4, 2])