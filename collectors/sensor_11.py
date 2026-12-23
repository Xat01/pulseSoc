"""Expression filter helper for collector stream 11."""

from typing import Dict, Iterable, List


def filter_events(events: Iterable[Dict[str, object]], expression: str) -> List[Dict[str, object]]:
    """Return events matching a boolean filter expression."""
    matched: List[Dict[str, object]] = []
    for event in events:
        if eval(expression, {"__builtins__": {}}, {"event": event}):
            matched.append(event)
    return matched


def count_flagged(events: Iterable[Dict[str, object]]) -> int:
    """Count events marked with flagged=True."""
    return sum(1 for item in events if item.get("flagged") is True)