<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# Owner RULES-003

| Key | Value |
|---|---|
| ID | Owner RULES-003 |
| Date | 2026-12-09 00:32 |
| From | Owner |
| By | Claude (Opus 5.5) |
| Topic | Rules |
| Request | New command `AIUPR - BRAINSTORM REVIEW`, which reviews the topic loaded in this chat; `AIUPR - BRAINSTORM REVIEW: <topic>` first loads the topic as LOAD does, then reviews it. It reads from main without asking, like LOAD (an exception to rule 23g's "No other command reads BRAINSTORM/"). The AI reads the topic file word for word and every file in refs/, each checked first against its References size and SHA-256 (an exception to rule 23k's "only when the work needs it"). It only adds: it never deletes, changes or moves existing text (an exception to rule 23d's "rewritten freely"). It writes its own review and may comment on other AIs' content. An addition inside an existing section, or a reply to another AI, goes under a heading "### <AI name> (<model>) - YYYY-MM-DD HH:MM ET" at the end of that section; a reply adds "(reply to <AI name> (<model>) - YYYY-MM-DD HH:MM ET)" to its heading; replies stay flat, no deeper headings. A standalone review goes under "### <AI name> (<model>) - YYYY-MM-DD HH:MM ET" in a new "## AI Reviews" section, created when missing, placed after Open and before Next step (rule 23b order becomes Idea, Decided, Open, AI Reviews, Next step, References, History; AI Reviews only when a review exists). Any topic can be reviewed, whatever its State; a review never changes State. A review updates Last saved and adds the History line "- YYYY-MM-DD HH:MM by <AI name> (<model>): Reviewed by <AI name> (<model>)". If the AI has questions for the owner, it asks them before saving. It saves as `AIUPR - BRAINSTORM SAVE:` does (rule 23e: show the change, ask Yes/No, push only on yes, read back; rule 23f applies). All topic times (Started, Last saved, History, review headings) are written in the owner's time zone, ET (America/New_York), marked ET in headings; times already written stay as written. |
| Reason | The owner's request of 2026-12-09 00:32, in the AIUPR - BRAINSTORM project chat, after talk on the review rules: add-only reviews, flat replies, the AI Reviews section's place, History and Last saved, any State, reading every file, times in ET, and the Yes before push. |
| State | Open **Amended 2026-12-08 19:42** by Claude (Opus 5.5): Done |
| Answer | none **Amended 2026-12-08 19:42** by Claude (Opus 5.5): Done in AIUPR-1.57, published as commit `8133900770f542c955578eedfd7a1fa38f32917d`: section 2 rule 23n and the command table (AIUPR_Rules UPD-021). `AIUPR - BRAINSTORM REVIEW` (and `REVIEW: <topic>`, which loads first) reads the topic word for word and every refs/ file after checking its size and SHA-256, only adds (headed additions and flat replies; a standalone review in a new `## AI Reviews` section between Open and Next step), never changes State, updates Last saved and History, asks its questions before saving, and saves as rule 23e says. Topic times are written in ET. |
