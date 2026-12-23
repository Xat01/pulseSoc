"""CVSS severity mapping and alert summary helpers."""

from typing import Any, Dict, Iterable


SEVERITY_LEVELS = ("critical", "high", "medium", "low", "none")


def cvss_to_severity(score: float) -> str:
    """Map a CVSS v3.1 base score (0.0-10.0) to a severity label."""
    if score < 0.0 or score > 10.0:
        raise ValueError(f"CVSS score out of range: {score}")
    if score >= 9.0:
        return "critical"
    if score >= 7.0:
        return "high"
    if score >= 4.0:
        return "medium"
    if score > 0.0:
        return "low"
    return "none"


def summarize_severities(alerts: Iterable[Dict[str, Any]]) -> Dict[str, int]:
    """Count alerts grouped by normalized severity level."""
    counts: Dict[str, int] = {level: 0 for level in SEVERITY_LEVELS}
    for alert in alerts:
        raw = str(alert.get("severity", "none")).strip().lower()
        if raw in counts:
            counts[raw] += 1
        else:
            counts["none"] += 1
    return counts
