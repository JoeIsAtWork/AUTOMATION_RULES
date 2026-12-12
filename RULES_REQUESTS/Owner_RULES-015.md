<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# Owner RULES-015

| Key | Value |
|---|---|
| ID | Owner RULES-015 |
| Date | 2026-12-12 13:20 |
| From | Owner |
| By | Claude (Opus 5.5) |
| Topic | Rules |
| Request | (1) The section 5 records rules bullet says ledgers have "two exceptions" to append-only; Record format rule 4n (row deletion on a board update, "an exception to rule 8") is a third; name it there. (2) Section 15 holds 11 rows (AIUPR-1.64 to 1.74) though its text says it holds only the newest; keep only the newest row. |
| Reason | Both are in AIUPR-1.74 [V] GitHub `2b29f55`, SHA-256 `37084144447ac70f890c6e792b485c7879efa46a90403bd946e03310fbc8281c`. (1) The bullet ("Ledgers, snapshots and standing text") names only rule 8e and rule 4l; a script or AI that follows it could refuse rule 4n's deletions, the update flow of the Hardware_Tables topic. (2) The 10 older rows are 7,145 bytes, each already in the changelog file; section 15 is 7,679 bytes, 3.9% of the file. Rules audit 7 on AIUPR-1.73 missed both; `rules_check.py` CHK-005 checks only the newest row. Found in the AIUPR_Rules_Review topic work, 2026-12-12; confirmed by a second Claude chat. |
| State | Open **Amended 2026-12-12 13:26** by Claude (Opus 5.5): Done |
| Answer | none **Amended 2026-12-12 13:26** by Claude (Opus 5.5): Done in AIUPR-1.75, published as commit `40c3f06760c5f20e2edafc01d7e73cadf672aa90` (AIUPR_Rules UPD-055): (1) section 5's "Ledgers, snapshots and standing text" bullet names three exceptions, adding Record format rule 4n's deletions; (2) section 15 holds only the newest row again. Also, on the owner's approval: Record format rule 14c says "the exceptions of rule 4" with no count. The extra rows came from Claude's drafts from 1.64 on adding rows instead of replacing (AIUPR_Rules E-002). |
