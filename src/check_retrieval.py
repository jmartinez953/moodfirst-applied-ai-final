from .ai_preferences import parse_preferences
from .config import PROJECT_ROOT
from .recommender import load_songs, recommend_songs
from .ai_explanations import generate_explanations
from .manual_preferences import ask_manual_preferences

def main(request: str = "I want chill music with energy 0.35.") -> None:
    """Check AI preference parsing followed by catalog retrieval."""
    songs = load_songs(str(PROJECT_ROOT / "data" / "songs.csv"))
    moods = {song["mood"].strip().lower() for song in songs}

    try:
        preferences = parse_preferences(request, moods)
        preference_source = "AI interpretation"
    except (ValueError, RuntimeError):
        print("AI interpretation was unavailable or did not produce usable preferences.")
        preferences = ask_manual_preferences(moods)
        if preferences is None:
            print("No recommendations requested.")
            return
        preference_source = "Manual selection"

    recommendations = recommend_songs(preferences, songs, k=3)

    try:
        explanations = generate_explanations(preferences, recommendations)
        explanation_source = "AI-generated; structure and song IDs validated"
    except (ValueError, RuntimeError):
        explanations = [
            {"song_id": song["id"], "explanation": reason}
            for song, score, reason in recommendations
        ]
        explanation_source = "Rule-based fallback: AI output unavailable or invalid"


    print(f"Request: {request}")
    print(f"Preference source: {preference_source}")
    print(f"Validated preferences: {preferences}")
    print(f"Explanation source: {explanation_source}")

    paired_results = zip(recommendations, explanations, strict=True)

    for rank, (recommendation, item) in enumerate(paired_results, start=1):
        song, score, scoring_reason = recommendation
        print(f"{rank}. {song['title']} — Score: {score:.2f}")
        print(f"   Explanation: {item['explanation']}")
        print(f"   Scoring evidence: {scoring_reason}")


if __name__ == "__main__":
    main()