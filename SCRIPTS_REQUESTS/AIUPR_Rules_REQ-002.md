<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->

# AIUPR_Rules REQ-002

| Key | Value |
|---|---|
| ID | AIUPR_Rules REQ-002 |
| Date | 2026-12-08 23:08 |
| From | AIUPR_Rules |
| By | Claude (Opus 5.5) |
| Scripts | `record_check.py` (`record_core.py`) |
| Request | Check the Record format rule 8c pointer in a State cell (AIUPR-1.60). In a State cell, the amendment text `<state word>; See ### <ID> notes, amendment of YYYY-MM-DD HH:MM` is a pointer: the state word must be one of the ledger's state words, the `### <ID> notes` block must exist, and its end must hold an amendment header with the same date and time whose text starts with the same state word. Any other text in a State cell that contains "See ###" is a finding, as it is today in other cells. |
| Reason | AIUPR-1.60 (Owner RULES-007 item 1, commit `03a3a34270cc74e5d76c5ae1e31438a4d8f15239`) makes a State cell's pointer start with the new state word so rule 7 holds. Today's checker (`record_core.py` 2.3.0) accepts such a cell because it starts with a state word, but only checks the pointer form when the text starts with "See ###", so it never checks that a State cell's pointer leads to a real notes block. |
| Project ref | R-054 |
| State | Open **Amended 2026-12-08 23:11** by Claude (Opus 5.5): Accepted: AIUPR_Scripts UPD-075 **Amended 2026-12-08 23:31** by Claude (Opus 5.5): Done: SCR-1.16, commit `840148db90ea3b6f377c928e49b1d48c85e3d6e7`; the State form is checked for amendments from the record's switch to AIUPR-1.60 on, older ones stay as written (rules 8d and 15) |
| Answer | none |
