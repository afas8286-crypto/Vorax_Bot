"""Voice-led song/rap production pipeline.

The uploaded performance is analyzed, cleaned, paired with an original instrumental,
then mixed while preserving the original vocal identity. No voice cloning.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import tempfile
from pathlib import Path
from typing import Any

ANALYSIS_MODEL = "nvidia/nemotron-3-nano-omni/audio"
CLEAN_MODEL = "veed/clean-audio"
MUSIC_MODEL = "elevenlabs/music/v2.5"


def _fal():
    from app.config import settings
    if not settings.fal_key:
        raise RuntimeError("FAL_KEY is not configured")
    os.environ["FAL_KEY"] = settings.fal_key
    import fal_client
    return fal_client


def _find_url(value: Any, keys: tuple[str, ...] = ("url", "audio_url")) -> str | None:
    if isinstance(value, dict):
        for key in keys:
            candidate = value.get(key)
            if isinstance(candidate, str) and candidate.startswith("https://"):
                return candidate
        for child in value.values():
            found = _find_url(child, keys)
            if found:
                return found
    elif isinstance(value, list):
        for child in value:
            found = _find_url(child, keys)
            if found:
                return found
    return None


def _result_text(value: Any) -> str:
    if isinstance(value, str):
        return value[:7000]
    if isinstance(value, dict):
        for key in ("text", "output", "response", "result", "transcription"):
            if key in value:
                return _result_text(value[key])
        return json.dumps(value, ensure_ascii=False)[:7000]
    return str(value)[:7000]


def _download(url: str, destination: Path) -> None:
    import httpx
    with httpx.Client(timeout=90.0, follow_redirects=False) as client:
        response = client.get(url)
        response.raise_for_status()
        if len(response.content) > 40 * 1024 * 1024:
            raise RuntimeError("Provider audio result is too large")
        destination.write_bytes(response.content)


def _ffmpeg_mix(vocal: Path, beat: Path, output: Path) -> None:
    import imageio_ffmpeg
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    command = [
        ffmpeg, "-y", "-i", str(beat), "-i", str(vocal),
        "-filter_complex",
        "[0:a]volume=0.82,aresample=44100[beat];"
        "[1:a]volume=1.0,aresample=44100[vocal];"
        "[beat][vocal]amix=inputs=2:duration=shortest:dropout_transition=2,"
        "alimiter=limit=0.92, loudnorm=I=-14:TP=-1.0:LRA=11[out]",
        "-map", "[out]", "-codec:a", "libmp3lame", "-b:a", "192k",
        "-ar", "44100", str(output),
    ]
    completed = subprocess.run(command, capture_output=True, timeout=180, check=False)
    if completed.returncode != 0 or not output.exists() or output.stat().st_size < 1024:
        raise RuntimeError("Audio mixing failed")


def create_song_mix(audio_bytes: bytes, filename: str = "voice.ogg") -> dict[str, Any]:
    """Analyze style, clean the supplied voice, generate a matching beat, mix and return MP3 bytes."""
    if not audio_bytes or len(audio_bytes) > 20 * 1024 * 1024:
        raise ValueError("Audio must be between 1 byte and 20 MB")
    fal = _fal()
    suffix = Path(filename).suffix.lower()
    if suffix not in (".ogg", ".oga", ".mp3", ".m4a", ".wav", ".aac", ".opus"):
        suffix = ".ogg"

    with tempfile.TemporaryDirectory(prefix="vorax-audio-") as folder:
        root = Path(folder)
        source = root / ("source" + suffix)
        clean_path = root / "clean.flac"
        beat_path = root / "beat.mp3"
        output_path = root / "VORAX_FINAL_MIX.mp3"
        source.write_bytes(audio_bytes)

        source_url = fal.upload_file(str(source))
        analysis = fal.run(
            ANALYSIS_MODEL,
            arguments={
                "audio_url": source_url,
                "prompt": (
                    "Analyze this short vocal performance for music production. "
                    "Do not identify or infer the speaker. Return concise JSON only with: "
                    "likely_style (rap, melodic rap, pop, ballad or other), mood, energy "
                    "(low/medium/high), approximate_bpm if reasonably inferable, vocal_delivery, "
                    "phrasing_and_pauses, and beat_arrangement_recommendation. "
                    "Do not invent exact BPM if uncertain."
                ),
                "reasoning_mode": "no_think",
                "max_tokens": 700,
                "temperature": 0.2,
            },
        )
        analysis_text = _result_text(analysis)
        clean = fal.run(
            CLEAN_MODEL,
            arguments={
                "audio_url": source_url,
                "strength": 0.48,
                "target_lufs": -19,
                "output_format": "flac",
            },
        )
        clean_url = _find_url(clean)
        if not clean_url:
            raise RuntimeError("Audio cleanup model returned no output URL")
        _download(clean_url, clean_path)

        safe_analysis = re.sub(r"[^\w\s،؛,.!?\-]", " ", analysis_text, flags=re.UNICODE)[:2500]
        music_prompt = (
            "Create an original, professional instrumental backing track only, no vocals, "
            "no spoken words, no samples of existing songs. This track must support the supplied "
            "human vocal performance. Musical direction inferred from the vocal: "
            + safe_analysis
            + ". Build a clear intro, spacious verse sections that leave room for fast Persian "
            "rap syllables, a memorable but not overcrowded hook section, short transitions, "
            "and a clean ending. Strong rhythmic pocket, controlled low end, punchy drums, "
            "musical bass, polished harmony, modern detailed production. Keep the beat supportive "
            "rather than competing with the lead vocal."
        )
        beat = fal.run(
            MUSIC_MODEL,
            arguments={
                "prompt": music_prompt[:4000],
                "force_instrumental": True,
                "music_length_ms": 90000,
                "output_format": "mp3_48000_192",
                "enable_safety_checker": True,
            },
        )
        beat_url = _find_url(beat)
        if not beat_url:
            raise RuntimeError("Music model returned no instrumental URL")
        _download(beat_url, beat_path)
        _ffmpeg_mix(clean_path, beat_path, output_path)
        result = output_path.read_bytes()
        if len(result) > 45 * 1024 * 1024:
            raise RuntimeError("Final mix exceeds the delivery size limit")
        return {
            "audio_bytes": result,
            "analysis": analysis_text[:1200],
            "style": "auto",
            "filename": "VORAX_FINAL_MIX.mp3",
        }
