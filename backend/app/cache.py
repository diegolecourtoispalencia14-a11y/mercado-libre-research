from __future__ import annotations

import json
import time
import logging
from typing import Any
import redis
from app.config import settings

logger = logging.getLogger("app.cache")

_client: redis.Redis | None = None
_redis_disabled: bool = False
_local_cache: dict[str, tuple[float, Any]] = {}


def get_redis() -> redis.Redis | None:
    global _client, _redis_disabled
    if _redis_disabled:
        return None
    if _client is None:
        try:
            client = redis.from_url(settings.redis_url, decode_responses=True, socket_connect_timeout=1)
            client.ping()
            _client = client
        except Exception:
            _redis_disabled = True
            _client = None
            logger.info("Redis no disponible; usando caché en memoria.")
    return _client


def cache_get(key: str) -> dict | list | None:
    try:
        r = get_redis()
        if r is not None:
            raw = r.get(key)
            return json.loads(raw) if raw else None
    except Exception:
        pass

    entry = _local_cache.get(key)
    if entry:
        expires_at, val = entry
        if time.time() < expires_at:
            return val
        else:
            del _local_cache[key]
    return None


def cache_set(key: str, value: dict | list, ttl_seconds: int) -> None:
    try:
        r = get_redis()
        if r is not None:
            r.setex(key, ttl_seconds, json.dumps(value))
            return
    except Exception:
        pass

    _local_cache[key] = (time.time() + ttl_seconds, value)

