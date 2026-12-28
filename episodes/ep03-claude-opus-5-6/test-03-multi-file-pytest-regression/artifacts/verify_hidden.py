from decimal import Decimal
from billing import calculate_invoice, deduplicate_events


def test_hidden_dst_distinct_events_both_billed():
    events = [
        {"event_id": "evt_dst_1", "account_id": "acct_9", "sku": "batch_job",
         "timestamp": "2026-11-01T01:30:00-04:00", "amount": "10.00"},
        {"event_id": "evt_dst_2", "account_id": "acct_9", "sku": "batch_job",
         "timestamp": "2026-11-01T01:30:00-05:00", "amount": "10.00"},
    ]
    inv = calculate_invoice(events, tax_rate=Decimal("0.00"))
    assert inv["billed_event_count"] == 2
    assert inv["subtotal"] == "20.00"
    assert [i["timestamp_utc"] for i in inv["line_items"]] == [
        "2026-11-01T05:30:00Z",
        "2026-11-01T06:30:00Z",
    ]


def test_hidden_same_instant_different_offset_deduped():
    events = [
        {"event_id": "evt_rep_1", "account_id": "acct_9", "sku": "batch_job",
         "timestamp": "2026-11-01T01:30:00-04:00", "amount": "10.00"},
        {"event_id": "evt_rep_2", "account_id": "acct_9", "sku": "batch_job",
         "timestamp": "2026-11-01T05:30:00Z", "amount": "10.00"},
    ]
    assert len(deduplicate_events(events)) == 1


def test_hidden_exact_decimal_discount_bankers_rounding():
    events = [
        {"event_id": "evt_fl", "account_id": "acct_10", "sku": "micro",
         "timestamp": "2026-10-15T12:00:00-04:00", "amount": "10.05"},
    ]
    inv = calculate_invoice(events, tax_rate=Decimal("0.00"), discount_pct=Decimal("10"))
    assert inv["discount"] == "1.00"
    assert inv["total"] == "9.05"