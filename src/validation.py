MAX_REQUEST_LENGTH = 500


def validate_request(request: str) -> str:
    """Return a trimmed listening request or raise a validation error."""
    if not isinstance(request, str):
        raise ValueError("The listening request must be text.")

    cleaned_request = request.strip()

    if not cleaned_request:
        raise ValueError("Enter a listening request.")

    if len(cleaned_request) > MAX_REQUEST_LENGTH:
        raise ValueError(
            f"Keep your listening request to {MAX_REQUEST_LENGTH} characters or fewer."
        )

    return cleaned_request




def validate_preferences(preferences: dict, allowed_moods: set[str]) -> dict:
    """Validate mood and energy preferences before scoring songs."""
    if not isinstance(preferences, dict):
        raise ValueError("Preferences must be a dictionary.")

    if set(preferences) != {"mood", "energy"}:
        raise ValueError("Preferences must contain only mood and energy.")

    mood = preferences["mood"]
    energy = preferences["energy"]

    if not isinstance(mood, str):
        raise ValueError("Mood must be text.")

    mood = mood.strip().lower()

    if mood not in allowed_moods:
        raise ValueError("Choose a mood available in the catalog.")

    if isinstance(energy, bool) or not isinstance(energy, (int, float)):
        raise ValueError("Energy must be a number.")

    if not 0.0 <= energy <= 1.0:
        raise ValueError("Energy must be between 0 and 1.")

    return {"mood": mood, "energy": float(energy)}



def validate_explanations(
    explanations: list,
    expected_ids: list[int],
) -> list[dict]:
    """Validate explanation structure and preserve retrieved song order."""
    if not isinstance(explanations, list):
        raise ValueError("Explanations must be a list.")

    if len(explanations) != len(expected_ids):
        raise ValueError("Each retrieved song must have one explanation.")

    validated = []

    for item, expected_id in zip(explanations, expected_ids):
        if not isinstance(item, dict) or set(item) != {"song_id", "explanation"}:
            raise ValueError("Each explanation must contain song_id and explanation.")

        if type(item["song_id"]) is not int or item["song_id"] != expected_id:
            raise ValueError("Explanation song IDs must match the retrieved order.")

        explanation = item["explanation"]

        if not isinstance(explanation, str):
            raise ValueError("Explanation must be text.")

        explanation = explanation.strip()

        if not 1 <= len(explanation) <= 500:
            raise ValueError("Explanation must contain 1 to 500 characters.")

        validated.append({"song_id": expected_id, "explanation": explanation})

    return validated


