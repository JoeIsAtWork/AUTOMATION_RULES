# Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
# Anything an AI wrote without [M] or [A] is a verified fact.
#
# Name:    hardware_build.py
# Version: 1.5.0
# Date:    2026-12-19
# Usage:   python3 -I hardware_build.py --out "<HARDWARE_X.md>" [--this-save "<C-nnn>"]
#                  [--previous "<previous PROJECT_X.md>"] "<PROJECT_X.md>"
#            --out     the output file; it must not exist yet. Name it
#                      HARDWARE_<Project>.md [V] AIUPR-1.48 section 10,
#                      checkpoint .zip rule 7. LF line ends.
#            --this-save, --previous  as for record_check.py 1.4.0: which
#                      Hardware rows count as changed since the previous
#                      save (record_core.hardware_form_findings).
#          Needs record_core.py 2.6.0 or later in the same folder.
# Runs at: only on the owner's PC, by the Page Creator; never at AIUPR -
#          CHECKPOINT [V] AIUPR-1.88 section 10, checkpoint .zip rule 7.
# Output:  line 1: one JSON object (keys sorted); then a short text summary.
# Exit:    0 file written; 1 not written, because the record defines an ID
#          twice, a cell points to notes that aren't there, or a row that
#          starts with "Shop: " doesn't follow rule 4b ("not_rule_4b"), or a
#          row fails the row checks ("rule_4b_problems", see below); in a
#          converted record, also when a Hardware or PCB boards section is
#          not frozen ("not_frozen") or a rule 14k check fails
#          ("rule_14k_problems"); 2 could not run.
# History: 1.0.0  2026-12-07  First version (AIUPR_Scripts UPD-065,
#                             UPD-068, MediaWiki_Hardware_Page_Creator
#                             REQ-001).
#                             Claude (Opus 5.5)
#          1.1.0  2026-12-07  ## Notes (each notes block a plain or trailing
#                             pointer names, once) and ## Pointers
#                             (AIUPR_Scripts UPD-069,
#                             MediaWiki_Hardware_Page_Creator REQ-002).
#                             Claude (Opus 5.5)
#          1.2.0  2026-12-07  A row is in 1.48 form when its Source cell's
#                             current value starts with "Shop: ", never by
#                             its Date (AIUPR-1.49 rule 4b; AIUPR_Scripts
#                             UPD-072, MediaWiki_Hardware_Page_Creator
#                             REQ-003).
#                             Claude (Opus 5.5)
#          1.3.0  2026-12-07  AIUPR-1.50: the part number is read from the
#                             code span at the end of Maker / part number
#                             (a plain one in a 1.48 or 1.49 row is still
#                             read); nothing is written and the exit code is
#                             1 when "not_rule_4b" is not empty; the cell
#                             readers are record_core 2.2.0's (AIUPR_Scripts
#                             UPD-073, MediaWiki_Hardware_Page_Creator REQ-004
#                             part 2 and REQ-005 part 2). Claude (Opus 5.5)
#          1.4.0  2026-12-07  The rule 4b row checks of record_core 2.3.0
#                             before writing, --this-save and --previous
#                             (MediaWiki_Hardware_Page_Creator REQ-006 part
#                             2, AIUPR_Scripts UPD-074). Claude (Opus 5.5)
#          1.5.0  2026-12-19  A converted record (one with ## Hardware
#                             items): Hardware is the Hardware items rows,
#                             PCB board items the PCB board parts rows;
#                             Hardware shops and PCB boards are left out;
#                             Project, Notes and Pointers kept. Records not
#                             converted are written as by 1.4.0 (Owner
#                             REQ-005 part 3, AIUPR_Scripts UPD-087,
#                             SCR-1.28). Claude (Opus 5.5)
"""Write the hardware file of a project record, for a program to read.

MediaWiki_Hardware_Page_Creator REQ-001 asks for "every Hardware and PCB
boards row at its current value, with pointers to notes blocks followed".
The owner fixed the form (AIUPR_Scripts UPD-065): Markdown, one table per
kind with fixed columns, every value in full on one line, a pipe written
\\|, one fixed word for an empty value.

The file holds the tag legend, the title "# HARDWARE_<Project>", then
exactly seven tables, each under its fixed ## heading, and nothing else:
  ## Project              | Key | Value |
  ## Hardware             HARDWARE_COLUMNS below
  ## Hardware shops       | ID | N | Shop | Item number | URL |
  ## PCB boards           | ID | File | Board | Size (W x H) | Layers | State |
  ## PCB board items      | ID | Item | Value |
  ## Notes                | Notes ID | Value |
  ## Pointers             | ID | Column | Notes ID | Kind |
A table with no rows is its header and divider only. The first five are
the same as in 1.0.0; the last two came with 1.1.0 (AIUPR_Scripts UPD-069,
MediaWiki_Hardware_Page_Creator REQ-002).

Pointers to a whole notes block: a cell whose current value is only
"See ### <name> notes" (the heading in a code span or not, with or without
" above", " below" or a full stop) is "plain"; a cell that ends with one
after other text is "trailing". Such a cell stays as written. It gets one
## Pointers row (ID, column, the block's name, plain or trailing), and the
block it names goes once into ## Notes: every line under its ### heading,
word for word, blank lines at the start and end left out, on one line with
the escapes below. The block is not read as a current value: it may hold
amendments, and a pointer to the whole block names none (the owner chose
this form over copying the block into each cell). A pointer to a block the
record doesn't have: nothing is written and the exit code is 1.

Values:
  - each cell at its current value: a State cell is its last amendment
    (Record format rule 7); any other cell follows rules 8b and 8d; a cell
    moved once (rule 8e) is the text before its "**Moved" marker;
  - a cell whose current value is a rule 8c pointer ("See ### <ID> notes,
    amendment of YYYY-MM-DD HH:MM") is replaced by that amendment's text in
    the notes block: from after its "**Amended ...**: " to the next line
    that starts an amendment or a move, or the end of the block. If that
    amendment isn't there, nothing is written and the exit code is 1;
  - written on one line with exactly three escapes: "\\\\" for a backslash,
    "\\|" for a pipe and "\\n" for a line break. A value with a blank line
    (paragraphs) or a table line is kept in full and named in the JSON
    under "multiline_cells";
  - the empty word EMPTY stands for an empty value, only as a whole cell.
    A "none" written in the record stays "none" (rule 4b: not known).

Hardware rows: a row is in 1.48 form when the current value of its Source
cell (the text after its last amendment, with an "amendment of" pointer
followed) starts with "Shop: "; never by the row's Date or the record's
rules version [V] AIUPR-1.49 section 5, Record format rule 4b. A plain
"See ### ... notes" Source is not followed for this test, so that row is
pre-1.48. Only 1.48 rows are split (rule 4b):
  - Maker and Part number: the maker, then the part number from the one
    code span at the end of the Maker / part number cell [V] AIUPR-1.50
    Record format rule 4b; a part number written plainly, as a row written
    under AIUPR-1.48 or 1.49 may hold, is cut at the cell's last space
    (record_core.split_maker_part);
  - the Shop part of Source: one Hardware shops row per code span, its
    three fields cut at "; "; the rest of the cell after "; " is Source
    notes.
Every row also keeps its Maker / part number cell as written, in a column
of that name (AIUPR_Scripts UPD-068). A 1.48 cell that doesn't follow rule
4b is not split and is named in the JSON under "not_rule_4b"; then nothing
is written and the exit code is 1 (MediaWiki_Hardware_Page_Creator REQ-004
part 2), so a wrong row never reaches the file.

Row checks (MediaWiki_Hardware_Page_Creator REQ-006 part 2): before writing,
every row that starts with "Shop: " must pass
record_core.hardware_standing_problems (no empty value and no word for not
known, a State that starts with a Hardware state word of the record's rules
version; a plain part number is allowed), and, in a record naming AIUPR-1.50
or later, every row record_core.hardware_form_findings picks (changed since
the previous save, a Date that can't be read, or new since --previous) must
pass check item j in full, so a new row with no "Shop: " start fails too.
Each failure is one entry of "rule_4b_problems"; then nothing is written and
the exit code is 1. Older rows ("pre-1.48") are passed through as written
and nothing in them is guessed: Maker and Part number are EMPTY, Source
notes is the whole Source cell, and they get no shop rows.

Converted records (1.5.0; Owner REQ-005 part 3): a record with a
## Hardware items section was converted by hardware_add.py [V] AIUPR-1.88
section 5, Record format rules 4g, 4h and 15c. Its file holds the tag
legend, the title, then exactly five tables:
  ## Project              as above
  ## Hardware             ITEM_COLUMNS: the Hardware items columns
  ## PCB board items      BOARD_PART_COLUMNS: the PCB board parts columns
  ## Notes                as above
  ## Pointers             as above
Each cell is at its current value, read as above (a Hardware items cell is
overwritten in place, rule 4l, so it is usually its text as written; a Qty
or Refs cell may hold amendments, rule 8). A row with a "### <ID> notes"
block under its ledger also gets that block in ## Notes and one Pointers
row: ID, Column "Notes", the ID, Kind "block" (rule 4l puts added Notes text
there without a pointer in the cell), unless a cell of the row already
points to it. The frozen Hardware and PCB boards sections are not read.
Before writing: a ## Hardware or ## PCB boards section without the frozen
line (rule 15c) is named under "not_frozen", and each rule 14k finding
(record_core 2.6.0) is one entry of "rule_14k_problems"; then nothing is
written and the exit code is 1. These two JSON keys, "converted" and the
converted counts are only in the output of a converted record, so a record
not converted gives the same output as with 1.4.0, apart from versions.

The record is opened for reading only; the one file written is --out, which
must be new. No clock, no network, standard library only.
"""

import json
import os
import re
import sys

# No __pycache__ beside the scripts (rules section 2 rule 20d).
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import record_core as core  # noqa: E402

__version__ = "1.5.0"
NAME = "hardware_build.py"
CORE_NEEDED = (2, 6)
USAGE = ('usage: python3 -I hardware_build.py --out "<HARDWARE_X.md>" [--this-save "<C-nnn>"] '
         '[--previous "<previous PROJECT_X.md>"] "<PROJECT_X.md>"')
LEGEND = ("<!--\nFact tags: [V] verified (source named) | [M] from memory, NOT verified | "
          "[A] assumed, NOT verified\nAnything an AI wrote without [M] or [A] is a verified fact.\n-->")
EMPTY = "EMPTY"
FORM_NEW = "1.48"
FORM_OLD = "pre-1.48"
PROJECT_COLUMNS = ("Key", "Value")
PROJECT_KEYS = ("Project", "Main file", "Main file version", "Brief item 1", "Record SHA-256", "Rules version",
                "Script")
HARDWARE_COLUMNS = ("ID", "Group", "Part", "Maker / part number", "Maker", "Part number", "Where", "Power",
                    "What it does", "Source notes", "State", "Form")
SHOP_COLUMNS = ("ID", "N", "Shop", "Item number", "URL")
PCB_COLUMNS = ("ID", "File", "Board", "Size (W x H)", "Layers", "State")
PCB_ITEM_COLUMNS = ("ID", "Item", "Value")
NOTES_COLUMNS = ("Notes ID", "Value")
POINTER_COLUMNS = ("ID", "Column", "Notes ID", "Kind")
# [V] AIUPR-1.88 section 5, the ledger table (via record_core 2.6.0).
ITEM_COLUMNS = next(l.columns for l in core.TEMPLATE_LEDGERS if l.section == core.ITEMS_LEDGER)
BOARD_PART_COLUMNS = next(l.columns for l in core.TEMPLATE_LEDGERS if l.section == core.BOARD_PARTS_LEDGER)
# The record's column names [V] AIUPR-1.48 section 5, Record format rule 4.
HW_SOURCE = {"Part": "Part", "Where": "Where", "Power": "Power", "What it does": "What it does", "State": "State"}
HW_MAKER = "Maker / part number"
HW_SOURCE_CELL = "Source"
STATE_COLUMNS = ("state",)
_BLOCK_POINTER = r"[Ss]ee `?### ([^`\n]+?) notes`?(?: above| below)?\.?"
_PLAIN = re.compile(_BLOCK_POINTER)
_TRAILING = re.compile(r"\s" + _BLOCK_POINTER + r"$")


def parse_args(args):
    """Return (options, paths, error)."""
    options = {"out": None, "this-save": None, "previous": None}
    paths = []
    index = 0
    while index < len(args):
        arg = args[index]
        if arg in ("--out", "--this-save", "--previous"):
            if index + 1 >= len(args):
                return options, paths, "%s needs a value" % arg
            options[arg[2:]] = args[index + 1]
            index += 2
            continue
        if arg.startswith("--"):
            return options, paths, "unknown option %s" % arg
        paths.append(arg)
        index += 1
    if len(paths) != 1:
        return options, paths, "name exactly one record"
    if options["out"] is None:
        return options, paths, "--out is needed"
    return options, paths, ""


def escape(value):
    """One line, three escapes; EMPTY for an empty value."""
    if value == "":
        return EMPTY
    return value.replace("\\", "\\\\").replace("|", "\\|").replace("\r\n", "\n").replace("\n", "\\n")


def table(columns, rows):
    """A table's lines: header, divider, rows."""
    lines = ["| %s |" % " | ".join(columns), "|" + "---|" * len(columns)]
    lines += ["| %s |" % " | ".join(escape(value) for value in row) for row in rows]
    return lines


def block_text(record, block):
    """Every line under a ### heading, word for word, blank ends left out."""
    lines = list(record.lines[block.line:block.last_line])
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    return "\n".join(lines)


class Reader:
    """Reads cells of one record at their current value, pointers followed."""

    def __init__(self, record):
        self.record = record
        self.start = core.amendment_rules_from(record)
        self.blocks = core.notes_blocks(record)
        self.multiline = []
        self.missing = []
        self.pointers = []
        self.notes = []

    def value(self, row_id, column, cell, state=False):
        """The cell's current value; notes pointers followed."""
        value, pointer, found = core.hardware_cell_value(self.record, self.blocks, self.start, cell, state)
        if not found:
            self.missing.append({"id": row_id, "column": column, "pointer": pointer})
            return value
        plain, trailing = _PLAIN.fullmatch(value), _TRAILING.search(value)
        if plain or trailing:
            name = (plain or trailing).group(1).strip()
            block = self.blocks.get("%s notes" % name)
            if block is None:
                self.missing.append({"id": row_id, "column": column, "pointer": (plain or trailing).group(0).strip()})
            else:
                self.pointers.append([row_id, column, name, "plain" if plain else "trailing"])
                if name not in [entry[0] for entry in self.notes]:
                    self.notes.append([name, block_text(self.record, block)])
        lines = value.split("\n")
        if len(lines) > 1:
            kind = "table" if any(line.strip().startswith("|") for line in lines) else (
                "paragraphs" if any(not line.strip() for line in lines) else "lines")
            self.multiline.append({"id": row_id, "column": column, "kind": kind})
        return value


def column_index(header):
    """Map visible column names to their index."""
    return {core.visible_text(cell).strip(): index for index, cell in enumerate(header)}


def hardware_tables(section):
    """[(group heading or "", Table)]: the table under the heading, or the
    first table under each ### group heading (Record format rule 4b)."""
    tables = [("", tbl) for tbl in section.tables()[:1]]
    if not tables:
        for child in section.children:
            title = child.title.strip()
            if core._NOTES_HEADING.fullmatch(title) or core._PCB_BLOCK_HEADING.fullmatch(title):
                continue
            tables += [(title, tbl) for tbl in child.tables()[:1]]
    return tables


def cell(cells, names, name):
    """The cell named name, or "" when the row has no such column."""
    index = names.get(name)
    return cells[index] if index is not None and index < len(cells) else ""


def hardware_rows(record, reader, output):
    """(Hardware rows, shop rows)."""
    section = next((s for s in record.sections(level=2) if s.name == "Hardware"), None)
    rows, shops = [], []
    if section is None:
        return rows, shops
    for group, tbl in hardware_tables(section):
        names = column_index(tbl.header)
        for row in tbl.rows:
            cells = list(row.cells)
            row_id = core.visible_text(cells[0]).strip() if cells else ""
            get = lambda name, state=False: reader.value(row_id, name, cell(cells, names, name), state)  # noqa: E731
            maker_cell, source_cell = get(HW_MAKER), get(HW_SOURCE_CELL)
            new = source_cell.startswith("Shop: ")
            maker, part, notes, items = "", "", source_cell, []
            if new:
                cut, source = core.split_maker_part(maker_cell), core.split_shop(source_cell)
                if cut is None or source is None:
                    output["not_rule_4b"].append({"id": row_id, "column": HW_MAKER if cut is None else
                                                  HW_SOURCE_CELL})
                else:
                    (maker, part, _in_span), (items, notes) = cut, source
            else:
                output["pre_148_rows"].append(row_id)
            rows.append([row_id, group, get("Part"), maker_cell, maker, part, get("Where"), get("Power"),
                         get("What it does"), notes, get("State", True), FORM_NEW if new else FORM_OLD])
            shops += [[row_id, str(number)] + list(item) for number, item in enumerate(items, 1)]
    return rows, shops


def pcb_rows(record, reader):
    """(PCB board rows, PCB board item rows)."""
    section = next((s for s in record.sections(level=2) if s.name == "PCB boards"), None)
    boards, items = [], []
    if section is None:
        return boards, items
    for tbl in section.tables()[:1]:
        names = column_index(tbl.header)
        for row in tbl.rows:
            cells = list(row.cells)
            row_id = core.visible_text(cells[0]).strip() if cells else ""
            boards.append([row_id] + [reader.value(row_id, name, cell(cells, names, name), name == "State")
                                      for name in PCB_COLUMNS[1:]])
    for child in section.children:
        block = core._PCB_BLOCK_HEADING.fullmatch(child.title.strip())
        if not block:
            continue
        for tbl in child.tables()[:1]:
            names = column_index(tbl.header)
            for row in tbl.rows:
                cells = list(row.cells)
                item = core.visible_text(cell(cells, names, "Item")).strip()
                items.append([block.group(1), item, reader.value(block.group(1), item, cell(cells, names, "Value"))])
    return boards, items


def project_rows(record, reader):
    """The ## Project table's rows."""
    header = {}
    brief = ""
    for section, tbl in record.tables():
        names = column_index(tbl.header)
        if section.name == "Record header" and "Key" in names:
            for row in tbl.rows:
                header[core.visible_text(cell(row.cells, names, "Key")).strip()] = cell(row.cells, names, "Value")
        if section.name == "Brief and project rules" and "#" in names and "Answer" in names:
            for row in tbl.rows:
                if core.visible_text(cell(row.cells, names, "#")).strip() == "1":
                    brief = reader.value("Project", "Brief item 1", cell(row.cells, names, "Answer"))
    main = header.get("Main file and version", "").strip()
    span = re.match(r"`([^`]+)`\s*(.*)$", main)
    main_file, main_version = (span.group(1), span.group(2).strip()) if span else (main, "")
    return [["Project", header.get("Project", "").strip()],
            ["Main file", main_file],
            ["Main file version", main_version],
            ["Brief item 1", brief],
            ["Record SHA-256", record.sha256],
            ["Rules version", header.get("Rules version", "").strip()],
            ["Script", "%s %s, record_core %s" % (NAME, __version__, core.__version__)]]


def item_rows(record, reader, title, columns, state_column):
    """The rows of one converted ledger at their current value, and the
    notes blocks under it (see the module docstring)."""
    section = next((s for s in record.sections(level=2) if s.name == title), None)
    rows = []
    if section is None:
        return rows
    blocks = set(child.title.strip() for child in section.children)
    for tbl in section.tables()[:1]:
        names = column_index(tbl.header)
        for row in tbl.rows:
            cells = list(row.cells)
            row_id = core.visible_text(cells[0]).strip() if cells else ""
            rows.append([row_id] + [reader.value(row_id, name, cell(cells, names, name), name == state_column)
                                    for name in columns[1:]])
            name = "%s notes" % row_id
            if name in blocks and not any(entry[0] == row_id and entry[2] == row_id for entry in reader.pointers):
                reader.pointers.append([row_id, "Notes", row_id, "block"])
                if row_id not in [entry[0] for entry in reader.notes]:
                    reader.notes.append([row_id, block_text(record, reader.blocks[name])])
    return rows


def is_converted(record):
    """True when the record has a ## Hardware items section."""
    return any(s.name == core.ITEMS_LEDGER for s in record.sections(level=2))


def build_converted(record, output):
    """The file of a converted record, or None when a pointer can't be
    followed."""
    reader = Reader(record)
    project = project_rows(record, reader)
    items = item_rows(record, reader, core.ITEMS_LEDGER, ITEM_COLUMNS, "Status")
    parts = item_rows(record, reader, core.BOARD_PARTS_LEDGER, BOARD_PART_COLUMNS, "")
    output["multiline_cells"] = reader.multiline
    output["missing_notes"] = reader.missing
    output["counts"] = {"hardware_items": len(items), "pcb_board_parts": len(parts), "notes": len(reader.notes),
                        "pointers": len(reader.pointers)}
    if reader.missing:
        return None
    name = project[0][1] or (record.title[len("PROJECT_"):] if record.title.startswith("PROJECT_") else record.title)
    out = [LEGEND, "# HARDWARE_%s" % name]
    for heading, columns, rows in (("Project", PROJECT_COLUMNS, project), ("Hardware", ITEM_COLUMNS, items),
                                   ("PCB board items", BOARD_PART_COLUMNS, parts),
                                   ("Notes", NOTES_COLUMNS, reader.notes),
                                   ("Pointers", POINTER_COLUMNS, reader.pointers)):
        out += ["", "## %s" % heading, ""] + table(columns, rows)
    return "\n".join(out) + "\n"


def build(record, output):
    """Return the file's text, or None when a pointer can't be followed."""
    reader = Reader(record)
    project = project_rows(record, reader)
    hardware, shops = hardware_rows(record, reader, output)
    boards, items = pcb_rows(record, reader)
    output["multiline_cells"] = reader.multiline
    output["missing_notes"] = reader.missing
    output["counts"] = {"hardware": len(hardware), "shops": len(shops), "pcb_boards": len(boards),
                        "pcb_board_items": len(items), "notes": len(reader.notes), "pointers": len(reader.pointers)}
    if reader.missing:
        return None
    name = project[0][1] or (record.title[len("PROJECT_"):] if record.title.startswith("PROJECT_") else record.title)
    out = [LEGEND, "# HARDWARE_%s" % name]
    for heading, columns, rows in (("Project", PROJECT_COLUMNS, project), ("Hardware", HARDWARE_COLUMNS, hardware),
                                   ("Hardware shops", SHOP_COLUMNS, shops), ("PCB boards", PCB_COLUMNS, boards),
                                   ("PCB board items", PCB_ITEM_COLUMNS, items),
                                   ("Notes", NOTES_COLUMNS, reader.notes),
                                   ("Pointers", POINTER_COLUMNS, reader.pointers)):
        out += ["", "## %s" % heading, ""] + table(columns, rows)
    return "\n".join(out) + "\n"


def row_problems(record, output, this_save, previous):
    """The rule 4b row checks (see the module docstring), as a list of
    {"id", "line", "problem"}."""
    version = core.format_rules_version(record)
    broken = set(row["id"] for row in output["not_rule_4b"])
    problems = []
    for info in core.hardware_row_infos(record):
        if info["values"]["Source"].startswith("Shop: ") and info["id"] not in broken:
            problems += [{"id": info["id"], "line": info["line"], "problem": problem}
                         for problem in core.hardware_standing_problems(info["values"], info["state"], version)]
    if version is not None and version >= core.HARDWARE_1_50_FROM:
        for finding in core.hardware_form_findings(record, this_save, previous):
            problems.append({"id": finding.text.split(",", 1)[0], "line": finding.line,
                             "problem": "check item j: " + finding.text.split(": ", 1)[1]})
    return problems


def run(path, options, output):
    """Do the work for one record; fill output; return the exit code."""
    output["path"] = path
    try:
        record = core.read_record(path)
    except OSError as error:
        output["error"] = "can't read the file: %s" % (error.strerror or error)
        return 2
    reason = core.why_not_a_record(record)
    if reason:
        output["error"] = reason
        return 2
    seen, twice = set(), []
    for record_id, _line in core._id_definitions(record):
        if record_id in seen and record_id not in twice:
            twice.append(record_id)
        seen.add(record_id)
    this_save = options["this-save"]
    if this_save is not None and this_save not in [row_id for row_id, _key in core.changelog_times(record)]:
        output["error"] = "--this-save %s is not a Changelog row of this record" % this_save
        return 2
    previous = None
    if options["previous"] is not None:
        try:
            previous = core.read_record(options["previous"])
        except OSError as error:
            output["error"] = "can't read the --previous record: %s" % (error.strerror or error)
            return 2
        reason = core.why_not_a_record(previous)
        if reason:
            output["error"] = "--previous: %s" % reason
            return 2
    converted = is_converted(record)
    if converted:
        output["converted"] = True
        text = build_converted(record, output)
        frozen = core.frozen_sections(record)
        output["not_frozen"] = [s.name for s in record.sections(level=2)
                                if s.name in core.FROZEN_SECTIONS and s.name not in frozen]
        output["rule_14k_problems"] = [{"line": f.line, "problem": f.text}
                                       for f in core._hardware_items_findings(record)]
    else:
        text = build(record, output)
    output["record_bytes"] = record.size
    if not converted:
        output["rule_4b_problems"] = row_problems(record, output, this_save, previous)
    if twice:
        output["defined_twice"] = twice
        return 1
    if text is None or output["not_rule_4b"] or output["rule_4b_problems"]:
        return 1
    if converted and (output["not_frozen"] or output["rule_14k_problems"]):
        return 1
    if os.path.exists(options["out"]):
        output["error"] = "the output file %s exists already" % options["out"]
        return 2
    data = text.encode("utf-8")
    with open(options["out"], "xb") as handle:
        handle.write(data)
    output["out"] = options["out"]
    output["out_bytes"] = len(data)
    return 0


def main(argv, out=print):
    """Write the hardware file of the record named on the command line."""
    output = {"script": NAME, "version": __version__, "core": core.__version__, "exit_code": 2, "error": "",
              "path": None, "counts": {}, "multiline_cells": [], "missing_notes": [], "not_rule_4b": [],
              "rule_4b_problems": [], "pre_148_rows": [], "defined_twice": [], "out": None, "out_bytes": None, "record_bytes": None}
    options, paths, error = parse_args(list(argv[1:]))
    if not error and tuple(int(part) for part in core.__version__.split(".")[:2]) < CORE_NEEDED:
        error = "record_core.py is %s; this script needs %d.%d or later" % ((core.__version__,) + CORE_NEEDED)
    code = 2
    if error:
        output["error"] = error
    else:
        code = run(paths[0], options, output)
    output["exit_code"] = code
    out(json.dumps(output, sort_keys=True, ensure_ascii=False))
    out("%s %s, record_core %s" % (NAME, __version__, core.__version__))
    if code == 2:
        out("could not run: %s" % output["error"])
        if error:
            out(USAGE)
    elif code == 1:
        if output["defined_twice"]:
            out("%s: not written: IDs defined twice: %s" % (output["path"], ", ".join(output["defined_twice"])))
        for missing in output["missing_notes"]:
            out("%s: not written: %s %s points to notes that aren't there: %s"
                % (output["path"], missing["id"], missing["column"], missing["pointer"]))
        for row in output["not_rule_4b"]:
            out("%s: not written: %s %s starts the 1.48 form but doesn't follow rule 4b"
                % (output["path"], row["id"], row["column"]))
        for row in output["rule_4b_problems"]:
            out("%s:%d: not written: %s: %s" % (output["path"], row["line"], row["id"], row["problem"]))
        for name in output.get("not_frozen", []):
            out("%s: not written: the record is converted, but ## %s has no frozen line (Record format rule 15c)"
                % (output["path"], name))
        for row in output.get("rule_14k_problems", []):
            out("%s:%d: not written: rule 14k: %s" % (output["path"], row["line"], row["problem"]))
    elif output.get("converted"):
        counts = output["counts"]
        out("%s: hardware file of a converted record written to %s, %d bytes: %d hardware item, %d board part, "
            "%d notes, %d pointer rows" % (output["path"], output["out"], output["out_bytes"],
                                           counts["hardware_items"], counts["pcb_board_parts"], counts["notes"],
                                           counts["pointers"]))
    else:
        counts = output["counts"]
        out("%s: hardware file written to %s, %d bytes: %d hardware, %d shop, %d board, %d board item, %d notes, "
            "%d pointer rows" % (output["path"], output["out"], output["out_bytes"], counts["hardware"],
                                 counts["shops"], counts["pcb_boards"], counts["pcb_board_items"], counts["notes"],
                                 counts["pointers"]))
    return code


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    sys.exit(main(sys.argv))
