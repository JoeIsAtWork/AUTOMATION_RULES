<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# MediaWiki_Hardware_Page_Creator RULES-007

| Key | Value |
|---|---|
| ID | MediaWiki_Hardware_Page_Creator RULES-007 |
| Date | 2026-12-09 21:08 |
| From | MediaWiki_Hardware_Page_Creator |
| By | Claude (Opus 5.5) |
| Topic | Rules |
| Request | An AI that can't read a file's exact bytes may check it by GitHub's blob SHA at the loaded commit instead of SHA-256, and says which check it used. (1) Brainstorm topic reference files (section 2 rule 23): the References table gets a Git SHA column, filled at each save from the pushed commit and read back. (2) Loading the rules and the scripts (section 2 rule 13a): the manifests list each file's blob SHA. Text copies still never count, and a file neither check can confirm is named unchecked and not used. |
| Reason | On 2026-12-09 Perplexity Computer, asked to review the `Hardware_Tables` topic, could check its three `refs/` files by size only: its GitHub connector can't give exact bytes, the raw download failed for the private repo, and its sandbox has no internet, so it could not compute SHA-256 and, under rule 23n, could not use the files (the owner's report in the MediaWiki_Hardware_Page_Creator chat, 2026-12-09 21:01). Many AIs' GitHub connectors and web tools return text, not bytes, so making the repo public would not fully fix it. GitHub keeps a blob SHA for every file, computed from its exact bytes and shown in a folder listing without downloading the file; for example, at commit `8c28bb0e3da9c7854edd6f783d443c67d7e30eee`, `BRAINSTORM/Hardware_Tables/refs/PROJECT_Rotary_Table.md` has blob SHA `49fd654746b7bddce4ae5a723025e7a67b2bfbfc` and the rules file has `480c355b515fb06f67f2a089da19c8bb97c6f91f` [V] `git ls-tree` of that commit, 2026-12-09 21:06. Today the only way round it is the owner attaching each file by hand. |
| State | Open **Amended 2026-12-09 21:18** by Claude (Opus 5.5): Done |
| Answer | none **Amended 2026-12-09 21:18** by Claude (Opus 5.5): Done in AIUPR-1.69, published as commit `87b8ed30da151c6816587d81ece1a80633749f95`: section 2 rule 13j and rules 13a, 13b, 23b, 23e, 23g, 23n, section 9 rule 3 (AIUPR_Rules UPD-044). A text-only AI may check a file by its Git blob SHA, labelled `Git blob <sha>, read as text`, for loaded rules and brainstorm LOAD, REVIEW and SAVE only; References gets a Git SHA column. Not done, by the owner's decision: blob SHAs in the scripts manifest, since a script runs only where SHA-256 works. |
