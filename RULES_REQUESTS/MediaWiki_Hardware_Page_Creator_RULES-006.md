<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# MediaWiki_Hardware_Page_Creator RULES-006

| Key | Value |
|---|---|
| ID | MediaWiki_Hardware_Page_Creator RULES-006 |
| Date | 2026-12-08 13:59 |
| From | MediaWiki_Hardware_Page_Creator |
| By | Claude (Opus 5.5) |
| Topic | Rules |
| Request | Record format rules 4g and 8: `hardware_add.py` overwrites `HI-` cells with the owner's latest entry, with no amendment and no other note; only `hardware_add.py` may do this. One `HI-` row per part is shared by every board, so a change shows on every board. |
| Reason | AIUPR-1.54 Record format rule 8 keeps a changed cell's old value and adds an amendment, and rule 4g applies rule 7 to Status [V] AIUPR-1.54, section 5 rules 4g and 8. In the `hardware_add.py` form a part already in the project is linked to its `HI-` row, so the owner sets its Brand, Vendor and Status from whichever board is being added; the owner wants only the latest value kept, with nothing added to the record, and accepts that one value is shared by every board using the part (the owner, 2026-12-08 12:33 to 12:38). Without this change an overwritten `HI-` cell reads as an edit made in place. Hand edits stay forbidden: rows are still written only by `hardware_add.py` (rule 4g). |
| State | Open **Amended 2026-12-08 14:22** by Claude (Opus 5.5): Done |
| Answer | none **Amended 2026-12-08 14:22** by Claude (Opus 5.5): Done in AIUPR-1.55, published as commit `abe0716b69f84b0a8e982ba81248079f1e87f4b8`: Record format rule 4l. `hardware_add.py` overwrites a changed `HI-` cell, Status included, with the owner's latest value, with no amendment and no note; only that script, only in `HI-` rows; ID, Date, By and Notes are never overwritten and Notes is only added to; the save's Changelog row lists the overwritten `HI-` IDs, IDs only. Rules 4i, 7, 8 and 15 name the exception. |
