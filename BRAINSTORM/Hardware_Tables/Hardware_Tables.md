<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# Hardware_Tables

| Key | Value |
|---|---|
| Topic | Hardware_Tables |
| State | Open |
| Started | 2026-12-07 15:27 |
| Last saved | 2026-12-07 21:24 |
| Affects | AIUPR rules (section 5 Record format rules 4, 4b, 4c, 7, 14 and 15, the Hardware and PCB boards tables), the record template, the shared scripts (`record_core.py`, `record_check.py`, `hardware_build.py`, `record_edit.py` or a new add-row script) |
| Became | none |

## Idea

Replace the Hardware table and the PCB boards parts lists with two tables that hold one value per cell: HARDWARE ITEM, one row per product (boards included), and PCB BOARDS, which ties each component to its board with a quantity and board designators. Rows in both tables are written only by a shared script, never by hand, so every row is in the right form and its ID and Date are always right. Started in the MediaWiki_Hardware_Page_Creator chat, where the wiki import needs clean hardware data.

Why:
- Today's Hardware row packs several values into one cell (maker and part number in `Maker / part number`; every shop, notes and fact tags in `Source`), so it needs code spans and a `Shop: ` prefix, and `hardware_build.py` must split the cells again [V] AIUPR-1.50 Record format rule 4b.
- Several parts are packed into one row (for example Thermocouple_Reader HW-012: "Capacitors C7, C8 and C9, 0.1 µF") [V] `PROJECT_Thermocouple_Reader.md`, read 2026-12-07.
- Board components can sit only in a board block's Parts text, with no Hardware row (for example Rotary_Table PCB-006: "Q2, Q3 NPN (TO-92, EBC); D1 1N4001; R2 100K; R5 10K; J1 7-pin terminal") [V] `PROJECT_Rotary_Table.md`, read 2026-12-07.
- The AI writes each row and its time by hand; scripts check only afterwards. Tested on SCR-1.15: a new row in the wrong form is stopped, but a later change with an earlier time, or a cell changed with no amendment, is not [V] tests on copies of `PROJECT_Thermocouple_Reader.md`, 2026-12-07 14:37.

## Decided

HARDWARE ITEM, one row per product; a board is an item too:

| ID | Date | Part Title | Part MFR Number | Part Description | Part Brand Name | Part URL | Part Vendor Name | Part Vendor Number | Part Vendor URL | Status | Notes | By |
|---|---|---|---|---|---|---|---|---|---|---|---|---|

- One value per cell; no code spans, no `Shop: ` prefix.
- Part Title is the product's name and can be the wiki page title.
- Part URL is the maker's page; Part Vendor URL is the shop's page.
- One vendor per item. No vendor table: this is a personal project and will stay small. A different colour or version with its own part number or item number is a separate item (for example the two Amazon push buttons on Rotary_Table, one blank and one silver; the owner, 2026-12-07 16:25).
- Status replaces State. Its words: Planned, Have but Waiting, In use, Removed (the AIUPR-1.50 Hardware state words). There is no State column.
- Notes holds fact tags and sources.
- A board's details that people read (size, layers, what was checked and not checked) go in Part Description.

PCB BOARDS, one row per component type per board:

| ID | Date | Board ID | Part ID | Qty | Notes | Refs | By |
|---|---|---|---|---|---|---|---|

- Board ID and Part ID are HARDWARE ITEM IDs.
- Qty is how many of that part the board holds.
- Refs are the board designators from the `.fzz` (for example `R3, R4` or `C7, C8, C9`).
- Notes holds what the part does on that board (for example "C7 from A3 to GND, battery divider").
- Every component tied to a board, hand-wired ones included, gets a PCB BOARDS row. A part tied to no board (for example a thermocouple probe or a battery) has only its HARDWARE ITEM row.

Writing rows:
- Rows in both tables, and every amendment to them, are written only by a shared script, never by hand, where the shared scripts are loaded.
- The script sets ID (the next free number) and Date (from its own clock).
- The AI gives each value as its own argument; the script checks it and writes the row, or refuses and says which value is wrong.
- The script offers fixed lists: Status words; Board ID and Part ID from the items already in the record.
- Facts still come from the AI (a wrong fact in the right form can't be caught by a script); the owner confirms where only the owner knows.

Hardware file (`HARDWARE_<Project>.md`, made by `hardware_build.py`):
- Still made only by the script, never by hand, and never edited.
- `## Hardware` becomes a straight copy of HARDWARE ITEM at each row's current value; nothing is split, so the `Maker`, `Part number`, `Source notes` and `Form` columns go away.
- `## Hardware shops` goes away (one vendor per item, held in HARDWARE ITEM).
- `## PCB board items` becomes a copy of PCB BOARDS (Board ID, Part ID, Qty, Notes, Refs).
- `## Project`, `## Notes` and `## Pointers` stay as they are.
- A record that still has the old Hardware table: its rows are written to the file as today (`pre-1.48`), under the old table's heading, until converted.
- The hardware file is made only when needed, by the owner or the Page Creator running `hardware_build.py`; checkpoints no longer make it (a change to section 10, checkpoint .zip rule 7).

Order of work: the rules request first, then the script request (the add-row script and the `record_check.py`, `hardware_build.py` and `record_core.py` updates for the new tables).

Not now: converting old Hardware rows (a later stage).

## Open

- Where a board's `.fzz` file name goes: in Part URL (for a board the owner made, which has no maker's page) or in its own File column. The wiki import reads it to find the `.fzz`. The owner checks the Fritzing files first. Found in `refs/DRIVER_SN74AHCT125N__MAX3490EPA.fzz`: the `.fzz` holds no path to itself; its inner `.fz` is named after the file name it was saved under (`DRIVER_SN74AHCT125N & MAX3490EPA.fz`), and the user parts it uses are named by their paths on the owner's PC [V] the file's contents, read 2026-12-07 21:24. So the record is the only place that says where a board's `.fzz` is.
- ID prefixes: `HW-` for HARDWARE ITEM rows; PCB BOARDS rows need their own prefix (`PCB-` today names the boards themselves).
- Whether the add-row script is new (`hardware_add.py`) or part of `record_edit.py`; left to the scripts chat.
- What happens to the existing Hardware and PCB boards tables in a record that switches: kept as written under their own heading until converted.
- `## PCB boards` in the hardware file (File, Board, Size, Layers, State): whether it stays, or whether board details come from the board's HARDWARE ITEM row; this depends on where the board's `.fzz` file name goes.

## Next step

The owner answers where a board's `.fzz` file name goes, then this topic is saved as Ready and an `AIUPR - REQUEST RULES` is made from it.

## References

| File | Size | SHA-256 | Why |
|---|---|---|---|
| `refs/DRIVER_SN74AHCT125N__MAX3490EPA.fzz` | 75265 | `fb12dd582df0c0bed391e7c05051fddb612c51ce26c5bfae13e702994220b41b` | A real owner's board, for the open question on where a board's `.fzz` file name goes, and as an example of the parts and Refs a PCB BOARDS table would hold (U3 SN74AHCT125N socket, U4 MAX3490EPA, Q1 and Q2 buck converters, R8 120, R9 and RT2 10k, C4 and C7 100nF, C6 and C8 10µF, J14, J15, J17, J18, MH1 to MH4; 83.4 x 56.8 mm, 2 layers) [V] the file's contents. Uploaded by the owner as `DRIVER_SN74AHCT125N__MAX3490EPA.fzz`; its inner file name has ` & ` where the upload has `__`. It looks like Rotary_Table PCB-002, which that record names `PCB_Boards/Nano_Driver_and_Talk.fzz` (a different file of 75150 bytes, but the same board size, 83.4 x 56.8 mm, and the same Q1, Q2 and J18) [A]: not compared. |

## History

- 2026-12-07 20:20 by Claude (Opus 5.5): Started from the talk in the MediaWiki_Hardware_Page_Creator chat, 2026-12-07 15:27 to 16:34.
- 2026-12-07 20:47 by Claude (Opus 5.5): Added how the hardware file changes with the new tables, and that checkpoints no longer make it; one Open item on the hardware file's PCB boards table.
- 2026-12-07 21:22 by Claude (Opus 5.5): Moved into its folder `BRAINSTORM/Hardware_Tables/` (AIUPR-1.52 section 2 rule 23l); added the References section (none yet); nothing else changed.
- 2026-12-07 21:24 by Claude (Opus 5.5): Added reference file `refs/DRIVER_SN74AHCT125N__MAX3490EPA.fzz` (uploaded by the owner); added what it shows to the Open item on where a board's `.fzz` file name goes.
