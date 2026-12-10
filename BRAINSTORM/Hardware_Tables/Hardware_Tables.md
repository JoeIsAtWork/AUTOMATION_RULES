<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# Hardware_Tables

| Key | Value |
|---|---|
| Topic | Hardware_Tables |
| Created By | Claude (Opus 5.5) |
| State | Open |
| Started | 2026-12-07 15:27 |
| Last saved | 2026-12-09 21:35 |
| Rules at last save | AIUPR-1.69, SHA-256 41f63cf3ee4e3225272eb2b63264d1b831e7241b78d7f3d207d2c324a83cafae |
| Affects | AIUPR rules (section 5 Record format rules 4, 4b, 4c, 7, 14 and 15, the Hardware and PCB boards tables), the record template, the shared scripts (`record_core.py`, `record_check.py`, `hardware_build.py`, a new `hardware_add.py`), the archive rule (section 5 Record format rule 17a) |
| Became | Owner RULES-001 (Done, AIUPR-1.53); MediaWiki_Hardware_Page_Creator RULES-006 (Done, AIUPR-1.55) |

## Idea

Replace the Hardware table and the PCB boards parts lists with two tables that hold one value per cell: HARDWARE ITEM, one row per product (boards included), and PCB BOARDS, which ties each component to its board with a quantity and board designators. Rows in both tables are written only by a shared script, never by hand, so every row is in the right form and its ID and Date are always right. Started in the MediaWiki_Hardware_Page_Creator chat, where the wiki import needs clean hardware data.

Why:
- Today's Hardware row packs several values into one cell (maker and part number in `Maker / part number`; every shop, notes and fact tags in `Source`), so it needs code spans and a `Shop: ` prefix, and `hardware_build.py` must split the cells again [V] AIUPR-1.50 Record format rule 4b.
- Several parts are packed into one row (for example Thermocouple_Reader HW-012: "Capacitors C7, C8 and C9, 0.1 µF") [V] `PROJECT_Thermocouple_Reader.md`, read 2026-12-07.
- Board components can sit only in a board block's Parts text, with no Hardware row (for example Rotary_Table PCB-006: "Q2, Q3 NPN (TO-92, EBC); D1 1N4001; R2 100K; R5 10K; J1 7-pin terminal") [V] `PROJECT_Rotary_Table.md`, read 2026-12-07.
- The AI writes each row and its time by hand; scripts check only afterwards. Tested on SCR-1.15: a new row in the wrong form is stopped, but a later change with an earlier time, or a cell changed with no amendment, is not [V] tests on copies of `PROJECT_Thermocouple_Reader.md`, 2026-12-07 14:37.

## Decided

HARDWARE ITEM, one row per product; a board is an item too:

| ID | Date | Part Title | Part Type | Part MFR Number | Part Description | Part Brand Name | Part URL | Part Vendor Name | Part Vendor Number | Part Vendor URL | Status | Notes | By |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

- One value per cell; no code spans, no `Shop: ` prefix.
- Part Title is the product's name and can be the wiki page title.
- Part Type is the kind of part (for example Resistor, Capacitor, Buck converter, Terminal, Diode), filled in from the lookup table (below); it can also serve wiki categories later.
- Part URL is the maker's page; Part Vendor URL is the shop's page.
- One vendor per item. No vendor table: this is a personal project and will stay small. A different colour or version with its own part number or item number is a separate item (for example the two Amazon push buttons on Rotary_Table, one blank and one silver; the owner, 2026-12-07 16:25).
- Status replaces State. Its words: Planned, Have but Waiting, In use, Removed (the AIUPR-1.50 Hardware state words). There is no State column.
- Notes holds fact tags and sources.
- A board's details that people read (size, layers, what was checked and not checked) go in Part Description.
- A board's own row: Part Title is the name the owner gives, or the file name without `.fzz`; Part MFR Number is the file name with `.fzz` (the owner is the maker, and the file name is the board's identity); Part URL is the folder path. When the owner gives only a name, the script writes the default path in full: `N:\_ELECTRONICS\PCB\<file name without .fzz>\<file name>.fzz` (for example `N:\_ELECTRONICS\PCB\Nano_Driver_and_Talk\Nano_Driver_and_Talk.fzz`). Part Brand Name, the maker URL and the vendor columns are `none`.
- The owner keeps a board's file name and overwrites the file for a new revision; if the owner renames a file, the owner says to update the row.
- A board's own row has Part Type `PCB board`, a fixed word that `hardware_add.py` sets when it reads a `.fzz` (not from the lookup table). Checks: every PCB BOARDS Board ID points to a HARDWARE ITEM row with Part Type `PCB board`, and a `PCB board` row's Part MFR Number ends in `.fzz`. Bought modules (Arduino, buck converter modules) are parts, not `PCB board`.

IDs:
- HARDWARE ITEM rows are `HI-`, PCB BOARDS rows are `BI-`, each starting at 001.
- A converted row notes its old ID in Notes (for example "was HW-008", "was PCB-001"). `HW-` and `PCB-` keep their old meaning and are not reused.

PCB BOARDS, one row per board, part and label:

| ID | Date | Board ID | Part ID | Label | Qty | Refs | Notes | By |
|---|---|---|---|---|---|---|---|---|

- Board ID and Part ID are HARDWARE ITEM IDs.
- Rows with the same Board ID, Part ID and Label are one row: identical parts on a board share it (for example five identical resistors: Qty 5, Refs `R1, R2, R3, R4, R5`).
- Label is the text the owner gives a part in Fritzing's "part number" property (for example `TO GIGA TALK HEADER`), or `none`. The same part with two labels on one board is two rows (for example a Camdenboss CTB0158-4 terminal block at J14, `TO GIGA TALK HEADER`, and at J17, `NANO & DRIVER HEADER`) [V] `refs/DRIVER_SN74AHCT125N__MAX3490EPA.fzz`.
- Qty is how many of that part, with that label, the board holds; Refs are their board designators from the `.fzz`.
- Notes: `none`; notes on what each part does are not needed.
- Each board has its own rows, because each has its own Refs and Qty; the part's details are written once, in its HARDWARE ITEM row, never in the board rows.
- Every component tied to a board, hand-wired ones included, gets a PCB BOARDS row. A part tied to no board (for example a thermocouple probe or a battery) has only its HARDWARE ITEM row.

Writing rows:
- Rows in both tables, and every amendment to them, are written only by a shared script, never by hand, where the shared scripts are loaded.
- The script is a new `hardware_add.py`, which reads and writes the record through `record_core.py`; `record_edit.py` stays for general edits.
- The script sets ID (the next free number) and Date (from its own clock).
- The AI gives each value as its own argument; the script checks it and writes the row, or refuses and says which value is wrong.
- The script offers fixed lists: Status words; Board ID and Part ID from the items already in the record.
- Facts still come from the AI (a wrong fact in the right form can't be caught by a script); the owner confirms where only the owner knows.
- Changing a part: `hardware_add.py` overwrites a changed HI- cell with the owner's latest entry, Status included, with no amendment and no note; ID, Date, By and Notes are never overwritten, and Notes is only added to; the save's Changelog row lists the overwritten HI- IDs, IDs only. One HI- row per part is shared by every board, so a change shows on every board [V] AIUPR-1.55 Record format rule 4l (MediaWiki_Hardware_Page_Creator RULES-006). Every other table keeps its full history.
- Telling script writes from hand edits: a changed HI- row not named in the save's Changelog list, or a new HI- or BI- row the script didn't write, is a hand edit.

Adding a board from its `.fzz`:
1. The owner uploads a `.fzz`, with or without a path.
2. A script reads it and drafts the board's HARDWARE ITEM row, one HARDWARE ITEM row per part, and the PCB BOARDS rows (Label, Qty, Refs), with Part Type from the lookup table.
3. The AI shows the draft as a form with the known fields filled in; the owner fills in the rest (Status, brand, vendor) and submits.
4. The add-row script checks every value and writes the rows.
Linking to parts already in the project's record is automatic:
- the same Part MFR Number: linked;
- a generic part with no part number: linked only when every value matches (for example two 10µF capacitors, one 16V and one 35V, stay two items) [V] `refs/DRIVER_SN74AHCT125N__MAX3490EPA.fzz`, C6 and C8;
- a label already in the project's PCB BOARDS rows: linked to that row's Part ID;
- a label not seen before in the project: the form asks once whether it is the same item as another; from then on it is linked automatically on every later board in that project. Labels are linked per project, so a label answered in one project is asked once more in another. Example: the two buck converters (Q1 `5-12v To 3.3v Buck Converter`, Q2 `12v To 5v Buck Converter`) are the same Fritzing part but two items; the two terminal blocks are one item used twice.
The owner's answers go only into the record's rows.
The form (the owner, 2026-12-08 12:23 to 12:38):
- The board's Part Title and Part Description are editable; Part MFR Number and Part URL come from the file and the default path.
- Every part row, linked ones included, has editable Brand, Vendor and Status; a linked row starts with its HI- row's values, and a change overwrites that row (rule 4l).
- A Brand or Vendor left empty is written as `none` (rule 4g).
- Status has no default and is picked (rule 4g).
- A label not seen before is asked as "Same as HI-021 (TO GIGA TALK HEADER)" or "New component", showing the existing item's label.
- How the form passes between the script and the chat: `hardware_add.py` writes a draft file; the AI shows it as the form; the owner's answers go back as a file, which the script checks and writes from. (Suggested; for AIUPR_Scripts to settle.)

Lookup table (Part Type):
- One file, `DATA/Fritzing_Part_ID_LookupTable.md`, a Markdown table, columns: Fritzing part ID, Fritzing title, Family, Part Type, From (core or user).
- Written only by a scan script the owner runs on the PC. It reads Fritzing's core parts library and the owner's user parts folder (`C:\Users\Joe\Documents\Fritzing\parts\user\`); between them, every part a board can use.
- Rerun whenever parts are added: it keeps every entry and the owner's edits, only adds, never removes, reports what it added, and a second run in a row changes nothing. A type it can't work out is left blank for the owner to fill in.
- It lives in `DATA/` on `main` of the rules repo (rules section 2 rule 24), so the add-row script can read it from a chat. It is the owner's file: made by the scan script and pushed by the owner's MediaWiki Hardware Page Creator (one menu click: pull, scan, update, push, read back); no request and no approval are needed to change it, and, being outside `SCRIPTS/`, it is not in the `SCRIPTS/MANIFEST.md` check. AIs only read it, never write or push it.

Hardware file (`HARDWARE_<Project>.md`, made by `hardware_build.py`):
- Still made only by the script, never by hand, and never edited.
- `## Hardware` becomes a straight copy of HARDWARE ITEM at each row's current value; nothing is split, so the `Maker`, `Part number`, `Source notes` and `Form` columns go away.
- `## Hardware shops` goes away (one vendor per item, held in HARDWARE ITEM).
- `## PCB board items` becomes a copy of PCB BOARDS (Board ID, Part ID, Label, Qty, Refs, Notes).
- `## PCB boards` goes away: a board's file, size and layers are in its own HARDWARE ITEM row.
- `## Project`, `## Notes` and `## Pointers` stay as they are.
- A record that still has the old Hardware table: its rows are written to the file as today (`pre-1.48`), under the old table's heading, until converted.
- The hardware file is made only on the owner's PC, by the Page Creator running `hardware_build.py` when the owner imports; no chat makes it, and checkpoints no longer make it (a change to section 10, checkpoint .zip rule 7).

Order of work:

| # | Done | Step | Where |
|---|---|---|---|
| 1 | Yes | Settle the last Open items | This topic |
| 2 | Yes | Rules change: the new tables, script-only writing, the record template, the lookup file in `DATA/` as the owner's file outside the manifest check, no hardware file at checkpoints | AIUPR_Rules |
| 3 | Yes | The lookup-table scan script (built into the Page Creator, D-046) | MediaWiki_Hardware_Page_Creator |
| 4 | Yes | Page Creator menu: update the lookup table, or push it only | MediaWiki_Hardware_Page_Creator |
| 5 | No | `hardware_add.py` with its `.fzz` reader, and the `record_core.py`, `record_check.py` and `hardware_build.py` updates for the new tables | AIUPR_Scripts |
| 6 | No | Convert the current records to the new tables, with `hardware_add.py` | Each project's chat |
| 7 | No | The import, on the owner's PC, reads the new hardware file | MediaWiki_Hardware_Page_Creator |

Switching a record:
- A record switches only when it is converted, in one save, with `hardware_add.py`. Records not yet converted keep working as today.
- At conversion the old Hardware and PCB boards tables are frozen in place, under their own headings, and scripts skip them.
- After a conversion, the owner's check of the new `HI-` and `BI-` rows is a Test record row naming the conversion's Changelog row, with Passed or Failed.
- At the first save after a Passed row, both frozen tables move whole to the archive, whatever their rows' states. They are not deleted: the archive is read only on demand (rule 17d) and keeps the "was HW-…" and "was PCB-…" notes valid. The rules change adds this exception to rule 17a.

## Open

None.

## AI Reviews - Recommendations (not an owner decision)

### Perplexity (not independent) - 2026-12-09 21:05 ET

Not independent: the whole topic was read earlier in this chat before this review was written. Checked (the owner attached the files, 2026-12-09): `Hardware_Tables.md` 19620 bytes, Git blob `6efc129d1778172a98b4c5e82ed1cff4dd5788a1`, the same as `main`; `refs/PROJECT_Rotary_Table.md` 556412 bytes, SHA-256 matches the References row; `refs/PROJECT_Thermocouple_Reader.md` 78679 bytes, SHA-256 matches the References row. Not checked and not used: `refs/DRIVER_SN74AHCT125N__MAX3490EPA.fzz` (not attached; size 75265 matches `main`, SHA-256 not computed), so the C6/C8 and J14/J17 examples are unverified here.

Confirmed [V] `PROJECT_Thermocouple_Reader.md`, `PROJECT_Rotary_Table.md`:
- Thermocouple_Reader HW-012 is "Capacitors C7, C8 and C9, 0.1 µF" in one row.
- Rotary_Table PCB-006 Parts text is "Q2, Q3 NPN (TO-92, EBC); D1 1N4001; R2 100K; R5 10K; J1 7-pin terminal".
- Thermocouple_Reader has HW-001 to HW-016 in 4 group tables and PCB-001 and PCB-002, on AIUPR-1.49 and TPL-1.2, so it is the smaller record to convert first.

Findings, worst first:
1. Conversion collapses the 4 Thermocouple_Reader group tables into one HARDWARE ITEM table, but the owner Rejected UPD-019 (Hardware as one table, D-015, 2026-12-07 04:23, reason not given) [V] `PROJECT_Thermocouple_Reader.md`. The topic does not mention D-015. Ask the owner whether the rejection still stands for the converted table.
2. Open says "None", but the form exchange between `hardware_add.py` and the chat is marked "Suggested; for AIUPR_Scripts to settle". Put it in Open or in the step 5 request.
3. The header says "Rules at last save: AIUPR-1.64"; the newest History line says AIUPR-1.62. One of them is wrong.
4. Rule 4l overwrites an HI- cell, Status included, with no amendment and no note, while every other table keeps its full history. One Status per item is shared by every board, so a part cannot be Planned on one board and In use on another.
5. One vendor per item drops the old Hardware shops table; a part bought from two shops needs a second item.
6. A board's Part URL holds a Windows folder path, which is not a maker's page; the wiki import must treat `PCB board` rows as a special case.

Recommendation: settle findings 1 and 2, then post the step 5 `AIUPR - REQUEST SCRIPTS:`. Confidence: Medium. Best case against: this is a small personal project and the overwrite was accepted on purpose. What would change it: a reason for the D-015 rejection.

### ChatGPT (GPT-6) - 2026-12-09 21:21 ET (not independent)

**Review scope and checks**

Reviewed the topic and its three reference files at `main`, commit `78d2747d1a7706857ccf36e3f6cd44fdbfd80826`. This review is marked not independent because the complete topic, including Perplexity's review, had already been retrieved in this chat before the review was written.

- `Hardware_Tables.md`: Git blob `ec8a5f64b4a4d759d90d12790528846cd7a73bf3`, read as text.
- `refs/PROJECT_Rotary_Table.md`: 556412 bytes; Git blob `49fd654746b7bddce4ae5a723025e7a67b2bfbfc`, read as text.
- `refs/PROJECT_Thermocouple_Reader.md`: 78679 bytes; Git blob `3d0fd1ab2775ea53dd11d912b47c3b8bea81faee`, read as text.
- `refs/DRIVER_SN74AHCT125N__MAX3490EPA.fzz`: 75265 bytes; Git blob `cef101ef123b8a1c85bb2794c34d0e87b0759ddd`, read as text. The binary Fritzing archive was not unpacked or inspected internally, so its component examples were not independently validated in this review.

The reference files' Git blob IDs and sizes were checked against the recursive Git tree for the loaded commit. The connector returned text rather than exact file bytes, so the checks above use Git blob SHA, not a newly computed SHA-256.

**Findings, worst first**

1. **Prior owner rejection needs to be reconciled — High.**  
   `PROJECT_Thermocouple_Reader.md` records D-015: the owner rejected UPD-019, described as “Hardware as one table, as in the template.” This proposal also consolidates the four old Hardware group tables into one `HARDWARE ITEM` table, although it adds a separate `PCB BOARDS` relationship table and changes the row model. It may be a sufficiently different design, but the topic does not record that distinction or an owner decision superseding D-015. Recommendation: explicitly establish whether D-015 applies to this revised design before implementation.

2. **Automatic component linking could merge different items — High.**  
   The proposal automatically links an item when its Part MFR Number matches, and uses a previously seen Fritzing label for automatic linking within a project. A label is a user-entered property, not necessarily a globally unique component identity. If a later board reuses a label for a different component, the script could silently link it to the wrong HI row. Generic parts also need a clearly defined identity key: “every value matches” could include fields such as vendor or Status that describe the purchase or current use rather than the component itself. Recommendation: define the identity key and require a conflict check using the Fritzing part ID and relevant component properties before accepting a label-based match.

3. **Status may be at the wrong level — Medium-high.**  
   Status lives in the shared `HARDWARE ITEM` row, while one item can be associated with multiple boards. The same part could be planned for one board and already in use on another. A single Status cannot represent both conditions. This is not a problem if Status deliberately means the overall project-level status of that item, but that meaning is not explicit. Recommendation: define Status as global inventory/project status, or move board-specific installation status to `PCB BOARDS`.

4. **The .fzz import does not define the manual-component path — Medium.**  
   The topic requires every component tied to a board, including hand-wired components, to have a `PCB BOARDS` row. A parser can only extract components represented in the `.fzz`; it cannot discover a physical component that was never entered in that file. Recommendation: specify how the owner adds missing components, including their Board ID, Part ID, Label, Qty and Refs, and how the script reports components that cannot be identified automatically.

5. **The board file path is overloaded into Part URL — Medium.**  
   Part URL is defined as the maker's page, but a board's Part URL contains a local Windows file path. The default-path example is a full file path, while the description also calls it a folder path. The Page Creator/wiki import therefore needs an explicit special case, and the folder-versus-file distinction needs to be settled. Recommendation: use a dedicated board-file-path field, or define the precise special meaning and downstream handling of Part URL for `PCB board` items.

6. **The script/chat form exchange is still unsettled — Medium.**  
   The topic calls the draft-file/form/answer-file exchange “Suggested; for AIUPR_Scripts to settle,” while Open says “None.” This is an implementation dependency, not a settled detail. Recommendation: include it explicitly in the step 5 script request and require the request to specify the draft format, returned-answer format, validation errors and handling of incomplete submissions.

**Recommendation**

Before step 5 implementation, settle D-015's applicability and define the component identity/linking rules and Status scope. Include the manual-component workflow, board path handling and form exchange in the script request's acceptance criteria.

**Confidence:** Medium-high.

**Best case against these findings:** This is a small personal project. The owner may intend Status to be global, may control Fritzing labels consistently, and may expect manual additions to use the same script. The board path may also be intentionally local input for the Page Creator. If those are the intended semantics, documenting them may be enough; a larger redesign may not be worthwhile.

**What would change this review:** An explicit owner decision on D-015, together with definitions for Status scope and the matching key, would remove the largest design uncertainties.

### Grok - 2026-12-09 21:24 ET

**Summary**  
The design is coherent and solves the real problems shown in the two project records: multi-value cells, multi-part rows, parts living only in board text, and hand-written IDs/Dates. One-value-per-cell + script-owned IDs/Dates is the right direction. HI- (product identity) / BI- (board placement) separation is clean. Order of work is clear; steps 1–4 are done. Next step (script request) is correct.

**Findings (worst first)**

1. **Status is global per HI- item.** A part used on two boards cannot be “Planned” on one and “In use” on the other. If that is intentional, state it explicitly in the rules change / script request. If board-specific status is needed later, it belongs on BI- rows.

2. **Form exchange still marked “Suggested”.** Open says “None.” The draft-file → form → answer-file path, validation errors, and incomplete-submission behaviour must be acceptance criteria in the step-5 script request.

3. **Hand-wired / missing components.** Every board-tied part (including ones never entered in the `.fzz`) must get a BI- row. The `.fzz` reader cannot invent them. The script request must define the manual-add path (same script, same validation).

4. **Board Part URL holds a local Windows path.** Part URL is defined as the maker’s page; for `PCB board` rows it becomes a filesystem path. Document the special case so the wiki/import code and any future reader treat it correctly. Prefer a dedicated field only if the Page Creator cannot special-case on Part Type = `PCB board`.

5. **Generic-part linking key is underspecified.** “Every value matches” for parts with no MFR number needs an explicit ordered key (e.g. Part Type + Part Title + Part Description + Part Brand Name, or whatever the owner decides) so two 10 µF capacitors of different voltage stay separate.

6. **One vendor per item.** Accepted for a personal project; just note that a second shop requires a second HI- row.

**Recommendation**  
Proceed to the step-5 `AIUPR - REQUEST SCRIPTS:` as written in Next step. Put findings 1–5 into that request’s acceptance criteria (or obtain an explicit owner decision on each first). No change to State. No change to existing text.

Confidence: High on the core design; Medium on the five points above until the owner confirms them.


### Claude (Opus 5.5) - 2026-12-09 21:35 ET (not independent)

Not independent: the whole topic, other AIs' reviews included, was shown by `AIUPR - BRAINSTORM LOAD:` earlier in this chat; the owner chose to review anyway (2026-12-09 21:35). Read at commit `4031a0548f470b14f772e742f4e70f473110aaec`: `Hardware_Tables.md` 30610 bytes, SHA-256 `199fcc8b8fa76ad7281028e33a8336a41c80c48d93b51dcb0245d0daded6248a`; all three reference files match their References size, SHA-256 and Git SHA. `refs/DRIVER_SN74AHCT125N__MAX3490EPA.fzz` was unpacked and its `.fz` instances listed by a script. `refs/PROJECT_Thermocouple_Reader.md` was searched for D-015 and UPD-019. `refs/PROJECT_Rotary_Table.md` (556412 bytes) was checked by hash only and not read word for word. Rules in use: AIUPR-1.69.

Confirmed [V] `refs/DRIVER_SN74AHCT125N__MAX3490EPA.fzz`: C6 is 10µF 16V and C8 is 10µF 35V; J14 is a Camdenboss CTB0158-4 labelled `TO GIGA TALK HEADER` and J17 the same part labelled `NANO & DRIVER HEADER`; Q1 and Q2 are the same Fritzing part (`My_12v_Converter_…`) labelled `5-12v To 3.3v Buck Converter` and `12v To 5v Buck Converter`. The examples in Decided hold.

Findings, worst first:
1. **The `.fzz` holds instances that are not board parts.** Besides the parts listed in References, the file has `Breadboard1` (a breadboard object) and five schematic subparts of the SN74AHCT125N socket (`Part1`, `U1_1` to `U1_4`), each with "part number" `4071` [V] the file's instances. A reader that takes every instance with a "part number" would add five rows labelled `4071` and a breadboard. The step 5 request should say which instances count (for example: skip breadboards, wires, vias and `_subpart` instances) and test it on this file.
2. **Fritzing's "part number" property holds both labels and maker part numbers.** On this board it holds labels (`TO GIGA TALK HEADER`) but also `MAX3490EPA` (U4) and `SN74AHCT125N SOCKET` (U3) [V] the file. Rule 4h reads it only as Label, so U4's Label would be `MAX3490EPA` and its Part MFR Number would have to come from somewhere else. Step 5 should say how the reader tells a label from a part number, or have the form ask.
3. **Generic parts with the same value merge into one row.** R9 and RT2 are both `ResistorModuleID`, 10k, with no label [V] the file, so the "every value matches" link makes them one HI- item and one BI- row (Qty 2, Refs `R9, RT2`). The `RT` designator suggests RT2 may be a thermistor [A]; if so, they are different items. The form should show merged rows so the owner can split them.
4. **Mounting holes.** MH1 to MH4 are `MountingHole_0125in_Isolated_v2` instances [V] the file. Decided doesn't say whether a mounting hole is a part with HI- and BI- rows or is skipped. One line in the step 5 request settles it.
5. **The topic's table names are out of date.** The rules call them Hardware items and PCB board parts (AIUPR-1.69 Record format rules 4g and 4h); this topic still says HARDWARE ITEM and PCB BOARDS [V] `UNIVERSAL_AI_PROJECT_RULES_UAPR.md` at `4031a05`. The step 5 request should use the rules' names.
6. **D-015.** Confirmed [V] `refs/PROJECT_Thermocouple_Reader.md`: D-015 (2026-12-07 04:24) rejected UPD-019, "Hardware as one table, as in the template", reason not given. It was decided before AIUPR-1.53 added Hardware items, so it may only have rejected merging the old group tables [A]. Only the owner can say; Thermocouple_Reader's conversion at step 6 depends on it.

Recommendation: put findings 1 to 4 into the step 5 `AIUPR - REQUEST SCRIPTS:` as acceptance tests on `refs/DRIVER_SN74AHCT125N__MAX3490EPA.fzz`, and ask the owner about D-015 before step 6. Confidence: High on 1, 2 and 5 (seen in the files); Medium on 3 and 4. Best case against: the owner fills in every row on the form anyway, so a wrong draft is caught there. What would change it: a reader design that already skips subparts and asks about every label.

## Next step

Make the step 5 script request from this topic: `AIUPR - REQUEST SCRIPTS:` for `hardware_add.py` (with its `.fzz` reader, the form exchange and rule 4l) and the `record_core.py`, `record_check.py` and `hardware_build.py` updates for the new tables.

## References

| File | Size | SHA-256 | Git SHA | Why |
|---|---|---|---|---|
| `refs/DRIVER_SN74AHCT125N__MAX3490EPA.fzz` | 75265 | `fb12dd582df0c0bed391e7c05051fddb612c51ce26c5bfae13e702994220b41b` | `cef101ef123b8a1c85bb2794c34d0e87b0759ddd` | A real owner's board, for the open question on where a board's `.fzz` file name goes, and as an example of the parts and Refs a PCB BOARDS table would hold (U3 SN74AHCT125N socket, U4 MAX3490EPA, Q1 and Q2 buck converters, R8 120, R9 and RT2 10k, C4 and C7 100nF, C6 and C8 10µF, J14, J15, J17, J18, MH1 to MH4; 83.4 x 56.8 mm, 2 layers) [V] the file's contents. Uploaded by the owner as `DRIVER_SN74AHCT125N__MAX3490EPA.fzz`; its inner file name has ` & ` where the upload has `__`. It looks like Rotary_Table PCB-002, which that record names `PCB_Boards/Nano_Driver_and_Talk.fzz` (a different file of 75150 bytes, but the same board size, 83.4 x 56.8 mm, and the same Q1, Q2 and J18) [A]: not compared. |
| `refs/PROJECT_Rotary_Table.md` | 556412 | `2358263515c7983c1955a2f4bb7ff6f1c123d34882f956e982ae0af244f754e0` | `49fd654746b7bddce4ae5a723025e7a67b2bfbfc` | A real project record with old-form Hardware and PCB boards tables (AIUPR-1.49, save 48), for converting to Hardware items (HI-) and PCB board parts (BI-) at Order of work step 6, and as test data for `hardware_add.py` at step 5. Uploaded by the owner 2026-12-09; byte-identical to the record in the reference `Checkpoint_Rotary_Table.zip` of 2026-12-07. |
| `refs/PROJECT_Thermocouple_Reader.md` | 78679 | `ed23933203061d8dadb16be5469b4451c389dfdc1a5c5bca7527f25e2e9c2760` | `3d0fd1ab2775ea53dd11d912b47c3b8bea81faee` | A real project record with old-form Hardware (HW-001 to HW-016 in 4 group tables) and PCB boards (PCB-001, PCB-002) (AIUPR-1.49, save 9), for the same uses; the smaller of the two, so the first to convert. Uploaded by the owner 2026-12-09; byte-identical to the record in the reference `Checkpoint_Thermocouple_Reader.zip` of 2026-12-07. |

## History

- 2026-12-07 20:20 by Claude (Opus 5.5): Started from the talk in the MediaWiki_Hardware_Page_Creator chat, 2026-12-07 15:27 to 16:34.
- 2026-12-07 20:47 by Claude (Opus 5.5): Added how the hardware file changes with the new tables, and that checkpoints no longer make it; one Open item on the hardware file's PCB boards table.
- 2026-12-07 21:22 by Claude (Opus 5.5): Moved into its folder `BRAINSTORM/Hardware_Tables/` (AIUPR-1.52 section 2 rule 23l); added the References section (none yet); nothing else changed.
- 2026-12-07 21:24 by Claude (Opus 5.5): Added reference file `refs/DRIVER_SN74AHCT125N__MAX3490EPA.fzz` (uploaded by the owner); added what it shows to the Open item on where a board's `.fzz` file name goes.
- 2026-12-07 22:33 by Claude (Opus 5.5): Settled where a board's `.fzz` file name goes (Part MFR Number, with the folder in Part URL and a default path); added Part Type; PCB BOARDS now one row per board, part and label, with a Label column; added the `.fzz` form with automatic linking and the lookup table; the hardware file's `## PCB boards` goes away; Open updated.
- 2026-12-07 22:58 by Claude (Opus 5.5): The lookup file lives in `SCRIPTS/` as the owner's file, pushed by the Page Creator, outside the manifest check, read only by AIs; the hardware file is made only on the owner's PC; Order of work replaced by seven steps; Next step and one Open item updated.
- 2026-12-07 23:29 by Claude (Opus 5.5): Settled every Open item: IDs `HI-` and `BI-` from 001 with old IDs in Notes; a board's own row has Part Type `PCB board`, with two checks; lookup file `SCRIPTS/Fritzing_Part_ID_LookupTable.md`; new `hardware_add.py`; how a record switches (old tables frozen, then moved whole to the archive after the conversion is confirmed, an exception to rule 17a); labels linked per project; removed the "Not now" line; State Ready. Reference files: none added, replaced or removed.
- 2026-12-07 23:37 by Claude (Opus 5.5): The owner's check of a conversion is a Test record row naming the conversion's Changelog row, Passed or Failed; the frozen old tables move to the archive at the first save after a Passed row; Became `Owner RULES-001`; State Sent; Next step updated. Reference files: none added, replaced or removed.
- 2026-12-08 16:50 by Claude (Opus 5.5): The lookup file moves from `SCRIPTS/` to `DATA/Fritzing_Part_ID_LookupTable.md` (rules section 2 rule 24); Order of work gets a Done column, steps 1 to 4 Done (the owner, 2026-12-08). Reference files: none added, replaced or removed.
- 2026-12-08 17:09 by Claude (Opus 5.5): Order of work columns reordered to #, Done, Step, Where (the owner, 2026-12-08); no values changed. Reference files: none added, replaced or removed.
- 2026-12-08 16:26 by Claude (Opus 5.5): State Open again for step 5; Became now names both requests, both Done (AIUPR-1.53 and AIUPR-1.55); added rule 4l (overwrite HI- cells) and how script writes are told from hand edits; added the form details from 2026-12-08; step 3's Where corrected to the Page Creator (D-046); Next step is the step 5 script request. Corrections: the lines dated 2026-12-08 16:50 and 17:09 carry UTC times (11:50 and 12:09 local; the commit was 12:10 local); the 2026-12-07 23:29 line's `SCRIPTS/` lookup path was replaced by `DATA/` at the 16:50 line. Reference files: none added, replaced or removed.
- 2026-12-08 20:00 by Claude (Opus 5.5): Brought in line with AIUPR-1.57: Created By added, from the first History line (rule 23o). The History lines dated 2026-12-08 16:50 and 17:09 were written in UTC; in ET they are 2026-12-08 11:50 and 12:09 (they stay as written). Reference files: none added, replaced or removed.
- 2026-12-09 20:38 by Claude (Opus 5.5): Added two reference files the owner uploaded, as test and conversion data for steps 5 and 6: `refs/PROJECT_Rotary_Table.md` and `refs/PROJECT_Thermocouple_Reader.md`; Rules at last save added (AIUPR-1.62 rule). Reference files: 2 added.
- 2026-12-09 21:05 by Perplexity: Reviewed by Perplexity (not independent); the .fzz reference was not checked.
- 2026-12-09 21:21 by ChatGPT (GPT-6): Reviewed by ChatGPT (GPT-6) (not independent); references checked by Git blob SHA.
- 2026-12-09 21:24 by Grok: Reviewed by Grok.
- 2026-12-09 21:35 by Claude (Opus 5.5): Reviewed by Claude (Opus 5.5)
