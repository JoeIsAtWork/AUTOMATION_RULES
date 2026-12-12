<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# Owner RULES-016

| Key | Value |
|---|---|
| ID | Owner RULES-016 |
| Date | 2026-12-12 13:43 |
| From | Owner |
| By | Claude (Opus 5.5) |
| Topic | Rules |
| Request | At AIUPR - LOAD RULES, AIUPR - NEW PROJECT and AIUPR - RESUME, the AI reads its own AIs/<AI>/AI_PROJECT_MANAGER.md from the same commit as the rules, without asking, only to compare its Skill version with the saved skill; name it in section 2 rule 10's list. The AIPM skill then stops asking "Also check the saved AIPM skill against GitHub?" (its section 3 already defers to such a rule). |
| Reason | The Claude AIPM skill v27 asks this Yes/No at every rules load, because section 2 rule 10 lists the only standing exceptions and none covers this read; its section 3 skips the question "unless the rules in use give standing approval for this read" [V] saved skill v27 and `AIs/Claude/AI_PROJECT_MANAGER.md` at `bc45876`, byte-identical, SHA-256 `71af633e80fefa6a98dbdb67405628d89a8dc4aa083e3b24412bd84213a8efa8`. The owner answered it 12 times in one chat (2026-12-08 to 2026-12-12). This reverses the owner's decision of 2026-12-12 12:23 in the AIUPR_Rules_Review topic (no standing answer). |
| State | Open **Amended 2026-12-12 13:53** by Claude (Opus 5.5): Done |
| Answer | none **Amended 2026-12-12 13:53** by Claude (Opus 5.5): Done in AIUPR-1.76, published as commit `e2c0432fd6f978f4db028cfd30657eae6d249830` (AIUPR_Rules UPD-056): new section 2 rule 13k, the skill version read at LOAD RULES, NEW PROJECT and RESUME, from the rules commit, without asking, only to compare Skill versions; a higher GitHub version is one line with the pull command, otherwise nothing. Rule 10's list already names rule 13, so it is unchanged (the owner's approval). |
