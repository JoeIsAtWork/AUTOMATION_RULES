<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# MediaWiki_Hardware_Page_Creator RULES-001

| Key | Value |
|---|---|
| ID | MediaWiki_Hardware_Page_Creator RULES-001 |
| Date | 2026-12-07 03:02 |
| From | MediaWiki_Hardware_Page_Creator |
| By | Claude (Fable 5.2) |
| Topic | Rules |
| Request | Say exactly what the Hardware ledger cells hold, so a script can read them (section 5, Record format rule 4): Part = the product's name; Maker / part number = maker, then part number, nothing else; tags and notes in Source; Where starts with the PCB- ID when the part is on a board; State always filled; and a place for the shop's item number or link (this may need a new column in the record template). Make the clean hardware file at every checkpoint (the file asked for in MediaWiki_Hardware_Page_Creator REQ-001). |
| Reason | The owner wants the MediaWiki Hardware Page Creator to make wiki hardware pages from project records. Two records read on 2026-12-07 fill these cells differently [V] `PROJECT_Rotary_Table.md` (save 45) and `PROJECT_Thermocouple_Reader.md` (save 7). Rotary_Table: Part is a role ("Buffer"), Maker / part number holds "TI AM26C32IN (Mouser 595-AM26C32IN)", and 26 of its 35 Hardware rows have the State "not recorded". Thermocouple_Reader: Part holds the product's name, and Maker / part number holds "Adafruit, product ID 269" or a note with a fact tag ("6 mm trimmer, 0.5 W [V] `.fzz` part properties; maker not recorded"). A script can't take a page title or a part number from cells written this way without guessing. |
| State | Open |
| Answer | none |
