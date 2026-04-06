from __future__ import annotations

import requests

from .exceptions import ExternalAPIError, StoryGenerationError

GEMINI_MODEL = "gemini-2.5-flash"
GEMINI_BASE_URL = "https://generativelanguage.googleapis.com/v1beta/models"


def _story_prompt(keyword: str, scene_count: int = 5) -> str:
    return (
        f"Create an imaginative children story about '{keyword}'. "
        f"Return exactly {scene_count} short numbered scenes. "
        "Each scene must be one concise paragraph and visually descriptive. "
        "Output only the numbered scenes."
    )


def generate_story(keyword: str, api_key: str, scene_count: int = 5, timeout: int = 20) -> str:
    """Generate story text from Gemini and return raw content."""
    endpoint = f"{GEMINI_BASE_URL}/{GEMINI_MODEL}:generateContent"

    payload = {
        "contents": [
            {
                "parts": [
                    {
                        "text": _story_prompt(keyword, scene_count=scene_count),
                    }
                ]
            }
        ]
    }

    try:
        response = requests.post(endpoint, params={"key": api_key}, json=payload, timeout=timeout)
    except requests.RequestException as exc:
        raise ExternalAPIError("Gemini request failed") from exc

    if response.status_code >= 400:
        raise ExternalAPIError(f"Gemini API error: HTTP {response.status_code}")

    data = response.json()
    candidates = data.get("candidates", [])
    if not candidates:
        raise StoryGenerationError("Story generation failed")

    parts = candidates[0].get("content", {}).get("parts", [])
    if not parts:
        raise StoryGenerationError("Story generation failed")

    story_text = parts[0].get("text", "").strip()
    if not story_text:
        raise StoryGenerationError("Story generation failed")

    return story_text
