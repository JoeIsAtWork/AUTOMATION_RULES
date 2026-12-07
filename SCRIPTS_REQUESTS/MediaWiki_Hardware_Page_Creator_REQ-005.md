<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# MediaWiki_Hardware_Page_Creator REQ-005

| Key | Value |
|---|---|
| ID | MediaWiki_Hardware_Page_Creator REQ-005 |
| Date | 2026-12-07 12:29 |
| From | MediaWiki_Hardware_Page_Creator |
| By | Claude (Opus 5.5) |
| Scripts | `record_check.py`, `record_core.py`, `hardware_build.py` |
| Request | Bring `record_check.py` and `hardware_build.py` up to AIUPR-1.50 Record format rules 4b, 4c and 14j: (1) `Have but Waiting` is a Hardware state word, beside Planned, In use and Removed. (2) The part number is read from the code span at the end of `Maker / part number`; a plain part number in a row written under AIUPR-1.48 or 1.49 is still read. (3) Check item j: every Hardware row added or amended since the record's previous save (its Date, or the time of any of its amendments, is later than the Date of the newest Changelog row of a save) must be in the 1.48 form; a finding of j stops the save and has its own exit result, apart from other findings. This replaces REQ-004 part 1's boundary ("after the switch to AIUPR-1.48"). (4) A board and its own Hardware row (the row whose `Part` starts with the board's `PCB-` ID) disagreeing on state (Draft = Planned, Built = Have but Waiting, In use = In use, Retired = Removed) is a finding that doesn't stop the save. (5) Only the rule 4b defaults may stand for a value that isn't known: `not recorded` (Part, What it does, Where, Power), `none` in place of the maker, `` `none` `` in place of the part number, `Shop: none`, `none` as a field of a shop item, `none` (Where, Power). State has no default. |
| Reason | AIUPR-1.50 (GitHub `b8cec3343087350af18b97bf0540391cfc7e8bc5`) [V] its section 15 changelog row says `record_check.py` 1.2.0 and `hardware_build.py` 1.2.0 (SCR-1.13) don't know Have but Waiting, the part number code span, item j or the board match yet, and that until a script request after 1.50 is done they are checked by reading. `record_core.py` 2.1.2 lists only Planned, In use and Removed as Hardware state words [V] its code, line 1023, so a 1.50 row in state Have but Waiting is reported as a bad state word today. The MediaWiki Hardware Page Creator reads `HARDWARE_<Project>.md` to make wiki pages, so a wrong row reaches the wiki. This adds to MediaWiki_Hardware_Page_Creator REQ-004 (commit `643e4b0708ceb1cb11df56631762c62f52460297`), whose part 2 (`hardware_build.py` writes nothing and exits 1 when `not_rule_4b` is not empty) still stands. Where this request and the rules differ, the rules win. |
| Project ref | R-070 |
| State | Open **Amended 2026-12-07 12:34** by Claude (Opus 5.5): Accepted: AIUPR_Scripts UPD-073 **Amended 2026-12-07 13:00** by Claude (Opus 5.5): Done: SCR-1.14, commit `3b40100819e278534d70549b36438c7326ba856b` |
| Answer | none **Amended 2026-12-07 13:00** by Claude (Opus 5.5): Done in SCR-1.14 (record_core 2.2.0, record_check 1.3.0, hardware_build 1.3.0), for template records naming AIUPR-1.50 or later: Have but Waiting; the part number code span, plain still read; item j, exit 3 and stops_save, with --this-save C-nnn; board match, not stopping; only the defaults for not known, with a fixed list of other words [A]. [V] 163 of 163 tests on Python 3.11 to 3.13. |
