<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# MediaWiki_Hardware_Page_Creator RULES-003

| Key | Value |
|---|---|
| ID | MediaWiki_Hardware_Page_Creator RULES-003 |
| Date | 2026-12-07 11:42 |
| From | MediaWiki_Hardware_Page_Creator |
| By | Claude (Opus 5.5) |
| Topic | Rules |
| Request | Record format rule 4b: (1) every Hardware row added, and every Hardware row amended, from now on must be in the 1.48 form; (2) a fixed default for each column when a value is not known: `none` in Maker / part number (for the maker, the part number or both), `Shop: none` or `none` inside a shop item in Source, and `not recorded` in What it does, Where and Power; (3) say how a part number that holds a space is written; (4) the save stops when a Hardware row added or amended in it is not in the 1.48 form. |
| Reason | The MediaWiki Hardware Page Creator is to make wiki pages from `HARDWARE_<Project>.md`, so the Hardware rows must be written the same way every time. Today nothing checks this: rule 4b defines the 1.48 form, but the check before saving (Record format rule 14, a to i) does not test it [V] AIUPR-1.49 section 5; `record_core.py` 2.1.2 checks only the Hardware column names [V] its code, line 1022; `hardware_build.py` 1.2.0 lists a row that starts with `Shop: ` but breaks the form under `not_rule_4b` and still writes the file with exit code 0 [V] its header, lines 93 to 95, and its code. A row written without `Shop: ` is simply read as an older row, so a forgotten form passes unseen [V] rule 4b. Rule 4b gives defaults only for the maker, part number and shop fields; What it does, Where and Power have none, and the records write "Not recorded", "not recorded" or leave them empty [V] `PROJECT_Rotary_Table.md` save 48 and `PROJECT_Thermocouple_Reader.md` save 9. `hardware_build.py` cuts Maker / part number at its last space, so a part number with a space splits wrongly, and the rules don't say how to write one [V] its header, lines 86 to 88. The owner's decision to allow rules and script changes for this again: recorded in this project at its next save. A script request for the matching checks follows once this rules version is published. |
| State | Open **Amended 2026-12-07 12:21** by Claude (Opus 5.5): Done |
| Answer | none **Amended 2026-12-07 12:21** by Claude (Opus 5.5): Done in AIUPR-1.50, published as commit `c12c475f6c612e328634c844bff745e0b1848316`: Record format rules 4, 4b, 4c, 14 and 15. From 1.50 on every Hardware row added is in the 1.48 form and an amended older row is converted in that save; a defaults table (Part, What it does: not recorded; Maker: none; part number: `none`; Where, Power: none or not recorded; State asked); every part number in one code span at the end; new state word Have but Waiting with meanings for Hardware and PCB boards words, matched by a board's own row; check item j stops the save. Scripts still to follow (SCR-1.13 doesn't test these) |
