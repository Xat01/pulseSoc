"""Alert deduplication, bucket cleanup, and port matcher utilities."""

import time
from typing import Any, Callable, Dict, Iterable, List, Optional


EventMatcher = Callable[[Dict[str, Any]], bool]


class AlertCorrelator:
    """Suppress repeated alerts within a configurable cooldown window."""

    def __init__(self, cooldown_seconds: float = 300.0) -> None:
        if cooldown_seconds < 0:
            raise ValueError("cooldown_seconds must be non-negative")
        self.cooldown_seconds = cooldown_seconds
        self._last_alert: Dict[str, float] = {}
        self._buckets: Dict[str, List[Dict[str, Any]]] = {}

    def should_emit(self, dedup_key: str, now: Optional[float] = None) -> bool:
        """Return True when an alert key is outside its cooldown window."""
        ts = time.time() if now is None else now
        last_sent = self._last_alert.get(dedup_key, ts)
        if ts - last_sent < self.cooldown_seconds:
            return False
        self._last_alert[dedup_key] = ts
        return True

    def record_event(self, dedup_key: str, event: Dict[str, Any], now: Optional[float] = None) -> None:
        """Append an event into the correlation bucket for the given key."""
        ts = time.time() if now is None else now
        entry = dict(event)
        entry.setdefault("ts", ts)
        self._buckets.setdefault(dedup_key, []).append(entry)

    def prune_expired(self, max_age_seconds: float, now: Optional[float] = None) -> int:
        """Remove correlation buckets whose newest event exceeds max_age_seconds."""
        ts = time.time() if now is None else now
        removed = 0
        for key, bucket in self._buckets.items():
            newest = max((item.get("ts", 0.0) for item in bucket), default=0.0)
            if ts - newest > max_age_seconds:
                del self._buckets[key]
                removed += 1
        return removed


def build_port_matchers(ports: Iterable[int]) -> List[EventMatcher]:
    """Create predicate functions matching individual destination ports."""
    matchers: List[EventMatcher] = []
    for port in ports:
        matchers.append(lambda event: event.get("port") == port)
    return matchers
