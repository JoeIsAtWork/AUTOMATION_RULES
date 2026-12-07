# Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
# Anything an AI wrote without [M] or [A] is a verified fact.
#
# Name:    hardware_build.py
# Version: 1.1.0
# Date:    2026-12-07
# Usage:   python3 -I hardware_build.py --out "<HARDWARE_X.md>" "<PROJECT_X.md>"
#            --out     the output file; it must not exist yet. Name it
#                      HARDWARE_<Project>.md [V] AIUPR-1.48 section 10,
#                      checkpoint .zip rule 7. LF line ends.
#          Needs record_core.py 2.1.0 or later in the same folder.
# Output:  line 1: one JSON object (keys sorted); then a short text summary.
# Exit:    0 file written; 1 not written, because the record defines an ID
#          twice or a cell points to notes that aren't there;
#          2 could not run.
# History: 1.0.0  2026-12-07  First version (AIUPR_Scripts UPD-065,
#                             UPD-068, MediaWiki_Hardware_Page_Creator
#                             REQ-001).
#                             Claude (Opus 5.5)
#          1.1.0  2026-12-07  ## Notes (each notes block a plain or trailing
#                             pointer names, once) and ## Pointers
#                             (AIUPR_Scripts UPD-069,
#                             MediaWiki_Hardware_Page_Creator REQ-002).
#                             Claude (Opus 5.5)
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

Hardware rows: a row is in 1.48 form when the record names AIUPR-1.48 or
later and the row's Date is at or after the first Changelog row that names
AIUPR-1.48 or a later version (as record_core.amendment_rules_from does for
AIUPR-1.41) [A] the rules say "rows written from AIUPR-1.48 on" and give no
other way to tell; a record that names 1.48 or later with no such Changelog
row is taken as 1.48 from the start. Only 1.48 rows are split (rule 4b):
  - Maker and Part number: the Maker / part number cell cut at its last
    space [A] rule 4b says "the maker's name, a space, then the maker's part
    number", so a part number that holds a space would be cut wrong;
  - the Shop part of Source: one Hardware shops row per code span, its
    three fields cut at "; "; the rest of the cell after "; " is Source
    notes.
Every row also keeps its Maker / part number cell as written, in a column
of that name (AIUPR_Scripts UPD-068). A 1.48 cell that doesn't follow rule
4b is not split: the row is treated like an older one and named in the JSON
under "not_rule_4b". Older rows ("pre-1.48") are passed through as written
and nothing in them is guessed: Maker and Part number are EMPTY, Source
notes is the whole Source cell, and they get no shop rows.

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

__version__ = "1.1.0"
NAME = "hardware_build.py"
CORE_NEEDED = (2, 1)
USAGE = 'usage: python3 -I hardware_build.py --out "<HARDWARE_X.md>" "<PROJECT_X.md>"'
LEGEND = ("<!--\nFact tags: [V] verified (source named) | [M] from memory, NOT verified | "
          "[A] assumed, NOT verified\nAnything an AI wrote without [M] or [A] is a verified fact.\n-->")
EMPTY = "EMPTY"
FORM_NEW = "1.48"
FORM_OLD = "pre-1.48"
NEW_FORM_FROM = (1, 48)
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
# The record's column names [V] AIUPR-1.48 section 5, Record format rule 4.
HW_SOURCE = {"Part": "Part", "Where": "Where", "Power": "Power", "What it does": "What it does", "State": "State"}
HW_MAKER = "Maker / part number"
HW_SOURCE_CELL = "Source"
STATE_COLUMNS = ("state",)
_POINTER = re.compile(r"See ### (%s) notes, amendment of ([0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2})"
                      % core.ID_PATTERN)
_MOVED = re.compile(r"\s*\*\*Moved\s+[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}\*\*\s*by\s+.+?\s+to\s+### "
                    r"%s notes\s*$" % core.ID_PATTERN)
_BLOCK_START = re.compile(r"\*\*(?:Amended|Moved)\s+[0-9]{4}-[0-9]{2}-[0-9]{2}")
_BLOCK_POINTER = r"[Ss]ee `?### ([^`\n]+?) notes`?(?: above| below)?\.?"
_PLAIN = re.compile(_BLOCK_POINTER)
_TRAILING = re.compile(r"\s" + _BLOCK_POINTER + r"$")
_SHOP_SPAN = re.compile(r"`([^`]*)`")
_FULL_TIME = re.compile(r"([0-9]{4}-[0-9]{2}-[0-9]{2}) ([0-9]{2}):([0-9]{2})")


def parse_args(args):
    """Return (options, paths, error)."""
    options = {"out": None}
    paths = []
    index = 0
    while index < len(args):
        arg = args[index]
        if arg == "--out":
            if index + 1 >= len(args):
                return options, paths, "--out needs a value"
            options["out"] = args[index + 1]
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


# split_cell, current_value and current_state are the same as in
# current_view_build.py 1.0.0, so both scripts read a cell the same way.
def split_cell(cell):
    """Cut a cell into its original text and its amendments, keeping code
    spans as written; an amendment form inside a code span is an example.

    Returns:
        (original text, list of (key "YYYY-MM-DD HH:MM" or "", text)).
    """
    blank = core._without_code(cell)
    matches = list(core._AMENDED.finditer(blank))
    if not matches:
        return cell, []
    parts = []
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(cell)
        begin = match.end()
        while begin > match.start() and blank[begin - 1] in " \t":
            begin -= 1
        while begin < end and cell[begin] in " \t":
            begin += 1
        found = core._FULL_TIME.search(match.group(1))
        key = core._time_key(found.group(1), found.group(2), found.group(3)) if found else ""
        parts.append((key, cell[begin:end]))
    return cell[:matches[0].start()], parts


def current_value(cell, start):
    """Return a cell's current value (Record format rules 8b and 8d); start
    is amendment_rules_from(record)."""
    original, parts = split_cell(cell)
    value = original.strip()
    for key, text in parts:
        text = text.strip()
        if start is not None and key and key >= start:
            value = text
        else:
            value = (value + " " + text).strip()
    return value


def current_state(cell):
    """Return a State cell's current state: its last amendment's text, or its
    original text (rule 7)."""
    original, parts = split_cell(cell)
    return (parts[-1][1] if parts else original).strip()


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


def notes_blocks(record):
    """Map "<name> notes" to its ### section, for every ### heading that ends
    with " notes" (rule 8c names "<ID> notes"; a plain pointer may name any)."""
    blocks = {}
    for section in record.sections(level=3):
        title = section.title.strip()
        if title.endswith(" notes"):
            blocks.setdefault(title, section)
    return blocks


def block_text(record, block):
    """Every line under a ### heading, word for word, blank ends left out."""
    lines = list(record.lines[block.line:block.last_line])
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    return "\n".join(lines)


def notes_value(record, blocks, notes_id, when):
    """The complete value an 8c pointer names, or None when it isn't there."""
    block = blocks.get("%s notes" % notes_id)
    if block is None:
        return None
    marker = "**Amended %s**" % when
    lines = record.lines[block.line:block.last_line]
    for index, line in enumerate(lines):
        at = line.find(marker)
        if at < 0:
            continue
        rest = line[at + len(marker):]
        found = re.match(r"\s*by\s+[^:\n]+?\s*:[ \t]*|\s*:[ \t]*", rest)
        first = rest[found.end():] if found else rest
        body = [first]
        for later in lines[index + 1:]:
            if _BLOCK_START.match(later.strip()) or later.startswith("#"):
                break
            body.append(later)
        while body and not body[-1].strip():
            body.pop()
        return "\n".join(body).strip()
    return None


class Reader:
    """Reads cells of one record at their current value, pointers followed."""

    def __init__(self, record):
        self.record = record
        self.start = core.amendment_rules_from(record)
        self.blocks = notes_blocks(record)
        self.multiline = []
        self.missing = []
        self.pointers = []
        self.notes = []

    def value(self, row_id, column, cell, state=False):
        """The cell's current value; notes pointers followed."""
        value = current_state(cell) if state else current_value(cell, self.start)
        value = _MOVED.sub("", value).strip()
        pointer = _POINTER.fullmatch(value)
        if pointer:
            found = notes_value(self.record, self.blocks, pointer.group(1), pointer.group(2))
            if found is None:
                self.missing.append({"id": row_id, "column": column, "pointer": value})
                return value
            value = found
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


def new_form_from(record):
    """The time from which Hardware rows are in 1.48 form, "" for every row,
    or None for none (see the module docstring)."""
    version = core.format_rules_version(record)
    if version is None or version < NEW_FORM_FROM:
        return None
    switches = []
    for section, tbl in record.tables():
        if section.name != "Changelog" or not tbl.header:
            continue
        names = [core.visible_text(cell).strip().casefold() for cell in tbl.header]
        if "date" not in names or "change" not in names:
            continue
        date_at, change_at = names.index("date"), names.index("change")
        for row in tbl.rows:
            if len(row.cells) <= max(date_at, change_at):
                continue
            named = [(int(a), int(b)) for a, b in core._RULES_VERSION.findall(row.cells[change_at])]
            found = _FULL_TIME.match(core.visible_text(row.cells[date_at]).strip())
            if found and any(number >= NEW_FORM_FROM for number in named):
                switches.append("%s %s:%s" % found.groups())
    return min(switches) if switches else ""


def split_maker(value):
    """(maker, part number) of a rule 4b cell, or None when it can't be cut."""
    if " " not in value.strip():
        return None
    maker, part = value.strip().rsplit(" ", 1)
    return (maker.strip(), part) if maker.strip() and part else None


def split_source(value):
    """(list of (shop, item, url), notes) of a rule 4b Source cell, or None."""
    if not value.startswith("Shop: "):
        return None
    rest = value[len("Shop: "):]
    if rest == "none" or rest.startswith("none; "):
        return [], rest[len("none; "):] if rest.startswith("none; ") else ""
    items, at = [], 0
    while True:
        span = _SHOP_SPAN.match(rest, at)
        if not span:
            return None
        fields = span.group(1).split("; ")
        if len(fields) != 3 or any(not field.strip() for field in fields):
            return None
        items.append(tuple(field.strip() for field in fields))
        at = span.end()
        if rest.startswith(", `", at):
            at += 2
            continue
        break
    tail = rest[at:]
    if tail == "":
        return items, ""
    if tail.startswith("; "):
        return items, tail[2:]
    return None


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
    from_time = new_form_from(record)
    for group, tbl in hardware_tables(section):
        names = column_index(tbl.header)
        for row in tbl.rows:
            cells = list(row.cells)
            row_id = core.visible_text(cells[0]).strip() if cells else ""
            get = lambda name, state=False: reader.value(row_id, name, cell(cells, names, name), state)  # noqa: E731
            date = _FULL_TIME.match(core.visible_text(cell(cells, names, "Date")).strip())
            new = from_time is not None and (from_time == "" or (date and "%s %s:%s" % date.groups() >= from_time))
            maker_cell, source_cell = get(HW_MAKER), get(HW_SOURCE_CELL)
            maker, part, notes, items = "", "", source_cell, []
            if new:
                cut, source = split_maker(maker_cell), split_source(source_cell)
                if cut is None or source is None:
                    output["not_rule_4b"].append({"id": row_id, "column": HW_MAKER if cut is None else
                                                  HW_SOURCE_CELL})
                else:
                    (maker, part), (items, notes) = cut, source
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
    text = build(record, output)
    output["record_bytes"] = record.size
    if twice:
        output["defined_twice"] = twice
        return 1
    if text is None:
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
              "pre_148_rows": [], "defined_twice": [], "out": None, "out_bytes": None, "record_bytes": None}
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
