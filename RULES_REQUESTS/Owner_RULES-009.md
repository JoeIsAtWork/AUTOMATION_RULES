<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# Owner RULES-009

| Key | Value |
|---|---|
| ID | Owner RULES-009 |
| Date | 2026-12-09 07:05 |
| From | Owner |
| By | Claude (Opus 5.5) |
| Topic | Rules |
| Request | Add a topic header key `Rules at last save` (version and SHA-256 of the rules the saving AI had loaded), filled at each brainstorm save, as listed in the AIUPR_MAINTENANCE topic's Open section. Section 2 rule 23b's fixed key list gains the key; every save under rule 23e fills it, including the saves made by `AIUPR - BRAINSTORM REVIEW`, `AIUPR - BRAINSTORM CLOSE:` and `AIUPR - BRAINSTORM UNLOAD`; an older topic without the key gets it at its next save. |
| Reason | Any AI reading a topic sees which rules its text was written against, so it knows when counts and rule numbers in the topic need checking again. The AIUPR_MAINTENANCE topic quoted counts from AIUPR-1.57 while its reviews used AIUPR-1.58, and its Idea line had to say so by hand. Listed in that topic's Open section (Claude, 2026-12-08 21:35; agreed by Perplexity's review, 2026-12-08 21:50 ET); not part of Owner RULES-008. |
| State | Open **Amended 2026-12-09 07:14** by Claude (Opus 5.5): Done |
| Answer | none **Amended 2026-12-09 07:14** by Claude (Opus 5.5): Done in AIUPR-1.62, published as commit `01214b6749776760e1cccee5f2aae3ea43ec7b2c`: section 2 rules 23b and 23e (AIUPR_Rules UPD-027). New topic key Rules at last save, `AIUPR-<x.y>, SHA-256 <full hash>` with no commit ID, right after Last saved; every save under rule 23e (SAVE, REVIEW, CLOSE, UNLOAD's Save, by any AI) overwrites it with the rules the saving AI had loaded; an older topic gets it at its next save, with no History line. |
