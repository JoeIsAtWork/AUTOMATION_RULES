<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# Owner RULES-025

| Key | Value |
|---|---|
| ID | Owner RULES-025 |
| Date | 2026-12-13 11:46 |
| From | Owner |
| By | Claude (Opus 5.5) |
| Topic | Rules |
| Request | Rules audit with child files: (1) section 2 rule 26d: the Script checks run rules_check.py with --child for every file in the Rules set table; (2) rule 26f: an audit is also due when the rules set (the parent plus every child) is 5% or more larger than at the last audit, and rule 26e's Last rules audit records the set's total size as well as the parent's; (3) rule 26e's section table also gets one row per child file, so CHK-003 reports each child's growth. |
| Reason | In AIUPR-1.82, rule 26d says only to run `rules_check.py`, rule 26f counts growth of "the rules file" only, and rule 26e's `Last rules audit` and section table cover the parent only [V] AIUPR-1.82 at commit `cb3de9d32eebe128532f514b79256c2c4aaf40c9`. `rules_check.py` 1.3.0 checks the set with `--child` (SCR-1.24, AIUPR_Rules REQ-006); run without it, its 27 cross-file findings on the set return [V] AIUPR_Rules REQ-006, its State cell. Run on AIUPR-1.82 with `--child`, CHK-003 lists the parent's 17 sections and gives the child one size line only (16,818 bytes) [V] run by Claude, 2026-12-13 11:44. Point 3 may also need a scripts request for CHK-003 to compare child rows. Related: Owner RULES-022 (the `Bytes read at load` line). |
| State | Open **Amended 2026-12-13 12:03** by Claude (Opus 5.5): Done |
| Answer | none **Amended 2026-12-13 12:03** by Claude (Opus 5.5): Done in AIUPR-1.84 (UPD-070), published in commit `452927722e0180c426b30cc608dc2a4328679b6a`: section 2 rule 26d runs `rules_check.py` with `--child`; rule 26e adds the key `Rules set bytes` and one section-table row per child; rule 26f is also due at 5% set growth, the AI's own set total deciding until the script counts the set. The `rules_check.py` part was offered to the owner as a scripts request text |
