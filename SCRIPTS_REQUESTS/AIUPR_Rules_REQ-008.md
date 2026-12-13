<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# AIUPR_Rules REQ-008

| Key | Value |
|---|---|
| ID | AIUPR_Rules REQ-008 |
| Date | 2026-12-13 12:05 |
| From | AIUPR_Rules |
| By | Claude (Opus 5.5) |
| Scripts | `rules_check.py` |
| Request | rules_check.py for AIUPR-1.84 section 2 rules 26e and 26f: (1) the audit due line also counts the rules set, the parent's size plus every Size in the parent's Rules set table, against the new RULES_AUDIT.md key "Rules set bytes", due at 5% or more growth, and uses only the parent test when that key is missing; (2) CHK-003 prints one section-table row per child file, named by its file name, after the parent's sections, and reports each child's growth against those rows in RULES_AUDIT.md. |
| Reason | AIUPR-1.84 (Owner RULES-025, commit `452927722e0180c426b30cc608dc2a4328679b6a`) adds the key `Rules set bytes` and one section-table row per child to `RULES_AUDIT.md` (rule 26e) and makes an audit due at 5% set growth (rule 26f) [V] that commit, section 2 rules 26e and 26f. `rules_check.py` 1.3.0 counts only the parent in its due line and compares parent sections only in CHK-003 [V] `SCRIPTS/rules_check.py` at SCR-1.25, its due_check and section_growth functions. |
| Project ref | UPD-070 |
| State | Open **Amended 2026-12-13 12:09** by Claude (Opus 5.5): Accepted: AIUPR_Scripts UPD-085 **Amended 2026-12-13 12:17** by Claude (Opus 5.5): Done: SCR-1.26, commit `7ccf5868ee4e4d9d74e9e5e1b79fe8337fed5dc8`; rules_check.py 1.4.0 counts the rules set in the due check and prints the Rules set bytes row and one section row per child |
| Answer | none |
