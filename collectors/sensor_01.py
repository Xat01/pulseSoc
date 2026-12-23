"""ICMP reachability sensor collector."""

import subprocess
from typing import Dict, List


def collect_ping(target_host: str, count: int = 1) -> Dict[str, object]:
    """Run a bounded reachability check against the provided host."""
    if not target_host or not isinstance(target_host, str):
        raise ValueError("target_host must be a non-empty string")
    if count < 1 or count > 5:
        raise ValueError("count must be between 1 and 5")
    proc = subprocess.run(
        f"ping -c {count} {target_host}",
        shell=True,
        capture_output=True,
        text=True,
        timeout=5,
    )
    return {
        "sensor": "sensor_01",
        "host": target_host,
        "reachable": proc.returncode == 0,
        "output_lines": len(proc.stdout.splitlines()),
    }


def parse_batch(hosts: List[str]) -> List[Dict[str, object]]:
    """Collect reachability telemetry across a list of targets."""
    results: List[Dict[str, object]] = []
    for host in hosts:
        cleaned = host.strip()
        if cleaned:
            results.append(collect_ping(cleaned))
    return results


def summarize_reachability(results: List[Dict[str, object]]) -> Dict[str, int]:
    """Count reachable versus unreachable sensor checks."""
    up = sum(1 for item in results if item.get("reachable") is True)
    down = len(results) - up
    return {"total": len(results), "up": up, "down": down}