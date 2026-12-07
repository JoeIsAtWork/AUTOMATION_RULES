<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# MediaWiki_Hardware_Page_Creator REQ-006

| Key | Value |
|---|---|
| ID | MediaWiki_Hardware_Page_Creator REQ-006 |
| Date | 2026-12-07 14:02 |
| From | MediaWiki_Hardware_Page_Creator |
| By | Claude (Fable 5.2) |
| Scripts | `record_check.py`, `record_core.py`, `hardware_build.py` |
| Request | (1) `record_check.py` item j (Record format rule 14j) checks every Hardware row whose ID is new since the record's previous save, whatever its Date says; a missing or malformed Date on such a row stops the save. (2) `hardware_build.py` applies the same rule 4b row checks itself to every row in the 1.48 form, and to every row with no `Shop: ` start that is new since the previous save; it writes nothing and exits 1 when one fails. (3) More words for a value that isn't known are caught, in any capitals: not sure, unsure, unk, see notes, ask owner, to be checked, to be confirmed, pending, missing, blank. |
| Reason | Tested on SCR-1.14 (`record_core.py` 2.2.0, `record_check.py` 1.3.0, `hardware_build.py` 1.3.0) with a test copy of a template record naming AIUPR-1.50 and wrong Hardware rows added [V] runs in the MediaWiki_Hardware_Page_Creator chat, 2026-12-07. (1) A new row dated before the previous save, and a new row with the Date `today`, each with a plain part number, empty cells, no `Shop: ` start and a bad state word, did not stop the save: `_hardware_findings` skips a row with no time later than the previous save [V] `record_core.py` 2.2.0, `if not times or (since and max(times) <= since): continue`. (2) With the four rows it stops on removed, `hardware_build.py` 1.3.0 exited 0 and wrote a file holding `TBD`, `n/a` and `unknown` as values and the state `Installed` in rows marked `1.48`, and a new row with no `Shop: ` start marked `pre-1.48`. (3) `not sure`, `see notes` and `unk.` passed item j: `NOT_KNOWN_WORDS` holds only unknown, not known, n/a, na, tbd, ? and - [V] `record_core.py` 2.2.0, line 1061. How the scripts tell which IDs are new since the previous save is left to AIUPR_Scripts. Where this request and the rules differ, the rules win. |
| Project ref | R-075 |
| State | Open **Amended 2026-12-07 14:06** by Claude (Opus 5.5): Accepted: AIUPR_Scripts UPD-074, read within Record format rule 14j: part 1 by an unreadable Date counting as changed and a `--previous` record for new IDs **Amended 2026-12-07 14:25** by Claude (Opus 5.5): Done: SCR-1.15, commit `a94a83d286d5c55e1b2bcabae48da3bce9d43dc2` |
| Answer | none **Amended 2026-12-07 14:25** by Claude (Opus 5.5): Done in SCR-1.15 (record_core 2.3.0, record_check 1.4.0, hardware_build 1.4.0), within rule 14j: (1) a row with an unreadable Date counts as changed (not a converted row's unknown, rule 15b); --previous finds new IDs whatever the Date, a backdated one also a finding. (2) hardware_build checks every Shop: row and item j rows; rule_4b_problems, exit 1. (3) the ten words added. [V] 173 of 173 tests, Python 3.11 to 3.13. |
