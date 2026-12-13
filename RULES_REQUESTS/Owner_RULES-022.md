<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# Owner RULES-022

| Key | Value |
|---|---|
| ID | Owner RULES-022 |
| Date | 2026-12-12 18:47 |
| From | Owner |
| By | Claude (Opus 5.5) |
| Topic | Rules |
| Request | Move brainstorming (section 2 rule 23) into the first child rules file, as decided in the AIUPR_Rules_Review topic: (1) the parent keeps a stub: each brainstorm command in one line (so AIUPR - SHOW CMDS still lists them), the child's file name, rule 23j (no topic in project files), and which child file an AI that takes only uploads must attach; (2) the Core Card says the parent always wins and a child never overrides it; (3) one version for the parent and every child, each child's header naming it, one changelog in the parent; (4) a manifest in the parent with each child's file name, size and SHA-256; a file not listed is not part of the rules; (5) the parent, changed children and manifest are published in one commit and every file read back; (6) any AIUPR - BRAINSTORM command loads the child from the parent's commit and checks it against the manifest before running, failing closed when anything doesn't match; (7) AIUPR - LOAD RULES, AIUPR - RESUME and AIUPR - NEW PROJECT load only the parent and unload every child; (8) a child already read is reused while its hash is unchanged and its text is still in the chat (section 0 rule 2), otherwise fetched again; (9) an AI without GitHub asks for the child file and runs nothing without it; (10) RULES_AUDIT.md gets one line of bytes read at each load (parent and any child) as a baseline. |
| Reason | The owner's decisions in the AIUPR_Rules_Review topic, 2026-12-12 12:23 to 18:44 ET [V] its Decided section at commit `bcdd4bc74f54ab397e4cb5b7e30d34d393d7df6f`. In AIUPR-1.80, section 2 rule 23 is 15,243 of the file's 193,087 bytes and is read in full at every load, though only `AIUPR - BRAINSTORM` commands use it [V] byte count of AIUPR-1.80. Main downside: a second load path and a manifest check that can fail; the parent and child checks are to be asked of `rules_check.py` by a scripts request once this is built (topic, Next step). |
| State | Open **Amended 2026-12-12 19:02** by Claude (Opus 5.5): Done |
| Answer | none **Amended 2026-12-12 19:02** by Claude (Opus 5.5): Done in AIUPR-1.81 (UPD-065, with the owner's additions a to e), published as commit `026e166f3a85d86aa6631a32a5f37a1689bab1de` with the first child file `UNIVERSAL_AI_PROJECT_RULES/AIUPR_CHILD_BRAINSTORM.md` (section 2 rule 23 apart from 23j); section 0 Rules set table, Core Card rule 17, section 2 rules 2, 13f, 13g, 13l, 14, 25b, 26d and 26e; points 1 to 10 all covered |
