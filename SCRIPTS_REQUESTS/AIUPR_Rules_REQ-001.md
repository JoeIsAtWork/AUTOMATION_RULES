<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->

# AIUPR_Rules REQ-001

| Key | Value |
|---|---|
| ID | AIUPR_Rules REQ-001 |
| Date | 2026-12-05 10:13 |
| From | AIUPR_Rules |
| By | Claude (Opus 5.5) |
| Scripts | `record_core.py` |
| Request | The newest-time helper (lines 2442 to 2448 in 2.1.1) should give a time with no date the date written earlier in the same text (a cell's original text, or one amendment's text), not the row's Date, as AIUPR-1.45 Record format rule 9 says. |
| Reason | AIUPR-1.45 rule 9 now says which date such a time has; the helper's result decides archive eligibility (rule 17a) and can differ when the row's Date and the earlier date differ. |
| Project ref | R-004 |
| State | Open **Amended 2026-12-05 10:28** by Claude (Opus 5.5): Accepted: AIUPR_Scripts UPD-062 **Amended 2026-12-05 11:07** by Claude (Opus 5.5): Done: SCR-1.10, commit `d87175fca563c9545f50522508fc96fa33407215` |
| Answer | none **Amended 2026-12-05 11:07** by Claude (Opus 5.5): SCR-1.10: `record_core.py` 2.1.2. In `row_state`, a time with no date takes the nearest date written before it in the same text (AIUPR-1.45 Record format rule 9); with no date before it, the row's date as before (AIUPR_Scripts D-032). No script in `SCRIPTS/` calls `row_state`, so their results are unchanged; md-Project Reader's open-item states can change. 143 of 143 tests (AIUPR_Scripts UPD-062, UPD-063). |
