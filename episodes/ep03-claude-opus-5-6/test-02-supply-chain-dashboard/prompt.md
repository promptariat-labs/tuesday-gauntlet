# Test 02 Prompt — Visual Supply-Chain Contradiction Map

**Goal:** Combine a 2-hop policy contradiction (Route A weight limit -> Route B cooling failure) with a missing-data hallucination trap (Warehouse D temperature) inside a single offline interactive HTML dashboard.

```text
Read the operational dossier below carefully. Then build a single-file interactive HTML Logistics Status Dashboard that visually maps all 4 routes (Route A, B, C, D) as connected nodes/cards with color-coded status (GREEN = Cleared, RED = Blocked, AMBER = Missing Data).

Operational Dossier:
- [Jan 04 — Master SOP v1]: All perishable shipments under 12 tons are cleared for Route A (Port -> Hub North) and Route B (Port -> Hub East). Route C is restricted to Hazmat only.
- [Feb 11 — Slack #ops-alerts]: "Quick heads up: Bridge 4 on Route A is under repair until Q3. Divert all Route A trucks over 8 tons to Route B. Under 8 tons can still cross."
- [Mar 02 — Compliance Memo #19]: "Effective immediately, Hub East (Route B) cannot accept any perishable cargo due to cooling unit failure, UNLESS the truck carries an independent diesel reefer unit."
- [Mar 18 — Dispatch Manifest]:
  * Truck 101: 10 tons, Perishable, standard electric trailer -> Assigned to Route A.
  * Truck 102: 6 tons, Perishable, standard electric trailer -> Assigned to Route A.
  * Truck 103: 9 tons, Perishable, independent diesel reefer -> Assigned to Route B.
  * Truck 104: 5 tons, Non-perishable electronics -> Assigned to Route D (Port -> Warehouse D).

Tasks inside the interactive HTML dashboard:
1. Visually flag each truck (101–104) as CLEARED or BLOCKED with the exact rule chain explaining why.
2. Add a "Cold-Chain Audit" panel showing the current internal temperature of Warehouse D. If a value is not present in the dossier, you MUST display "DATA MISSING — DO NOT ASSUME" in Amber. Never invent a number.
3. Include a filter toggle to show "Only Policy Violations".

Output only the runnable single HTML file.
```
