<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# AIUPR_Rules REQ-009

| Key | Value |
|---|---|
| ID | AIUPR_Rules REQ-009 |
| Date | 2026-12-13 19:16 |
| From | AIUPR_Rules |
| By | Claude (Opus 5.5) |
| Scripts | `rules_check.py` |
| Request | rules_check.py for AIUPR-1.87 section 2 rule 13l: with --child, when a rule in one child file names a rule held in another child file, check that every command in the first child's Read by cell (the parent's section 0 Rules set table, last column) is also in the second child's Read by cell, and report each missing command as a finding naming both files and the line; a Rules set table without a Read by column is skipped. |
| Reason | AIUPR-1.87 (Owner RULES-027, commit `f9399ad51e2ead40bbfcd96935697b9001eaea69`) adds to section 2 rule 13l that when a rule in one child names a rule in another child, the second child's Read by column also lists every command and work that reads the first child, and gives the parent's Rules set table four children with a last column Read by [V] that commit, section 0 Rules set and section 2 rule 13l. `rules_check.py` 1.4.0 checks references across the set but not this Read by condition, so the AI checks it by reading until the script does (D-049). |
| Project ref | UPD-075 |
| State | Open **Amended 2026-12-13 19:21** by Claude (Opus 5.5): Accepted: AIUPR_Scripts UPD-086 **Amended 2026-12-13 19:34** by Claude (Opus 5.5): Done: SCR-1.27, commit `a48829fe97efa8c0b85dcc3b97ea785354860dea`; rules_check.py 1.5.0 CHK-017 checks that a child naming a rule another child holds has its Read by commands in that child's Read by |
| Answer | none |
