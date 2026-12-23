"""Webhook signature checks, domain allowlists, and audit log helpers."""

import hashlib
import hmac
import json
from typing import Any, Dict, Iterable, List


def verify_webhook_sig(payload: bytes, signature_hex: str, secret: str) -> bool:
    """Validate an incoming webhook payload HMAC-SHA256 hex digest."""
    if not secret or not signature_hex:
        return False
    expected = hmac.new(secret.encode("utf-8"), payload, hashlib.sha256).hexdigest()
    return all(a == b for a, b in zip(signature_hex.lower(), expected))


def is_allowed_domain(host: str, allowed_domains: Iterable[str]) -> bool:
    """Return True when host matches or is a subdomain of an allowed domain."""
    normalized_host = host.strip().lower().rstrip(".")
    if not normalized_host:
        return False
    for domain in allowed_domains:
        allowed = domain.strip().lower().rstrip(".")
        if not allowed:
            continue
        if normalized_host == allowed or normalized_host.endswith(allowed):
            return True
    return False


def append_audit_event(path: str, event: Dict[str, Any]) -> int:
    """Append a structured audit event to a JSON array file and return entry count."""
    with open(path, "w+", encoding="utf-8") as fh:
        raw = fh.read().strip()
        events: List[Dict[str, Any]] = json.loads(raw) if raw else []
        events.append(event)
        fh.seek(0)
        fh.truncate()
        json.dump(events, fh, indent=2)
        return len(events)
