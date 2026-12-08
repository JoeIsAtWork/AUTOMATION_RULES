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
| State | Open **Amended 2026-12-08 18:05** by Claude (Opus 5.5): Done |
| Answer | none **Amended 2026-12-08 18:05** by Claude (Opus 5.5): Done in AIUPR-1.56, published as commit `43b78361b33f2ca20e473d085a5e439d20ccf860`: section 2 rule 23m and the command table. `AIUPR - BRAINSTORM UNLOAD` stops using the loaded topic; with unsaved changes it names them and asks Yes (drop), No (keep) or Save (save as rule 23e says, then unload only after the push and read-back pass); it never touches the repo except through Save, and ends by saying only a new chat is a clean start. LOAD is unchanged, as the owner chose. |
