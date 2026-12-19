# Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
# Anything an AI wrote without [M] or [A] is a verified fact.
#
# Name:    hardware_add.py
# Version: 1.1.2
# Date:    2026-12-19
# Usage:   Step 1, draft a board from its .fzz:
#            python3 -I hardware_add.py draft --fzz "<board.fzz>" [--name "<upload name>"]
#                   [--path "<full path of the .fzz>"] [--board "<old board.fzz>"]...
#                   --data "<DATA folder>" --by "<who>" --out "<draft.json>" "<PROJECT_X.md>"
#          Step 2, the form for the owner, from the draft:
#            python3 -I hardware_add.py form --draft "<draft.json>" [--text] --out "<form.html or .txt>"
#          Step 3, write the rows, from the draft and the owner's answers:
#            python3 -I hardware_add.py write --draft "<draft.json>" --answers "<answers.txt>"
#                   --out "<new PROJECT_X.md>" "<PROJECT_X.md>"
#          Step 1 for a part on no board (AIUPR - ADD HARDWARE):
#            python3 -I hardware_add.py part --facts "<facts.json>" --data "<DATA folder>"
#                   --by "<who>" --out "<draft.json>" "<PROJECT_X.md>"
#          Step 1 to change one Hardware items row:
#            python3 -I hardware_add.py change --id HI-0xx --by "<who>" --out "<draft.json>" "<PROJECT_X.md>"
#          Step 1 to convert a record (rule 15c), every board .fzz given:
#            python3 -I hardware_add.py convert --board "<board.fzz>"... --data "<DATA folder>"
#                   --by "<who>" --out "<draft.json>" "<PROJECT_X.md>"
#          Steps 2 and 3 are the same for every draft.
#            --fzz     the board's .fzz as uploaded.
#            --name    the upload's file name when the file on disk has
#                      another name; default: the --fzz file's own name.
#                      A random upload prefix (8 hex digits and "-") is
#                      taken off (Record format rule 4g).
#            --path    the full path the owner gave with the upload; default
#                      N:\_ELECTRONICS\PCB\<name without .fzz>\<name>.
#            --board   the checkpoint copy of another board .fzz of the
#                      record, once per file; asked for by name when a link
#                      needs its values (rule 4j), and the board's own old
#                      file for an update (rule 4n). For convert: every
#                      board .fzz the PCB boards rows name.
#            --facts   for part: JSON {"owner_text": text, "page_read":
#                      true|false, "read": "YYYY-MM-DD HH:MM" (optional),
#                      "facts": [{"column", "value", "source"}]}: the
#                      owner's form text and each value read, with where it
#                      was read (AIUPR section 2 rule 12a).
#            --id      for change: the HI- row to change.
#            --data    the folder holding Fritzing_Part_Overrides.md and
#                      Fritzing_Part_ID_LookupTable.md (rules section 2
#                      rule 24).
#            --by      who runs it: "<AI name> (<model>)" or "Owner"; the By
#                      of every row.
#            --text    write the copy box (plain text) instead of the web
#                      form.
#            --answers the owner's answers, word for word: the lines the
#                      form's Send edits posted, or the edited copy box.
#            --now     "YYYY-MM-DD HH:MM": for the test suite only, in place
#                      of the clock. An AI never passes it.
#            --out     the one file written; it must not exist yet.
#          Needs record_core.py 2.6.0 or later in the same folder.
# Output:  line 1: one JSON object (keys sorted); then a short text summary.
# Exit:    0 file written; 1 not written: the problems are listed (a step
#          that stops and asks, such as two board outlines, is one); 2 could
#          not run (bad arguments, a file that can't be read, not a record,
#          --out exists, a board file needed and not given).
# History: 1.0.0  2026-12-19  First version: adding a board from its .fzz
#                             (Owner REQ-005 part 1, AIUPR_Scripts UPD-087,
#                             SCR-1.29). Claude (Opus 5.5)
#          1.1.0  2026-12-19  Parts on no board (part), changing a row
#                             (change; Notes only added to, rule 4l), board
#                             updates with a change list (rule 4n) and
#                             record conversion with frozen sections (convert,
#                             rule 15c) (Owner REQ-005 part 3, UPD-087,
#                             SCR-1.30). Claude (Opus 5.5)
#          1.1.1  2026-12-19  Header only: every step, input, column value,
#                             card, answer line, stop and Changelog text
#                             described (Owner REQ-006, UPD-088, SCR-1.31);
#                             behavior unchanged. Claude (Opus 5.5)
#          1.1.2  2026-12-19  write puts new HI- and BI- rows in ascending
#                             ID order; convert splits only AIUPR-1.48 form
#                             maker cells, an older value goes whole to Part
#                             Brand Name with a card (Thermocouple_Reader
#                             REQ-001, UPD-089, SCR-1.32). Claude (Opus 5.5)
r"""Write Hardware items (HI-) and PCB board parts (BI-) rows.

[V] AIUPR-1.88 section 5, Record format rules 4g to 4o and 15c, section 2
rules 12a and 24, and the topic BRAINSTORM/Hardware_Tables (where the rules
and the topic differ, the rules win). This header describes everything the
script does (Owner REQ-006); every quoted text is printed or written word
for word, with <...> filled in. "Squashed" means compared ignoring case and
spaces. "none" is the value written for a value that isn't known.

STEPS
  Step 1 makes a draft (JSON, a working file the owner never sees):
    draft    a board .fzz: a new board, or an update of a board already in
             the record (see BOARD UPDATE).
    part     a part on no board (AIUPR - ADD HARDWARE).
    change   one HI- row.
    convert  a record that still has ## Hardware or ## PCB boards.
  Step 2, form: the web form, or with --text the copy box, from a draft.
  Step 3, write: the new record, from the draft and the owner's answers.
  Every step writes exactly one new file, named by --out; the record is never
  changed. No network; standard library only.

WHICH RECORDS (every step but form)
  - A file that can't be read: exit 2, "can't read the file: <reason>".
    Not a record: exit 2 with the reason.
  - No Template key: exit 2, "the record has no Template key; Hardware items
    are in records built from the template".
  - draft, part, change, and write of their drafts: a record whose ## Hardware
    or ## PCB boards has no frozen line stops with exit 2, "the record still
    has ## <section>[ and ## <section>], not frozen: it is not converted;
    convert it first with hardware_add.py convert (Record format rule 15c)".
  - convert, and write of a convert draft: a record with no ## Hardware and
    no ## PCB boards that lacks the frozen line, or one that has Hardware
    items rows already, stops with exit 2, "nothing to convert: the record
    has no ## Hardware or ## PCB boards that is not frozen, or has Hardware
    items rows already (Record format rule 15c)".

DATA (draft, part, convert)
  --data is a folder with Fritzing_Part_Overrides.md (columns Fritzing part
  ID, Item, Part Type) and Fritzing_Part_ID_LookupTable.md (columns Fritzing
  part ID, Fritzing title, Family, Part Type). The first table of each file
  with those columns is read; the first row of a Fritzing part ID (squashed)
  counts. A file that can't be read, or has no such table: exit 2, "can't
  read <path>: <reason>" or "<path> has no table with the columns <list>".

READING A .fzz (draft, convert; rule 4m)
  The .fzz is a zip with exactly one .fz file at its top, at most 100 MiB;
  otherwise exit 2: "can't read the .fzz <path>: <reason>", "the .fzz holds
  <n> .fz files at its top; one is needed", "the .fz file is over <n>
  bytes". XML with a DOCTYPE or ENTITY: exit 2, "the .fzz holds XML with a
  DOCTYPE or ENTITY; not read". XML that can't be parsed: exit 2, "the .fz
  file is not XML that can be read: <reason>". Each instance, in file order:
  1. Fritzing ID (moduleIdRef) holding "logo" or "silkscreen" (squashed):
     skipped before anything else of it is read.
  2. pcbView layer "board": a board outline. Its width and height (mm) give
     the size "<w> x <h> mm", one decimal each (none when either isn't a
     number); its layers property gives the layers (none when empty).
  3. Any other layer than copper0 or copper1, and the Fritzing IDs
     WireModuleID, ViaModuleID, PadModuleID, GroundPlaneModuleID and
     CopperBlockerModuleID (squashed): skipped.
  4. The rest are parts, but a part is skipped when its Fritzing ID or title
     holds "hole", or its Fritzing ID, title or family holds "jumper"
     (squashed). Title and family come from the lookup file, else from the
     part's part.<ID>.fzp in the .fzz.
  Skipped parts are never listed. The ref (designator) is the instance's
  title.

ONE PART'S FACTS (rules 4g and 4j)
  - "part number" property: when it has no spaces and its squashed text is
    in the squashed Fritzing ID or title, it is the Part MFR Number and the
    Label is none; otherwise the Label is that text (none when empty) and
    the Part MFR Number is none.
  - Values: every other property, except "pin spacing", "voltageHigh" and
    names ending in a number and "mm" (such as capacitance5mm). A
    resistance gets "Ω" added unless it ends in it. Order: resistance,
    capacitance, inductance, voltage, power, then the rest in file order.
    Part Description is the values joined by ", ", or none.
  - Value test: a capacitance, inductance, voltage or power must end in a
    digit, an optional space, an optional prefix p, n, µ, m, k or M, then F,
    H, V or W. A failed value puts on the item's card: "<name> "<value>"
    does not end in <unit> with an optional prefix p, n, µ, m, k or M".
  - Part Type: the Overrides file's, else the lookup file's. Empty or "ask"
    puts "ask" in the row and on the card: "Part Type is ask in the DATA
    files: pick one, or none" (ask), or "Part Type is missing in the DATA
    files: pick one, or none" (empty). A Part Type is written in the
    record's first spelling (squashed match), else as given.
  - Part Title: the Overrides Item (a grouped part); else, with a
    resistance, "<resistance> Resistor" [A] (Fritzing's resistor title holds
    one fixed value); else the Fritzing title; else the Fritzing ID.
  - Fritzing ID: word for word; none for a grouped item (Overrides Item).
  - Status: In use. Brand, URL, vendor cells: none. Notes: "[V] <board
    file name>". Date: the draft's clock. By: --by.
  One item per Overrides Item; else per Part MFR Number; else per Fritzing
  ID, values and Label (squashed). Items are drafted in natural order of
  their first ref (R2 before R10).

LINKING TO ITEMS ALREADY IN THE RECORD (rule 4j), first match wins:
  1. Overrides Item: an HI- row with that Part Title and Fritzing ID none.
  2. Part MFR Number: an HI- row with the same one.
  3. Fritzing ID: an HI- row with the same one that a BI- row (Refs not
     none) puts on a board; that board's .fzz (by its Part MFR Number, given
     with --board) is read, the BI- row's first ref found, and the item
     linked when its facts give the same item key. A needed board file not
     given: exit 2, "give the checkpoint copy of <board.fzz> with --board: a
     link needs its values (Record format rule 4j)".
  4. An HI- row with that Fritzing ID on no board: the new item gets the
     card "Same as HI-0xx? It has the same Fritzing ID and is on no board,
     so its values can't be compared", answered "HI-0xx Same as HI-0yy =
     Yes|No". Yes drops the new item and points its BI- rows at HI-0yy.
  A linked part gets no card and no new HI- row; the form lists "<refs>
  linked to HI-0xx, with no card."

DRAFT, A NEW BOARD (rule 4j)
  Inputs: --fzz the board's .fzz; --name the upload name when the file on
  disk has another (default the --fzz name; an upload prefix of 8 hex digits
  and "-" is taken off, rule 4g); --path the full path the owner gave;
  --board other boards' .fzz from the checkpoint, once each; --data; --by;
  --now (tests only). A name not ending in .fzz: exit 2, "the board file
  name "<name>" does not end in .fzz". More or fewer than one board outline:
  exit 1, nothing drafted, "the .fzz has <n> board outlines; one board per
  .fzz: which one is the board? (Record format rule 4m)".
  The board's own row: Part Title the name without .fzz, "_" as spaces;
  Part Type "PCB board"; Part MFR Number the name; Part Description "<size>,
  <layers> layers; checked: the parts on the copper layers, read by
  hardware_add.py <version>; not checked: wiring and footprints"; Part URL
  --path, else "N:\_ELECTRONICS\PCB\<name without .fzz>\<name>"; Brand,
  vendor cells, Fritzing ID: none; Status empty, picked on the form; Notes
  "[V] <name>, read <date>".
  Then one HI- row per new item and one BI- row per item and Label: Board
  ID the board's ID, Label, Qty the count, Refs in natural order joined by
  ", ", Notes none. BI- rows in natural order of their first ref.
  Cards only for: Part Type ask or missing, a failed value test, Same as.

BOARD UPDATE (draft; rule 4n)
  A --fzz whose name (prefix taken off) equals a board row's Part MFR
  Number (squashed) is an update of that row, never a new board. The
  board's own old .fzz must be given with --board (no SHA-256 check);
  otherwise exit 2, "give the checkpoint copy of <name> with --board: this
  is an update of HI-0xx; nothing is written until the old file is here
  (Record format rule 4n)". The parts are drafted and linked as for a new
  board (the old file gives the old values). Then, comparing the board's
  BI- rows with Refs not none, by Part ID and Label (squashed):
  - a new part: a new BI- row (and HI- row when it is a new item);
  - a part still there whose Qty or Refs differ: each differing cell is
    amended by rule 8, "<old> **Amended <date>** by <by>: <new value>";
  - a BI- row whose part is gone: deleted. Its HI- row is deleted too when
    no BI- row left uses it and it is not a PCB board, with its ### HI-0xx
    notes block; an HI- row an Images and drawings row's For cell names is
    kept instead, Status overwritten to Removed.
  - hand-wired rows (Refs none) are never compared; "Remove HI-0xx" on the
    Hand-wired parts line deletes that row (and its HI- row as above).
  The form lists every change, each as "change: <text>": "the board outline
  in the new file: <size>, <layers> layers", "add HI-0xx: <Part Title>
  (<refs>)", "add BI-0xx: HI-0xx, Label <label>, Qty <n>, Refs <refs>",
  "delete BI-0xx: HI-0xx, Label <label>, Refs <refs>", "delete HI-0xx:
  <Part Title>, used by no board", "keep HI-0xx with Status Removed: an
  Images and drawings row names it", "change BI-0xx by amendment: Qty <old>
  to <new>, Refs <old> to <new>" (only the cells that differ). The board's
  own row is on the form with its current values (Part Title, Part
  Description, Part URL, Status, Notes editable) and overwritten at write.

PART (AIUPR - ADD HARDWARE; rules 4g, 4j, section 2 rule 12a)
  --facts is JSON: {"owner_text": text, "page_read": true|false, "read":
  "YYYY-MM-DD HH:MM" (optional), "facts": [{"column", "value", "source"}]},
  column one of Part Title, Part Type, Part MFR Number, Part Description,
  Part Brand Name, Part URL, Part Vendor Name, Part Vendor Number, Part
  Vendor URL, Fritzing ID; source not empty. Otherwise exit 2, "can't read
  the facts <path>: <reason>", "the facts file needs "owner_text" (text),
  "page_read" (true or false) and "facts" (a list)", or "each fact is
  {"column": one of <columns>, "value": text, "source": text}: <fact>".
  - Values: spaces squeezed; "Unbranded", "Does Not Apply" (squashed) or
    empty become none; a later fact of a column wins.
  - Part Type: the facts'; else, with a Fritzing ID, the Overrides then
    lookup Part Type, else "ask"; else none.
  - Notes: "[V] <source>, read <read>" per source in order, joined by "; ";
    <read> is "read" when given as YYYY-MM-DD HH:MM, else the clock. With
    page_read false: "From the owner's form, <YYYY-MM-DD>; shop page not
    readable" before them (after "; ").
  - The same product already in the record: the first HI- row with the same
    Part MFR Number (facts' not none); or, with no Part MFR Number and no
    Fritzing ID in the facts and both vendor cells not none, the same Part
    Vendor Name and Part Vendor Number. Then no new row: a card for that row,
    "The same product as HI-0xx (the same Part MFR Number|the same Part
    Vendor Name and Part Vendor Number): the values below overwrite it; Notes
    is only added to", with the facts' values (not a Part Type "ask") over
    its own and the new Notes added after "; ".
  - Else a new HI- row: the values above; Part Title the facts', else the
    first line of owner_text (spaces squeezed, at most 200 characters);
    every other cell none; Status empty, picked on the form. Its card: "A
    part on no board: check every value before it is written", and "Part
    Type is ask in the DATA files: pick one, or none" when ask.
  Both cards let every column but ID, Date and By be changed; Status is a
  pick of the four words.

CHANGE (rule 4l)
  --id HI-0xx (not an HI- ID: exit 2; not a row: exit 2, "HI-0xx is not a
  Hardware items row of this record"). The card: "Change any value; Notes is
  only added to (Record format rule 4l)", with the row's current values;
  every column but ID, Date and By can change (for a PCB board row also not
  Part Type, Part MFR Number, Fritzing ID); Status is a pick.

CONVERT (rule 15c)
  Tables read: the first table under ## PCB boards (each row's ID, its File
  cell's current value, rule 8, without code span and folder, and its State
  cell's current state, rule 7), and every Hardware table, the ### group
  tables included, at current values (amendments, Moved marks and rule 8c
  pointers to notes blocks followed; line breaks in a value become spaces).
  The per-board ### PCB-0xx: <name> blocks are not read: board parts come
  from the .fzz only.
  1. Every PCB- row's file must be given with --board (upload name,
     squashed); otherwise exit 2, "give every board .fzz of the record with
     --board; missing: <files> (Record format rule 15c)". A file with more
     or fewer than one outline: exit 1, nothing drafted, "<file> has <n>
     board outlines; one board per .fzz: which one is the board? (Record
     format rule 4m)".
  2. Each PCB- row, in table order, becomes a board row as in DRAFT, A NEW
     BOARD (Part URL the default path), with Notes "[V] <file>, read <date>;
     was PCB-0xx" and Status from its State: Draft to Planned, Built to Have
     but Waiting, In use to In use, Retired to Removed (the word the State
     starts with); any other State leaves Status empty, to be picked on the
     form. Its parts are drafted as for a new board.
  3. Each HW- row, in order:
     a. Its Part starts with the ID of a PCB- row: it is that board's own
        row; only "; was HW-0xx" is added to the board row's Notes.
     b. Else its Maker / part number, in the AIUPR-1.48 form, gives a part
        number equal (squashed) to a drafted board part's Part MFR Number: only "; was HW-0xx" is
        added to that part's Notes.
     In a and b nothing else of the HW- row, its State included, is kept.
     c. Else it becomes its own HI- row: Part Title its Part (or none);
        Part Brand Name and Part MFR Number from Maker / part number: only
        the AIUPR-1.48 form "<maker> `<number>`" is split; none, "none
        none", "not recorded" or another word for not known gives none and
        none; any other value goes whole to Part Brand Name, Part MFR
        Number none, with a card; Part Vendor Name, Part
        Vendor Number, Part Vendor URL the first shop item of a Source that
        starts with a rule 4b Shop part (each none when empty; all none
        otherwise); Part Description "<What it does>; Where: <Where>; Power:
        <Power>", or only What it does (or none) when that is over 500
        characters; Status the word its current State starts with
        (Planned, Have but Waiting, In use, Removed; Removed stays
        Removed), else empty; Notes "was HW-0xx; <the rest of Source after
        the Shop part, or the whole Source when there is no Shop part>"
        ("was HW-0xx" when that is empty or none), or "was HW-0xx; its Source
        is in the frozen Hardware row" when over 500 characters; Part Type,
        Part URL and Fritzing ID none.
        Its card, when any of these hold, lets every column but ID, Date
        and By change:
        - the boards have parts: "HW-0xx matched no board part by maker
          number: is it one of them? Pick its HI- ID, or none to keep it as
          its own item", choices none and each drafted board part's HI- ID,
          answered "HI-0xx Same as = none|HI-0yy". An HI- ID drops the new
          row and adds "; was HW-0xx" to HI-0yy's Notes; that HI- ID is not
          written or named in the Changelog.
        - a Maker / part number not in the AIUPR-1.48 form (and not a word
          for not known): 'HW-0xx's Maker / part number "<value>" is not in
          the AIUPR-1.48 form: check Part Brand Name and Part MFR Number'.
        - empty Status: "HW-0xx's State has no Status word: pick one", a
          pick of the four words.
        - a cell over 500 characters: "<column> is over 500 characters:
          shorten it".
  4. ### HW-0xx notes and ### PCB-0xx notes blocks are not copied: they
     stay, unchanged, inside the frozen sections (pointers to them are
     followed for the values in 3c).
  5. At write, the line "<!-- Frozen at C-0xx; converted to HI-/BI- rows -->"
     goes directly under the ## Hardware and ## PCB boards headings, after
     one blank line. C-0xx is the record's next free C- ID: the AI writes
     the conversion's Changelog row with that ID in the same save.
  Left to the AI: that Changelog row; the owner's Test record row naming
  it; and, at the first save after a Passed Test record row, moving both
  frozen sections whole to the archive (rule 15c). The scripts skip frozen
  sections from then on.

IDS AND DATE (rules 4i and 4k)
  Each new row takes the next free number of its prefix, counting every HI-
  or BI- ID the record defines or its Changelog names (a deleted ID is never
  used again); BI- IDs follow the HI- IDs. Date is the clock in the record's
  Time zone at the draft (--now for tests): exit 2, "the clock can't be read
  in the record's Time zone "<zone>" here", when the zone can't be read and
  isn't America/New_York. The draft holds every ID, Board ID, Part ID,
  Label, Qty and Refs, and the record's SHA-256.

FORM (rule 4o)
  --draft and --out (--text for the copy box). Not a draft of this script:
  exit 2, "<path> is not a hardware_add.py draft". The form's title: "Board
  <name>" (new board), "Board update <name>", "Part: <Part Title>", "Change
  HI-0xx", or "Conversion of <record file name>". The web form: one field
  per column the owner can change; ID, Date and By shown, read only; Status
  a pick of Planned, Have but Waiting, In use, Removed on a board's own row
  and on the cards of part, change and convert; on a board component's card
  it shows In use and can't be changed, and a component with no card isn't
  on the form (rule 4o); card reasons in red;
  Part Type a field with the record's Part Types listed; the change list of
  an update; a Hand-wired parts box; Send edits (posts the lines, with a
  "Changed: <fields>" line first), Copy and Reset; the rows added with no
  card, the links, the BI- rows, and the copy box. The copy box: first
  "# hardware_add.py form for <board name or draft title>, drafted <date>.
  Edit the values after " = " and send every line back.", then "# change:
  <text>" lines, "# <ID> card: <reason>" lines, then one "<ID> <column> =
  <value>" line per field; a Status not yet picked shows "Planned | Have but
  Waiting | In use | Removed" after "# <ID> Status: keep one of the four
  words", a Same as question "Yes | No" after "# <ID>: keep Yes or No", a
  choice "none | HI-0xx | ..." after "# <ID>: keep one"; for an update "#
  Hand-wired parts: none, or one line each: Same as HI-0xx, New: <name>, or
  Remove HI-0xx"; last "Hand-wired parts = none". A draft that can't be
  read: exit 2, "can't read the draft <path>: <reason>".

WRITE
  --draft, --answers (the owner's lines, word for word), --out, the record.
  The record's SHA-256 must be the draft's; otherwise exit 1, "the record
  changed since the draft was made (SHA-256 <now>, the draft's <then>);
  draft it again". Answers can't be read: exit 2.
  Answer lines: "<ID> <column> = <value>", "<ID> Same as HI-0xx = Yes|No",
  "<ID> Same as = <choice>", "Hand-wired parts = <none | Same as HI-0xx |
  New: <name> | Remove HI-0xx>"; blank lines, "#" lines and the "Changed:"
  line are skipped. A Part Type that is a word for not known, or none, is
  written none. Problems (each "not written: <ID> <column>: <problem>",
  exit 1, nothing written): 'line <n>: not "<ID> <column> = <value>":
  <line>'; "not an ID of this draft; IDs come from the draft only (Record
  format rule 4i)"; "this draft asks no such question"; 'answer Yes or No,
  not "<value>"'; "pick one of: <choices>"; "not a column the owner can
  change here"; "can't be changed on this form" (a changed value in a
  column not on the form); "is empty; write none"; a board Status not one
  of the four words, "pick one of: Planned, Have but Waiting, In use,
  Removed"; "still ask: pick a Part Type, or none"; "answer Yes or No"
  and "pick one of: ..." for unanswered questions; a Status pick not
  answered; "is <n> characters; a cell holds at most 500" (Notes of a row
  already in the record goes to its notes block instead); "its table's
  columns are not the Hardware items columns"; "Notes is only added to:
  keep its text and add after it (Record format rule 4l)".
  Hand-wired parts (boards only; other forms: "this form has no board; only
  none"): "Same as HI-0xx" adds one BI- row per item, Label none, Qty the
  number of such lines, Refs none, for an HI- ID of the record or the draft
  ("HI-0xx is not a part of the record or this draft" otherwise); "New:
  <name>" adds an HI- row (Part Title the name, Status In use, Notes "From
  the owner's form, <date>", the rest none) and its BI- row; "Remove
  HI-0xx", updates only, see BOARD UPDATE ("HI-0xx is not a hand-wired part
  of this board" otherwise); anything else: 'not "none", "Same as HI-0xx"[,
  "Remove HI-0xx"] or "New: <name>": <line>'.
  Overwriting a row already in the record (rule 4l): each changed cell is
  written in place; ID, Date and By never; Notes only added to: the new
  value must start with the old one (a Notes "none" is replaced), the added
  text goes after "; ", and when that would pass 500 characters the added
  text goes to the row's ### HI-0xx notes block (made in ID order when
  missing) and the cell stays.
  New rows go at the end of their tables, HI- rows and BI- rows each in
  ascending ID order, whatever order they were drafted in; a missing ## Hardware items or ##
  PCB board parts section is made in template order. The written record
  must have no format finding (numbers ignored) more than the old one:
  otherwise exit 1, "the rows add a finding: <kind>: <text>". --out that
  exists: exit 2. Then it prints "Changelog: hardware_add.py <version>
  <segments> (<what>).", segments joined by "; ": "wrote <HI- IDs> and
  <BI- IDs>", "overwrote <IDs>", "amended <IDs>", "deleted <HI- IDs> and
  <BI- IDs>" (each only when it has IDs; runs of three or more as "<first>
  to <last>"), or "changed nothing"; <what> is "board <name>", "board update
  <name>", "part", "change", or "conversion; Hardware and PCB boards frozen
  at C-0xx".

OUTPUT AND EXIT
  Line 1: one JSON object (keys sorted), then a short text summary. Exit 0:
  the file was written. Exit 1: not written, every problem listed. Exit 2:
  could not run, with "could not run: <reason>" (and the usage after a bad
  argument): "name the step first: draft, part, change, convert, form or
  write", "<option> needs a value", "<option> is given twice", "unknown
  option <option> for <step>", "<step> needs <option>", "name exactly one
  record" (form: "name no record"), '--now is not "YYYY-MM-DD HH:MM"', '--id
  "<value>" is not an HI- ID', '--by "<value>" is not Owner or <AI name>
  (<model>)', "record_core.py is <version>; this script needs 2.6 or
  later", "the output file <path> exists already", "can't read the answers:
  <reason>", and the reading stops above. Text printed after line 1: for a
  draft, "draft written to <out>: <n> hardware item, <n> board part rows,
  <n> cards, <n> links", then "change: <text>" and "card <ID>: <reasons>"
  lines; for form, "form|copy box written to <out>, <n> bytes"; for write,
  "record written to <out>, <n> bytes; rows <IDs or none added>" and the
  Changelog line; for exit 1, one "not written: ..." line per problem.
"""

import datetime
import html
import json
import os
import re
import sys
import xml.etree.ElementTree as ET
import zipfile

# No __pycache__ beside the scripts (rules section 2 rule 20d).
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import record_core as core  # noqa: E402

__version__ = "1.1.2"
NAME = "hardware_add.py"
CORE_NEEDED = (2, 6)
USAGE = ('usage: python3 -I hardware_add.py draft --fzz "<board.fzz>" [--name "<upload name>"] [--path "<path>"] '
         '[--board "<old.fzz>"]... --data "<DATA folder>" --by "<who>" --out "<draft.json>" "<PROJECT_X.md>"\n'
         '       python3 -I hardware_add.py form --draft "<draft.json>" [--text] --out "<form>"\n'
         '       python3 -I hardware_add.py write --draft "<draft.json>" --answers "<answers.txt>" '
         '--out "<new PROJECT_X.md>" "<PROJECT_X.md>"\n'
         '       python3 -I hardware_add.py part --facts "<facts.json>" --data "<DATA folder>" --by "<who>" '
         '--out "<draft.json>" "<PROJECT_X.md>"\n'
         '       python3 -I hardware_add.py change --id HI-0xx --by "<who>" --out "<draft.json>" "<PROJECT_X.md>"\n'
         '       python3 -I hardware_add.py convert --board "<board.fzz>"... --data "<DATA folder>" --by "<who>" '
         '--out "<draft.json>" "<PROJECT_X.md>"')
DRAFT_KIND = "hardware_add board draft"
ITEM_COLUMNS = next(l.columns for l in core.TEMPLATE_LEDGERS if l.section == core.ITEMS_LEDGER)
PART_COLUMNS = next(l.columns for l in core.TEMPLATE_LEDGERS if l.section == core.BOARD_PARTS_LEDGER)
STATUS_WORDS = ("Planned", "Have but Waiting", "In use", "Removed")
BOARD_STATUS = "In use"
NONE = "none"
OVERRIDES_FILE = "Fritzing_Part_Overrides.md"
LOOKUP_FILE = "Fritzing_Part_ID_LookupTable.md"
DEFAULT_PATH = "N:\\_ELECTRONICS\\PCB\\%s\\%s"
COPPER_LAYERS = ("copper0", "copper1")
OUTLINE_LAYER = "board"
SKIP_IDS = ("wiremoduleid", "viamoduleid", "padmoduleid", "groundplanemoduleid", "copperblockermoduleid")
LABEL_PROPERTY = "part number"
LEFT_OUT = ("pin spacing", "voltagehigh")
_ALTERNATIVE = re.compile(r"[a-z ]+[0-9.]+mm", re.IGNORECASE)
VALUE_ORDER = ("resistance", "capacitance", "inductance", "voltage", "power")
UNITS = {"capacitance": "F", "inductance": "H", "voltage": "V", "power": "W"}
OHM = "\u03a9"
_UPLOAD_PREFIX = re.compile(r"[0-9a-fA-F]{8}-")
_BY = re.compile(r"Owner|[A-Z][A-Za-z0-9]* \([^()]+\)")
_NOW = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}")
_NUMBER = re.compile(r"[0-9]+")
_ANSWER = re.compile(r"((?:HI|BI)-[0-9]{3,}) (.+?) = (.*)")
_SAME_AS = re.compile(r"Same as (HI-[0-9]{3,})")
_HAND = re.compile(r"Hand-wired parts = (.*)")
# Columns the owner can change (rule 4o).
BOARD_EDITABLE = ("Part Title", "Part Description", "Part URL", "Status", "Notes")
CARD_EDITABLE = ("Part Title", "Part Type", "Part MFR Number", "Part Description", "Part Brand Name", "Part URL",
                 "Part Vendor Name", "Part Vendor Number", "Part Vendor URL", "Notes")
MAX_FZ_BYTES = 100 * 1024 * 1024


class Stop(Exception):
    """The run can't go on: (exit code, message)."""

    def __init__(self, code, message):
        Exception.__init__(self, message)
        self.code = code
        self.message = message


def squash(text):
    """Text compared ignoring case and spaces (rule 4j)."""
    return re.sub(r"\s+", "", text or "").casefold()


def natural(ref):
    """Sort key for designators: R2 before R10."""
    return [(0, int(part), "") if part.isdigit() else (1, 0, part.casefold())
            for part in re.findall(r"[0-9]+|[^0-9]+", ref)]


def id_runs(ids):
    """"HI-001 to HI-003, HI-005, HI-006" for a list of IDs of one prefix: a
    run of three or more is written "<first> to <last>"."""
    if not ids:
        return ""
    prefix = ids[0][:3]
    numbers = sorted(int(record_id[3:]) for record_id in ids)
    runs, start, last = [], numbers[0], numbers[0]
    for number in numbers[1:] + [None]:
        if number is not None and number == last + 1:
            last = number
            continue
        if last - start >= 2:
            runs.append("%s%03d to %s%03d" % (prefix, start, prefix, last))
        else:
            runs += ["%s%03d" % (prefix, number) for number in range(start, last + 1)]
        if number is not None:
            start = last = number
    return ", ".join(runs)


# ---------------------------------------------------------------------------
# Arguments
# ---------------------------------------------------------------------------

STEPS = {
    "draft": (("--fzz", "--name", "--path", "--data", "--by", "--out", "--now"), ("--board",), (), 1),
    "form": (("--draft", "--out"), (), ("--text",), 0),
    "write": (("--draft", "--answers", "--out", "--now"), (), (), 1),
    "part": (("--facts", "--data", "--by", "--out", "--now"), (), (), 1),
    "change": (("--id", "--by", "--out", "--now"), (), (), 1),
    "convert": (("--data", "--by", "--out", "--now"), ("--board",), (), 1),
}
NEEDED = {"draft": ("--fzz", "--data", "--by", "--out"), "form": ("--draft", "--out"),
          "write": ("--draft", "--answers", "--out"), "part": ("--facts", "--data", "--by", "--out"),
          "change": ("--id", "--by", "--out"), "convert": ("--data", "--by", "--out")}


def parse_args(args):
    """Return (step, options, paths, error)."""
    if not args or args[0] not in STEPS:
        return None, {}, [], "name the step first: draft, part, change, convert, form or write"
    step = args[0]
    single, repeated, flags, record_count = STEPS[step]
    options = dict((name, None) for name in single)
    options.update((name, []) for name in repeated)
    options.update((name, False) for name in flags)
    paths = []
    index = 1
    while index < len(args):
        arg = args[index]
        if arg in flags:
            options[arg] = True
            index += 1
            continue
        if arg in single or arg in repeated:
            if index + 1 >= len(args):
                return step, options, paths, "%s needs a value" % arg
            if arg in repeated:
                options[arg].append(args[index + 1])
            elif options[arg] is not None:
                return step, options, paths, "%s is given twice" % arg
            else:
                options[arg] = args[index + 1]
            index += 2
            continue
        if arg.startswith("--"):
            return step, options, paths, "unknown option %s for %s" % (arg, step)
        paths.append(arg)
        index += 1
    for name in NEEDED[step]:
        if options.get(name) in (None, []):
            return step, options, paths, "%s needs %s" % (step, name)
    if len(paths) != record_count:
        return step, options, paths, ("name exactly one record" if record_count else "name no record")
    if options.get("--now") is not None and not _NOW.fullmatch(options["--now"]):
        return step, options, paths, '--now is not "YYYY-MM-DD HH:MM"'
    if options.get("--id") is not None and not re.fullmatch(r"HI-[0-9]{3,}", options["--id"]):
        return step, options, paths, '--id "%s" is not an HI- ID' % options["--id"]
    if options.get("--by") is not None and not _BY.fullmatch(options["--by"]):
        return step, options, paths, '--by "%s" is not Owner or <AI name> (<model>)' % options["--by"]
    return step, options, paths, ""


# ---------------------------------------------------------------------------
# The clock
# ---------------------------------------------------------------------------

def _us_eastern_now(utc):
    """America/New_York from UTC by the US rules (second Sunday of March to
    first Sunday of November, 02:00 local), for a Python without zoneinfo
    data."""
    year = utc.year

    def nth_sunday(month, nth):
        day = datetime.datetime(year, month, 1)
        day += datetime.timedelta(days=(6 - day.weekday()) % 7)
        return day + datetime.timedelta(weeks=nth - 1)

    start = nth_sunday(3, 2) + datetime.timedelta(hours=7)   # 02:00 EST = 07:00 UTC
    end = nth_sunday(11, 1) + datetime.timedelta(hours=6)    # 02:00 EDT = 06:00 UTC
    naive = utc.replace(tzinfo=None)
    return naive + datetime.timedelta(hours=-4 if start <= naive < end else -5)


def clock(record, now):
    """"YYYY-MM-DD HH:MM" in the record's Time zone (rule 9)."""
    if now is not None:
        return now
    zone = record_header(record).get("Time zone", "").strip()
    utc = datetime.datetime.now(datetime.timezone.utc)
    try:
        import zoneinfo
        local = utc.astimezone(zoneinfo.ZoneInfo(zone)).replace(tzinfo=None)
    except Exception:  # noqa: BLE001 - no zone data on this computer
        if zone != "America/New_York":
            raise Stop(2, 'the clock can\'t be read in the record\'s Time zone "%s" here' % zone)
        local = _us_eastern_now(utc)
    return local.strftime("%Y-%m-%d %H:%M")


# ---------------------------------------------------------------------------
# The record
# ---------------------------------------------------------------------------

def record_header(record):
    """The Record header table as {key: value}."""
    header = {}
    section = next((s for s in record.sections(level=2) if s.title == "Record header"), None)
    for table in (section.tables()[:1] if section is not None else []):
        for row in table.rows:
            if len(row.cells) >= 2:
                header[core.visible_text(row.cells[0]).strip()] = row.cells[1].strip()
    return header


def read_project(path, convert=False):
    """Read a record and check this version can work on it: a converted
    record, or with convert, one still to convert."""
    try:
        record = core.read_record(path)
    except OSError as error:
        raise Stop(2, "can't read the file: %s" % (error.strerror or error))
    reason = core.why_not_a_record(record)
    if reason:
        raise Stop(2, reason)
    if core.template_version(record) is None:
        raise Stop(2, "the record has no Template key; Hardware items are in records built from the template")
    frozen = core.frozen_sections(record)
    old = [s.title for s in record.sections(level=2) if s.title in core.FROZEN_SECTIONS and s.title not in frozen]
    if convert:
        if not old or core.ledger_rows(record, core.ITEMS_LEDGER):
            raise Stop(2, "nothing to convert: the record has no ## Hardware or ## PCB boards that is not frozen, "
                       "or has Hardware items rows already (Record format rule 15c)")
        return record
    if old:
        raise Stop(2, "the record still has ## %s, not frozen: it is not converted; convert it first with "
                   "hardware_add.py convert (Record format rule 15c)" % " and ## ".join(old))
    return record


def used_numbers(record, prefix):
    """Every number of an ID with prefix the record defines or its Changelog
    names (a deleted ID is never used again, rule 5)."""
    numbers = set()
    for record_id in core.id_index(record):
        if record_id.startswith(prefix) and record_id[len(prefix):].isdigit():
            numbers.add(int(record_id[len(prefix):]))
    section = next((s for s in record.sections(level=2) if s.title == "Changelog"), None)
    for table in (section.tables()[:1] if section is not None else []):
        for row in table.rows:
            for record_id in core.changelog_named_ids(" | ".join(row.cells)):
                if record_id.startswith(prefix):
                    numbers.add(int(record_id[len(prefix):]))
    return numbers


def record_part_types(record):
    """{squashed Part Type: the record's first spelling}."""
    types = {}
    for row in core.ledger_rows(record, core.ITEMS_LEDGER):
        value = row["values"].get("Part Type", "")
        if value and value != NONE:
            types.setdefault(squash(value), value)
    return types


# ---------------------------------------------------------------------------
# DATA
# ---------------------------------------------------------------------------

def read_table(path, columns):
    """The rows of the first Markdown table of a DATA file, as dicts."""
    try:
        with open(path, "r", encoding="utf-8") as handle:
            text = handle.read()
    except OSError as error:
        raise Stop(2, "can't read %s: %s" % (path, error.strerror or error))
    record = core.parse_text(text, path)
    for _section, table in record.tables():
        names = [core.visible_text(cell).strip() for cell in table.header]
        if all(column in names for column in columns):
            return [dict((name, core.visible_text(row.cells[index]).strip() if index < len(row.cells) else "")
                         for index, name in enumerate(names)) for row in table.rows]
    raise Stop(2, "%s has no table with the columns %s" % (path, ", ".join(columns)))


def read_data(folder):
    """({squashed ID: Overrides row}, {squashed ID: lookup row})."""
    overrides = read_table(os.path.join(folder, OVERRIDES_FILE), ("Fritzing part ID", "Item", "Part Type"))
    lookup = read_table(os.path.join(folder, LOOKUP_FILE), ("Fritzing part ID", "Fritzing title", "Family",
                                                            "Part Type"))
    over = {}
    for row in overrides:
        over.setdefault(squash(row["Fritzing part ID"]), row)
    look = {}
    for row in lookup:
        look.setdefault(squash(row["Fritzing part ID"]), row)
    return over, look


# ---------------------------------------------------------------------------
# The .fzz
# ---------------------------------------------------------------------------

def upload_name(name):
    """The file name without a random upload prefix."""
    base = os.path.basename(name.replace("\\", "/"))
    return base[_UPLOAD_PREFIX.match(base).end():] if _UPLOAD_PREFIX.match(base) else base


def read_fzz(path):
    """Return (outlines, instances, fzp): outlines as [{property: value}];
    instances on the copper layers as dicts (id, ref, properties as a list
    of pairs); fzp as {squashed Fritzing ID: (title, family)} from the
    .fzp files in the .fzz. Logo and silkscreen instances are passed over
    by their Fritzing ID before anything else of them is read."""
    try:
        archive = zipfile.ZipFile(path)
    except (OSError, zipfile.BadZipFile) as error:
        raise Stop(2, "can't read the .fzz %s: %s" % (path, error))
    with archive:
        members = [info for info in archive.infolist() if info.filename.lower().endswith(".fz")
                   and "/" not in info.filename]
        if len(members) != 1:
            raise Stop(2, "the .fzz holds %d .fz files at its top; one is needed" % len(members))
        if members[0].file_size > MAX_FZ_BYTES:
            raise Stop(2, "the .fz file is over %d bytes" % MAX_FZ_BYTES)
        data = archive.read(members[0])
        fzp = {}
        for info in archive.infolist():
            found = re.fullmatch(r"part\.(.+)\.fzp", info.filename)
            if found and info.file_size <= MAX_FZ_BYTES:
                try:
                    root = ET.fromstring(_no_doctype(archive.read(info)))
                except ET.ParseError:
                    continue
                family = next((p.text or "" for p in root.iter("property") if p.get("name") == "family"), "")
                fzp[squash(found.group(1))] = ((root.findtext("title") or "").strip(), family.strip())
    try:
        root = ET.fromstring(_no_doctype(data))
    except ET.ParseError as error:
        raise Stop(2, "the .fz file is not XML that can be read: %s" % error)
    outlines, instances = [], []
    for instance in root.iter("instance"):
        module = instance.get("moduleIdRef", "")
        key = squash(module)
        if "logo" in key or "silkscreen" in key:
            continue
        pcb = instance.find("views/pcbView")
        layer = pcb.get("layer", "") if pcb is not None else ""
        if layer == OUTLINE_LAYER:
            outlines.append(dict((p.get("name", ""), p.get("value", "")) for p in instance.findall("property")))
            continue
        if layer not in COPPER_LAYERS or key in SKIP_IDS:
            continue
        instances.append({"id": module, "ref": (instance.findtext("title") or "").strip(),
                          "properties": [(p.get("name", ""), p.get("value", "")) for p in instance.findall("property")]})
    return outlines, instances, fzp


def _no_doctype(data):
    """Refuse XML with a DOCTYPE (no entity expansion from an upload)."""
    if b"<!DOCTYPE" in data[:4096].upper() or b"<!ENTITY" in data.upper():
        raise Stop(2, "the .fzz holds XML with a DOCTYPE or ENTITY; not read")
    return data


def board_size(outline):
    """("83.4 x 56.8 mm", "2") from an outline's properties."""
    try:
        width, height = float(outline.get("width", "")), float(outline.get("height", ""))
        size = "%.1f x %.1f mm" % (width, height)
    except ValueError:
        size = NONE
    return size, outline.get("layers", "").strip() or NONE


def value_problem(name, value):
    """The value test (rule 4j): None, or why the value gets a card."""
    unit = UNITS.get(name.casefold())
    if unit is None:
        return None
    if re.search(r"[0-9] ?[pnµmkM]?%s$" % unit, value):
        return None
    return ('%s "%s" does not end in %s with an optional prefix p, n, \u00b5, m, k or M' % (name, value, unit))


def part_facts(instance, over, look, fzp):
    """Everything the draft needs about one copper instance, or None when it
    is skipped (holes and jumpers)."""
    fid = instance["id"]
    key = squash(fid)
    looked = look.get(key, {})
    title, family = looked.get("Fritzing title", ""), looked.get("Family", "")
    if not title:
        title, family = fzp.get(key, ("", ""))
    if "hole" in key or "hole" in squash(title):
        return None
    if any("jumper" in squash(text) for text in (fid, title, family)):
        return None
    label_text = ""
    values, problems = [], []
    for name, value in instance["properties"]:
        lower = name.casefold().strip()
        if lower == LABEL_PROPERTY:
            label_text = value.strip()
            continue
        if lower in LEFT_OUT or _ALTERNATIVE.fullmatch(lower):
            continue
        value = value.strip()
        if lower == "resistance" and value and not value.endswith((OHM, "\u2126")):
            value += OHM
        problem = value_problem(lower, value)
        if problem:
            problems.append(problem)
        values.append((lower, value))
    values.sort(key=lambda pair: VALUE_ORDER.index(pair[0]) if pair[0] in VALUE_ORDER else len(VALUE_ORDER))
    mfr = NONE
    if label_text and " " not in label_text and (squash(label_text) in key or squash(label_text) in squash(title)):
        mfr = label_text
    label = NONE if mfr != NONE or not label_text else label_text
    overrides = over.get(key)
    item = overrides.get("Item", "").strip() if overrides else ""
    item = "" if squash(item) in ("", NONE) else item
    part_type = (overrides.get("Part Type", "").strip() if overrides else "") or looked.get("Part Type", "").strip()
    resistance = next((value for name, value in values if name == "resistance"), "")
    if item:
        part_title = item
    elif resistance:
        part_title = "%s Resistor" % resistance
    else:
        part_title = title or fid
    return {"ref": instance["ref"], "fritzing_id": fid, "title": part_title, "item": item, "mfr": mfr,
            "label": label, "values": values, "value_problems": problems, "part_type": part_type}


def identity(facts):
    """The key that makes two parts one item (rule 4j)."""
    if facts["item"]:
        return ("item", squash(facts["item"]))
    if facts["mfr"] != NONE:
        return ("mfr", squash(facts["mfr"]))
    return ("fritzing", squash(facts["fritzing_id"]), tuple(sorted((n, squash(v)) for n, v in facts["values"])),
            squash(facts["label"]))


# ---------------------------------------------------------------------------
# Step 1: the draft
# ---------------------------------------------------------------------------

def old_board_parts(record, boards, needed_board, cache, why="a link needs its values (Record format rule 4j)"):
    """({ref: instance}, fzp) of a board of the record, from its --board file."""
    if needed_board in cache:
        return cache[needed_board]
    wanted = squash(needed_board)
    path = next((given for given in boards if squash(upload_name(given)) == wanted), None)
    if path is None:
        raise Stop(2, "give the checkpoint copy of %s with --board: %s" % (needed_board, why))
    _outlines, instances, fzp = read_fzz(path)
    cache[needed_board] = dict((instance["ref"], instance) for instance in instances), fzp
    return cache[needed_board]


def link_existing(record, facts, boards, over, look, cache):
    """(HI- ID linked, or None; HI- ID for a "Same as" card, or None)."""
    items = core.ledger_rows(record, core.ITEMS_LEDGER)
    if facts["item"]:
        for row in items:
            if squash(row["values"].get("Part Title")) == squash(facts["item"]) and \
                    squash(row["values"].get("Fritzing ID")) == NONE:
                return row["id"], None
        return None, None
    if facts["mfr"] != NONE:
        for row in items:
            if squash(row["values"].get("Part MFR Number")) == squash(facts["mfr"]):
                return row["id"], None
    by_id = dict((row["id"], row) for row in items)
    parts = core.ledger_rows(record, core.BOARD_PARTS_LEDGER)
    same_as = None
    for row in items:
        if squash(row["values"].get("Fritzing ID")) != squash(facts["fritzing_id"]):
            continue
        uses = [part for part in parts if part["values"].get("Part ID") == row["id"]
                and squash(part["values"].get("Refs")) != NONE]
        if not uses:
            same_as = same_as or row["id"]
            continue
        for part in uses:
            board = by_id.get(part["values"].get("Board ID"))
            if board is None:
                continue
            instances, fzp = old_board_parts(record, boards, board["values"].get("Part MFR Number", ""), cache)
            ref = part["values"].get("Refs", "").split(",")[0].strip()
            if ref not in instances:
                continue
            old = part_facts(instances[ref], over, look, fzp)
            if old is not None and identity(old) == identity(facts):
                return row["id"], None
    return None, same_as


def blank_item(item_id, date, by):
    return dict((column, NONE) for column in ITEM_COLUMNS) | {"ID": item_id, "Date": date, "By": by}


def cell_value(raw):
    """A cell as written, as a value: "\\|" read as "|"."""
    return raw.strip().replace("\\|", "|")


def current_rows(record, title):
    """{ID: {column: value as written}} of a ledger (Hardware items cells are
    overwritten in place, rule 4l, so the text is the value)."""
    return dict((row["id"], dict((name, cell_value(raw)) for name, raw in row["cells"].items()))
                for row in core.ledger_rows(record, title))


class Drafter:
    """IDs, Part Types and items of one draft."""

    def __init__(self, record, options, over, look, date, by):
        self.record, self.options, self.over, self.look = record, options, over, look
        self.date, self.by = date, by
        self.types = record_part_types(record)
        hi_numbers, bi_numbers = used_numbers(record, "HI-"), used_numbers(record, "BI-")
        self.next = {"HI-": max(hi_numbers) + 1 if hi_numbers else 1, "BI-": max(bi_numbers) + 1 if bi_numbers else 1}
        self.cache, self.known = {}, {}
        self.items, self.cards, self.links = [], [], []

    def new_id(self, prefix):
        value = "%s%03d" % (prefix, self.next[prefix])
        self.next[prefix] += 1
        return value

    def part_type(self, value):
        """(Part Type in the record's spelling, or "ask"; True when asked)."""
        if squash(value) in ("", "ask"):
            return "ask", True
        return self.types.setdefault(squash(value), value), False

    def board_row(self, name, size, layers, path):
        stem = name[:-4]
        board = blank_item(self.new_id("HI-"), self.date, self.by)
        board.update({"Part Title": stem.replace("_", " "), "Part Type": core.BOARD_PART_TYPE,
                      "Part MFR Number": name,
                      "Part Description": "%s, %s layers; checked: the parts on the copper layers, read by %s %s; "
                                          "not checked: wiring and footprints" % (size, layers, NAME, __version__),
                      "Part URL": path or DEFAULT_PATH % (stem, name),
                      "Status": "", "Notes": "[V] %s, read %s" % (name, self.date)})
        return board

    def board_parts(self, instances, fzp, board_id, name):
        """Draft the items of one board's parts; return its BI- rows, no IDs."""
        groups, order = {}, []
        for instance in instances:
            facts = part_facts(instance, self.over, self.look, fzp)
            if facts is None:
                continue
            key = identity(facts)
            if key not in groups:
                groups[key] = {"facts": facts, "refs": [], "labels": {}}
                order.append(key)
            group = groups[key]
            group["refs"].append(facts["ref"])
            group["labels"].setdefault(facts["label"] if facts["item"] else NONE if facts["mfr"] != NONE else
                                       facts["label"], []).append(facts["ref"])
        order.sort(key=lambda key: natural(sorted(groups[key]["refs"], key=natural)[0]))
        parts = []
        for key in order:
            group = groups[key]
            facts = group["facts"]
            refs = sorted(group["refs"], key=natural)
            if key in self.known:
                linked, same_as = self.known[key], None
            else:
                linked, same_as = link_existing(self.record, facts, self.options["--board"], self.over, self.look,
                                                self.cache)
            if linked:
                item_id = linked
                self.links.append({"refs": refs, "item": linked})
            else:
                item_id = self.new_id("HI-")
                part_type, asked = self.part_type(facts["part_type"])
                reasons = []
                if asked:
                    reasons.append("Part Type is %s in the DATA files: pick one, or none"
                                   % ("ask" if squash(facts["part_type"]) == "ask" else "missing"))
                reasons += facts["value_problems"]
                if same_as:
                    reasons.append("Same as %s? It has the same Fritzing ID and is on no board, so its values can't "
                                   "be compared" % same_as)
                row = blank_item(item_id, self.date, self.by)
                row.update({"Part Title": facts["title"], "Part Type": part_type, "Part MFR Number": facts["mfr"],
                            "Part Description": ", ".join(value for _name, value in facts["values"]) or NONE,
                            "Status": BOARD_STATUS, "Fritzing ID": NONE if facts["item"] else facts["fritzing_id"],
                            "Notes": "[V] %s" % name})
                self.items.append({"row": row, "refs": refs})
                if reasons:
                    self.cards.append({"id": item_id, "reasons": reasons, "same_as": same_as})
                self.known[key] = item_id
            for label in sorted(group["labels"], key=lambda label: natural(sorted(group["labels"][label],
                                                                                    key=natural)[0])):
                label_refs = sorted(group["labels"][label], key=natural)
                parts.append({"ID": None, "Board ID": board_id, "Part ID": item_id, "Label": label,
                              "Qty": str(len(label_refs)), "Refs": ", ".join(label_refs)})
        parts.sort(key=lambda part: natural(part["Refs"].split(", ")[0]))
        return parts

    def number_parts(self, parts):
        for part in parts:
            part["ID"] = self.new_id("BI-")
            part.update({"Date": self.date, "Notes": NONE, "By": self.by})
        return parts


def images_named(record):
    """Every ID an Images and drawings row's For cell names (rule 4d)."""
    named = set()
    section = next((s for s in record.sections(level=2) if s.title == "Images and drawings"), None)
    for table in (section.tables()[:1] if section is not None else []):
        names = [core.visible_text(cell).strip() for cell in table.header]
        if "For" in names:
            for row in table.rows:
                if names.index("For") < len(row.cells):
                    named.update(match.group(0) for match in core._ID_TOKEN.finditer(row.cells[names.index("For")]))
    return named


def item_fate(record, deleted_parts, new_parts, kept_new_items=()):
    """(HI- IDs to delete, HI- IDs kept with Status Removed) once the BI-
    rows deleted_parts are gone and new_parts added (rule 4n)."""
    parts = current_rows(record, core.BOARD_PARTS_LEDGER)
    items = current_rows(record, core.ITEMS_LEDGER)
    used = set(row.get("Part ID") for record_id, row in parts.items() if record_id not in deleted_parts)
    used |= set(part["Part ID"] for part in new_parts) | set(kept_new_items)
    named = images_named(record)
    delete, removed = [], []
    for record_id in deleted_parts:
        part_id = parts.get(record_id, {}).get("Part ID")
        if part_id is None or part_id in used or part_id in delete or part_id in removed or part_id not in items:
            continue
        if squash(items[part_id].get("Part Type")) == squash(core.BOARD_PART_TYPE):
            continue
        (removed if part_id in named else delete).append(part_id)
    return sorted(delete), sorted(removed)


def draft_head(record, path, date, by):
    return {"kind": DRAFT_KIND, "script": NAME, "version": __version__,
            "record": {"name": os.path.basename(path), "sha256": record.sha256}, "date": date, "by": by}


def make_draft(path, options):
    """Build the draft dict for a board: a new one, or an update (rule 4n)."""
    record = read_project(path)
    name = upload_name(options["--name"] or options["--fzz"])
    if not name.lower().endswith(".fzz"):
        raise Stop(2, 'the board file name "%s" does not end in .fzz' % name)
    existing = next((row for row in core.ledger_rows(record, core.ITEMS_LEDGER)
                     if squash(row["values"].get("Part MFR Number")) == squash(name)), None)
    over, look = read_data(options["--data"])
    outlines, instances, fzp = read_fzz(options["--fzz"])
    problems = []
    if len(outlines) != 1:
        problems.append({"id": "board", "column": "Part Description",
                         "problem": "the .fzz has %d board outlines; one board per .fzz: which one is the board? "
                                    "(Record format rule 4m)" % len(outlines)})
        return record, None, problems
    date = clock(record, options["--now"])
    drafter = Drafter(record, options, over, look, date, options["--by"])
    size, layers = board_size(outlines[0])
    if existing is not None:
        return record, update_draft(record, path, options, drafter, existing, name, instances, fzp, size,
                                    layers), problems
    board = drafter.board_row(name, size, layers, options["--path"])
    parts = drafter.number_parts(drafter.board_parts(instances, fzp, board["ID"], name))
    items, cards, links = drafter.items, drafter.cards, drafter.links
    draft = draft_head(record, path, date, options["--by"])
    draft.update({"fzz": {"name": name, "sha256": file_sha256(options["--fzz"])},
                  "board": board, "items": items, "parts": parts, "cards": cards,
                  "links": links, "next": dict(drafter.next),
                  "part_types": sorted(set(drafter.types.values()), key=str.casefold)})
    draft["drafted"] = [board["ID"]] + [item["row"]["ID"] for item in items] + [part["ID"] for part in parts]
    return record, draft, problems


def update_draft(record, path, options, drafter, existing, name, instances, fzp, size, layers):
    """The draft of a board update (rule 4n): the new parts against the BI-
    rows of the board, with the old .fzz from the checkpoint for the values."""
    board_id = existing["id"]
    old_board_parts(record, options["--board"], name, drafter.cache,
                    "this is an update of %s; nothing is written until the old file is here (Record format rule 4n)"
                    % board_id)
    board = current_rows(record, core.ITEMS_LEDGER)[board_id]
    candidates = drafter.board_parts(instances, fzp, board_id, name)
    rows = current_rows(record, core.BOARD_PARTS_LEDGER)
    drawn = dict(((row["Part ID"], squash(row["Label"])), record_id) for record_id, row in rows.items()
                 if row.get("Board ID") == board_id and squash(row.get("Refs")) != NONE)
    start = core.amendment_rules_from(record)
    raw = dict((row["id"], row["cells"]) for row in core.ledger_rows(record, core.BOARD_PARTS_LEDGER))
    new_parts, amend, seen = [], [], set()
    for part in candidates:
        key = (part["Part ID"], squash(part["Label"]))
        record_id = drawn.get(key)
        if record_id is None:
            new_parts.append(part)
            continue
        seen.add(record_id)
        old_qty = core.visible_text(core.current_cell_value(raw[record_id]["Qty"], start)).strip()
        old_refs = core.visible_text(core.current_cell_value(raw[record_id]["Refs"], start)).strip()
        entry = dict((column, [old, part[column]]) for column, old in (("Qty", old_qty), ("Refs", old_refs))
                     if old != part[column])
        if entry:
            amend.append(dict(entry, id=record_id))
    delete = sorted(record_id for record_id in drawn.values() if record_id not in seen)
    drafter.number_parts(new_parts)
    delete_hi, removed = item_fate(record, delete, new_parts)
    changes = ["the board outline in the new file: %s, %s layers" % (size, layers)]
    changes += ["add %s: %s (%s)" % (item["row"]["ID"], item["row"]["Part Title"], ", ".join(item["refs"]))
                for item in drafter.items]
    changes += ["add %s: %s, Label %s, Qty %s, Refs %s" % (part["ID"], part["Part ID"], part["Label"], part["Qty"],
                                                         part["Refs"]) for part in new_parts]
    changes += ["delete %s: %s, Label %s, Refs %s" % (record_id, rows[record_id]["Part ID"], rows[record_id]["Label"],
                                                      rows[record_id]["Refs"]) for record_id in delete]
    changes += ["delete %s: %s, used by no board" % (record_id, current_rows(record, core.ITEMS_LEDGER)[record_id]
                                                     ["Part Title"]) for record_id in delete_hi]
    changes += ["keep %s with Status Removed: an Images and drawings row names it" % record_id for record_id in removed]
    changes += ["change %s by amendment: %s" % (entry["id"], ", ".join("%s %s to %s" % (column, entry[column][0],
                                                                                      entry[column][1])
                                                                   for column in ("Qty", "Refs") if column in entry))
                for entry in amend]
    draft = draft_head(record, path, drafter.date, drafter.by)
    draft.update({"step": "update", "title": "Board update %s" % name,
                  "fzz": {"name": name, "sha256": file_sha256(options["--fzz"])},
                  "board": board, "board_existing": True, "items": drafter.items, "parts": new_parts,
                  "cards": drafter.cards, "links": drafter.links, "amend": amend, "delete": delete,
                  "changes": changes, "next": dict(drafter.next),
                  "part_types": sorted(set(drafter.types.values()), key=str.casefold)})
    draft["drafted"] = [board_id] + [item["row"]["ID"] for item in drafter.items] + [p["ID"] for p in new_parts]
    return draft


PART_EDITABLE = CARD_EDITABLE + ("Status", "Fritzing ID")
FACT_COLUMNS = ("Part Title", "Part Type", "Part MFR Number", "Part Description", "Part Brand Name", "Part URL",
                "Part Vendor Name", "Part Vendor Number", "Part Vendor URL", "Fritzing ID")
NOT_APPLY = ("unbranded", "doesnotapply")


def read_facts(path):
    """The facts JSON of AIUPR - ADD HARDWARE (section 2 rule 12a)."""
    try:
        with open(path, "r", encoding="utf-8") as handle:
            facts = json.load(handle)
    except (OSError, ValueError) as error:
        raise Stop(2, "can't read the facts %s: %s" % (path, error))
    if not isinstance(facts, dict) or not isinstance(facts.get("owner_text"), str) or \
            not isinstance(facts.get("facts", []), list) or not isinstance(facts.get("page_read", False), bool):
        raise Stop(2, 'the facts file needs "owner_text" (text), "page_read" (true or false) and "facts" (a list)')
    for fact in facts.get("facts", []):
        if not isinstance(fact, dict) or fact.get("column") not in FACT_COLUMNS or \
                not isinstance(fact.get("value"), str) or not isinstance(fact.get("source"), str) or \
                not fact["source"].strip():
            raise Stop(2, 'each fact is {"column": one of %s, "value": text, "source": text}: %s'
                       % (", ".join(FACT_COLUMNS), json.dumps(fact, ensure_ascii=False)[:120]))
    return facts


def make_part_draft(path, options):
    """A part not on a board (AIUPR - ADD HARDWARE; rules 4g, 4j and 4o)."""
    record = read_project(path)
    facts = read_facts(options["--facts"])
    over, look = read_data(options["--data"])
    date = clock(record, options["--now"])
    drafter = Drafter(record, options, over, look, date, options["--by"])
    values = {}
    for fact in facts.get("facts", []):
        value = " ".join(fact["value"].split())
        values[fact["column"]] = NONE if squash(value) in NOT_APPLY or not value else value
    fid = values.get("Fritzing ID", NONE)
    if "Part Type" not in values and fid != NONE:
        overrides, looked = over.get(squash(fid), {}), look.get(squash(fid), {})
        values["Part Type"] = (overrides.get("Part Type", "").strip() or looked.get("Part Type", "").strip()
                               or "ask")
    read = facts.get("read") if isinstance(facts.get("read"), str) and _NOW.fullmatch(facts.get("read", "")) else date
    sources = list(dict.fromkeys(fact["source"].strip() for fact in facts.get("facts", [])))
    notes = "; ".join("[V] %s, read %s" % (source, read) for source in sources)
    if not facts.get("page_read", False):
        notes = "From the owner's form, %s; shop page not readable%s" % (date[:10], "; " + notes if notes else "")
    mfr, vendor = values.get("Part MFR Number", NONE), (values.get("Part Vendor Name", NONE),
                                                        values.get("Part Vendor Number", NONE))
    match = None
    for record_id, row in current_rows(record, core.ITEMS_LEDGER).items():
        if mfr != NONE and squash(row.get("Part MFR Number")) == squash(mfr):
            match, how = (record_id, row), "the same Part MFR Number"
            break
        if mfr == NONE and fid == NONE and NONE not in vendor and \
                (squash(row.get("Part Vendor Name")), squash(row.get("Part Vendor Number"))) == \
                (squash(vendor[0]), squash(vendor[1])):
            match, how = (record_id, row), "the same Part Vendor Name and Part Vendor Number"
            break
    draft = draft_head(record, path, date, options["--by"])
    if match is not None:
        record_id, row = match
        row = dict(row)
        for column, value in values.items():
            if column == "Part Type" and squash(value) == "ask":
                continue
            row[column] = value
        if notes:
            row["Notes"] = notes if squash(row["Notes"]) == NONE else row["Notes"] + "; " + notes
        card = {"id": record_id, "existing": True, "row": row, "editable": list(PART_EDITABLE), "status_pick": True,
                "reasons": ["The same product as %s (%s): the values below overwrite it; Notes is only added to"
                            % (record_id, how)]}
        draft.update({"step": "part", "title": "Part: %s" % row["Part Title"], "items": [], "parts": [],
                      "cards": [card], "links": [], "next": dict(drafter.next), "drafted": [record_id],
                      "part_types": sorted(set(drafter.types.values()), key=str.casefold)})
        return record, draft, []
    row = blank_item(drafter.new_id("HI-"), date, options["--by"])
    row.update(values)
    if "Part Title" not in values:
        lines = facts["owner_text"].strip().splitlines()
        row["Part Title"] = " ".join(lines[0].split())[:200] if lines else NONE
    part_type = row["Part Type"]
    if squash(part_type) not in (NONE, "", "ask"):
        row["Part Type"] = drafter.part_type(part_type)[0]
    row.update({"Status": "", "Notes": notes or NONE})
    reasons = ["A part on no board: check every value before it is written"]
    if squash(row["Part Type"]) == "ask":
        reasons.append("Part Type is ask in the DATA files: pick one, or none")
    card = {"id": row["ID"], "editable": list(PART_EDITABLE), "status_pick": True, "reasons": reasons}
    draft.update({"step": "part", "title": "Part: %s" % row["Part Title"], "items": [{"row": row, "refs": []}],
                  "parts": [], "cards": [card], "links": [], "next": dict(drafter.next), "drafted": [row["ID"]],
                  "part_types": sorted(set(drafter.types.values()), key=str.casefold)})
    return record, draft, []


def make_change_draft(path, options):
    """Change a Hardware items row (rule 4l): the form of one row."""
    record = read_project(path)
    rows = current_rows(record, core.ITEMS_LEDGER)
    record_id = options["--id"]
    if record_id not in rows:
        raise Stop(2, "%s is not a Hardware items row of this record" % record_id)
    row = rows[record_id]
    board = squash(row.get("Part Type")) == squash(core.BOARD_PART_TYPE)
    editable = [column for column in PART_EDITABLE if not (board and column in ("Part Type", "Part MFR Number",
                                                                                 "Fritzing ID"))]
    card = {"id": record_id, "existing": True, "row": row, "editable": editable, "status_pick": True,
            "reasons": ["Change any value; Notes is only added to (Record format rule 4l)"]}
    date = clock(record, options["--now"])
    draft = draft_head(record, path, date, options["--by"])
    draft.update({"step": "change", "title": "Change %s" % record_id, "items": [], "parts": [], "cards": [card],
                  "links": [], "drafted": [record_id], "next": {},
                  "part_types": sorted(set(record_part_types(record).values()), key=str.casefold)})
    return record, draft, []


NOT_RECORDED = ("none", "none none", "not recorded")


def old_maker(value):
    """(Part Brand Name, Part MFR Number, True when the value needs the
    owner's check) from an old Maker / part number cell: only the AIUPR-1.48
    form "<maker> `<number>`" is split; a word for not known gives none and
    none; any other value goes whole to Part Brand Name (Thermocouple_Reader
    REQ-001)."""
    cut = core.split_maker_part(value)
    if cut is not None and cut[2]:
        return (" ".join(core.visible_text(cut[0]).split()) or NONE,
                " ".join(core.visible_text(cut[1]).split()) or NONE, False)
    whole = " ".join(core.visible_text(value).split())
    if not whole or whole.casefold() in NOT_RECORDED or core._not_known(whole):
        return NONE, NONE, False
    return whole, NONE, True


def make_convert_draft(path, options):
    """Convert a record (rule 15c): every PCB- board from its .fzz, then the
    HW- rows; the old sections frozen at the conversion's save."""
    record = read_project(path, convert=True)
    over, look = read_data(options["--data"])
    pcb = []
    section = next((s for s in record.sections(level=2) if s.title == "PCB boards"), None)
    start = core.amendment_rules_from(record)
    for table in (section.tables()[:1] if section is not None else []):
        names = [core.visible_text(cell).strip() for cell in table.header]
        for row in table.rows:
            cells = dict((name, row.cells[index]) for index, name in enumerate(names) if index < len(row.cells))
            pcb.append({"id": core.visible_text(row.cells[0]).strip(),
                        "file": os.path.basename(core.visible_text(core.current_cell_value(cells.get("File", ""),
                                                                                             start)).strip()),
                        "state": core.current_cell_state(cells.get("State", ""))})
    missing = [board["file"] for board in pcb
               if not any(squash(upload_name(given)) == squash(board["file"]) for given in options["--board"])]
    if missing:
        raise Stop(2, "give every board .fzz of the record with --board; missing: %s (Record format rule 15c)"
                   % ", ".join(missing))
    date = clock(record, options["--now"])
    drafter = Drafter(record, options, over, look, date, options["--by"])
    problems, boards, parts, by_pcb = [], [], [], {}
    for entry in pcb:
        path_given = next(given for given in options["--board"] if squash(upload_name(given)) == squash(entry["file"]))
        outlines, instances, fzp = read_fzz(path_given)
        if len(outlines) != 1:
            problems.append({"id": entry["id"], "column": "File", "problem": "%s has %d board outlines; one board per "
                             ".fzz: which one is the board? (Record format rule 4m)" % (entry["file"], len(outlines))})
            continue
        size, layers = board_size(outlines[0])
        name = upload_name(entry["file"])
        board = drafter.board_row(name, size, layers, None)
        word = core._state_word(entry["state"], [old for old, _new in core.BOARD_MATCH])
        board["Status"] = dict(core.BOARD_MATCH).get(word, "")
        board["Notes"] += "; was %s" % entry["id"]
        boards.append(board)
        by_pcb[entry["id"]] = board
        parts.append(drafter.board_parts(instances, fzp, board["ID"], name))
    if problems:
        return record, None, problems
    components = [item["row"] for item in drafter.items]
    by_mfr = dict((squash(row["Part MFR Number"]), row) for row in components if row["Part MFR Number"] != NONE)
    for info in core.hardware_row_infos(record):
        values = dict((column, " ".join(core.visible_text(value).split())) for column, value in info["values"].items())
        state = core._state_word(info["state"], core.HARDWARE_STATES_1_50)
        own = re.match(r"(PCB-[0-9]{3,})(?![\w-])", values.get("Part", ""))
        if own and own.group(1) in by_pcb:
            by_pcb[own.group(1)]["Notes"] += "; was %s" % info["id"]
            continue
        maker, number, plain = old_maker(info["values"].get("Maker / part number", ""))
        if number != NONE and squash(number) in by_mfr:
            by_mfr[squash(number)]["Notes"] += "; was %s" % info["id"]
            continue
        row = blank_item(drafter.new_id("HI-"), date, options["--by"])
        shop = core.split_shop(info["values"].get("Source", ""))
        vendor, source = ((NONE, NONE, NONE), values.get("Source", ""))
        if shop is not None:
            items_found, source = shop
            if items_found:
                vendor = tuple(core.visible_text(part).strip() or NONE for part in items_found[0])
            source = " ".join(core.visible_text(source).split())
        description = "%s; Where: %s; Power: %s" % (values.get("What it does", ""), values.get("Where", ""),
                                                    values.get("Power", ""))
        if len(description) > core.LONG_CELL_CHARS:
            description = values.get("What it does", "") or NONE
        notes = "was %s%s" % (info["id"], "; " + source if source and source != NONE else "")
        if len(notes.replace("|", "\\|")) > core.LONG_CELL_CHARS:
            notes = "was %s; its Source is in the frozen Hardware row" % info["id"]
        row.update({"Part Title": values.get("Part", "") or NONE, "Part MFR Number": number or NONE,
                    "Part Brand Name": maker or NONE, "Part Description": description or NONE,
                    "Part Vendor Name": vendor[0], "Part Vendor Number": vendor[1], "Part Vendor URL": vendor[2],
                    "Status": state, "Notes": notes})
        drafter.items.append({"row": row, "refs": []})
        reasons, card = [], {"id": row["ID"]}
        if components:
            reasons.append("%s matched no board part by maker number: is it one of them? Pick its HI- ID, or none to "
                           "keep it as its own item" % info["id"])
            card["choices"] = [NONE] + [component["ID"] for component in components]
            card["was"] = info["id"]
        if plain:
            reasons.append('%s\'s Maker / part number "%s" is not in the AIUPR-1.48 form: check Part Brand Name and '
                           "Part MFR Number" % (info["id"], maker))
        if not state:
            reasons.append("%s's State has no Status word: pick one" % info["id"])
            card["status_pick"] = True
        long_cells = [column for column in ITEM_COLUMNS if len(row[column].replace("|", "\\|")) > core.LONG_CELL_CHARS]
        reasons += ["%s is over %d characters: shorten it" % (column, core.LONG_CELL_CHARS) for column in long_cells]
        if reasons:
            card["reasons"] = reasons
            card["editable"] = list(PART_EDITABLE)
            drafter.cards.append(card)
    all_parts = []
    for board_parts in parts:
        all_parts += drafter.number_parts(board_parts)
    frozen = core.next_id(record, "C-")
    draft = draft_head(record, path, date, options["--by"])
    draft.update({"step": "convert", "title": "Conversion of %s" % os.path.basename(path), "boards": boards,
                  "items": drafter.items, "parts": all_parts, "cards": drafter.cards, "links": drafter.links,
                  "frozen": frozen, "next": dict(drafter.next),
                  "part_types": sorted(set(drafter.types.values()), key=str.casefold)})
    draft["drafted"] = ([board["ID"] for board in boards] + [item["row"]["ID"] for item in drafter.items]
                        + [part["ID"] for part in all_parts])
    return record, draft, []


def file_sha256(path):
    import hashlib
    with open(path, "rb") as handle:
        return hashlib.sha256(handle.read()).hexdigest()


# ---------------------------------------------------------------------------
# Step 2: the form and the copy box (rule 4o)
# ---------------------------------------------------------------------------

def board_rows(draft):
    return ([draft["board"]] if draft.get("board") else []) + list(draft.get("boards", []))


def form_fields(draft):
    """[(ID, column, value, editable, kind)] in form order; kind is "status",
    "fixed", "same", "choice", "parttype" or "text"."""
    fields = []
    for board in board_rows(draft):
        for column in ITEM_COLUMNS:
            if column in ("ID", "Date", "By"):
                fields.append((board["ID"], column, board[column], False, "fixed"))
            elif column == "Status":
                fields.append((board["ID"], column, board[column], True, "status"))
            else:
                fields.append((board["ID"], column, board[column], column in BOARD_EDITABLE, "text"))
    by_id = dict((item["row"]["ID"], item["row"]) for item in draft["items"])
    for card in draft["cards"]:
        row = card.get("row") or by_id[card["id"]]
        editable = card.get("editable", CARD_EDITABLE)
        for column in ITEM_COLUMNS:
            if column == "Status" and card.get("status_pick"):
                fields.append((card["id"], column, row[column], True, "status"))
            elif column in editable and column not in ("ID", "Date", "By"):
                fields.append((card["id"], column, row[column], True, "parttype" if column == "Part Type" else "text"))
            else:
                fields.append((card["id"], column, row[column], False, "fixed"))
        if card.get("same_as"):
            fields.append((card["id"], "Same as %s" % card["same_as"], "", True, "same"))
        if card.get("choices"):
            fields.append((card["id"], "Same as", "", True, "choice"))
    return fields


def draft_title(draft):
    return draft.get("title") or "Board %s" % draft["fzz"]["name"]


def copy_box(draft):
    """The copy box: one "<ID> <column> = <value>" line per field the owner
    can change; card reasons as "#" lines."""
    subject = draft["fzz"]["name"] if "title" not in draft else draft["title"]
    lines = ["# %s form for %s, drafted %s. Edit the values after \" = \" and send every line back."
             % (NAME, subject, draft["date"])]
    lines += ["# change: %s" % change for change in draft.get("changes", [])]
    reasons = dict((card["id"], card["reasons"]) for card in draft["cards"])
    choices = dict((card["id"], card["choices"]) for card in draft["cards"] if card.get("choices"))
    shown = set()
    for record_id, column, value, editable, kind in form_fields(draft):
        if record_id in reasons and record_id not in shown:
            shown.add(record_id)
            lines += ["# %s card: %s" % (record_id, reason) for reason in reasons[record_id]]
        if not editable:
            continue
        if kind == "status" and value not in STATUS_WORDS:
            value = " | ".join(STATUS_WORDS)
            lines.append("# %s Status: keep one of the four words" % record_id)
        if kind == "same":
            value = "Yes | No"
            lines.append("# %s: keep Yes or No" % record_id)
        if kind == "choice":
            value = " | ".join(choices[record_id])
            lines.append("# %s: keep one" % record_id)
        lines.append("%s %s = %s" % (record_id, column, value))
    if draft.get("step") == "update":
        lines.append("# Hand-wired parts: none, or one line each: Same as HI-0xx, New: <name>, or Remove HI-0xx")
    lines.append("Hand-wired parts = none")
    return "\n".join(lines) + "\n"


FORM_STYLE = """body{font-family:system-ui,sans-serif;margin:16px;max-width:980px}
fieldset{margin:12px 0;border:1px solid #999;border-radius:6px}legend{font-weight:600}
label{display:grid;grid-template-columns:190px 1fr;gap:8px;margin:4px 0;align-items:center}
input,select,textarea{font:inherit;padding:3px}input[readonly]{background:#eee;border:1px solid #ccc}
.changed{outline:2px solid #d80}.reason{color:#a00;margin:4px 0}table{border-collapse:collapse;font-size:90%}
td,th{border:1px solid #bbb;padding:2px 6px;text-align:left}pre{white-space:pre-wrap;background:#f4f4f4;padding:8px}
button{margin:6px 6px 0 0;padding:4px 12px}"""

FORM_SCRIPT = """const fields=[...document.querySelectorAll('[data-col]')];
function mark(){for(const f of fields){f.classList.toggle('changed',f.value!==f.dataset.start);}}
function lines(){const out=[];const changed=[];for(const f of fields){if(f.readOnly||f.disabled)continue;
let v=f.value.trim();if(v==='')v='none';const name=f.dataset.id+' '+f.dataset.col;
if(f.value!==f.dataset.start)changed.push(name);out.push(name+' = '+v);}
let hw=document.getElementById('hand').value.split('\\n').map(s=>s.trim()).filter(s=>s);if(!hw.length)hw=['none'];
for(const h of hw)out.push('Hand-wired parts = '+h);
return 'Changed: '+(changed.length?changed.join(', '):'none')+'\\n'+out.join('\\n');}
function send(){const t=lines();document.getElementById('out').textContent=t;
if(typeof window.sendPrompt==='function'){window.sendPrompt(t);}else if(navigator.clipboard){navigator.clipboard.writeText(t);}}
function copyAll(){const t=lines();document.getElementById('out').textContent=t;if(navigator.clipboard)navigator.clipboard.writeText(t);}
function reset(){for(const f of fields)f.value=f.dataset.start;document.getElementById('hand').value='none';mark();
document.getElementById('out').textContent='';}
for(const f of fields)f.addEventListener('input',mark);"""


def form_html(draft):
    """The web form (rule 4o), with the copy box below it."""
    esc = html.escape
    reasons = dict((card["id"], card["reasons"]) for card in draft["cards"])
    choices = dict((card["id"], card["choices"]) for card in draft["cards"] if card.get("choices"))
    boards = set(board["ID"] for board in board_rows(draft))
    types = draft.get("part_types", [])
    title = draft_title(draft)
    out = ["<!DOCTYPE html>", '<html lang="en"><head><meta charset="utf-8">',
           "<title>%s</title><style>%s</style></head><body>" % (esc(title), FORM_STYLE),
           "<h1>%s</h1>" % esc(title),
           "<p>Made by %s %s from the draft of %s. ID, Date and By are set by the script.</p>"
           % (NAME, __version__, esc(draft["date"])),
           '<datalist id="types">%s</datalist>' % "".join('<option value="%s">' % esc(t) for t in types + [NONE])]
    if draft.get("changes"):
        out.append("<h2>Rows to be added, deleted or changed</h2><ul>%s</ul>"
                   % "".join("<li>%s</li>" % esc(change) for change in draft["changes"]))
    current = None
    for record_id, column, value, editable, kind in form_fields(draft):
        if record_id != current:
            if current is not None:
                out.append("</fieldset>")
            current = record_id
            legend = "The board's own row" if record_id in boards else "Card"
            out.append("<fieldset><legend>%s: %s</legend>" % (legend, esc(record_id)))
            out += ['<p class="reason">%s</p>' % esc(reason) for reason in reasons.get(record_id, [])]
        attrs = 'data-id="%s" data-col="%s"' % (esc(record_id), esc(column))
        if kind == "status":
            options = "".join('<option%s>%s</option>' % (" selected" if word == value else "", esc(word))
                              for word in STATUS_WORDS)
            start = value if value in STATUS_WORDS else ""
            if not start:
                options = '<option value="" selected>pick one</option>' + options
            out.append('<label>%s<select %s data-start="%s">%s</select></label>' % (esc(column), attrs, esc(start),
                                                                                    options))
        elif kind == "same":
            out.append('<label>%s?<select %s data-start=""><option value="" selected>pick one</option>'
                       "<option>Yes</option><option>No</option></select></label>" % (esc(column), attrs))
        elif kind == "choice":
            out.append('<label>%s<select %s data-start=""><option value="" selected>pick one</option>%s</select>'
                       "</label>" % (esc(column), attrs, "".join("<option>%s</option>" % esc(choice)
                                                                  for choice in choices[record_id])))
        elif not editable:
            out.append('<label>%s<input %s value="%s" data-start="%s" readonly></label>'
                       % (esc(column), attrs if column != "Status" else 'data-fixed="1"', esc(value), esc(value)))
        else:
            extra = ' list="types"' if kind == "parttype" else ""
            out.append('<label>%s<input %s value="%s" data-start="%s"%s></label>'
                       % (esc(column), attrs, esc(value), esc(value), extra))
    if current is not None:
        out.append("</fieldset>")
    out.append('<fieldset><legend>Hand-wired parts</legend><p>none, or one line each: Same as HI-0xx, or New: '
               '&lt;name&gt;%s</p><textarea id="hand" rows="3" cols="60">none</textarea></fieldset>'
               % (", or Remove HI-0xx" if draft.get("step") == "update" else ""))
    out.append('<button onclick="send()">Send edits</button><button onclick="copyAll()">Copy</button>'
               '<button onclick="reset()">Reset</button><pre id="out"></pre>')
    added = [item["row"] for item in draft["items"] if item["row"]["ID"] not in reasons]
    out.append("<h2>Rows added with no card</h2><table><tr>%s</tr>" % "".join(
        "<th>%s</th>" % esc(column) for column in ("ID", "Part Title", "Part Type", "Part Description",
                                                   "Fritzing ID")))
    for row in added:
        out.append("<tr>%s</tr>" % "".join("<td>%s</td>" % esc(row[column]) for column in
                                            ("ID", "Part Title", "Part Type", "Part Description", "Fritzing ID")))
    out.append("</table>")
    for link in draft["links"]:
        out.append("<p>%s linked to %s, with no card.</p>" % (esc(", ".join(link["refs"])), esc(link["item"])))
    out.append("<h2>PCB board parts</h2><table><tr>%s</tr>" % "".join("<th>%s</th>" % esc(c) for c in
                                                                      ("ID", "Board ID", "Part ID", "Label", "Qty",
                                                                       "Refs")))
    for part in draft["parts"]:
        out.append("<tr>%s</tr>" % "".join("<td>%s</td>" % esc(part[c]) for c in
                                            ("ID", "Board ID", "Part ID", "Label", "Qty", "Refs")))
    out.append("</table><h2>Copy box</h2><pre>%s</pre>" % esc(copy_box(draft)))
    out.append("<script>%s</script></body></html>" % FORM_SCRIPT)
    return "\n".join(out) + "\n"


# ---------------------------------------------------------------------------
# Step 3: write
# ---------------------------------------------------------------------------

def read_draft(path):
    try:
        with open(path, "r", encoding="utf-8") as handle:
            draft = json.load(handle)
    except (OSError, ValueError) as error:
        raise Stop(2, "can't read the draft %s: %s" % (path, error))
    if not isinstance(draft, dict) or draft.get("kind") != DRAFT_KIND:
        raise Stop(2, "%s is not a %s draft" % (path, NAME))
    return draft


def apply_answers(draft, text, problems):
    """Return (rows on the form by ID, same-as answers, choice answers,
    hand-wired lines)."""
    rows = dict((board["ID"], dict(board)) for board in board_rows(draft))
    rows.update((item["row"]["ID"], dict(item["row"])) for item in draft["items"])
    cards = dict((card["id"], card) for card in draft["cards"])
    rows.update((card["id"], dict(card["row"])) for card in draft["cards"] if card.get("row"))
    editable = dict((record_id, BOARD_EDITABLE) for record_id in (board["ID"] for board in board_rows(draft)))
    for card in draft["cards"]:
        editable[card["id"]] = tuple(card.get("editable", CARD_EDITABLE)) + (("Status",) if card.get("status_pick")
                                                                              else ())
    drafted = set(draft["drafted"])
    same, chosen, hand = {}, {}, []
    for number, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#") or line.startswith("Changed:"):
            continue
        found = _HAND.fullmatch(line)
        if found:
            hand.append(found.group(1).strip())
            continue
        found = _ANSWER.fullmatch(line)
        if not found:
            problems.append({"id": "line %d" % number, "column": "", "problem": 'not "<ID> <column> = <value>": %s'
                             % line[:80]})
            continue
        record_id, column, value = found.group(1), found.group(2).strip(), found.group(3).strip()
        if record_id not in drafted:
            problems.append({"id": record_id, "column": column, "problem": "not an ID of this draft; IDs come from "
                             "the draft only (Record format rule 4i)"})
            continue
        card = cards.get(record_id)
        same_column = _SAME_AS.fullmatch(column)
        if same_column:
            if card is None or card.get("same_as") != same_column.group(1):
                problems.append({"id": record_id, "column": column, "problem": "this draft asks no such question"})
            elif value.casefold() not in ("yes", "no"):
                problems.append({"id": record_id, "column": column, "problem": 'answer Yes or No, not "%s"' % value})
            else:
                same[record_id] = value.casefold() == "yes"
            continue
        if column == "Same as" and card is not None and card.get("choices"):
            if value not in card["choices"]:
                problems.append({"id": record_id, "column": column, "problem": "pick one of: %s"
                                 % ", ".join(card["choices"])})
            else:
                chosen[record_id] = value
            continue
        row = rows.get(record_id)
        if row is None or column not in ITEM_COLUMNS:
            problems.append({"id": record_id, "column": column, "problem": "not a column the owner can change here"})
            continue
        if column not in editable.get(record_id, ()):
            if value != row[column]:
                problems.append({"id": record_id, "column": column, "problem": "can't be changed on this form"})
            continue
        if not value:
            problems.append({"id": record_id, "column": column, "problem": "is empty; write none"})
            continue
        if column == "Part Type" and (core._not_known(value) or squash(value) == NONE):
            value = NONE
        row[column] = value
    return rows, same, chosen, hand


def check_rows(draft, rows, same, chosen, types, problems):
    """The checks of the rows before writing."""
    for board in board_rows(draft):
        if rows[board["ID"]]["Status"] not in STATUS_WORDS:
            problems.append({"id": board["ID"], "column": "Status", "problem": "pick one of: %s"
                             % ", ".join(STATUS_WORDS)})
    existing = set(card["id"] for card in draft["cards"] if card.get("existing"))
    if draft.get("board_existing"):
        existing.add(draft["board"]["ID"])
    for card in draft["cards"]:
        row = rows[card["id"]]
        if squash(row["Part Type"]) == "ask":
            problems.append({"id": card["id"], "column": "Part Type", "problem": "still ask: pick a Part Type, or none"})
        if card.get("same_as") and card["id"] not in same:
            problems.append({"id": card["id"], "column": "Same as %s" % card["same_as"], "problem": "answer Yes or No"})
        if card.get("choices") and card["id"] not in chosen:
            problems.append({"id": card["id"], "column": "Same as", "problem": "pick one of: %s"
                             % ", ".join(card["choices"])})
        if card.get("status_pick") and row["Status"] not in STATUS_WORDS:
            problems.append({"id": card["id"], "column": "Status", "problem": "pick one of: %s"
                             % ", ".join(STATUS_WORDS)})
    for record_id, row in rows.items():
        if row["Part Type"] not in (NONE, core.BOARD_PART_TYPE) and squash(row["Part Type"]) != "ask":
            row["Part Type"] = types.setdefault(squash(row["Part Type"]), row["Part Type"])
        for column in ITEM_COLUMNS:
            value = row[column]
            if not value.strip() and column != "Status":
                problems.append({"id": row["ID"], "column": column, "problem": "is empty; write none"})
            elif len(value.replace("|", "\\|")) > core.LONG_CELL_CHARS and not (column == "Notes" and
                                                                                record_id in existing):
                problems.append({"id": row["ID"], "column": column, "problem": "is %d characters; a cell holds at "
                                 "most %d" % (len(value), core.LONG_CELL_CHARS)})


def table_line(columns, row):
    return "| %s |" % " | ".join(row[column].replace("|", "\\|") for column in columns)


def insert_rows(lines, title, columns, rows):
    """Lines with rows added at the end of ## title's table; the section or
    its table is made when missing (template order)."""
    if not rows:
        return lines
    text = "\n".join(lines) + "\n"
    record = core.parse_text(text, "")
    new = [table_line(columns, row) for row in rows]
    section = next((s for s in record.sections(level=2) if s.title == title), None)
    header = ["| %s |" % " | ".join(columns), "|" + "---|" * len(columns)]
    if section is not None:
        tables = section.tables()
        if tables:
            return lines[:tables[0].last_line] + new + lines[tables[0].last_line:]
        block = next((b for b in section.blocks if core._is_none_line(b)), None)
        if block is not None:
            return lines[:block.first_line - 1] + header + new + lines[block.last_line:]
        return lines[:section.line] + [""] + header + new + lines[section.line:]
    order = [name for name, _needed in core.SECTION_NAMES_TEMPLATE]
    place = order.index(title)
    after = next((s for s in record.sections(level=2) if s.title in order and order.index(s.title) > place), None)
    at = after.line - 1 if after is not None else len(lines)
    return lines[:at] + ["## %s" % title, ""] + header + new + [""] + lines[at:]


def add_to_notes_block(lines, record_id, text):
    """Lines with text added at the end of ### <ID> notes under Hardware
    items, the block made in ID order when missing (rules 4l and 10)."""
    record = core.parse_text("\n".join(lines) + "\n", "")
    section = next(s for s in record.sections(level=2) if s.title == core.ITEMS_LEDGER)
    block = next((child for child in section.children if child.title.strip() == "%s notes" % record_id), None)
    if block is not None:
        end = block.last_line
        while end > block.line and not lines[end - 1].strip():
            end -= 1
        return lines[:end] + ["", text] + lines[end:]
    number = int(record_id[3:])
    later = next((child for child in section.children if core._NOTES_HEADING.fullmatch(child.title.strip())
                  and child.title.startswith("HI-") and int(child.title[3:].split()[0]) > number), None)
    if later is not None:
        at = later.line - 1
        return lines[:at] + ["### %s notes" % record_id, "", text, ""] + lines[at:]
    end = section.last_line
    while end > section.line and not lines[end - 1].strip():
        end -= 1
    return lines[:end] + ["", "### %s notes" % record_id, "", text] + lines[end:]


def overwrite(record, record_id, new, problems, notes_out):
    """The row's line with changed cells overwritten in place (rule 4l):
    never ID, Date or By; Notes only added to. Returns (line number, new
    line, changed columns) or None when nothing changed."""
    row = next(row for row in core.ledger_rows(record, core.ITEMS_LEDGER) if row["id"] == record_id)
    if tuple(row["cells"]) != ITEM_COLUMNS:
        problems.append({"id": record_id, "column": "", "problem": "its table's columns are not the Hardware items "
                         "columns"})
        return None
    cells = dict(row["cells"])
    changed = []
    for column in ITEM_COLUMNS:
        if column in ("ID", "Date", "By"):
            continue
        old = cell_value(cells[column])
        value = new.get(column, old)
        if value == old:
            continue
        if column == "Notes":
            if not value.startswith(old) and squash(old) != NONE:
                problems.append({"id": record_id, "column": "Notes", "problem": "Notes is only added to: keep its "
                                 "text and add after it (Record format rule 4l)"})
                continue
            added = value[len(old):].lstrip(" ;") if squash(old) != NONE else value
            if not added:
                continue
            value = added if squash(old) == NONE else old + "; " + added
            if len(value.replace("|", "\\|")) > core.LONG_CELL_CHARS:
                notes_out.append((record_id, added))
                changed.append(column)
                continue
        cells[column] = value
        changed.append(column)
    if not changed:
        return None
    return row["line"], table_line(ITEM_COLUMNS, cells), changed


def notes_block_lines(record, record_id):
    """The line numbers of ### <ID> notes under Hardware items, with the
    blank lines before it (a deleted row's overflow goes with it, rule 4n)."""
    section = next(s for s in record.sections(level=2) if s.title == core.ITEMS_LEDGER)
    block = next((child for child in section.children if child.title.strip() == "%s notes" % record_id), None)
    if block is None:
        return []
    first, last = block.line, block.last_line
    while last > first and not record.lines[last - 1].strip():
        last -= 1
    while first > 1 and not record.lines[first - 2].strip():
        first -= 1
    return range(first, last + 1)


def amended(raw, text, date, by):
    """A BI- cell with a rule 8 amendment holding its complete new value."""
    return "%s **Amended %s** by %s: %s" % (raw, date, by, text)


def write_record(path, options, output):
    """Step 3. Return the exit code."""
    draft = read_draft(options["--draft"])
    record = read_project(path, convert=draft.get("step") == "convert")
    if draft["record"]["sha256"] != record.sha256:
        raise Stop(1, "the record changed since the draft was made (SHA-256 %s, the draft's %s); draft it again"
                   % (record.sha256, draft["record"]["sha256"]))
    try:
        with open(options["--answers"], "r", encoding="utf-8") as handle:
            text = handle.read()
    except OSError as error:
        raise Stop(2, "can't read the answers: %s" % (error.strerror or error))
    problems = output["problems"]
    rows, same, chosen, hand = apply_answers(draft, text, problems)
    types = record_part_types(record)
    check_rows(draft, rows, same, chosen, types, problems)
    step = draft.get("step", "board")
    parts = [dict(part) for part in draft["parts"]]
    new_ids = [board["ID"] for board in board_rows(draft) if not draft.get("board_existing")]
    new_ids += [item["row"]["ID"] for item in draft["items"]]
    dropped = set()
    for card in draft["cards"]:
        target = card["same_as"] if same.get(card["id"]) else chosen.get(card["id"])
        if target and target != NONE:
            dropped.add(card["id"])
            for part in parts:
                if part["Part ID"] == card["id"]:
                    part["Part ID"] = target
            if card.get("was") and target in rows:
                rows[target]["Notes"] += "; was %s" % card["was"]
    existing = [card["id"] for card in draft["cards"] if card.get("existing")]
    if draft.get("board_existing"):
        existing.insert(0, draft["board"]["ID"])
    board_id = draft["board"]["ID"] if draft.get("board") else None
    known = set(current_rows(record, core.ITEMS_LEDGER)) | set(new_ids)
    next_hi, next_bi = draft["next"].get("HI-", 1), draft["next"].get("BI-", 1)
    hand_counts, new_hand, removals = {}, [], []
    hand_wired = dict((row["Part ID"], record_id) for record_id, row in current_rows(record, core.BOARD_PARTS_LEDGER)
                      .items() if row.get("Board ID") == board_id and squash(row.get("Refs")) == NONE)
    for line in hand:
        if squash(line) in (NONE, ""):
            continue
        if board_id is None:
            problems.append({"id": "Hand-wired parts", "column": "", "problem": "this form has no board; only none"})
            continue
        found = re.fullmatch(r"(Same as|Remove) (HI-[0-9]{3,})", line, re.IGNORECASE)
        if found and found.group(1).casefold() == "remove":
            part_id = found.group(2).upper()
            if step != "update" or part_id not in hand_wired:
                problems.append({"id": "Hand-wired parts", "column": "", "problem": "%s is not a hand-wired part of "
                                 "this board" % part_id})
            else:
                removals.append(hand_wired[part_id])
            continue
        if found:
            part_id = found.group(2).upper()
            if part_id not in known or part_id == board_id:
                problems.append({"id": "Hand-wired parts", "column": "", "problem": "%s is not a part of the record "
                                 "or this draft" % part_id})
            else:
                hand_counts[part_id] = hand_counts.get(part_id, 0) + 1
            continue
        found = re.fullmatch(r"New: (.+)", line, re.IGNORECASE)
        if not found:
            problems.append({"id": "Hand-wired parts", "column": "", "problem": 'not "none", "Same as HI-0xx"%s or '
                             '"New: <name>": %s' % (', "Remove HI-0xx"' if step == "update" else "", line[:80])})
            continue
        row = blank_item("HI-%03d" % next_hi, draft["date"], draft["by"])
        next_hi += 1
        row.update({"Part Title": found.group(1).strip(), "Status": BOARD_STATUS,
                    "Notes": "From the owner's form, %s" % draft["date"]})
        new_hand.append(row)
        hand_counts[row["ID"]] = hand_counts.get(row["ID"], 0) + 1
    for part_id, count in hand_counts.items():
        parts.append({"ID": "BI-%03d" % next_bi, "Date": draft["date"], "Board ID": board_id, "Part ID": part_id,
                      "Label": NONE, "Qty": str(count), "Refs": NONE, "Notes": NONE, "By": draft["by"]})
        next_bi += 1
    delete_bi = sorted(set(draft.get("delete", [])) | set(removals))
    kept_new = [record_id for record_id in new_ids if record_id not in dropped]
    delete_hi, removed = item_fate(record, delete_bi, parts, kept_new) if delete_bi else ([], [])
    unique = []
    for problem in problems:
        if problem not in unique:
            unique.append(problem)
    problems[:] = unique
    if problems:
        return 1
    # In-place edits, by line: overwrites, amendments, deletions, frozen lines.
    lines = list(record.lines)
    edits, notes_out, overwritten = {}, [], []
    for record_id in existing + removed:
        new = dict(rows.get(record_id, {}))
        if record_id in removed:
            new = dict(current_rows(record, core.ITEMS_LEDGER)[record_id])
            new["Status"] = "Removed"
        done = overwrite(record, record_id, new, problems, notes_out)
        if done is not None:
            edits[done[0]] = done[1]
            overwritten.append(record_id)
    bi_raw = dict((row["id"], row) for row in core.ledger_rows(record, core.BOARD_PARTS_LEDGER))
    amended_ids = []
    for entry in draft.get("amend", []):
        row = bi_raw[entry["id"]]
        cells = dict(row["cells"])
        for column in ("Qty", "Refs"):
            if column in entry:
                cells[column] = amended(cells[column], entry[column][1], draft["date"], draft["by"])
        edits[row["line"]] = table_line(PART_COLUMNS, cells)
        amended_ids.append(entry["id"])
    hi_lines = dict((row["id"], row["line"]) for row in core.ledger_rows(record, core.ITEMS_LEDGER))
    for record_id in delete_bi:
        edits[bi_raw[record_id]["line"]] = None
    for record_id in delete_hi:
        edits[hi_lines[record_id]] = None
        for number in notes_block_lines(record, record_id):
            edits[number] = None
    if problems:
        return 1
    frozen_after = []
    if draft.get("frozen"):
        frozen_after = [s.line for s in record.sections(level=2) if s.title in core.FROZEN_SECTIONS]
    out_lines = []
    for number, line in enumerate(lines, 1):
        if number in edits:
            if edits[number] is not None:
                out_lines.append(edits[number])
        else:
            out_lines.append(line)
        if number in frozen_after:
            out_lines += ["", "<!-- Frozen at %s; converted to HI-/BI- rows -->" % draft["frozen"]]
    new_rows = sorted([rows[record_id] for record_id in new_ids if record_id not in dropped] + new_hand,
                      key=lambda row: int(row["ID"][3:]))
    parts.sort(key=lambda part: int(part["ID"][3:]))
    out_lines = insert_rows(out_lines, core.ITEMS_LEDGER, ITEM_COLUMNS, new_rows)
    out_lines = insert_rows(out_lines, core.BOARD_PARTS_LEDGER, PART_COLUMNS, parts)
    for record_id, added in notes_out:
        out_lines = add_to_notes_block(out_lines, record_id, added)
    new_text = "\n".join(out_lines) + "\n"
    edited = core.parse_text(new_text, record.path, len(new_text.encode("utf-8")), "")
    edited.bom = False
    before, after = finding_keys(core.check_format(record)), finding_keys(core.check_format(edited))
    for key in sorted(after):
        if after[key] > before.get(key, 0):
            problems.append({"id": "record", "column": "", "problem": "the rows add a finding: %s: %s" % key})
    if problems:
        return 1
    if os.path.exists(options["--out"]):
        raise Stop(2, "the output file %s exists already" % options["--out"])
    data = new_text.encode("utf-8")
    with open(options["--out"], "xb") as handle:
        handle.write(data)
    hi_ids = [row["ID"] for row in new_rows]
    bi_ids = [part["ID"] for part in parts]
    wrote = " and ".join(text for text in (id_runs(hi_ids), id_runs(bi_ids)) if text)
    segments = (["wrote %s" % wrote] if wrote else []) + (["overwrote %s" % id_runs(sorted(overwritten))]
                                                          if overwritten else [])
    segments += ["amended %s" % id_runs(sorted(amended_ids))] if amended_ids else []
    deleted = " and ".join(text for text in (id_runs(delete_hi), id_runs(delete_bi)) if text)
    segments += ["deleted %s" % deleted] if deleted else []
    what = {"board": "board %s" % draft.get("fzz", {}).get("name"), "update": "board update %s"
            % draft.get("fzz", {}).get("name"), "part": "part", "change": "change",
            "convert": "conversion; Hardware and PCB boards frozen at %s" % draft.get("frozen")}[step]
    output.update({"out": options["--out"], "out_bytes": len(data), "written": hi_ids + bi_ids,
                   "changelog": "%s %s %s (%s)." % (NAME, __version__, "; ".join(segments) or "changed nothing", what)})
    if step != "board":
        output.update({"overwritten": sorted(overwritten), "amended": sorted(amended_ids),
                       "deleted": delete_hi + delete_bi})
    return 0


def finding_keys(findings):
    """Findings as (kind, text with every number N), counted (record_edit.py)."""
    keys = {}
    for finding in findings:
        key = (finding.kind, _NUMBER.sub("N", finding.text))
        keys[key] = keys.get(key, 0) + 1
    return keys


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def write_new(path, text):
    if os.path.exists(path):
        raise Stop(2, "the output file %s exists already" % path)
    data = text.encode("utf-8")
    with open(path, "xb") as handle:
        handle.write(data)
    return len(data)


DRAFTERS = {"draft": make_draft, "part": make_part_draft, "change": make_change_draft, "convert": make_convert_draft}


def run(step, options, paths, output):
    """Do one step; fill output; return the exit code."""
    if step in DRAFTERS:
        if os.path.exists(options["--out"]):
            raise Stop(2, "the output file %s exists already" % options["--out"])
        _record, draft, problems = DRAFTERS[step](paths[0], options)
        output["problems"] = problems
        if problems:
            return 1
        output["out_bytes"] = write_new(options["--out"], json.dumps(draft, indent=1, ensure_ascii=False,
                                                                     sort_keys=True) + "\n")
        output["out"] = options["--out"]
        output["counts"] = {"hardware_items": len(board_rows(draft)) + len(draft["items"]),
                            "pcb_board_parts": len(draft["parts"]),
                            "cards": len(draft["cards"]), "links": len(draft["links"])}
        if draft.get("board_existing"):
            output["counts"]["hardware_items"] -= 1
        output["cards"] = [{"id": card["id"], "reasons": card["reasons"]} for card in draft["cards"]]
        if "changes" in draft:
            output["changes"] = draft["changes"]
        return 0
    if step == "form":
        draft = read_draft(options["--draft"])
        text = copy_box(draft) if options["--text"] else form_html(draft)
        output["out_bytes"] = write_new(options["--out"], text)
        output["out"] = options["--out"]
        return 0
    return write_record(paths[0], options, output)


def main(argv, out=print):
    output = {"script": NAME, "version": __version__, "core": core.__version__, "exit_code": 2, "error": "",
              "step": None, "out": None, "out_bytes": None, "problems": []}
    step, options, paths, error = parse_args(list(argv[1:]))
    output["step"] = step
    if not error and tuple(int(part) for part in core.__version__.split(".")[:2]) < CORE_NEEDED:
        error = "record_core.py is %s; this script needs %d.%d or later" % ((core.__version__,) + CORE_NEEDED)
    code = 2
    if error:
        output["error"] = error
    else:
        try:
            code = run(step, options, paths, output)
        except Stop as stop:
            code = stop.code
            if stop.code == 1:
                output["problems"].append({"id": "record", "column": "", "problem": stop.message})
            else:
                output["error"] = stop.message
    output["exit_code"] = code
    out(json.dumps(output, sort_keys=True, ensure_ascii=False))
    out("%s %s, record_core %s" % (NAME, __version__, core.__version__))
    if code == 2:
        out("could not run: %s" % output["error"])
        if error:
            out(USAGE)
    elif code == 1:
        for problem in output["problems"]:
            out("not written: %s%s: %s" % (problem["id"], " " + problem["column"] if problem["column"] else "",
                                           problem["problem"]))
    elif step in DRAFTERS:
        counts = output["counts"]
        out("draft written to %s: %d hardware item, %d board part rows, %d cards, %d links"
            % (output["out"], counts["hardware_items"], counts["pcb_board_parts"], counts["cards"], counts["links"]))
        for change in output.get("changes", []):
            out("change: %s" % change)
        for card in output["cards"]:
            out("card %s: %s" % (card["id"], "; ".join(card["reasons"])))
    elif step == "form":
        out("%s written to %s, %d bytes" % ("copy box" if options["--text"] else "form", output["out"],
                                           output["out_bytes"]))
    else:
        out("record written to %s, %d bytes; rows %s" % (output["out"], output["out_bytes"],
                                                        ", ".join(output["written"]) or "none added"))
        out("Changelog: %s" % output["changelog"])
    return code


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    sys.exit(main(sys.argv))
