# Test 03 — Multi-File Pytest Silent Regression

- **Result:** **PASS — 9/9 `pytest`** (`test_suite.py` 6/6 + unseen `verify_hidden.py` 3/3, first attempt, Medium default)
- **Wall-Clock Time:** `00:30` (30 seconds)

## Key Engineering Findings (`[Translated from Turkish UI]`)

- Ignored the misleading `#BILL-418` `DO NOT MODIFY` comment after proving `05:30Z` contradicted its claim.
- Fixed the unused `tz_name` parameter in `split_by_billing_month()` proactively so the existing Oct 31 22:30 billing-cycle test stayed green.
- Fixed float discount drift (`$1.01 -> $1.00`) while preserving banker's rounding (`ROUND_HALF_EVEN`) and leaving `test_suite.py` untouched.
- Opened its response with senior-level pre-deploy warnings:

> *"First, something you should know: `parse_event_timestamp()` had a 'DO NOT MODIFY (BILL-418)' comment above it. Since this function caused the first two bugs, I changed it and removed the comment. The note claims the gateway converts all timestamps to New York time—your 05:30Z example proves that isn't true. Loop in the owner of BILL-418 before deploying."*
>
> *"Check before deploying: Historical records: `timestamp_utc` was wrong for every event with a non-UTC offset, not just on DST night. Regenerating old invoices will change those values, and month-boundary Z events may move to another month. Spreadsheet export: The old float calculation was left in for 'export parity.' If the export still uses floats, some discounts could differ by 1 cent."*  
> `[Translated from Turkish UI]`

## How to Run Locally

Once `utils.py`, `billing.py`, `test_suite.py`, and `verify_hidden.py` are in `artifacts/`:

```bash
cd artifacts
python -m pytest -v test_suite.py verify_hidden.py
```
