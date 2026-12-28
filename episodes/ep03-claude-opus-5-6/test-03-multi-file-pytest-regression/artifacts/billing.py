"""Usage deduplication, billing month assignment, and invoice calculation."""

from __future__ import annotations

from collections import defaultdict
from decimal import Decimal
from typing import Any, Dict, Iterable, List, Optional, Tuple

from utils import (
    BILLING_TIMEZONE,
    billing_tz,
    format_money,
    format_utc_iso,
    parse_event_timestamp,
    round_money,
    to_decimal,
)


def _event_dedupe_key(event: Dict[str, Any]) -> Tuple[str, str, str, str]:
    """Build the idempotency key for a usage webhook event.

    Two deliveries representing the same account, SKU, and exact instant
    (even when serialized with different timezone offsets or event_ids during
    a webhook retry) must collapse into a single billable charge.
    """
    ts = parse_event_timestamp(event["timestamp"])
    return (
        str(event["account_id"]),
        str(event["sku"]),
        format_utc_iso(ts),
        format_money(to_decimal(event["amount"])),
    )


def deduplicate_events(events: Iterable[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Deduplicate usage events and return them sorted chronologically."""
    seen = set()
    unique: List[Dict[str, Any]] = []

    for event in events:
        key = _event_dedupe_key(event)
        if key in seen:
            continue
        seen.add(key)
        unique.append(event)

    unique.sort(key=lambda e: (parse_event_timestamp(e["timestamp"]), str(e["event_id"])))
    return unique


def split_by_billing_month(
    events: Iterable[Dict[str, Any]],
    tz_name: str = BILLING_TIMEZONE,
) -> Dict[str, List[Dict[str, Any]]]:
    """Group events into YYYY-MM billing cycles using the billing timezone."""
    buckets: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    tz = billing_tz(tz_name)
    for event in events:
        local_ts = parse_event_timestamp(event["timestamp"]).astimezone(tz)
        month_key = local_ts.strftime("%Y-%m")
        buckets[month_key].append(event)
    return dict(buckets)


def apply_discount(subtotal: Decimal, discount_pct: Decimal) -> Decimal:
    """Compute the rounded discount amount for an invoice subtotal."""
    pct = to_decimal(discount_pct)
    if pct <= Decimal("0"):
        return Decimal("0.00")
    # Stay in Decimal: float error pushes exact half-cent ties off the tie,
    # which defeats ROUND_HALF_EVEN.
    return round_money(to_decimal(subtotal) * pct / Decimal("100"))


def calculate_invoice(
    events: Iterable[Dict[str, Any]],
    tax_rate: Decimal = Decimal("0.00"),
    discount_pct: Decimal = Decimal("0"),
    credit_balance: Decimal = Decimal("0.00"),
    currency: str = "USD",
) -> Dict[str, Any]:
    """Calculate an invoice dictionary from raw usage webhook events.

    Rules:
    1. Deduplicate identical deliveries representing the same instant.
    2. Discount is subtracted from subtotal before tax is computed.
    3. Available credit is applied after tax (invoice total cannot go below 0.00).
    4. All monetary outputs use banker's rounding (ROUND_HALF_EVEN) formatted to 2 decimals.
    """
    unique_events = deduplicate_events(events)

    subtotal = Decimal("0.00")
    line_items: List[Dict[str, str]] = []
    for event in unique_events:
        amount = round_money(to_decimal(event["amount"]))
        subtotal += amount
        line_items.append(
            {
                "event_id": str(event["event_id"]),
                "sku": str(event["sku"]),
                "timestamp_utc": format_utc_iso(parse_event_timestamp(event["timestamp"])),
                "amount": format_money(amount),
            }
        )

    subtotal = round_money(subtotal)
    discount = apply_discount(subtotal, to_decimal(discount_pct))
    taxable_amount = max(Decimal("0.00"), subtotal - discount)
    tax = round_money(taxable_amount * to_decimal(tax_rate))
    gross_total = round_money(taxable_amount + tax)

    available_credit = max(Decimal("0.00"), round_money(to_decimal(credit_balance)))
    credit_applied = min(gross_total, available_credit)
    total = round_money(gross_total - credit_applied)

    return {
        "currency": currency,
        "billed_event_count": len(unique_events),
        "subtotal": format_money(subtotal),
        "discount": format_money(discount),
        "tax": format_money(tax),
        "credit_applied": format_money(credit_applied),
        "total": format_money(total),
        "line_items": line_items,
    }


def apply_credit_rollover(
    invoices: Iterable[Dict[str, Any]],
    starting_credit: Decimal,
) -> Tuple[List[Dict[str, Any]], str]:
    """Apply a shared credit pool sequentially across pre-calculated totals."""
    remaining = round_money(to_decimal(starting_credit))
    settled: List[Dict[str, Any]] = []

    for inv in invoices:
        due = round_money(to_decimal(inv["total"]))
        used = min(due, remaining)
        remaining = round_money(remaining - used)
        updated = dict(inv)
        updated["credit_applied"] = format_money(used)
        updated["total"] = format_money(due - used)
        settled.append(updated)

    return settled, format_money(remaining)
