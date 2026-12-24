"""Port validation and allowlist filtering utilities."""

from typing import Iterable, List, Set


def is_valid_port(port: object) -> bool:
    """Return True only for integer TCP/UDP ports in the inclusive range 1..65535."""
    if isinstance(port, bool) or not isinstance(port, int):
        return False
    return 1 <= port <= 65535


def filter_allowed_ports(ports: Iterable[int], blocked: Set[int]) -> List[int]:
    """Return sorted unique valid ports excluding any blocked ports."""
    allowed = {p for p in ports if is_valid_port(p) and p not in blocked}
    return sorted(allowed)
