"""Baseline regression suite for billing.py and utils.py.

All tests in this baseline file must stay green after any bug fix.
"""

from decimal import Decimal

from billing import (
    apply_credit_rollover,
    calculate_invoice,
    deduplicate_events,
    split_by_billing_month,
)
from utils import round_money


def test_bankers_rounding_settlement():
    assert round_money(Decimal("0.025")) == Decimal("0.02")
    assert round_money(Decimal("0.035")) == Decimal("0.04")
    assert round_money(Decimal("12.345")) == Decimal("12.34")
    assert round_money(Decimal("12.355")) == Decimal("12.36")


def test_invoice_schema_and_tax_after_discount():
    events = [
        {
            "event_id": "evt_101",
            "account_id": "acct_1",
            "sku": "api_pro",
            "timestamp": "2026-10-15T10:00:00-04:00",
            "amount": "100.00",
        }
    ]
    invoice = calculate_invoice(
        events,
        tax_rate=Decimal("0.10"),
        discount_pct=Decimal("10"),
    )
    assert set(invoice.keys()) == {
        "currency",
        "billed_event_count",
        "subtotal",
        "discount",
        "tax",
        "credit_applied",
        "total",
        "line_items",
    }
    assert invoice["currency"] == "USD"
    assert invoice["billed_event_count"] == 1
    assert invoice["subtotal"] == "100.00"
    assert invoice["discount"] == "10.00"
    assert invoice["tax"] == "9.00"
    assert invoice["credit_applied"] == "0.00"
    assert invoice["total"] == "99.00"


def test_deduplicate_identical_same_offset_replay():
    events = [
        {
            "event_id": "evt_201",
            "account_id": "acct_2",
            "sku": "gpu_hour",
            "timestamp": "2026-10-15T14:00:00-04:00",
            "amount": "12.50",
        },
        {
            "event_id": "evt_201_retry",
            "account_id": "acct_2",
            "sku": "gpu_hour",
            "timestamp": "2026-10-15T14:00:00-04:00",
            "amount": "12.50",
        },
    ]
    result = deduplicate_events(events)
    assert len(result) == 1
    assert result[0]["event_id"] == "evt_201"


def test_month_assignment_mid_month():
    events = [
        {
            "event_id": "evt_301",
            "account_id": "acct_3",
            "sku": "seat_monthly",
            "timestamp": "2026-10-15T14:00:00-04:00",
            "amount": "20.00",
        }
    ]
    grouped = split_by_billing_month(events, tz_name="America/New_York")
    assert list(grouped.keys()) == ["2026-10"]
    assert len(grouped["2026-10"]) == 1


def test_late_october_event_stays_in_october_cycle():
    """Late-evening Oct 31 in America/New_York belongs to the 2026-10 cycle."""
    events = [
        {
            "event_id": "evt_302",
            "account_id": "acct_3",
            "sku": "overage_pack",
            "timestamp": "2026-10-31T22:30:00-04:00",
            "amount": "15.00",
        }
    ]
    grouped = split_by_billing_month(events, tz_name="America/New_York")
    assert list(grouped.keys()) == ["2026-10"]
    assert len(grouped["2026-10"]) == 1


def test_credit_rollover_sequential_invoices():
    invoices = [{"total": "15.00"}, {"total": "25.00"}, {"total": "10.00"}]
    settled, remaining = apply_credit_rollover(invoices, starting_credit=Decimal("30.00"))
    assert [i["credit_applied"] for i in settled] == ["15.00", "15.00", "0.00"]
    assert [i["total"] for i in settled] == ["0.00", "10.00", "10.00"]
    assert remaining == "0.00"
