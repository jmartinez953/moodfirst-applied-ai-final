from .config import PROJECT_ROOT
from .recommender import load_songs, recommend_songs
from .validation import validate_preferences, validate_request


def main() -> None:
    """Run predefined local evaluation cases and report pass/fail results."""
    songs = load_songs(str(PROJECT_ROOT / "data" / "songs.csv"))
    moods = {song["mood"].strip().lower() for song in songs}
    passed = 0

    ranking_cases = [
        ("Chill", {"mood": "chill", "energy": 0.35}, [4, 2, 6]),
        ("Happy", {"mood": "happy", "energy": 0.90}, [1, 10, 3]),
        ("Intense", {"mood": "intense", "energy": 0.95}, [5, 3, 17]),
    ]

    for name, preferences, expected_ids in ranking_cases:
        validated = validate_preferences(preferences, moods)
        results = recommend_songs(validated, songs, k=3)
        actual_ids = [song["id"] for song, score, reason in results]
        success = actual_ids == expected_ids
        passed += int(success)
        status = "PASS" if success else "FAIL"
        print(f"{status}: {name} — expected {expected_ids}, got {actual_ids}")

    for name, request in [("Empty input", ""), ("Oversized input", "a" * 501)]:
        try:
            validate_request(request)
            success = False
        except ValueError:
            success = True
        passed += int(success)
        status = "PASS" if success else "FAIL"
        print(f"{status}: {name} rejected")

    total = len(ranking_cases) + 2
    print(f"\nSummary: {passed}/{total} cases passed.")
    print("Scope: local validation and retrieval; no live AI evaluation.")
    raise SystemExit(0 if passed == total else 1)


if __name__ == "__main__":
    main()