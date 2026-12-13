"""Server-side Persian text-to-speech adapter using fal.ai.

Only synthetic preset voices are exposed. No voice cloning or user-audio conversion.
"""
from __future__ import annotations

import os
from typing import Any

MODEL_ID = "elevenlabs/tts/eleven-v4"

# Curated preset names exposed by the model schema. These are synthetic presets,
# not a way to imitate a particular real person.
VOICES = {
    "Rachel": "زنانه",
    "Aria": "زنانه",
    "Sarah": "زنانه",
    "Laura": "زنانه",
    "Charlotte": "زنانه",
    "Alice": "زنانه",
    "Matilda": "زنانه",
    "Lily": "زنانه",
    "Roger": "مردانه",
    "Charlie": "مردانه",
    "George": "مردانه",
    "Liam": "مردانه",
    "Will": "مردانه",
    "Eric": "مردانه",
    "Chris": "مردانه",
    "Brian": "مردانه",
    "Daniel": "مردانه",
}


def generate_speech(text: str, voice: str = "Rachel", stability: float = 0.5) -> dict[str, Any]:
    """Generate an MP3 and return the provider-hosted audio URL."""
    if voice not in VOICES:
        raise ValueError("Unsupported preset voice")
    if not isinstance(text, str) or not text.strip() or len(text) > 1200:
        raise ValueError("Text must contain 1 to 1200 characters")
    if not 0 <= stability <= 1:
        raise ValueError("Stability must be between 0 and 1")

    from app.config import settings
    if not settings.fal_key:
        raise RuntimeError("FAL_KEY is not configured")

    # fal-client reads credentials from the server process environment.
    os.environ["FAL_KEY"] = settings.fal_key
    import fal_client

    result = fal_client.subscribe(
        MODEL_ID,
        arguments={
            "text": text.strip(),
            "voice": voice,
            "stability": stability,
            "language_code": "fa",
            "output_format": "mp3_44100_128",
            "enable_safety_checker": True,
        },
        with_logs=False,
    )
    audio = result.get("audio") if isinstance(result, dict) else None
    url = audio.get("url") if isinstance(audio, dict) else None
    if not isinstance(url, str) or not url.startswith("https://"):
        raise RuntimeError("Speech provider returned no secure audio URL")
    return {"audio_url": url, "voice": voice, "model": MODEL_ID}
