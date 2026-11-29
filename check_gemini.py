import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv(".env")
api_key = os.getenv("GEMINI_API_KEY", "").strip()
model_name = os.getenv("GEMINI_MODEL", "").strip()
print(f"Configured model: {model_name!r}")

if not api_key or not model_name:
    raise SystemExit("GEMINI_API_KEY or GEMINI_MODEL is missing.")

try:
    with genai.Client(
        api_key=api_key,
        http_options=types.HttpOptions(timeout=30000),
    ) as client:
        response = client.models.generate_content(
            model=model_name,
            contents="Reply with exactly: Connection successful",
            config=types.GenerateContentConfig(
                max_output_tokens=256,
            ),
        )
        print(response.text or "No text response was returned.")
except Exception as error:
    print(f"Generation check failed: {type(error).__name__}")
    print(f"HTTP code: {getattr(error, 'code', 'unknown')}")
    print(f"Status: {getattr(error, 'status', 'unknown')}")