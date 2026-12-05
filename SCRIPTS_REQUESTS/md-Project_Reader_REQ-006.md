<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->

# md-Project_Reader REQ-006

| Key | Value |
|---|---|
| ID | md-Project_Reader REQ-006 |
| Date | 2026-12-05 14:07 |
| From | md-Project_Reader |
| By | Claude (Opus 5.5) |
| Scripts | `record_check.py` (1.2.0, SCR-1.10) |
| Request | Fill the JSON field `test_record_row` with the finished Test record row text for the record check (What, Level, and Result with the quoted summary line), so the AI copies the row instead of writing it. Nothing else changes. |
| Reason | The field is there but empty: `record_check.py` 1.2.0 printed `"test_record_row": null` on 2026-12-05, after `AIUPR - LOAD SCRIPTS` [V] run in the AI workspace. A hand-written row once carried wrong counts: md-Project_Reader T-178, 2026-12-05 13:56, corrected before delivery. |
| Project ref | R-224 |
| State | Open |
| Answer | none |
