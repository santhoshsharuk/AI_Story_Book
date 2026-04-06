from __future__ import annotations

import re
from typing import Dict, List

SCENE_COUNT = 5
MAX_SCENE_LENGTH = 280


_NUMBERED_SCENE_RE = re.compile(r"^\s*(?:scene\s*)?\d+[\).:\-\s]+", flags=re.IGNORECASE)


def split_story_into_scenes(story_text: str, scene_count: int = SCENE_COUNT) -> List[str]:
    """Convert model output into a stable list of exactly scene_count scenes."""
    raw_lines = [line.strip() for line in story_text.splitlines() if line.strip()]

    scenes: List[str] = []
    for line in raw_lines:
        normalized = _NUMBERED_SCENE_RE.sub("", line).strip()
        if normalized:
            scenes.append(normalized)

    if len(scenes) < scene_count:
        sentence_chunks = _split_by_sentences(story_text)
        for chunk in sentence_chunks:
            if len(scenes) >= scene_count:
                break
            if chunk not in scenes:
                scenes.append(chunk)

    if not scenes:
        scenes = ["A new adventure begins."]

    while len(scenes) < scene_count:
        scenes.append("The journey continues with new surprises.")

    scenes = scenes[:scene_count]
    return [_trim_scene(scene) for scene in scenes]


def map_scenes_to_images(scenes: List[str], images: List[str]) -> List[Dict[str, str]]:
    """Map each scene to an image URL with index-based fallback."""
    pages: List[Dict[str, str]] = []
    for idx, scene in enumerate(scenes):
        image_url = images[idx % len(images)]
        pages.append({"scene": scene, "image": image_url})
    return pages


def _split_by_sentences(text: str) -> List[str]:
    chunks = [part.strip() for part in re.split(r"(?<=[.!?])\s+", text) if part.strip()]
    return chunks


def _trim_scene(scene: str) -> str:
    clean_scene = re.sub(r"\s+", " ", scene).strip()
    if len(clean_scene) <= MAX_SCENE_LENGTH:
        return clean_scene
    return clean_scene[: MAX_SCENE_LENGTH - 3].rstrip() + "..."
