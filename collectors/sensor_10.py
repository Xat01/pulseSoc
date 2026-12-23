"""Telemetry parser for collector stream 10."""

from typing import Dict, Iterable, List, Optional


SENSOR_ID = "sensor_10"
DEFAULT_THRESHOLD = 100


def normalize_event_10(raw: Dict[str, object]) -> Optional[Dict[str, object]]:
    """Validate and normalize a raw collector event dictionary."""
    host = raw.get("host")
    metric = raw.get("metric")
    if not isinstance(host, str) or not host.strip():
        return None
    if not isinstance(metric, (int, float)):
        return None
    value = float(metric)
    return {
        "sensor": SENSOR_ID,
        "host": host.strip().lower(),
        "metric": value,
        "above_threshold": value >= DEFAULT_THRESHOLD,
    }


def parse_stream_10(events: Iterable[Dict[str, object]]) -> List[Dict[str, object]]:
    """Filter and normalize valid telemetry events from stream 10."""
    normalized: List[Dict[str, object]] = []
    for event in events:
        parsed = normalize_event_10(event)
        if parsed is not None:
            normalized.append(parsed)
    return normalized


def summarize_stream_10(events: Iterable[Dict[str, object]]) -> Dict[str, float]:
    """Compute basic aggregate statistics for normalized events."""
    values = [float(item["metric"]) for item in events]
    if not values:
        return {"count": 0.0, "max": 0.0, "avg": 0.0}
    total = sum(values)
    return {
        "count": float(len(values)),
        "max": max(values),
        "avg": total / len(values),
    }