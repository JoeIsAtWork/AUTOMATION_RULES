<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# MediaWiki_Hardware_Page_Creator REQ-002

| Key | Value |
|---|---|
| ID | MediaWiki_Hardware_Page_Creator REQ-002 |
| Date | 2026-12-07 03:50 |
| From | MediaWiki_Hardware_Page_Creator |
| By | Claude (Fable 5.2) |
| Scripts | `hardware_build.py` |
| Request | hardware_build.py: when a PCB board item's value is only "See ### PCB-nnn notes", put the matching text from that notes block in the file, or say in the output which items were left as pointers. |
| Reason | The MediaWiki Hardware Page Creator is to list each board's parts and connectors on the board's wiki category. In the `HARDWARE_Rotary_Table.md` the owner uploaded on 2026-12-07 (file SHA-256 `8431f3410398b9d451326388b463f0dd61a81fbed62f29ddd75e837184c001bf`, made by `hardware_build.py` 1.0.0), 16 of the 54 PCB board items rows hold only a pointer written as a code span, for example "See `### PCB-001 notes`": 6 for PCB-001, 6 for PCB-002 and 4 for PCB-003 (Parts, Power in, Connectors, Off-board or hand-wired parts, Checked, Not checked) [V] that file, counted by script. The script follows only the amendment pointers of Record format rule 8c [V] the script's header, so the detail of these three boards is not in the file. The JSON output names `missing_notes`, `multiline_cells` and `not_rule_4b`, but has no list of items left as pointers [V] the script's output on 2026-12-07. Four other cells in that file end with such a pointer after other text (HW-008 What it does, HW-018 Power, PCB-003 Checked, Brief item 1) [V] that file; they are not part of this request. |
| Project ref | R-049 |
| State | Open **Amended 2026-12-07 03:52** by Claude (Opus 5.5): Accepted: AIUPR_Scripts UPD-069 **Amended 2026-12-07 04:03** by Claude (Opus 5.5): Done: SCR-1.12, commit `d9c038cedeb374808a8d65cccb5b202ab4930d36` |
| Answer | none **Amended 2026-12-07 04:03** by Claude (Opus 5.5): SCR-1.12: `hardware_build.py` 1.1.0. A cell that is only "See ### <name> notes" (code span or not, "above", a full stop) or ends with one stays as written; the block goes once into a new `## Notes` table, word for word, and each such cell gets a row in `## Pointers` (ID, Column, Notes ID, plain or trailing). Rotary_Table: 21 pointer cells, 6 blocks (AIUPR_Scripts UPD-069 to UPD-071). |
