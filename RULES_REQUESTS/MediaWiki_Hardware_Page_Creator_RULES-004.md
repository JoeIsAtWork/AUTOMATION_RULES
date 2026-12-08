<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# MediaWiki_Hardware_Page_Creator RULES-004

| Key | Value |
|---|---|
| ID | MediaWiki_Hardware_Page_Creator RULES-004 |
| Date | 2026-12-07 19:37 |
| From | MediaWiki_Hardware_Page_Creator |
| By | Claude (Opus 5.5) |
| Topic | Rules |
| Request | Add a `BRAINSTORM/` folder in the rules repo, one Markdown file per topic, for ideas not yet ready as a rules or script request and not part of any project. Topic file: a header table (Topic; State: Open, Ready, Sent, Done or Dropped; Started; Last saved; Affects; Became), then the sections Idea, Decided, Open, Next step and History. Commands: `AIUPR - BRAINSTORM SAVE: <topic>` (write or update the topic file from the talk in the chat, show the change, push after the owner's Yes, read it back), `AIUPR - BRAINSTORM LOAD: <topic>`, `AIUPR - BRAINSTORM LIST`, `AIUPR - BRAINSTORM CLOSE: <topic>`. A request made from a topic names the topic, and the topic's Became names the request. If the topic file changed on GitHub since this chat loaded it, the AI shows both versions and asks which to keep. Nothing about a topic is written to any project record. |
| Reason | Ideas about the rules and the shared scripts often start in a project chat, for example a new layout for the Hardware tables and a script that writes Hardware rows, which came up in the MediaWiki_Hardware_Page_Creator chat on 2026-12-07. Section 2 rule 22b keeps that talk out of the project's files, which is what the owner wants, but until an idea is ready to become a rules or script request it has nowhere to live, so the owner carries it between chats by copy and paste. `RULES_REQUESTS/` and `SCRIPTS_REQUESTS/` carry only finished requests, and a posted request can't be changed (section 2 rule 21c). A topic file that any chat can load and update closes that gap. The owner already keeps such a file by hand: `Brainstorm_Handoff_Wiki_Import.md`. |
| State | Open **Amended 2026-12-07 20:13** by Claude (Opus 5.5): Done |
| Answer | none **Amended 2026-12-07 20:13** by Claude (Opus 5.5): Done in AIUPR-1.51, published as commit `a8f2d0dfc559bb509ec40a143cfcee366818be98`: section 2 rule 23 (brainstorm topics in `BRAINSTORM/`; States Open, Ready, Sent, Done, Dropped; History only grows; a topic changed on `main` since it was loaded is shown both ways and asked about), the commands `AIUPR - BRAINSTORM SAVE:`, `LOAD:`, `LIST` and `CLOSE:` in any chat, Core Card rule 17, section 2 rules 15 and 22b. |
