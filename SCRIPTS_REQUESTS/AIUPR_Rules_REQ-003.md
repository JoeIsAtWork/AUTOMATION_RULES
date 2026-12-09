<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->

# AIUPR_Rules REQ-003

| Key | Value |
|---|---|
| ID | AIUPR_Rules REQ-003 |
| Date | 2026-12-08 23:49 |
| From | AIUPR_Rules |
| By | Claude (Opus 5.5) |
| Scripts | `rules_check.py` (new) |
| Request | New script `rules_check.py` for AIUPR section 2 rule 26 (`AIUPR - RULES AUDIT`, AIUPR-1.61). It reads one rules file as exact bytes, plus optionally the changelog file and `RULES_AUDIT.md`, and prints one result block per Script check, IDs as in the `CHK-` ledger of `PROJECT_AIUPR_Rules.md`. It never changes any file. CHK-001: every rule reference resolves to a rule that exists, using a written grammar of every reference form the rules use (section X rule Y, rule Ya, rules X and Y, rules X to Y, Record format rule N, Core Card rule N, section N alone), with the grammar printed in `--help`. CHK-002: every command in the section 4 table has a rule, and every `AIUPR - ` command a rule names is in the table. CHK-003: each `##` section's size in bytes and SHA-256, and its growth since the size in `RULES_AUDIT.md` when given. CHK-004: passages of 8 or more words repeated 3 or more times, with counts and lines. CHK-005: the Rules version line, the newest section 15 row and the changelog file's last row name the same version. CHK-010: every rule saying "standing approval" is in section 2 rule 10's list, and every listed rule says it. CHK-014: the header Date equals the newest section 15 row's date. It also prints whether an audit is due (5 changelog rows after the audited version, or 5% growth), or "no audit yet". Output: plain text plus `--json`, exit 0 with no findings, 1 with findings, 2 when it can't run. |
| Reason | AIUPR-1.61 (Owner RULES-008, commit `1ccda9af855bb358a57da10eb5adc0c5114e8b9e`) adds `AIUPR - RULES AUDIT`, whose Script checks must be exact (rule 26d); until this script exists they are marked Blocked. The Adopted Script checks are CHK-001 to CHK-005, CHK-010 and CHK-014 (Addendum A-1.1 of `PROJECT_AIUPR_Rules.md`). |
| Project ref | R-058 |
| State | Open **Amended 2026-12-08 23:52** by Claude (Opus 5.5): Accepted: AIUPR_Scripts UPD-076 **Amended 2026-12-09 00:05** by Claude (Opus 5.5): Done: SCR-1.17, commit `6c3e920ce1720636459683e5b5c5fbad317b5b6d`; `rules_check.py` 1.0.0, CHK-001 grammar in `--help` |
| Answer | none |
