<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->

# AIUPR_Rules RULES-002

| Key | Value |
|---|---|
| ID | AIUPR_Rules RULES-002 |
| Date | 2026-12-09 09:08 |
| From | AIUPR_Rules |
| By | Claude (Opus 5.5) |
| Topic | Rules |
| Request | Section 2 rule 26: when `AIUPR - RULES AUDIT` finishes (after the `RULES_AUDIT.md` Yes/No), it also runs `AIUPR - CLEAN REPO` as section 2 rule 25 says: it shows the old versioned rules files it would delete and asks its own Yes/No before deleting anything. The command table row for `AIUPR - RULES AUDIT` says so. |
| Reason | The owner's request of 2026-12-09 09:07 ET in the AIUPR_Rules project: every rules audit should also clean the rules folder, so it is never forgotten. |
| State | Open **Amended 2026-12-09 11:47** by Claude (Opus 5.5): Done |
| Answer | none **Amended 2026-12-09 11:47** by Claude (Opus 5.5): Done in AIUPR-1.64, published as commit `8b36b38fceb9594b2fc9d1d1c19c252bf778ffdf`: section 2 rule 26h and the section 4 command table row for `AIUPR - RULES AUDIT` (AIUPR_Rules UPD-034). After its first reply, the audit runs `AIUPR - CLEAN REPO` as its second reply, with that command's own Yes/No; nothing is deleted without it. |
