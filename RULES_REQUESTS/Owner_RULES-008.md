<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# Owner RULES-008

| Key | Value |
|---|---|
| ID | Owner RULES-008 |
| Date | 2026-12-08 23:40 |
| From | Owner |
| By | Claude (Opus 5.5) |
| Topic | Rules |
| Request | Add the command `AIUPR - RULES AUDIT`, as decided in the AIUPR_MAINTENANCE brainstorm topic. (1) It checks the rules themselves and reports what needs cleaning; it never changes the rules: each finding comes with a proposed fix that goes on the update list for the owner's approval, then into a new version through the usual cycle, and every removal or merge says where that meaning still lives. (2) It runs only in the AIUPR_Rules project, and only when the owner sends it; never automatically, not even its script part. (3) Its checks are the Adopted rows of a `CHK-` ledger in `PROJECT_AIUPR_Rules.md`, the prefix defined in its Addendum; rows are only added, a check is dropped by its State (Proposed, Adopted, Dropped), and Kind is Script (exact: the AI runs the shared script and copies its output word for word) or AI (judgment). The first ledger is the topic's: CHK-001 to CHK-005 and CHK-007 to CHK-010, CHK-012 and CHK-014 Adopted; CHK-006 Adopted as an AI check; CHK-011 still Proposed, narrowed to the record template against section 5; CHK-013 Dropped. (4) An audit is finished when every Adopted check was run or marked Blocked with its reason. (5) `Last rules audit` (the version, date and file size at the last audit) lives in `UNIVERSAL_AI_PROJECT_RULES/RULES_AUDIT.md`, not in the rules text, read from the same commit as the rules; it is updated when an audit finishes, so an audit never makes a rules version by itself. (6) At `AIUPR - LOAD RULES`, `AIUPR - NEW PROJECT` and `AIUPR - RESUME` the AI checks whether an audit is due: 5 versions since the last audit, counted as rows of the changelog file after the audited version, or 5% growth in the file's size. (7) When due: in the AIUPR_Rules project the reply's first line is `## ⚠️ RULES AUDIT DUE: <n> versions since AIUPR-<x.y>` (or the growth), then a Yes/No to run `AIUPR - RULES AUDIT` now; in any other chat, one plain line, once per chat. (8) Not yet decided in the topic, but needed by (5): reading `RULES_AUDIT.md` with the rules is a standing approval, named in section 2 rule 10's list. |
| Reason | The owner's decisions in the AIUPR_MAINTENANCE topic, 2026-12-08 20:24 to 23:37, saved at commit `617a6f737a301105544325a97813914ad964d367`. Today nothing checks the rules for repeated text, broken references, clashes or growth; such problems are found only when an AI trips over one in a project chat. Two found in the topic's reviews were already fixed through Owner RULES-006 (AIUPR-1.59). The script part goes to the AIUPR_Scripts project as a separate `AIUPR - REQUEST SCRIPTS` (`rules_check.py`, with the CHK-001 reference grammar). |
| State | Open |
| Answer | none |
