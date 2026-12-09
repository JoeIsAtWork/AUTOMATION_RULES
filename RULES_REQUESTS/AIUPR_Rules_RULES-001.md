<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->

# AIUPR_Rules RULES-001

| Key | Value |
|---|---|
| ID | AIUPR_Rules RULES-001 |
| Date | 2026-12-09 07:39 |
| From | AIUPR_Rules |
| By | Claude (Opus 5.5) |
| Topic | Rules |
| Request | Section 2 rule 26b: the reply that finishes `AIUPR - RULES AUDIT` always lists every proposed fix with its `UPD-` ID and one line each, and ends with a copy box holding `AIUPR - APPROVE <every UPD- ID the audit added>` on one line and `AIUPR - BUILD` on the next, so the owner can approve and build them without asking for the list. |
| Reason | The first audit (AIUPR-1.62, 2026-12-09 07:19) listed its five fixes, UPD-028 to UPD-032, as text with no ready command; the owner had to ask for one. |
| State | Open **Amended 2026-12-09 11:47** by Claude (Opus 5.5): Done |
| Answer | none **Amended 2026-12-09 11:47** by Claude (Opus 5.5): Done in AIUPR-1.64, published as commit `8b36b38fceb9594b2fc9d1d1c19c252bf778ffdf`: section 2 rule 26h and the section 4 command table row for `AIUPR - RULES AUDIT` (AIUPR_Rules UPD-033). A finished audit's first reply shows the results, the fix list and the RULES_AUDIT.md Yes/No; its last reply shows the results, the fixes and the APPROVE/BUILD copy box, or says "No fixes proposed" and shows no box. |
