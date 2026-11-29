from .check_retrieval import main as run_request
from .validation import validate_request


def main() -> None:
    """Read one listening request and run the recommendation pipeline."""
    print("MoodFirst — AI Music Discovery")
    print("Your request will be sent to Google Gemini.")
    print("Use music preferences only; do not enter private information.")

    try:
        request = input("\nWhat would you like to listen to? ")
        request = validate_request(request)
    except ValueError as error:
        print(f"Invalid request: {error}")
        return
    except (EOFError, KeyboardInterrupt):
        print("\nRequest cancelled.")
        return

    run_request(request)


if __name__ == "__main__":
    main()
    