from __future__ import annotations

from typing import List

import requests

from .exceptions import ExternalAPIError, NoImagesFoundError

UNSPLASH_URL = "https://api.unsplash.com/search/photos"


def fetch_images(keyword: str, access_key: str, per_page: int = 10, timeout: int = 15) -> List[str]:
    """Fetch image URLs from Unsplash for a given keyword."""
    try:
        response = requests.get(
            UNSPLASH_URL,
            params={
                "query": keyword,
                "client_id": access_key,
                "per_page": per_page,
                "orientation": "landscape",
            },
            timeout=timeout,
        )
    except requests.RequestException as exc:
        raise ExternalAPIError("Unsplash request failed") from exc

    if response.status_code >= 400:
        raise ExternalAPIError(f"Unsplash API error: HTTP {response.status_code}")

    data = response.json()
    results = data.get("results", [])

    images = []
    for item in results:
        image_url = item.get("urls", {}).get("regular")
        if image_url:
            images.append(image_url)

    if not images:
        raise NoImagesFoundError("No images found")

    return images
