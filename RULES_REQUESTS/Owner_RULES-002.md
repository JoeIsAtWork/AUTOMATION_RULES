<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# Owner RULES-002

| Key | Value |
|---|---|
| ID | Owner RULES-002 |
| Date | 2026-12-08 22:39 |
| From | Owner |
| By | Claude (Opus 5.5) |
| Topic | Rules |
| Request | New command `AIUPR - BRAINSTORM UNLOAD`. It stops using the topic loaded in this chat and says so in one line. It only affects the chat and never reads or writes the repo, except through its Save answer. If the chat holds changes to the topic not yet saved with `AIUPR - BRAINSTORM SAVE:`, it names them and asks Yes/No/Save: Yes drops the changes and unloads the topic; No keeps the topic loaded and changes nothing; Save runs `AIUPR - BRAINSTORM SAVE: <topic>` as section 2 rule 23e says (show the change, then its own Yes/No before pushing), then unloads the topic. It reminds the owner that only a new chat is a truly clean start. Named UNLOAD, not CLEAR, so it can't be read as deleting the topic on GitHub. |
| Reason | The owner's request of 2026-12-08 22:39, in the AIUPR - BRAINSTORM project chat, agreed after talk on the name (CLEAR could be read as deleting the topic on GitHub) and on warning before unsaved changes are dropped. |
| State | Open |
| Answer | none |
