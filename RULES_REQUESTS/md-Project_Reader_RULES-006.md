<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# md-Project_Reader RULES-006

| Key | Value |
|---|---|
| ID | md-Project_Reader RULES-006 |
| Date | 2026-12-06 15:12 |
| From | md-Project_Reader |
| By | Claude (Opus 5.5) |
| Topic | Rules |
| Request | Allow md-Project Reader, run on the owner's PC with the owner's API key, to send only named rules sections (Core Card plus the sections the task uses) instead of the whole file, naming the full file's version and SHA-256 in the call; everything it proposes must pass the shared checks and the owner's preview before saving. No other sender gets this exception. |
| Reason | Section 0 rule 2 requires the whole file at the start of every new chat, and every API call is a new chat (the Messages API is stateless). Sending only the sections a task uses lowers the cost of each call made more than 5 minutes after the last (no prompt cache) by about $0.11 to $0.16 at Opus 5.5 prices [A: token counts estimated, not measured]. |
| State | Open **Amended 2026-12-06 15:51** by Claude (Opus 5.5): Declined |
| Answer | none **Amended 2026-12-06 15:51** by Claude (Opus 5.5): Declined by the owner (AIUPR_Rules D-005) |
