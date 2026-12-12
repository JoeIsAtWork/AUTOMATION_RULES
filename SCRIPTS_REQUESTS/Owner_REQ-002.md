<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# Owner REQ-002

| Key | Value |
|---|---|
| ID | Owner REQ-002 |
| Date | 2026-12-12 13:22 |
| From | Owner |
| By | Claude (Opus 5.5) |
| Scripts | `rules_check.py` |
| Request | rules_check.py: (1) section 15 holds exactly one version row; (2) every counted or closed list in the rules ("two exceptions", "the only standing exceptions") matches the rules that claim to belong to it, rule 4n's "an exception to rule 8" included. Both were missed by rules audit 7 on AIUPR-1.73. |
| Reason | AIUPR-1.74 [V] GitHub `2b29f55` holds both defects: section 15 has 11 rows though its text says it holds only the newest, and the section 5 records rules bullet names "two exceptions" to append-only while rule 4n calls row deletion "an exception to rule 8". `rules_check.py` 1.1.0 (SCR-1.19) CHK-005 checks only the newest section 15 row; CHK-010 checks only section 2 rule 10's list. The rules fixes are Owner RULES-015. Per section 2 rule 26c, the AIUPR_Rules project adds a `CHK-` row for each new check before the audit runs it. |
| Project ref | none (no project open; the owner's request of 2026-12-12 13:22 ET) |
| State | Open **Amended 2026-12-12 13:29** by Claude (Opus 5.5): Accepted: AIUPR_Scripts UPD-079 **Amended 2026-12-12 13:38** by Claude (Opus 5.5): Done: SCR-1.20, commit `b3da02958397217feba5a022257d7fe80fd32b0e`; `rules_check.py` 1.2.0, CHK-015 one section 15 row and CHK-016 counted lists |
| Answer | none |
