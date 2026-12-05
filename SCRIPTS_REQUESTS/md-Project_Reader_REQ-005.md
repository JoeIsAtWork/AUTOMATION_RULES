<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->

# md-Project_Reader REQ-005

| Key | Value |
|---|---|
| ID | md-Project_Reader REQ-005 |
| Date | 2026-12-04 19:41 |
| From | md-Project_Reader |
| By | Claude (Opus 5.5) |
| Scripts | `record_edit.py` (1.0.1, SCR-1.8) |
| Request | Let `--by` take the By forms the owner's records already use, `Owner; <AI name> (<model>)` and `Owner; recorded by <AI name> (<model>)`, next to `Owner` and `<AI name> (<model>)`, and write the value as given. Nothing else changes: every other check stays, and the other scripts are not touched. |
| Reason | `record_edit.py` 1.0.1 refused `--by "Owner; Claude (Opus 5.5)"` on 2026-12-04 18:37 [V] run in the AI workspace, so Request ledger rows are still written by hand. md-Project_Reader uses that form on its Request ledger rows; Rotary_Table has 80 By cells of that form and 60 of `Owner; recorded by Claude (Opus 5.5)` [V] count of its 2026-12-04 13:25 copy. The owner wants the records unchanged (2026-12-04 18:52). AIUPR-1.42 names neither form; that gap is logged as md-Project_Reader FR-004. |
| Project ref | R-196 |
| State | Open **Amended 2026-12-04 20:11** by Claude (Opus 5.5): Accepted: AIUPR_Scripts UPD-057 **Amended 2026-12-04 20:25** by Claude (Opus 5.5): Done: SCR-1.9, commit `370960f6690b42ea4ebd4397fa92fd99cb4416a7` |
| Answer | none **Amended 2026-12-04 20:25** by Claude (Opus 5.5): SCR-1.9: `record_edit.py` 1.0.2. With `--add`, `--by` also takes `Owner; <AI name> (<model>)` and `Owner; recorded by <AI name> (<model>)`, written as given. With `--amend` it keeps `Owner` or `<AI name> (<model>)`, the forms of Record format rule 8. Other checks unchanged. 142 of 142 tests. |
