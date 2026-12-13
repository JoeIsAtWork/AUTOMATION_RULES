<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->

# AIUPR_Rules RULES-004

| Key | Value |
|---|---|
| ID | AIUPR_Rules RULES-004 |
| Date | 2026-12-13 13:02 |
| From | AIUPR_Rules |
| By | Claude (Opus 5.5) |
| Topic | AIPM skill (Claude) |
| Request | AI PROJECT MANAGER skill (Claude, v28) for AIUPR-1.86 child files: section 2 step 9 reads each child the parent's Rules set table lists before every command or work its Read by column names (AIUPR-1.86 section 2 rule 13l), not only the brainstorm child before AIUPR - BRAINSTORM commands; same version line, size and SHA-256 check, and a mismatch runs nothing. Sections 1, 4, 10 and 11 name both children where they now name the brainstorm child. |
| Reason | AIUPR-1.86 (commit `0e659879a2951c301cb96a39c36af1c6bd1aabee`) adds the maintenance child `AIUPR_CHILD_MAINTENANCE.md` and a Read by column in the Rules set table; skill v28 section 2 step 9 loads only the brainstorm child, so the rules file wins meanwhile (skill section 3) [V] AIUPR-1.86 section 0 Rules set and section 2 rule 13l at that commit. The owner's request of 2026-12-13 13:02 ET in the AIUPR_Rules project (AIUPR_Rules UPD-073, D-047). |
| State | Open **Amended 2026-12-13 13:51** by Claude (Opus 5.5): Done |
| Answer | none **Amended 2026-12-13 13:51** by Claude (Opus 5.5): Done in AIPM skill (Claude) v29 (UPD-074), pushed as commit `059e5740cdb6fdeb7ed7ef4e4fae3f7958143d21` with its archive copy and `Changes v29.md`: section 2 step 9 loads each child before the commands its Read by column names, with the brainstorm child alone for rules without the column (AIUPR-1.81 to 1.85); the help page names each child. Sections 1, 10 and 11 already say "each child" and "every child", so they were left unchanged (owner approved, plan question 1) |
