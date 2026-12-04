<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->

# md-Project_Reader REQ-002

| Key | Value |
|---|---|
| ID | md-Project_Reader REQ-002 |
| Date | 2026-12-03 23:33 |
| From | md-Project_Reader |
| By | Claude (Opus 5.5) |
| Scripts | `record_core.py` (2.0.0, SCR-1.3) |
| Request | (1) md-Project Reader 1.0.0 uses six private names of `record_core.py`: `_BACKSLASH`, `_FENCE`, `_ID_FULL`, `_LINK`, `_segments` (its display code) and `_PCB_BLOCK_HEADING` (its tests) [V] `RECORD_CORE_PRIVATE` in `md_project_reader_core.py` 1.0.0. Make them public under stable names, or keep them and add a test in AIUPR_Scripts that they exist, listed as used by md-Project Reader. (2) `checkpoint_report` writes "Made by md-Project Reader <record_core version>" [V] `record_core.py` 2.0.0 line 2621; write "Made by record_core.py <version>" instead, since the page is built by `record_core.py`. Results of the three scripts must not change otherwise. |
| Reason | (1) A rename in `record_core.py` stops the reader at start (`RecordCoreError`), and the AIUPR_Scripts tests can't see it. (2) The reader shows that page in its Checkpoint tab, where "md-Project Reader 2.0.0" names a version the reader doesn't have (md-Project_Reader P-023). |
| Project ref | R-170 |
| State | Open **Amended 2026-12-03 23:40** by Claude (Opus 5.5): Accepted: AIUPR_Scripts UPD-029 **Amended 2026-12-03 23:48** by Claude (Opus 5.5): Done: SCR-1.4, commit `e6a3306c5eedd8bde3bf4b94cbd3d61a48e66d1f` |
| Answer | none **Amended 2026-12-03 23:48** by Claude (Opus 5.5): (1) Kept as they are (AIUPR_Scripts D-021): `record_core.py` 2.0.1 keeps the six names, with a comment, and `tests/run_tests.py` 1.6.0 fails if one is missing; md-Project Reader needs no change. (2) `checkpoint_report` writes "Made by record_core.py <version>". The three scripts' output is byte-identical to SCR-1.3 on all 80 cases (AIUPR_Scripts UPD-030). |
