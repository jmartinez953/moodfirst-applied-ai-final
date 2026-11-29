from .validation import validate_preferences


def ask_manual_preferences(allowed_moods: set[str]) -> dict | None:
    """Ask for validated preferences, or return None if cancelled."""
    print("Choose your preferences directly. Enter q to cancel.")
    print("Available moods:", ", ".join(sorted(allowed_moods)))

    while True:
        try:
            mood = input("Mood: ").strip().lower()
            if mood == "q":
                return None

            energy_text = input("Energy from 0 to 1: ").strip()
            if energy_text.lower() == "q":
                return None

            try:
                energy = float(energy_text)
            except ValueError:
                print("Energy must be a number, such as 0.35.")
                continue

            return validate_preferences(
                {"mood": mood, "energy": energy},
                allowed_moods,
            )
        except ValueError as error:
            print(f"Invalid preferences: {error}")
        except (EOFError, KeyboardInterrupt):
            print("\nManual selection cancelled.")
            return None