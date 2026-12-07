<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# MediaWiki_Hardware_Page_Creator REQ-001

| Key | Value |
|---|---|
| ID | MediaWiki_Hardware_Page_Creator REQ-001 |
| Date | 2026-12-07 03:02 |
| From | MediaWiki_Hardware_Page_Creator |
| By | Claude (Fable 5.2) |
| Scripts | A new script; the nearest existing one is `current_view_build.py` |
| Request | A script that writes a clean hardware file from a record: every Hardware and PCB boards row at its current value, with pointers to notes blocks followed, for the MediaWiki Hardware Page Creator to read. |
| Reason | The MediaWiki Hardware Page Creator is to make wiki pages from a record's Hardware and PCB boards ledgers. `current_view_build.py` 1.0.0 (SCR-1.10) gives each cell's current value, but it leaves out the `###` notes blocks and keeps pointers: run on `PROJECT_Rotary_Table.md` (save 45) on 2026-12-07, it left three Hardware cells as pointers (HW-001 Power, HW-008 What it does, HW-018 Power) [V] its output file. The form of the file (for example TOML or CSV) is not decided. |
| Project ref | R-048 |
| State | Open **Amended 2026-12-07 03:17** by Claude (Opus 5.5): Accepted: AIUPR_Scripts UPD-065 **Amended 2026-12-07 03:32** by Claude (Opus 5.5): Done: SCR-1.11, commit `0e0e19b3ecd827143ca886af6a3dba165d70018b` |
| Answer | none **Amended 2026-12-07 03:32** by Claude (Opus 5.5): SCR-1.11: `hardware_build.py` 1.0.0, run at `AIUPR - CHECKPOINT` (AIUPR-1.48 checkpoint .zip rule 7), writes `HARDWARE_<Project>.md`: five fixed tables, every Hardware and PCB boards row at its current value with notes pointers followed, one line per value; rule 4b rows split into maker, part number and shops (AIUPR_Scripts UPD-065 to UPD-068). |
