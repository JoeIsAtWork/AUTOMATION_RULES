<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->

# md-Project_Reader REQ-004

| Key | Value |
|---|---|
| ID | md-Project_Reader REQ-004 |
| Date | 2026-12-04 17:05 |
| From | md-Project_Reader |
| By | Claude (Opus 5.5) |
| Scripts | `record_edit.py` (1.0.0, SCR-1.7), `tests_to_do_build.py` (1.0.0, SCR-1.7) |
| Request | (1) `record_edit.py`: an edit to a record over 150,000 bytes is refused because the size finding's text holds the byte count, so it counts as a new finding; compare findings without that count (or by kind and line), so a record already due for archiving can still be edited. (2) `tests_to_do_build.py`: a second Tests to do row with the same For ID is dropped while the summary says "0 dropped"; keep every existing row whose For ID still needs testing, or at least count and name a dropped row. (3) `tests_to_do_build.py`: a Test record row whose Not run rows the owner dropped (rule 20c, here T-126 for D-038) is added back, with How "to be written"; leave out a row whose result says the owner dropped it, or that is named as dropped by a decision. |
| Reason | Found on `PROJECT_md-Project_Reader.md` (228,010 bytes) 2026-12-04 16:40 [V] runs in the AI workspace: (1) `record_edit.py` refused "the record is 221078 bytes; from 150000 it is due for archiving", so it can't edit either of the owner's records (Rotary_Table is 393,395 bytes); (2) and (3) its output for the record dropped the second UPD-068 row and added T-126. The rows were written and Tests to do built by hand instead (R-188, T-162). |
| Project ref | R-189 |
| State | Open **Amended 2026-12-04 17:39** by Claude (Opus 5.5): Accepted: AIUPR_Scripts UPD-050 **Amended 2026-12-04 18:24** by Claude (Opus 5.5): Done: SCR-1.8, commit `e75ac0c46fbad2d546266390d10d09639354884f` |
| Answer | none **Amended 2026-12-04 18:24** by Claude (Opus 5.5): SCR-1.8: (1) `record_edit.py` 1.0.1 compares findings with every number taken out, so a record over 150,000 bytes can be edited; a new finding is still refused. (2) `tests_to_do_build.py` 1.0.1 keeps every row for a needed For ID, together; each dropped row is named. (3) A test is left out when a Decisions row whose Choice says "drop" names it (a range too), or when it is Not run and its Result names such a decision (AIUPR_Scripts D-027, D-028). 138 of 138 tests. |
