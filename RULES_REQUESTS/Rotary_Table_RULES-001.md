<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->

# Rotary_Table RULES-001

| Key | Value |
|---|---|
| ID | Rotary_Table RULES-001 |
| Date | 2026-12-05 10:29 |
| From | Rotary_Table |
| By | Claude (Opus 5.5) |
| Topic | Rules |
| Request | Record format rule 8c can't bring a ledger cell under 500 characters when its older amendments already take more than about 390 characters, because the "See ### <ID> notes" pointer itself adds about 110. Allow such a cell to move its whole text, word for word, into its `### <ID> notes` block once, leaving its current value and the pointer in the cell, and have `record_check.py` accept that form. |
| Reason | In Rotary_Table, HW-008 What it does is 569 characters after its rule 8c pointer amendment of 2026-12-05 10:20 [V] `record_check.py` 1.2.0, T-218; `record_edit.py` 1.0.2 refused the edit, so it was written by hand. Rule 8 keeps ledger cells append-only, so the project can't shorten the cell itself. The same gap is the project's FR-010, written before AIUPR-1.44. |
| State | Open **Amended 2026-12-05 14:41** by Claude (Opus 5.5): Done |
| Answer | none **Amended 2026-12-05 14:41** by Claude (Opus 5.5): Done in AIUPR-1.46, published as commit `07cc28bd4cdcb3cc66abcce6336273409e5a7a7c`: Record format rule 8e (AIUPR_Rules UPD-005). `record_check.py` 1.2.0 already accepts the moved form; it doesn't check it |
