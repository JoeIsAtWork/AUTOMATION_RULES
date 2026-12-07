<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# MediaWiki_Hardware_Page_Creator REQ-004

| Key | Value |
|---|---|
| ID | MediaWiki_Hardware_Page_Creator REQ-004 |
| Date | 2026-12-07 11:43 |
| From | MediaWiki_Hardware_Page_Creator |
| By | Claude (Opus 5.5) |
| Scripts | `record_check.py`, `record_core.py`, `hardware_build.py` |
| Request | (1) `record_check.py`: report as a finding every Hardware row added, and every Hardware row amended, after the record's switch to AIUPR-1.48 (the date of the Changelog row that records it) that is not in the 1.48 form of Record format rule 4b. (2) `hardware_build.py`: when `not_rule_4b` is not empty, write nothing and exit 1. |
| Reason | Today nothing stops a Hardware row in the wrong form: `record_core.py` 2.1.2 checks only the Hardware column names [V] its code, line 1022; `hardware_build.py` 1.2.0 lists a row that starts with `Shop: ` but breaks rule 4b under `not_rule_4b`, then still writes the file and exits 0 [V] its header, lines 13 and 93 to 95. The MediaWiki Hardware Page Creator reads `HARDWARE_<Project>.md` to make wiki pages, so a wrong row reaches the wiki. The matching rules change is MediaWiki_Hardware_Page_Creator RULES-003 (`RULES_REQUESTS/`, commit `41a656fe67de52eeaf209763d1aadf3c0ead9239`), still Open; where this request and the rules version that answers RULES-003 differ, the rules win. |
| Project ref | R-069 |
| State | Open **Amended 2026-12-07 12:34** by Claude (Opus 5.5): Accepted: AIUPR_Scripts UPD-073 **Amended 2026-12-07 13:00** by Claude (Opus 5.5): Done: SCR-1.14, commit `3b40100819e278534d70549b36438c7326ba856b` |
| Answer | none **Amended 2026-12-07 13:00** by Claude (Opus 5.5): Done in SCR-1.14. Part 1 is replaced by REQ-005 part 3, as REQ-005 says: record_check.py 1.3.0 checks rows changed since the previous save, from AIUPR-1.50, exit 3 (--this-save C-nnn names this save's own Changelog row). Part 2: hardware_build.py 1.3.0 writes nothing and exits 1 when not_rule_4b is not empty. [V] 163 of 163 tests on Python 3.11 to 3.13. |
