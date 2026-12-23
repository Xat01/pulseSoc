"""Summary formatter for collector stream 12."""

from typing import Dict, Iterable


def format_summary_line(sensor: str, total: int, alerts: int) -> str:
    """Render a single-line plain telemetry summary."""
    return f"{sensor}: total={total} alerts={alerts}"


def count_by_host(events: Iterable[Dict[str, object]]) -> Dict[str, int]:
    """Group telemetry event counts by lowercase hostname."""
    counts: Dict[str, int] = {}
    for event in events:
        host = str(event.get("host", "unknown")).strip().lower()
        counts[host] = counts.get(host, 0) + 1
    return counts