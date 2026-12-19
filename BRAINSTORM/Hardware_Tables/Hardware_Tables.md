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
| Last saved | 2026-12-19 01:57 |
| Rules at last save | AIUPR-1.88, SHA-256 18e239f55ba688d59e8d4a4e112358095e806b263387fce7e7470d03e9b32c9b |
| Affects | AIUPR rules (section 5 Record format rules 4, 4b, 4c, 4g, 4h, 4j, 4l, 7, 14 and 15, the Hardware, PCB boards, Hardware items and PCB board parts tables; section 2 rules 12 and 24; the command table), the record template, the shared scripts (`record_core.py`, `record_check.py`, `hardware_build.py`, a new `hardware_add.py`), the archive rule (section 5 Record format rule 17a), the owner's `DATA/Fritzing_Part_Overrides.md` |
| Became | Owner RULES-001 (Done, AIUPR-1.53); MediaWiki_Hardware_Page_Creator RULES-006 (Done, AIUPR-1.55); Owner RULES-014 (Done, AIUPR-1.73); Owner REQ-005 (Done, SCR-1.30); Owner REQ-006 (Open) |

## Idea

Replace the Hardware table and the PCB boards parts lists with two tables that hold one value per cell: Hardware items, one row per product (boards included), and PCB board parts, which ties each component to its board with a quantity and board designators. Rows in both tables are written only by a shared script, never by hand, so every row is in the right form and its ID and Date are always right. Started in the MediaWiki_Hardware_Page_Creator chat, where the wiki import needs clean hardware data.

Why:
- Today's Hardware row packs several values into one cell (maker and part number in `Maker / part number`; every shop, notes and fact tags in `Source`), so it needs code spans and a `Shop: ` prefix, and `hardware_build.py` must split the cells again [V] AIUPR-1.50 Record format rule 4b.
- Several parts are packed into one row (for example Thermocouple_Reader HW-012: "Capacitors C7, C8 and C9, 0.1 µF") [V] `PROJECT_Thermocouple_Reader.md`, read 2026-12-07.
- Board components can sit only in a board block's Parts text, with no Hardware row (for example Rotary_Table PCB-006: "Q2, Q3 NPN (TO-92, EBC); D1 1N4001; R2 100K; R5 10K; J1 7-pin terminal") [V] `PROJECT_Rotary_Table.md`, read 2026-12-07.
- The AI writes each row and its time by hand; scripts check only afterwards. Tested on SCR-1.15: a new row in the wrong form is stopped, but a later change with an earlier time, or a cell changed with no amendment, is not [V] tests on copies of `PROJECT_Thermocouple_Reader.md`, 2026-12-07 14:37.

## Decided

Hardware items (`HI-`), one row per product; a board is an item too:

| ID | Date | Part Title | Part Type | Part MFR Number | Part Description | Part Brand Name | Part URL | Part Vendor Name | Part Vendor Number | Part Vendor URL | Status | Fritzing ID | Notes | By |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

- One value per cell; no code spans, no `Shop: ` prefix.
- Part Title is the product's name and can be the wiki page title. A grouped item (Overrides file, below) takes its Item name, for example `Terminal header` [A]. A board's own row takes a clean version of the uploaded file's name: the upload's random prefix and `.fzz` removed, underscores written as spaces (for example `d5acc4ee-Roatary_Table_-_HandWheel.fzz` gives `Roatary Table - HandWheel`; the owner, 2026-12-10).
- Part Type is the kind of part, taken from the Overrides file when it has a Part Type for the Fritzing ID, otherwise from the lookup table (below). `ask`, or no Part Type in either file, means the form asks once [A], with `none` always one of the buttons. A part with no Fritzing ID that is on no board gets `none` automatically, with no question; the owner can still set one. An answer such as "n/a" is written as `none` (the owner, 2026-12-10). Part Types are compared ignoring case and spaces; the first spelling used in a record is the one every later row in that record uses (the owner, 2026-12-09). Wiki categories are a reference only; they don't shape these tables (the owner, 2026-12-09).
- Part MFR Number is the maker's part number. It comes from Fritzing's "part number" text when that text is a maker number: no spaces, and it appears in the part's Fritzing ID or title (for example `MAX3490EPA`) [A]; the form shows the guess. Otherwise it is `none`, grouped and socket items included. A standard shape or size code shared by many makers (for example the insert code `CNMG120408`) is not a maker number: it goes in Part Title. When the shop is the maker (Adafruit's own NeoTrellis M4), Part MFR Number and Part Vendor Number both hold its product number; when the shop only resells (Adafruit's capacitors, Amazon), the maker columns hold the real maker's values or `none` (the owner, 2026-12-10).
- Part URL is the maker's page (an `http` URL). For a board's own row it is the full folder path and file name of the `.fzz` (the owner, 2026-12-09); default `N:\_ELECTRONICS\PCB\<file name without .fzz>\<file name>.fzz`.
- Part Description is written as entered by the owner or as the source gives it; the script never reformats it (the owner, 2026-12-10).
- Part Vendor URL is the shop's page, shortened to the plain product link (for example `https://www.amazon.com/dp/B09PY5C2QC`, without search and tracking text). The shop's own item number (for example Amazon's `B09PY5C2QC`) goes in Part Vendor Number (the owner, 2026-12-10).
- Prices and stock are never written: they change (the owner, 2026-12-10).
- Fritzing ID is the Fritzing part ID word for word (for example `ResistorModuleID`). It is `none` for a board's own row, a grouped item and a hand-wired part (the owner, 2026-12-09 and 2026-12-10). Column place [A].
- One vendor per item. No vendor table: this is a personal project and will stay small. A different colour or version with its own part number or item number is a separate item (for example the two Amazon push buttons on Rotary_Table, one blank and one silver; the owner, 2026-12-07 16:25).
- Status replaces State. Its words: Planned, Have but Waiting, In use, Removed. There is no State column. One Status per item, shared by every board that uses it (the owner, 2026-12-09). ~~It has no default and is picked.~~ **(Edited By: Claude 2026-12-10 14:51)** A component on a board is always In use, set by the script with no question (the owner, 2026-12-10). Every other item, a board's own row included, has no default and is picked in its form.
- Notes holds fact tags and sources only. No pin count, Fritzing ID or silkscreen text goes in Notes (the owner, 2026-12-09).
- A board's details that people read go in Part Description: size and layers, read from the board outline on the PCB tab, and what was checked and not checked.
- The owner keeps a board's file name and overwrites the file for a new revision; if the owner renames a file, the owner says to update the row.
- A board's own row has Part Type `PCB board`, a fixed word that `hardware_add.py` sets when it reads a `.fzz` (not from the lookup table). Part MFR Number is the file name with `.fzz`. Part Brand Name and the vendor columns are `none`. Checks: every PCB board parts Board ID points to a Hardware items row with Part Type `PCB board`, and a `PCB board` row's Part MFR Number ends in `.fzz`. Bought modules (Arduino, buck converter modules) are parts, not `PCB board`.

IDs:
- Hardware items rows are `HI-`, PCB board parts rows are `BI-`, each starting at 001.
- A converted row notes its old ID in Notes (for example "was HW-008", "was PCB-001"). `HW-` and `PCB-` keep their old meaning and are not reused.
- An ID of a deleted row (Updating a board, below) is never reused.

PCB board parts (`BI-`), one row per board, part and label:

| ID | Date | Board ID | Part ID | Label | Qty | Refs | Notes | By |
|---|---|---|---|---|---|---|---|---|

- Board ID and Part ID are Hardware items IDs.
- Rows with the same Board ID, Part ID and Label are one row: identical parts on a board share it (for example five identical resistors: Qty 5, Refs `R1, R2, R3, R4, R5`).
- Label is Fritzing's "part number" text word for word (for example `TO GIGA TALK HEADER`), or `none`. The same part with two labels on one board is two rows (for example the Camdenboss CTB0158-4 terminal block at J14, `TO GIGA TALK HEADER`, and at J17, `NANO & DRIVER HEADER`) [V] `refs/DRIVER_SN74AHCT125N__MAX3490EPA.fzz`.
- When the "part number" text is used as the Part MFR Number (no spaces, and it appears in the part's Fritzing ID or title), the Label is `none`: a Label holds only the owner's own wording. For example U4: Part MFR Number `MAX3490EPA`, Label `none` (the owner, 2026-12-19 00:04).
- Qty is how many of that part, with that label, the board holds; Refs are their board designators from the `.fzz`.
- Notes: `none`; notes on what each part does are not needed.
- Each board has its own rows, because each has its own Refs and Qty; the part's details are written once, in its Hardware items row, never in the board rows.
- Every component tied to a board, hand-wired ones included, gets a PCB board parts row. A hand-wired part has Refs `none`, and that alone marks it as hand-wired (the owner, 2026-12-10). A part tied to no board (for example a thermocouple probe or a battery) has only its Hardware items row.

What the reader takes from a `.fzz`:
- Only the PCB tab: parts on the copper layers (the owner, 2026-12-09).
- Skipped, never logged: mounting holes, jumpers, silkscreen text (~~never read or used~~ **(Edited By: Claude 2026-12-10 14:51)** never read, period: no text of a silkscreen item is read, shown or used; it is skipped by its Fritzing ID alone; the owner, 2026-12-10), the breadboard, schematic sub-parts, vias, wires, pads, copper fill, logo images and other holes (the owner, 2026-12-09 and 2026-12-10). A jumper is a part with "jumper" in its Fritzing ID, title or family (case and spaces ignored); Fritzing's own drawn PCB jumper is not in the lookup table and its Fritzing ID is not known yet [M]: the first board that has one shows it.
- The board outline gives the board's size and layers.
- One board per `.fzz`; a file with more than one board outline stops and asks [A].
- Checked on `refs/DRIVER_SN74AHCT125N__MAX3490EPA.fzz` [V] the file's instances: the breadboard is on layer `breadboardbreadboard` and the five SN74AHCT125N socket sub-parts on `schematic`, so the PCB tab rule skips them.

Linking a part to an item already in the record, in this order (the owner, 2026-12-09 and 2026-12-10). Everything is compared ignoring case and spaces; values are written as given.
1. Overrides Item: parts whose Fritzing IDs have the same Item in the Overrides file are one item, whatever their pin count, label, values or maker number. All terminal headers are one item, `Terminal header`.
2. Same Part MFR Number: one item. The maker number wins over the label.
2a. No maker number and no Fritzing ID: the same Part Vendor Name and Part Vendor Number is one item (for example Amazon `B09PY5C2QC`), so the same product bought again is not a second item (the owner, 2026-12-10).
3. Otherwise, the same Fritzing ID, the same values and the same label: one item. An item whose values can't be compared (a bought part with a Fritzing ID but no board values, such as HI-017 in the examples) is offered once on the form: "Same as HI-0xx?"; once answered, it is linked. A different Fritzing ID, a different value or a different label is a new item, automatically, with no question. Values left out of the comparison: pin spacing, Fritzing's alternative-value lists (`capacitance5mm` and the like) and `voltageHigh`.
Labels are linked per project. The owner's answers go only into the record's rows.

Expected rows for `refs/DRIVER_SN74AHCT125N__MAX3490EPA.fzz` [V] the file's instances and the Overrides file at DATA commit `52e03fbd1f0f3ea97658631a2c0cd63dc05e5230`:
- J14, J15, J17 and J18: one `Terminal header` item, four PCB board parts rows (four labels).
- C4 and C7 (100nF, 50V): one item, Qty 2.
- R9 and RT2 (10k): one item, Qty 2; their pin spacing differs (400 and 200 mil), which is ignored. They are the same resistor, mounted differently (the owner, 2026-12-09).
- C6 (10µF 16V) and C8 (10µF 35V): two items.
- Q1 and Q2: the same Fritzing part with two labels (`5-12v To 3.3v Buck Converter`, `12v To 5v Buck Converter`): two items.
- U3: the SN74AHCT125N socket with its chip is one item (the owner, 2026-12-09); Part Type `ask`.
- MH1 to MH4: skipped.
- U4 (`MAX3490EPA`): one item, Part MFR Number `MAX3490EPA`, Label `none` (the owner, 2026-12-19 00:04); Part Type `microcontroller` from the lookup table.
- R8 (`120`): one item, written `120Ω`.
- In all: 11 Hardware items rows (the board, 83.43 x 56.83 mm, 2 layers, included) and 13 PCB board parts rows, with one card (U3, Part Type `ask`); also skipped: Breadboard1, the five socket sub-parts (`Part1`, `U1_1` to `U1_4`) and every silkscreen text [V] the file's instances and the DATA files at commit `52e03fbd1f0f3ea97658631a2c0cd63dc05e5230`, read by script 2026-12-19 00:00 to 00:09.

Adding a part that is not on a board (from a shop link or the owner's text; the owner, 2026-12-10):
- Command `AIUPR - ADD HARDWARE: <anything>`: the text after the colon can be a link only, a title and description with no link, or a title only (the owner, 2026-12-10 11:47). Standing approval, an exception to section 2 rule 12, for this one product only: the AI reads the owner's link without asking; when there is no link, or the page can't be read, it may use up to 3 other sources (search or page read), the maker's own site first. Read only, no downloads; facts are used only on an exact match, otherwise the owner's words stand; every source used is named in Notes; when nothing matches exactly, the editable form is filled from the owner's text. Any source beyond those 3 still needs a Yes first.
- The AI reads the shop page and ~~fills in the row~~ hands each fact it found, with its source, to the script **(Edited By: Claude 2026-12-10 20:00)**. Then, for every part the owner enters (from a shop link or the owner's text), ~~the AI always shows the editable form with every field filled in, Notes included, before anything is written, whether the page was read or not (the owner, 2026-12-10). In the form the AI asks Status always;~~ the script always builds the editable form with every field filled in, Notes included, and the AI shows it unchanged, before anything is written, whether the page was read or not (the owner, 2026-12-10; scripts only, 2026-12-10 19:49). The form always asks Status; **(Edited By: Claude 2026-12-10 20:00)** for a board component bought ahead of its board, "Which Fritzing part?" (choices from the lookup table, and `none`), which gives its Fritzing ID and Part Type so it links when it later shows up on a board.
- When the shop page can't be read, the script fills in what it can from the owner's text and the link, and the editable form shows that; Notes then says `From the owner's form, <date>; shop page not readable`.
- ~~Parts read from a `.fzz` (Adding a board, below) don't get the full form: the form asks only what still needs an answer (the owner, 2026-12-10).~~ **(Edited By: Claude 2026-12-10 14:51)**
- Parts read from a `.fzz` follow Adding a board, below: the board's own row always gets the full form; a component gets a card in the same form only when something is missing or needs the owner's confirmation (the owner, 2026-12-10 12:48).
- The form is the same every time, until the owner asks to change it (the owner, 2026-12-10 11:54): one field per column the owner can change; ID, Date and By shown as set by the script, not editable; Status a pick list of its four words; each changed field marked; no field left blank (`none` instead); a Send edits button that posts every field as `<column> = <value>` lines, naming the changed ones; Copy and Reset buttons. ~~An AI that can't show a web form gives the same fields in one copy box, one `<column> = <value>` line each, for the owner to edit and send back.~~ The script also makes the same fields as one copy box, one `<column> = <value>` line each; an AI that can't show the web form shows that copy box unchanged, for the owner to edit and send back. **(Edited By: Claude 2026-12-10 20:00)** Tried on HI-020 (below); for a board, each line starts with the row's ID (`<ID> <column> = <value>`), tried on HI-022 (below).
- A shop listing's "Unbranded" or "Does Not Apply" (brand, MPN and the like) is written as `none` (the owner, 2026-12-12 12:10).
- The maker's own site is used only when it matches the product exactly. With any guess or question (for example a size the maker doesn't sell), only the shop link is used, and the maker columns stay as the owner's text gives them, or `none`.

Worked examples from the simulations of 2026-12-10 (examples only; no record holds them; Date and By as the script would write them):

| ID | Date | Part Title | Part Type | Part MFR Number | Part Description | Part Brand Name | Part URL | Part Vendor Name | Part Vendor Number | Part Vendor URL | Status | Fritzing ID | Notes | By |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HI-016 | 2026-12-10 07:31 | Adafruit NeoTrellis M4 with Enclosure and Buttons Kit Pack | none | 4020 | ATSAMD51 Cortex M4 120 MHz; 4x8 elastomer button pads with NeoPixels; includes enclosure kit, 2 x 4x4 silicone keypads, 4 rubber feet | Adafruit | https://www.adafruit.com/product/4020 | Adafruit | 4020 | https://www.adafruit.com/product/4020 | In use | none | [V] adafruit.com/product/4020, read 2026-12-10 07:29 | Claude (Opus 5.5) |
| HI-017 | 2026-12-10 07:40 | Electrolytic capacitor 10µF 50V | Capacitor | none | 10µF, 50V; body 12 x 5 mm; pack of 10 | none | none | Adafruit | 2195 | https://www.adafruit.com/product/2195 | Have but Waiting | MediumElectrolyticCapacitorModuleID | [V] adafruit.com/product/2195, stored copy of 2026-10-17 | Claude (Opus 5.5) |
| HI-018 | 2026-12-10 07:46 | CNMG120408 CNMG432 Carbide Turning Inserts | none | none | Rough Semi Finishing for steel | none | none | Amazon | B09PY5C2QC | https://www.amazon.com/dp/B09PY5C2QC | In use | none | From the owner's form, 2026-12-10; shop page not readable | Claude (Opus 5.5) |
| HI-019 | 2026-12-10 07:48 | Logitech Signature M650 for Business Wireless Mouse Small - Graphite | none | none | Wireless mouse, Graphite, Small | Logitech | none | Amazon | B09NSCZVB1 | https://www.amazon.com/dp/B09NSCZVB1 | In use | none | From the owner's form, 2026-12-10; shop page not readable | Claude (Opus 5.5) |
| HI-020 | 2026-12-10 11:38 | CCMT09T308-HMP PC9030 CCMT32.52-HMP PC9030 Carbide Inserts | none | none | Turning Insert; Carbide; pack of 10; country of origin China | none | none | eBay | 266836824592 | https://www.ebay.com/itm/266836824592 | In use | none | [V] ebay.com/itm/266836824592, read 2026-12-10 11:38; full item description not read (on a separate eBay page) | Claude (Opus 5.5) |

- HI-016: the shop is the maker, so both number columns hold 4020; not a board part, so Part Type and Fritzing ID are `none`.
- HI-017: a reseller, so the maker columns are `none`; "Which Fritzing part?" answered Medium electrolytic, giving Part Type `Capacitor`.
- HI-018: `CNMG120408` is a shape code, so it stays in the title; the page could not be read, so the owner checked the form.
- HI-019: Logitech sells the M650 for Business only in Medium and Large [V] logitech.com spec pages, read 2026-12-10; "Small" was a guess away from an exact match, so the maker columns stay `none` and only the shop link is used.
- HI-020: the page was read after the owner's Yes [V] ebay.com/itm/266836824592, read 2026-12-10 11:38: Brand "Unbranded", MPN "Does Not Apply", so the maker columns are `none`; `CCMT09T308` and `CCMT32.52` are shape codes, so they stay in the title; "10pcs" from the listing title went into Part Description. The owner then asked for the editable form, which became the rule above.
- HI-022 (a board, 2026-12-10 12:21 to 12:48; `Roatary Table - HandWheel.fzz`, 70.6 x 49.4 mm, 2 layers): none of its components was in the record. Terminal header HI-023 (three labels, BI-001 to BI-003), tantalum capacitor 0.1µF 35V HI-024 (C3, C4) and converter HI-028 had nothing open, so they were added without a card, In use. Resistors HI-025 to HI-027 (R1 to R6, drawn as 3.3, 6.8 and 1 Ω) got cards for the odd values. **(Edited By: Claude 2026-12-12 12:13)** Under the value test of 2026-12-12 they would get no card: they are written as `3.3Ω`, `6.8Ω` and `1Ω`. Skipped: Hole1 to Hole4, the breadboard, schematic labels and silkscreen. The board's own row kept its Status pick. Example only; no record holds it.

Overrides file (`DATA/Fritzing_Part_Overrides.md`, the owner, 2026-12-09):
- One table, `| Fritzing part ID | Item | Part Type | Rule |`. Item: every Fritzing part ID with the same Item is one item. Part Type: replaces the lookup table's Part Type; `ask` means the form asks once. Rule names what made the row: `terminal`, `socket` or `owner`.
- Kept by the Page Creator's existing lookup-table run (no new menu item): keyword rules `terminal` (terminal headers) and `socket` (Part Type `ask`). Rows may be deleted (the owner, 2026-12-10). Rows sorted by Fritzing part ID, ignoring case.
- The owner's file, like the lookup table (rules section 2 rule 24): AIs only read it.
- Tested in this topic at DATA commit `52e03fbd1f0f3ea97658631a2c0cd63dc05e5230` (Page Creator v3.17.0), 31 rows: format, keyword rows and the board's expected rows pass.

Writing rows:
- Rows in both tables, and every change to them, are written only by a shared script, never by hand, where the shared scripts are loaded.
- The script is a new `hardware_add.py`, which reads and writes the record through `record_core.py`; `record_edit.py` stays for general edits.
- The script sets ID (the next free number) and Date (from its own clock).
- ~~The AI gives each value as its own argument; the script checks it and writes the row, or refuses and says which value is wrong.~~ **(Edited By: Claude 2026-12-12 12:13)** The script takes every value from the `.fzz`, the record and the owner's form answers (and, in ADD HARDWARE, the facts the AI handed it with their sources); it checks each value and writes the row, or refuses and says which value is wrong.
- The script offers fixed lists: Status words; Board ID and Part ID from the items already in the record.
- ~~Facts still come from the AI (a wrong fact in the right form can't be caught by a script); the owner confirms where only the owner knows.~~ **(Edited By: Claude 2026-12-12 12:13)** Facts come from the AI only in ADD HARDWARE, from the shop page (a wrong fact in the right form can't be caught by a script); the owner checks every value in the form.
- Changing a part: `hardware_add.py` overwrites a changed HI- cell with the owner's latest entry, Status included, with no amendment and no note; ID, Date, By and Notes are never overwritten, and Notes is only added to; the save's Changelog row lists the overwritten HI- IDs, IDs only. One HI- row per part is shared by every board, so a change shows on every board [V] AIUPR-1.55 Record format rule 4l (MediaWiki_Hardware_Page_Creator RULES-006). Every other table keeps its full history, except the deletions under Updating a board.
- Telling script writes from hand edits: a changed HI- row not named in the save's Changelog list, or a new HI- or BI- row the script didn't write, is a hand edit.

Adding a board from its `.fzz`:
1. The owner uploads a `.fzz`, with or without a path.
2. `hardware_add.py` reads it and writes a draft file (JSON): the board's Hardware items row, one row per new item, and the PCB board parts rows (Label, Qty, Refs), with the links found and the fields still blank.
3. ~~The AI shows the draft and asks only what is blank, with as few questions as possible: one question for all new items (Status; Brand and Vendor `none`), then only the exceptions; Part Type where it is `ask` or missing; and "Any parts wired to this board that aren't drawn in the .fzz?", default `none`, each answered as "Same as HI-0xx" or "New".~~ **(Edited By: Claude 2026-12-10 14:51)**
3. ~~The AI checks each component against the record first (Linking, above): a component that matches an item links to it, with no card. For each new component it checks whether anything is missing or needs the owner's confirmation: Part Type `ask` or missing, "Same as HI-0xx?" (Linking 3), or a value that looks wrong (for example R1 to R6 drawn as 3.3, 6.8 and 1 Ω on HI-022). A new component with nothing open is added with no card, Status In use. Then the AI shows one web form (Adding a part, above), with every field filled in from the file as drawn: the board's own row always; one card for each component that needs an answer, with the reason on the card; and a Hand-wired parts field, `none` to start, one line each as "Same as HI-0xx" or "New: <name>". The owner corrects values in the form (the owner, 2026-12-10 12:30 and 12:48).~~ **(Edited By: Claude 2026-12-10 20:00)**
3. The script checks each component against the record first (Linking, above): a component that matches an item links to it, with no card. For each new component the script checks, by written tests only, whether anything is missing or needs the owner's confirmation: Part Type `ask` or missing, "Same as HI-0xx?" (Linking 3), or a value that fails the ~~unit test (below; for example R1 to R6 stored as `3.3`, `6.8` and `1` on HI-022)~~ value test (below) **(Edited By: Claude 2026-12-12 12:13)**. A new component with nothing open is added with no card, Status In use. Then the script builds one web form (Adding a part, above), with every field filled in from the file as drawn: the board's own row always; one card for each component that needs an answer, with the reason on the card; and a Hand-wired parts field, `none` to start, one line each as "Same as HI-0xx" or "New: <name>". The AI shows the form unchanged. The owner corrects values in the form (the owner, 2026-12-10 12:30, 12:48 and 19:49). **(Edited By: Claude 2026-12-10 20:00)**
4. ~~The AI writes the owner's answers word for word to an answers file (JSON). The script checks every value and writes all the rows at once, or writes nothing and lists each problem by row and column; the AI then asks only about those.~~ **(Edited By: Claude 2026-12-10 20:00)**
4. The form's answers go back to the script word for word; the AI only passes them on and changes nothing. The script checks every value and writes all the rows at once, or writes nothing and lists each problem by row and column, and the AI shows that list unchanged. **(Edited By: Claude 2026-12-10 20:00)**
- The owner never sees or edits the JSON files; JSON is used because every AI and script reads it the same way (the owner, 2026-12-09). They are working files, never saved in the record or the checkpoint. The exact JSON fields are for AIUPR_Scripts to settle.
- The board's Part Title and Part Description are editable; Part MFR Number and Part URL come from the file and the default path. ~~Every part row, linked ones included, has editable Brand, Vendor and Status;~~ **(Edited By: Claude 2026-12-10 14:51)** A component card has every column the owner can change editable, with Status shown as In use; a linked row starts with its HI- row's values, and a change overwrites that row (rule 4l). A Brand or Vendor left empty is `none` (rule 4g).
- Scripts do all of it, with nothing left to an AI's judgment (the owner, 2026-12-10 19:49): the script reads the `.fzz`, decides every link and which components get a card, builds every form (adding a board, updating a board, and a part not on a board), makes everything shown about the hardware tables, and writes every row to the project file. Every ID it shows (HI- and BI- IDs, Board ID, Part ID) and every Label, Qty and Refs comes from the script's draft file, so the form and the rows written can't disagree; when the answers come back, the script refuses any ID it didn't draft and writes nothing (the owner, 2026-12-10 16:10; in the HI-030 simulation, BI- numbers typed by hand on the form were wrong).
- The AI interprets nothing and decides nothing about the hardware tables: it runs the script, shows the script's forms and output exactly as made, and passes the owner's answers back word for word. It never reads a `.fzz` itself, never types an ID, value, Label, Qty or Refs, and never chooses what to ask or show. Every test the script uses is written down in these rules or the script. When the script isn't there or can't run, the AI shows nothing of its own, writes nothing, and says the step waits on the script.
- In a simulation, until the script exists, an AI may show a mock-up form, marked as a mock-up on the form; nothing is written (the owner, 2026-12-10 19:56).
- ~~Unit test, the only test for a value that needs the owner's confirmation (the owner, 2026-12-10 19:56): a component's value (resistance, capacitance, inductance, voltage, power) must end in its unit (Ω, F, H, V or W), with an optional prefix p, n, µ, m, k or M in front; a value that doesn't gets a card. On HI-022, R1 to R6 were stored as `3.3`, `6.8` and `1` with no unit, while C3 and C4 were stored as `0.1µF` [V] `Roatary Table - HandWheel.fzz`, read 2026-12-10 19:56. That Fritzing always writes the unit is [M].~~ **(Edited By: Claude 2026-12-12 12:13)**
- Value test, script only (the owner, 2026-12-12 12:10): Fritzing stores resistance without Ω, as a number with an optional `k` or `M` (R8 `120`, R9 and RT2 `10k` [V] `refs/DRIVER_SN74AHCT125N__MAX3490EPA.fzz`; R1 to R6 `3.3`, `6.8`, `1` [V] `Roatary Table - HandWheel.fzz`; 9 of 9 resistors, read 2026-12-12 12:05), so my 2026-12-10 note that Fritzing always writes the unit was wrong. The script always adds `Ω` to a resistance (`10k` gives `10kΩ`), unless it already ends in `Ω`; no question. Capacitance, inductance, voltage and power are written as stored and must end in their unit (F, H, V or W, with an optional prefix p, n, µ, m, k or M); one that doesn't gets a card, and that is the only value card. No other test, and no AI flag: a value that is well formed but wrong (for example the HandWheel's `3.3`, meant as 3.3k) is written as the file holds it and fixed by the owner in Fritzing.
- `AIUPR - ADD HARDWARE:` (section 2 rule 12a): a script can't read a shop page, so the AI reads it, as rule 12a says, and hands each fact it found to the script with its source; the script builds the form from the owner's text and those facts, and the owner checks every value in the form before anything is written (the owner, 2026-12-10 19:56).

Updating a board (a new revision of a `.fzz` already in the record; the owner, 2026-12-10):
1. The script compares the parts in the old `.fzz` (from the checkpoint) with the new one. No SHA-256 check: the owner's files may have silkscreen changes while the board and parts are the same.
2. New parts are added as in Adding a board.
3. A part no longer on the board: its PCB board parts row is deleted; if no other board in the project uses the item, its Hardware items row is deleted too. A deleted ID is never reused.
4. Rows with Refs `none` (hand-wired) are never touched by the comparison; the hand-wired ~~question~~ **(Edited By: Claude 2026-12-10 14:51)** field also takes removals.
5. An uploaded `.fzz` whose file name equals an existing `PCB board` row's Part MFR Number is an update, never a new board (the owner, 2026-12-10 16:10).
6. A part still on the board gets its PCB board parts row's Qty and Refs corrected (the owner, 2026-12-10 16:10).
7. Before anything is written, the script builds the same web form as Adding a board (the board's own row, a card only for a component that needs an answer, the Hand-wired parts field) and, with it, a list of every row to be added, deleted or changed, with old and new values; the AI shows both unchanged (the owner, 2026-12-10 19:44 and 19:49).
- Added by the rules audit on AIUPR-1.73, in the rules from AIUPR-1.74 (section 5 Record format rules 4j and 4n) [V] rules at commit `43ef1eca72c08a33f55eb0d47ea360593a3d69ea`: an existing item's values for linking come from the checkpoint copy of a board `.fzz` that uses it, so a checkpoint packs every board `.fzz` a `PCB board` row names (section 10 rule 1); an `HI-` row named by an Images and drawings row is kept with Status Removed, not deleted, when no board uses it any more; a part's corrected Qty and Refs are written as an amendment; when the old `.fzz` is missing the script stops, asks for it, and writes nothing; the deleted `HI-` and `BI-` IDs are listed in the Changelog. Also from the rules chat's questions (2026-12-12 12:46): `BI-` Notes are always `none`; `u` is not read as micro, so `10uF` gets a card.

Converting a record (step 6; the owner, 2026-12-09 and 2026-12-10):
- Every record is converted to Hardware items and PCB board parts. D-015 in Thermocouple_Reader (UPD-019, "Hardware as one table", rejected 2026-12-07) does not apply to the new tables (the owner, 2026-12-09).
- The owner uploads all the record's board `.fzz` files at once, matched to the PCB- rows by file name; each board is added as above.
- Old Hardware rows link by maker number, otherwise the form asks once; rows on no board become items on their own; each new row's Notes gives its old ID ("was HW-008", "was PCB-001"); each old row's State is copied into Status, so it isn't asked again.
- No new command: listing the record's boards is a plain question, and the conversion itself is an update item (`UPD-`) approved in that project.

Lookup table (Part Type):
- One file, `DATA/Fritzing_Part_ID_LookupTable.md`, a Markdown table, columns: Fritzing part ID, Fritzing title, Family, Part Type, From (core or user).
- Written only by a scan script the owner runs on the PC. It reads Fritzing's core parts library and the owner's user parts folder (`C:\Users\Joe\Documents\Fritzing\parts\user\`); between them, every part a board can use.
- Rerun whenever parts are added: it keeps every entry and the owner's edits, only adds, never removes, reports what it added, and a second run in a row changes nothing. A type it can't work out is left blank for the owner to fill in.
- It lives in `DATA/` on `main` of the rules repo (rules section 2 rule 24), so the add-row script can read it from a chat. It is the owner's file: made by the scan script and pushed by the owner's MediaWiki Hardware Page Creator (one menu click: pull, scan, update, push, read back); no request and no approval are needed to change it, and, being outside `SCRIPTS/`, it is not in the `SCRIPTS/MANIFEST.md` check. AIs only read it, never write or push it.
- Its Part Type values are the owner's (some are wrong, for example `microcontroller` for MAX3490EPA, an RS-485 transceiver [M]); fixing them is outside this topic. The Overrides file can replace one.

Hardware file (`HARDWARE_<Project>.md`, made by `hardware_build.py`):
- Still made only by the script, never by hand, and never edited.
- `## Hardware` becomes a straight copy of Hardware items at each row's current value, the Fritzing ID column included; nothing is split, so the `Maker`, `Part number`, `Source notes` and `Form` columns go away.
- `## Hardware shops` goes away (one vendor per item, held in Hardware items).
- `## PCB board items` becomes a copy of PCB board parts (Board ID, Part ID, Label, Qty, Refs, Notes).
- `## PCB boards` goes away: a board's file, size and layers are in its own Hardware items row.
- `## Project`, `## Notes` and `## Pointers` stay as they are.
- A record that still has the old Hardware table: its rows are written to the file as today (`pre-1.48`), under the old table's heading, until converted.
- The hardware file is made only on the owner's PC, by the Page Creator running `hardware_build.py` when the owner imports; no chat makes it, and checkpoints no longer make it (a change to section 10, checkpoint .zip rule 7). The import reading the new file is Page Creator work (step 7).

Order of work:

| # | Done | Step | Where |
|---|---|---|---|
| 1 | Yes | Settle the last Open items | This topic |
| 2 | Yes | Rules change: the new tables, script-only writing, the record template, the lookup file in `DATA/` as the owner's file outside the manifest check, no hardware file at checkpoints | AIUPR_Rules |
| 3 | Yes | The lookup-table scan script (built into the Page Creator, D-046) | MediaWiki_Hardware_Page_Creator |
| 4 | Yes | Page Creator menu: update the lookup table, or push it only | MediaWiki_Hardware_Page_Creator |
| 5 | ~~No~~ Yes **(Edited By: Claude 2026-12-19 01:35)** | `hardware_add.py` with its `.fzz` reader, the JSON form exchange, board updates and record conversion, and the `record_core.py`, `record_check.py` and `hardware_build.py` updates for the new tables; after step 9 | ~~AIUPR_Scripts~~ AIUPR_Scripts; requested as Owner REQ-005 (Open, 2026-12-19 00:09) **(Edited By: Claude 2026-12-19 00:13)**; Done in SCR-1.30 (commit `22a1f3276b0faf328fa401e049a71b4b9af8dbb5`) **(Edited By: Claude 2026-12-19 01:35)** |
| 6 | No | Convert the current records to the new tables, with `hardware_add.py` | Each project's chat |
| 7 | No | The import, on the owner's PC, reads the new hardware file | MediaWiki_Hardware_Page_Creator |
| 8 | Yes | The Overrides file, kept by the lookup-table run (Page Creator v3.17.0, DATA commit `52e03fbd1f0f3ea97658631a2c0cd63dc05e5230`) | MediaWiki_Hardware_Page_Creator |
| 9 | ~~No~~ Yes | Rules change for the answers of 2026-12-09 and 2026-12-10: the Fritzing ID column, Part URL, Part Type from the Overrides file and case, linking, PCB tab only and what is skipped, Refs `none` for hand-wired parts, deleting unused items and BI- rows (Record format rules 4g, 4h, 4j and 4l; section 2 rule 24 names the Overrides file); ~~the `AIUPR - ADD HARDWARE:` command and its standing approval (an exception to section 2 rule 12);~~ (already in the rules: AIUPR-1.70, Owner RULES-011) **(Edited By: Claude 2026-12-12 12:13)** the editable form always shown first for parts the owner enters; the board form, with cards only for components that need an answer, and board components In use; before step 5 | AIUPR_Rules Done as Owner RULES-014 (AIUPR-1.73; the audit's fixes in AIUPR-1.74). **(Edited By: Claude 2026-12-12 15:16)** |

Switching a record:
- A record switches only when it is converted, in one save, with `hardware_add.py`. Records not yet converted keep working as today.
- At conversion the old Hardware and PCB boards tables are frozen in place, under their own headings, and scripts skip them.
- After a conversion, the owner's check of the new `HI-` and `BI-` rows is a Test record row naming the conversion's Changelog row, with Passed or Failed.
- At the first save after a Passed row, both frozen tables move whole to the archive, whatever their rows' states. They are not deleted: the archive is read only on demand (rule 17d) and keeps the "was HW-…" and "was PCB-…" notes valid. The rules change adds this exception to rule 17a.

## Open

- ~~Are "Unbranded" and "Does Not Apply" in a shop listing always written as `none` (HI-020)?~~ **(Deleted By: Claude 2026-12-12 12:13)** Answered, moved to Decided (Adding a part).
- ~~Does a pack count in the listing title ("10pcs") always go in Part Description, not Part Title (HI-020, HI-017)?~~ **(Deleted By: Claude 2026-12-12 12:13)** (the owner, 2026-12-12 12:10: no rule about pack counts)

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
   - **Reply by Claude (Opus 5.5) - 2026-12-10 01:04 ET:** Correction: R9 and RT2 are not the same in the file; R9 has 400 mil and RT2 200 mil pin spacing [V] the file's instances. The owner decided that pin spacing is ignored and that they are the same resistor, mounted differently (2026-12-09), so they are one item, Qty 2 (Decided, Linking).
4. **Mounting holes.** MH1 to MH4 are `MountingHole_0125in_Isolated_v2` instances [V] the file. Decided doesn't say whether a mounting hole is a part with HI- and BI- rows or is skipped. One line in the step 5 request settles it.
5. **The topic's table names are out of date.** The rules call them Hardware items and PCB board parts (AIUPR-1.69 Record format rules 4g and 4h); this topic still says HARDWARE ITEM and PCB BOARDS [V] `UNIVERSAL_AI_PROJECT_RULES_UAPR.md` at `4031a05`. The step 5 request should use the rules' names.
   - **Reply by Claude (Opus 5.5) - 2026-12-10 01:04 ET:** Done: the topic now uses the rules' names, Hardware items and PCB board parts.
6. **D-015.** Confirmed [V] `refs/PROJECT_Thermocouple_Reader.md`: D-015 (2026-12-07 04:24) rejected UPD-019, "Hardware as one table, as in the template", reason not given. It was decided before AIUPR-1.53 added Hardware items, so it may only have rejected merging the old group tables [A]. Only the owner can say; Thermocouple_Reader's conversion at step 6 depends on it.

Recommendation: put findings 1 to 4 into the step 5 `AIUPR - REQUEST SCRIPTS:` as acceptance tests on `refs/DRIVER_SN74AHCT125N__MAX3490EPA.fzz`, and ask the owner about D-015 before step 6. Confidence: High on 1, 2 and 5 (seen in the files); Medium on 3 and 4. Best case against: the owner fills in every row on the form anyway, so a wrong draft is caught there. What would change it: a reader design that already skips subparts and asks about every label.

## Next step

Every review finding is answered (the owner, 2026-12-09 21:43 to 2026-12-10 01:00). ~~First, step 9: `AIUPR - REQUEST RULES:` for the rules change. Then step 5:~~ Step 9 is done (Owner RULES-014, AIUPR-1.73; AIUPR-1.76 in use at this save). Next, step 5: **(Edited By: Claude 2026-12-12 15:16)** `AIUPR - REQUEST SCRIPTS:` for `hardware_add.py` (its `.fzz` reader, the JSON form exchange, board updates and record conversion) and the `record_core.py`, `record_check.py` and `hardware_build.py` updates for the new tables, with the expected rows for `refs/DRIVER_SN74AHCT125N__MAX3490EPA.fzz` (Decided) as its acceptance test.

Also for steps 9 and 5 (the owner, 2026-12-10 16:10, 19:44 and 19:49; add to the request texts when they are sent): scripts build every hardware form and make everything shown, and write every row; the AI interprets nothing, shows the script's output unchanged and passes answers back word for word (in ADD HARDWARE it hands the shop page's facts, with sources, to the script); ~~the unit test is the only odd-value test;~~ the value test (script only: Ω added to resistance; other values must end in their unit, else a card; no AI flag) **(Edited By: Claude 2026-12-12 12:13)**; every ID, Label, Qty and Refs on a form comes from the script's draft; a `.fzz` whose file name matches a `PCB board` row is an update: Qty and Refs corrected, and the form plus a list of rows to be added, deleted and changed shown before writing.

Review of 2026-12-12 against AIUPR-1.72 (add to the step 9 request when it is sent; the saved request text below is kept as written):
- Drop: the `AIUPR - ADD HARDWARE:` command and its standing approval, already in section 2 rule 12a (AIUPR-1.70, Owner RULES-011).
- Rule 12a: the form is shown every time, not only when nothing matches; the AI hands the facts it read, with sources, to the script; "Unbranded" and "Does Not Apply" are `none`.
- Rule 4g: the Fritzing ID column; Part Type from the Overrides file first, `ask`, case ignored, first spelling wins, `none` off a board; Part MFR Number guess, shape codes, shop as maker; a board's Part Title is the cleaned upload name; board components always In use; plain shop link and item number; no prices; Part Description as given; what Notes may hold.
- Rule 4h: Refs `none` marks a hand-wired part.
- Rule 4i: scripts do all of it and the AI interprets nothing (Writing rows, Adding a board).
- Rule 4j, a conflict to name: the rules link a label already in the record to that row's Part ID and ask once about a new label; the topic links by Overrides Item, maker number, vendor number, then the same Fritzing ID, values and label, and a different label is a new item with no question. Also the board form with cards only where needed, the Hand-wired parts field, and the value test.
- The `.fzz` reader: PCB tab only, what is skipped, silkscreen never read, one board per file, jumpers.
- Updating a board 1 to 7: deleting rows is a new exception to rule 8; IDs never reused; Qty and Refs corrected; the form with a list of rows to be added, deleted and changed.
- Section 2 rule 24: the Overrides file `DATA/Fritzing_Part_Overrides.md`, like the lookup file.
- The form specification and mock-up forms in simulations.
- ~~The next rules version is likely to make the rules audit due (3 versions and 4.95% after AIUPR-1.68 at AIUPR-1.72).~~ **(Edited By: Claude 2026-12-12 15:16)** The rules audit ran on AIUPR-1.73 (2026-12-12 13:03); the count above was wrong: AIUPR-1.72 was 4 versions after AIUPR-1.68, not 3.

Request text for step 9, to send as it is:

```
AIUPR - REQUEST RULES: Hardware_Tables answers of 2026-12-09 and 2026-12-10 (Order of work step 9): Fritzing ID column, Part URL full path, Part Type from the Overrides file and case, linking order, PCB tab only and what is skipped, Refs none for hand-wired parts, deleting unused items and BI- rows; AIUPR - ADD HARDWARE: command, with standing approval to read the owner's link and up to 3 other sources; editable form always first for parts the owner enters; board form with cards only for components that need an answer, board components In use; see BRAINSTORM/Hardware_Tables Decided
```

Step 5 requested as Owner REQ-005 (2026-12-19 00:09; `SCRIPTS_REQUESTS/Owner_REQ-005.md`, commit `71fa5f227c0601358ad0a95c1c7c2e2388e24d4f`), checked against AIUPR-1.88, with the full expected rows for `refs/DRIVER_SN74AHCT125N__MAX3490EPA.fzz` and a test that the two old-format records give the same `record_check.py` and `hardware_build.py` output as on SCR-1.27. Next: AIUPR_Scripts takes up Owner REQ-005; then step 6 (convert each record, when the owner asks in its own project) and step 7 (the Page Creator import).

Step 5 is done: Owner REQ-005 is Done in SCR-1.28 to SCR-1.30 (`record_core.py` 2.6.0, `record_check.py` 1.5.0, `hardware_build.py` 1.5.0, `hardware_add.py` 1.1.0; SCR-1.30 commit `22a1f3276b0faf328fa401e049a71b4b9af8dbb5`) [V] the request's State cell and `SCRIPTS/MANIFEST.md` at commit `d7690fdb9c848d341acb3953a98ca7f01062bc71`. Acceptance tests run by Claude (Opus 5.5) on SCR-1.30, 2026-12-19 01:34: (a) `hardware_add.py draft` on `refs/DRIVER_SN74AHCT125N__MAX3490EPA.fzz` with the record template and DATA at that commit gave 11 Hardware items rows and 13 PCB board parts rows as in Decided, U4 with Part MFR Number `MAX3490EPA` and Label `none`, and one card (U3, Part Type `ask`); L2, passed; only the `draft` step was run, not `form` or `write`. (b) `record_check.py` and `hardware_build.py` on `refs/PROJECT_Rotary_Table.md` and `refs/PROJECT_Thermocouple_Reader.md` gave the same output as on SCR-1.27 apart from the script version numbers, the hardware files the same apart from their Script line; L2, passed. Next: step 6, converting each record with `hardware_add.py convert`, in each project's own chat when the owner asks there; and step 7, the Page Creator import reading the new hardware file.

Owner REQ-006 (2026-12-19 01:54; `SCRIPTS_REQUESTS/Owner_REQ-006.md`, commit `1606d6e59edd085489626a96d18c689821c2327c`) asks for the header of `hardware_add.py` to describe everything the script does, behavior unchanged, so an AI reading only the header can say what each step will draft, ask and write. The 1.1.0 header leaves out, among other things, how `convert` sets a converted HW- row's Status: the code gives it the Status word its current State starts with, so Removed stays Removed, and a card when there is none [V] `hardware_add.py` 1.1.0, `make_convert_draft`, SCR-1.30. Step 6 doesn't wait for it.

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
- 2026-12-10 01:04 by Claude (Opus 5.5): The owner's answers to the four reviews (2026-12-09 21:43 to 2026-12-10 01:00) written into Decided: D-015 does not apply; one Status per item; new Fritzing ID column; Part URL holds the full `.fzz` path and file name; linking order (Overrides Item, maker number, then Fritzing ID, values and label; case and spaces ignored; pin spacing, alternative values and `voltageHigh` left out); PCB tab only, with jumpers, silkscreen and mounting holes skipped; hand-wired parts with Refs `none`; the JSON form exchange; updating a board (unused items deleted); converting a record; the Overrides file (tested at DATA `52e03fb`). Table names now Hardware items and PCB board parts; Order of work steps 8 (Done) and 9 added and step 5 widened; Next step updated; two replies added under Claude's review. Reference files: none added, replaced or removed.
- 2026-12-10 01:08 by Claude (Opus 5.5): Next step now holds the exact request text for step 9, so it isn't lost (the owner, 2026-12-10). Reference files: none added, replaced or removed.
- 2026-12-10 07:53 by Claude (Opus 5.5): The owner's answers from four add-hardware simulations (2026-12-10 07:29 to 07:52) written into Decided: Part Type `none` for parts on no board, and a `none` button; Part Description as entered or sourced; shape codes in Part Title, not Part MFR Number; maker versus shop columns; shortened vendor URLs with the shop's item number; no prices or stock; linking by shop and item number (2a) and a one-time "Same as HI-0xx?" for values that can't be compared; a new part "Adding a part that is not on a board", with the editable form when a shop page can't be read and the maker's site only on an exact match; four worked examples (HI-016 to HI-019). Reference files: none added, replaced or removed.
- 2026-12-10 11:54 by Claude (Opus 5.5): Added the `AIUPR - ADD HARDWARE: <anything>` command with standing approval for the owner's link and up to 3 other sources (the owner, 2026-12-10 11:40 to 11:49) to Decided, Order of work step 9, the step 9 request text and Affects. Mistake logged: in the four simulations of 2026-12-10 07:29 to 07:48, Claude (Opus 5.5) fetched the owner's links and searched other sites without asking first, against section 2 rule 12. Reference files: none added, replaced or removed.
- 2026-12-10 12:12 by Claude (Opus 5.5): The owner's answers from the HI-020 add-hardware simulation (2026-12-10 11:36 to 11:54) written into Decided: the editable form with every field filled in, Notes included, always comes first for parts the owner enters; parts from a `.fzz` are asked only what needs an answer; the form is the same every time, with a copy-box form for AIs without web forms; worked example HI-020 added; Order of work step 9 and its request text name the form. Two questions from HI-020 added to Open. Reference files: none added, replaced or removed.
- 2026-12-10 14:51 by Claude (Opus 5.5): The owner's answers from the HI-022 add-board simulation (2026-12-10 12:20 to 12:48) written into Decided: a board's Part Title is the cleaned upload name; a board component is always In use; silkscreen is never read; a board gets one web form, its own row always, with a card only for a component that needs an answer (Part Type, "Same as HI-0xx?" or an odd value) and a Hand-wired parts field; values filled from the file and corrected in the form; worked example HI-022 added; Order of work step 9 and its request text name the board form. Replaced text is struck through, not removed (the owner, 2026-12-10 14:49). Reference files: none added, replaced or removed.
- 2026-12-10 20:00 by Claude (Opus 5.5): The owner's answers of 2026-12-10 16:10, 19:44, 19:49 and 19:56 written into Decided: scripts read the `.fzz`, decide links and cards, build every form, make everything shown and write every row; the AI interprets and decides nothing, shows script output unchanged and passes answers back word for word; every ID, Label, Qty and Refs on a form comes from the script's draft (after the HI-030 simulation's hand-typed BI- numbers were wrong); Updating a board items 5 to 7 (a matching `.fzz` is an update, Qty and Refs corrected, the form with a list of rows to be added, deleted and changed). Struck and marked as Edited: "fills in the row" and the form lines of Adding a part and Adding a board steps 3 and 4, where they said the AI does it. Decided the same evening (19:56): mock-up forms in simulations, the unit test as the only odd-value test, and in ADD HARDWARE the AI hands the facts it read, with sources, to the script. Next step notes these for the step 9 and step 5 requests. Rules at last save set to AIUPR-1.71. Reference files: none added, replaced or removed.
- 2026-12-10 20:26 by Claude (Opus 5.5): Every strike signed in bold, at the owner's one-time instruction (2026-12-10 20:23 and 20:26), which sets aside rule 23d's no-change rule for this edit only: the six strikes of the 14:51 save, made before AIUPR-1.71 and unmarked, each got `**(Edited By: Claude 2026-12-10 14:51)**` after the struck text, added now with the time of the save that struck them; the five plain markers of the 20:00 save were made bold, and the struck steps 3 and 4 got a bold 20:00 marker right after the struck text too. No other text changed. Rules at last save set to AIUPR-1.72. Reference files: none added, replaced or removed.
- 2026-12-12 12:13 by Claude (Opus 5.5): Review of the topic against AIUPR-1.72 (2026-12-12). The unit test is replaced by the value test (the owner, 2026-12-12 12:10): Fritzing stores resistance without Ω in both reference boards (9 of 9 resistors), so the script adds Ω, other values must end in their unit or get a card, and no AI flag; the step 3 example, the HI-022 worked example and the Next step line are edited to match. Writing rows: the two bullets saying the AI gives the values and the facts are edited (facts from the AI only in ADD HARDWARE). Open: "Unbranded" and "Does Not Apply" are written as `none`, moved to Decided; the pack-count question is deleted with no rule. Order of work step 9: the ADD HARDWARE part is struck (already in AIUPR-1.70); Next step gets the review's list for the step 9 request. Reference files: none added, replaced or removed.
- 2026-12-12 15:16 by Claude (Opus 5.5): Step 9 done: Owner RULES-014 became AIUPR-1.73, and the rules audit's fixes AIUPR-1.74; Became gets Owner RULES-014; Order of work step 9 marked Yes; Next step names step 5 next; the audit line in Next step is struck and corrected (4 versions, not 3; the audit ran on AIUPR-1.73). Decided gets the audit's additions now in the rules (values from the checkpoint `.fzz`, Images and drawings rows kept as Removed, Qty and Refs by amendment, a missing old `.fzz` stops the script, deleted IDs in the Changelog) and the rules chat's answers (`BI-` Notes `none`, `u` not micro). Rules at last save set to AIUPR-1.76. Reference files: none added, replaced or removed.
- 2026-12-12 16:59 by Claude (Opus 5.5): No change to the design since the 15:16 save. Checked against AIUPR-1.77 and SCR-1.21 (2026-12-12 16:57): rules 4b, 4c, 14j and 15c are word for word as in AIUPR-1.72, and the only script change since SCR-1.19 besides `rules_check.py` is `record_core.py` 2.5.0 (no rule 8a warning for a pointer value, Owner REQ-003), so unconverted records work as before; Owner RULES-018 and RULES-019 don't touch these tables. Rules at last save set to AIUPR-1.77. Reference files: none added, replaced or removed.
- 2026-12-12 17:15 by Claude (Opus 5.5): No change to the design. AIUPR-1.78 (Owner RULES-020: a topic's State changes only by BRAINSTORM CLOSE or when the owner names it) doesn't touch these tables; rules 4b, 4c, 14j and 15c are still word for word as in AIUPR-1.72. Rules at last save set to AIUPR-1.78. Reference files: none added, replaced or removed.
- 2026-12-19 00:13 by Claude (Opus 5.5): Step 5 requested as Owner REQ-005 (commit `71fa5f2`); Became gets Owner REQ-005 (Open); Decided gets the owner's Label decision (2026-12-19 00:04: "part number" text used as the Part MFR Number gives Label `none`) and the full expected rows for the reference `.fzz` (U4, R8, totals); Order of work step 5 names the request; Next step names what follows. Rules at last save set to AIUPR-1.88. Reference files: none added, replaced or removed.
- 2026-12-19 01:35 by Claude (Opus 5.5): Owner REQ-005 Done in SCR-1.30; Became updated; Order of work step 5 marked done; Next step gets the acceptance test results on SCR-1.30 (draft step and old-record outputs, both passed) and names steps 6 and 7. Reference files: none added, replaced or removed.
- 2026-12-19 01:57 by Claude (Opus 5.5): Owner REQ-006 posted (the hardware_add.py header to describe everything the script does); Became gets Owner REQ-006 (Open); Next step names it. Reference files: none added, replaced or removed.
