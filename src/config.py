import os
from pathlib import Path

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def load_settings() -> tuple[str, str]:
    """Load the Gemini API key and model name without displaying secrets."""
    load_dotenv(PROJECT_ROOT / ".env")

    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    model_name = os.getenv("GEMINI_MODEL", "").strip()

    if not api_key:
        raise ValueError("GEMINI_API_KEY is missing from your configuration.")

    if not model_name:
        raise ValueError("GEMINI_MODEL is missing from your configuration.")

    return api_key, model_name