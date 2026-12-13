<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# AIUPR_Rules REQ-006

| Key | Value |
|---|---|
| ID | AIUPR_Rules REQ-006 |
| Date | 2026-12-12 19:06 |
| From | AIUPR_Rules |
| By | Claude (Opus 5.5) |
| Scripts | `rules_check.py` |
| Request | rules_check.py should check an AIUPR rules set (AIUPR-1.81 section 0 "Rules set", section 2 rule 13l): read the parent's Rules set table, check each listed child file's version line, size and SHA-256 against it (a --child FILE option, repeatable), and resolve CHK-001 references, CHK-002 command rules and the CHK-010 standing approval list across the parent and its children, so a rule that lives in a child is not reported as missing. A child file not in the table is a finding. |
| Reason | On AIUPR-1.81 (commit `026e166f3a85d86aa6631a32a5f37a1689bab1de`) rules_check.py 1.2.0 reports 27 findings that only come from section 2 rule 23 moving into AIUPR_CHILD_BRAINSTORM.md [V] `audits_rc_181.txt`: CHK-001 20, CHK-002 5, CHK-010 2, each naming a rule 23 sub-rule other than 23j. |
| Project ref | R-141 |
| State | Open **Amended 2026-12-12 19:08** by Claude (Opus 5.5): Accepted: AIUPR_Scripts UPD-083 **Amended 2026-12-12 19:18** by Claude (Opus 5.5): Done: SCR-1.24, commit `e4b3e0bdfcaf76c8faeabf0062a14142c76a1139`; `rules_check.py` 1.3.0, `--child` with CHK-017 and CHK-001, CHK-002 and CHK-010 across the set; on AIUPR-1.81 with its child the 27 findings are gone |
| Answer | none |
