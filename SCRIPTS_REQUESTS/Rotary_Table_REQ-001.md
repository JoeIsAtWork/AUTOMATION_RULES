<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->

# Rotary_Table REQ-001

| Key | Value |
|---|---|
| ID | Rotary_Table REQ-001 |
| Date | 2026-12-04 12:23 |
| From | Rotary_Table |
| By | Claude (Opus 5.5) |
| Scripts | `record_check.py` (and `record_core.py` if the checks live there) |
| Request | Two new checks for AIUPR-1.41 Record format rule 8. (1) Rule 8a: flag, as a finding for a person to look at, an amendment whose text may not hold the complete value of its cell: its text is much shorter than the value it replaces, or it is missing most of the words of that value. Apply it only to amendments dated at or after the Changelog row that records the record's switch to AIUPR-1.41 (rule 8d); older amendments are exempt. (2) Rule 8c: an amendment text that starts `See ###` must be exactly `See ### <ID> notes, amendment of YYYY-MM-DD HH:MM`, the `### <ID> notes` block must exist, and it must hold an amendment with that same date and time. |
| Reason | Rule 8a can't stop an AI writing only part of a value; Rotary_Table had three such amendments on 2026-12-04 (HW-001 Power, HW-008 What it does, PCB-003 Power in). A value can rightly get shorter (for example "Enclosure not recorded" to "Enclosure 1"), so (1) is a warning to check, not a failure. |
| Project ref | R-352 |
| State | Open **Amended 2026-12-04 12:49** by Claude (Opus 5.5): Accepted: AIUPR_Scripts UPD-034 **Amended 2026-12-04 12:59** by Claude (Opus 5.5): Done: SCR-1.5, commit `62eec234eaa246f5b9a8fd17c2ccbde2e01574f9` |
| Answer | none **Amended 2026-12-04 12:59** by Claude (Opus 5.5): `record_core.py` 2.1.0 and `record_check.py` 1.2.0 (SCR-1.5). (1) Rule 8a: one warning line per amendment, from the record's switch to AIUPR-1.41 on, that is under half the length of the value it replaces or keeps under half of its words; State, Status and Result cells are skipped; the exit code doesn't change. (2) Rule 8c: a finding (amendment form) for a wrong `See ###` text, a missing notes block, or a block without that amendment. 80 old cases unchanged; 10 new (AIUPR_Scripts UPD-034). |
