<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# Owner RULES-001

| Key | Value |
|---|---|
| ID | Owner RULES-001 |
| Date | 2026-12-07 23:35 |
| From | Owner |
| By | Claude (Opus 5.5) |
| Topic | Rules |
| Request | Add the two hardware tables of the brainstorm topic Hardware_Tables, as its Decided section sets them out: HARDWARE ITEM (`HI-` rows, one value per cell, a board's own row has Part Type `PCB board`) and PCB BOARDS (`BI-` rows: Board ID, Part ID, Label, Qty, Refs). Rows in both, and their amendments, are written only by the shared script `hardware_add.py`, never by hand. The lookup file `SCRIPTS/Fritzing_Part_ID_LookupTable.md` is the owner's file, outside the `SCRIPTS/MANIFEST.md` check, read only by AIs. Checkpoints no longer make `HARDWARE_<Project>.md` (section 10, checkpoint .zip rule 7). A record switches only when `hardware_add.py` converts it, in one save: its old Hardware and PCB boards tables are frozen in place, then moved whole to the archive at the first save after a Test record row in which the owner passes the conversion's rows, whatever their states (an exception to section 5, Record format rule 17a). Update the record template to match. |
| Reason | From the brainstorm topic `BRAINSTORM/Hardware_Tables/Hardware_Tables.md`, State Ready, commit `8ec9ada25bfa58a37deb62455f109a87aabfc042`. Today's Hardware row packs several values into one cell, so `hardware_build.py` must split them again (AIUPR-1.50 Record format rule 4b); some board parts are only in a board block's Parts text, with no Hardware row; and rows are written by hand and checked only afterwards [V] the topic's Idea section. The MediaWiki Hardware Page Creator import needs clean hardware data. The topic's Order of work, steps 3 to 7, follows in the AIUPR_Scripts, MediaWiki_Hardware_Page_Creator and project chats. |
| State | Open **Amended 2026-12-07 23:49** by Claude (Opus 5.5): Done |
| Answer | none **Amended 2026-12-07 23:49** by Claude (Opus 5.5): Done in AIUPR-1.53 (commit `eccf5ed16a61fd0b851dcc250d9b0466d9aa9246`) and record template TPL-1.3 (commit `dae62597488966dd18265976138ebf60bbbff4ff`). New ledgers Hardware items (`HI-`) and PCB board parts (`BI-`), Record format rules 4g to 4k and check item k; rows written only by `hardware_add.py`, none where it isn't loaded; conversion only at the owner's request, old sections frozen then archived after a Passed owner check (rule 15c, rule 17a exception); the lookup file is `DATA/Fritzing_Part_ID_LookupTable.md` (section 2 rule 24, outside `SCRIPTS/`, read only by AIs); no hardware file at checkpoints (section 10 rule 7). `hardware_add.py` and the checker's item k are still to be built (AIUPR_Scripts). |
