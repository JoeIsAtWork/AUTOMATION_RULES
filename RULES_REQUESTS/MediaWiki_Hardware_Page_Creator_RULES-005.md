<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# MediaWiki_Hardware_Page_Creator RULES-005

| Key | Value |
|---|---|
| ID | MediaWiki_Hardware_Page_Creator RULES-005 |
| Date | 2026-12-07 20:53 |
| From | MediaWiki_Hardware_Page_Creator |
| By | Claude (Opus 5.5) |
| Topic | Rules |
| Request | Section 2 rule 23: each brainstorm topic is a folder `BRAINSTORM/<Topic>/` holding `<Topic>.md` and an optional `refs/` folder for reference files (record excerpts, `.fzz` files, test results, notes). The topic file gets a `## References` section listing each reference file with its path, size, SHA-256 and why it is there. `AIUPR - BRAINSTORM SAVE:` can push reference files with the topic in one commit, naming every file in its Yes/No question. `AIUPR - BRAINSTORM LOAD:` reads the topic file and shows the reference list, reading a reference file only when it is needed. The changed-meanwhile check (rule 23f) covers every file pushed. No secrets, and no file over 10 MB. Existing topic files move into their folders. New command `AIUPR - BRAINSTORM`, on a line by itself: lists every brainstorm command, and only those, each with a one-line description, and changes nothing. |
| Reason | AIUPR-1.51 section 2 rule 23 keeps one file per topic directly in `BRAINSTORM/` [V] AIUPR-1.51 rule 23a and 23b, so a topic has no place for the material an idea needs, and that material still goes from chat to chat by hand. Example: `BRAINSTORM/Hardware_Tables.md` (commit `56d2264849b7cf919c90f5341d108debc132c3cd`) has an open question that needs the owner's Fritzing `.fzz` files, and its reasons quote rows from two project records and test results from this chat; none of these can be kept with the topic today. The owner also wants one command that shows only the brainstorm commands, so they don't have to be picked out of the full command list. |
| State | Open **Amended 2026-12-07 21:17** by Claude (Opus 5.5): Done |
| Answer | none **Amended 2026-12-07 21:17** by Claude (Opus 5.5): Done in AIUPR-1.52, published as commit `76b873e9cc057f26210e6943d0f030df4bb34033`: section 2 rule 23 (each topic a folder `BRAINSTORM/<Topic>/` with an optional `refs/`; a References section; a save adds, replaces or removes reference files in one commit, each named and read back; no secrets, no file over 10 MB; topics saved before 1.52 move at their own next save; LOAD and LIST read both forms until then), rule 15 and the new command `AIUPR - BRAINSTORM`. |
