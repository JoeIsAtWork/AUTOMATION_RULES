<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->

# Owner RULES-029

| Key | Value |
|---|---|
| ID | Owner RULES-029 |
| Date | 2026-12-29 23:12 |
| From | Owner |
| By | Claude (Opus 5.6) |
| Topic | Rules |
| Request | Each AI's AI PROJECT MANAGER skill is its own and is no longer part of AIUPR_Rules work. An AI may build and push any change the owner approves to its own skill, synced or not, in any chat, with or without a project open, and never needs `AIUPR - REQUEST RULES` for it. `AIUPR - APPROVE` and `AIUPR - BUILD`, the changes file and the read-back stay. Nothing is written to any project's files. Remove the Skill pushes report and its Request ledger rows from AIUPR_Rules (section 2 rule 22g). If a skill change conflicts with the rules, the AI stops and tells the owner. |
| Reason | AIUPR-1.44 put skill changes in the AIUPR_Rules project together with rules work, and AIUPR-1.89 lets only `AIPM - SYNC` builds happen in other chats. The owner says each AI's skill is that AI's own and does not need the AIUPR_Rules project. |
| State | Open **Amended 2026-12-29 23:23** by Claude (Opus 5.5): Done |
| Answer | none **Amended 2026-12-29 23:23** by Claude (Opus 5.5): Done in AIUPR-1.90 (UPD-078), published in commit `6d715025c67f50216cff3472a3cb85140431d1f4`: Core Card rule 23 and section 2 rules 22, 22a and 22b make each AI's AI PROJECT MANAGER skill its own and not rules work; an AI may build and push any change the owner approves to it, synced or not, in any chat, with or without a project open, with no rules request and nothing written to any project's files; maintenance child rule 16 keeps `AIUPR - APPROVE`/`AIUPR - BUILD`, the changes file and the read-back, and its rule 16f stops and tells the owner on a conflict with the rules; the `Skill pushes:` report (rule 22g) is removed. |
