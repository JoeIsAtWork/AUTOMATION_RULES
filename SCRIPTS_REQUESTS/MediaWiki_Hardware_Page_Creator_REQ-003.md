<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# MediaWiki_Hardware_Page_Creator REQ-003

| Key | Value |
|---|---|
| ID | MediaWiki_Hardware_Page_Creator REQ-003 |
| Date | 2026-12-07 04:06 |
| From | MediaWiki_Hardware_Page_Creator |
| By | Claude (Fable 5.2) |
| Scripts | `hardware_build.py` |
| Request | hardware_build.py: decide whether a Hardware row is in the 1.48 form as AIUPR-1.49 Record format rule 4b says: the current value of its Source cell, after its last amendment, starts with "Shop: ". Never by the row's Date. |
| Reason | AIUPR-1.49 says: "A row is in the 1.48 form when the current value of its `Source` cell (the text after its last amendment, rule 8b) starts with `Shop: `. A script decides by this test, never by the row's Date." [V] AIUPR-1.49 section 5, Record format rule 4b. `hardware_build.py` 1.1.0 (SCR-1.12, SHA-256 `80b9e87ab05f213026f8f07a98d729319a9e660a5da1f1c651fa703f93044550`) still says "a row is in 1.48 form when the record names AIUPR-1.48 or later and the row's Date is at or after the first Changelog row that names AIUPR-1.48 or a later version" [V] the script's header, lines 74 to 76. So an older row converted by amendment, as rule 4b now allows, would still be written as pre-1.48, with no maker, part number or shop rows. The MediaWiki Hardware Page Creator needs those fields for the wiki's part number and shop fields. The rules changelog row for AIUPR-1.49 names this request as needed [V] AIUPR-1.49 section 15. |
| Project ref | R-050 |
| State | Open **Amended 2026-12-07 04:09** by Claude (Opus 5.5): Accepted: AIUPR_Scripts UPD-072 **Amended 2026-12-07 04:16** by Claude (Opus 5.5): Done: SCR-1.13, commit `a887694325487bbe3cfb7e86d4950bd06e655b05` |
| Answer | none **Amended 2026-12-07 04:16** by Claude (Opus 5.5): Done in hardware_build.py 1.2.0 (SCR-1.13): a row is in 1.48 form when its Source cell's current value, after its last amendment with an "amendment of" pointer followed, starts with "Shop: "; the row's Date and the record's rules version are no longer used. Columns and JSON keys are unchanged. [V] 151 of 151 tests on Python 3.11 to 3.13, new case hw_form; PROJECT_Rotary_Table.md gives the same rows as 1.1.0. |
