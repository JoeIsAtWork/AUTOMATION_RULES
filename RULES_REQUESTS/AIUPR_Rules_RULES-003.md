<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->

# AIUPR_Rules RULES-003

| Key | Value |
|---|---|
| ID | AIUPR_Rules RULES-003 |
| Date | 2026-12-12 19:28 |
| From | AIUPR_Rules |
| By | Claude (Opus 5.5) |
| Topic | AIPM skill (Claude) |
| Request | AIPM skill v27 update for AIUPR-1.81 child files (section 2 rule 13l): (1) skill section 2 steps 7 and 8: a child file counts as rule 13l says, not as data; (2) step 1: find an attached child by its "# AIUPR CHILD:" heading, whatever its file name, and never treat it as a candidate rules file in step 3; (3) section 10: LOAD RULES reads only the parent, children are read by rule 13l; (4) AIPM - rules also lists the Rules set rows and which children are loaded and match; (5) help page "Moving to a new chat": an upload-only AI also attaches the child for BRAINSTORM commands; (6) sections 10 and 11: LOAD RULES, RESUME and NEW PROJECT unload every loaded child; (7) section 2 step 5: a child is reused only while its hash is unchanged and its text is still in the chat. |
| Reason | Another chat's review after loading AIUPR-1.81 (commit `026e166f3a85d86aa6631a32a5f37a1689bab1de`) found the skill out of date on these points; the rules file wins meanwhile (skill section 3). The owner's request of 2026-12-12 19:28 ET in the AIUPR_Rules project. |
| State | Open **Amended 2026-12-13 10:13** by Claude (Opus 5.5): Done |
| Answer | none **Amended 2026-12-13 10:13** by Claude (Opus 5.5): Done in AIPM skill (Claude) v28 (UPD-066), pushed as commit `414e2d803a7b3ed779ebcddc2b7cab15a2745893` with its archive copy and `Changes v28.md`: all seven points, in skill section 2 steps 1, 5, 7 and 9, the `AIPM - rules` row, the help page, and sections 10 and 11 |
