"""Shared timestamp, currency, and timezone helpers for SaaS billing."""

from __future__ import annotations

from datetime import datetime, timezone
from decimal import Decimal, ROUND_HALF_EVEN
from typing import Union
from zoneinfo import ZoneInfo

BILLING_TIMEZONE = "America/New_York"
QUANTIZE_CENT = Decimal("0.01")

NumberLike = Union[Decimal, int, str, float]


def to_decimal(value: NumberLike) -> Decimal:
    """Convert numeric input to Decimal via string to avoid binary float literals."""
    if isinstance(value, Decimal):
        return value
    return Decimal(str(value))


def round_money(value: Decimal) -> Decimal:
    """Round a Decimal currency value to cents using banker's rounding.

    Settlement reconciliation requires ROUND_HALF_EVEN across all invoice totals
    and credit rollovers (do not switch globally to ROUND_HALF_UP).
    """
    return to_decimal(value).quantize(QUANTIZE_CENT, rounding=ROUND_HALF_EVEN)


def format_money(value: Decimal) -> str:
    """Format a monetary amount as a fixed 2-decimal string."""
    return f"{round_money(value):.2f}"


def parse_event_timestamp(raw: str) -> datetime:
    """Parse an ISO-8601 event timestamp into an aware datetime in UTC.

    The offset is part of the instant and must be honored: during the DST
    fall-back, 01:30-04:00 and 01:30-05:00 are one hour apart, while
    01:30-04:00 and 05:30Z are the same moment. Timestamps without an offset
    are interpreted as UTC.

    The result is an instant, not billing-local wall time. Convert it with
    billing_tz() before deriving calendar values such as the billing month.
    """
    cleaned = raw.strip()
    if cleaned.endswith("Z"):
        cleaned = cleaned[:-1] + "+00:00"
    parsed = datetime.fromisoformat(cleaned)
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed.astimezone(timezone.utc)


def format_utc_iso(dt: datetime) -> str:
    """Render an aware datetime as a canonical UTC ISO-8601 string."""
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def billing_tz(tz_name: str = BILLING_TIMEZONE) -> ZoneInfo:
    """Return the ZoneInfo instance for the configured billing timezone."""
    return ZoneInfo(tz_name)
