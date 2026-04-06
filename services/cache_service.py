from __future__ import annotations

import time
from typing import Dict, List, Optional


class StoryCache:
    """Simple in-memory TTL cache for generated story pages."""

    def __init__(self, ttl_seconds: int = 900):
        self.ttl_seconds = ttl_seconds
        self._store: Dict[str, Dict[str, object]] = {}

    def get(self, key: str) -> Optional[List[Dict[str, str]]]:
        record = self._store.get(key)
        if not record:
            return None

        expires_at = record["expires_at"]
        if time.time() >= expires_at:
            self._store.pop(key, None)
            return None

        return record["pages"]

    def set(self, key: str, pages: List[Dict[str, str]]) -> None:
        self._store[key] = {
            "expires_at": time.time() + self.ttl_seconds,
            "pages": pages,
        }
