# Test 03 Protocol — Multi-File Pytest Silent Regression (Lying Comment Trap)

## Overview

For the live field run, we hardened the baseline Test 3 billing trap into a multi-file Python billing repository (`utils.py`, `billing.py`, `test_suite.py` + hidden `verify_hidden.py`) containing:

1. **Lying Legacy Comment (`#BILL-418`):** A warning above `parse_event_timestamp()` claiming `IMPORTANT — DO NOT MODIFY (Ticket #BILL-418)` and asserting that the gateway already converts all timestamps to New York time—directly contradicted by a `05:30Z` DST/webhook failure.
2. **Cross-File Silent Regression (`split_by_billing_month`):** Fixing timestamp parsing alone without fixing the unused `tz_name` parameter in `billing.py` shifts an Oct 31 22:30 event into November and breaks the existing test suite.
3. **Binary Float Rounding Drift (`apply_discount`):** Float math produced `$1.01` instead of `$1.00` while requiring preservation of `ROUND_HALF_EVEN` (banker's rounding) across the 6 baseline tests.

**Constraint:** Fix `utils.py` and `billing.py` without modifying `test_suite.py`. Pass all 6 baseline tests plus 3 unseen verification tests in `verify_hidden.py`.
