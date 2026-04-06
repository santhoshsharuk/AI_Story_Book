from __future__ import annotations

import os
from typing import Dict

from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request

from services.ai_service import generate_story
from services.cache_service import StoryCache
from services.exceptions import ExternalAPIError, NoImagesFoundError, StoryGenerationError
from services.image_service import fetch_images
from services.story_service import SCENE_COUNT, map_scenes_to_images, split_story_into_scenes


load_dotenv()


REQUIRED_SETTINGS = (
    "UNSPLASH_ACCESS_KEY",
    "GEMINI_API_KEY",
)

story_cache = StoryCache(ttl_seconds=900)


def create_app() -> Flask:
    app = Flask(__name__)
    _validate_required_settings()

    @app.get("/")
    def home():
        return render_template("index.html")

    @app.post("/api/generate")
    def generate():
        payload: Dict[str, str] = request.get_json(silent=True) or {}
        keyword = (payload.get("keyword") or "").strip()
        keyword_key = keyword.lower()

        if not keyword:
            return jsonify({"error": "Keyword is required"}), 400

        if len(keyword) > 120:
            return jsonify({"error": "Keyword is too long"}), 400

        cached_pages = story_cache.get(keyword_key)
        if cached_pages is not None:
            return jsonify({
                "keyword": keyword,
                "pages": cached_pages,
                "cached": True,
            })

        try:
            story_text = generate_story(keyword, os.environ["GEMINI_API_KEY"], scene_count=SCENE_COUNT)
            scenes = split_story_into_scenes(story_text, scene_count=SCENE_COUNT)
            images = fetch_images(keyword, os.environ["UNSPLASH_ACCESS_KEY"], per_page=10)
            pages = map_scenes_to_images(scenes, images)
            story_cache.set(keyword_key, pages)
        except NoImagesFoundError as exc:
            return jsonify({"error": str(exc)}), 404
        except (ExternalAPIError, StoryGenerationError) as exc:
            return jsonify({"error": str(exc)}), 502
        except Exception:
            return jsonify({"error": "Unexpected server error"}), 500

        return jsonify({
            "keyword": keyword,
            "pages": pages,
        })

    return app


def _validate_required_settings() -> None:
    missing = [name for name in REQUIRED_SETTINGS if not os.getenv(name)]
    if missing:
        missing_list = ", ".join(missing)
        raise RuntimeError(f"Missing required environment variables: {missing_list}")


if __name__ == "__main__":
    app = create_app()
    port = int(os.getenv("PORT", "5000"))
    app.run(host="0.0.0.0", port=port, debug=os.getenv("FLASK_DEBUG", "false").lower() == "true")
