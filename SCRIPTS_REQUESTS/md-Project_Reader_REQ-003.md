<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->

# md-Project_Reader REQ-003

| Key | Value |
|---|---|
| ID | md-Project_Reader REQ-003 |
| Date | 2026-12-04 15:57 |
| From | md-Project_Reader |
| By | Claude (Opus 5.5) |
| Scripts | New: `record_edit.py`, `tests_to_do_build.py`, `current_view_build.py` (on `record_core.py`) |
| Request | (1) `record_edit.py`: add a row to a ledger, or amend one cell with its complete value (Record format rules 8a to 8c): it reads the time from the clock, writes the By cell, moves a value that would pass 500 characters into the `### <ID> notes` block, and refuses an unknown ID, a wrong column or a row out of ID order. (2) `tests_to_do_build.py`: builds the Tests to do table from the record (Record format rule 20a), as `contents_build.py` builds Contents. (3) `current_view_build.py`: writes `PROJECT_<Project>_CURRENT.md`: the snapshots, every row not closed, and each amended cell at its current value only (rules 8b and 8d). Each one writes only its output file, as section 7 "Shared scripts" rule 4 says. |
| Reason | Hand-edited tables cause most record errors: in md-Project_Reader on 2026-12-04 a wrong Saved time, an amendment in the wrong column (U-017), a cell over 500 characters (P-015) and stale Tests to do text; in Rotary_Table 4 amendment form, 10 bad date, 40 long cell and 28 template findings [V] `record_check.py` 1.2.0. Changelog and Test record are 42% of Rotary_Table and 61% of md-Project_Reader [V] byte count 2026-12-04, read at every resume. Using script (3) at resume needs a rules change (not asked here). |
| Project ref | R-184 |
| State | Open **Amended 2026-12-04 16:02** by Claude (Opus 5.5): Accepted: AIUPR_Scripts UPD-039 **Amended 2026-12-04 16:31** by Claude (Opus 5.5): Done: SCR-1.7, commit `ddc723b593bcc25a787bdf526841b585ba296c2c` |
| Answer | none **Amended 2026-12-04 16:31** by Claude (Opus 5.5): SCR-1.7: (2) `tests_to_do_build.py` 1.0.0, run at every save; (3) `current_view_build.py` 1.0.0, on request; (1) `record_edit.py` 1.0.0, on request, in the form the rules allow: the time passed in with `--when`, the edited record written as a new file with `--out` (AIUPR_Scripts D-025). Also `record_core.py` 2.1.1: amendment texts keep their code spans. 133 of 133 tests. |
