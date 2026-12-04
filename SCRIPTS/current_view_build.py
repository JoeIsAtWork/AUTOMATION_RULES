# Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
# Anything an AI wrote without [M] or [A] is a verified fact.
#
# Name:    current_view_build.py
# Version: 1.0.0
# Date:    2026-12-04
# Usage:   python3 -I current_view_build.py --out "<PROJECT_X_CURRENT.md>" "<PROJECT_X.md>"
#            --out     the output file; it must not exist yet. Name it
#                      PROJECT_<Project>_CURRENT.md (md-Project_Reader
#                      REQ-003). LF line ends.
#          Needs record_core.py 2.1.0 or later in the same folder.
# Output:  line 1: one JSON object (keys sorted); then a short text summary.
# Exit:    0 view written, 1 not written because the record defines an ID
#          twice, 2 could not run.
# History: 1.0.0  2026-12-04  First version (AIUPR_Scripts UPD-041,
#                             md-Project_Reader REQ-003 part 3).
#                             Claude (Opus 5.5)
"""Write a short view of a project record: what is current, nothing else.

md-Project_Reader REQ-003 part 3 asks for "the snapshots, every row not
closed, and each amended cell at its current value only (rules 8b and 8d)".
The view holds, in the record's order:
  - the snapshot sections, word for word: [V] AIUPR-1.41 section 5, records
    rules: Record header, Contents, Current state, Tests to do, Current
    versions and How it works; and Safety notes, word for word, because a
    hazard is always current [A] (the request names snapshots only; rules
    Core Card rule 14 puts safety first);
  - each ledger with only its rows that are not closed, every cell at its
    current value: a State or Result cell is the text of its last amendment
    (Record format rule 7); any other cell follows rules 8b and 8d (an
    amendment from the record's switch to AIUPR-1.41 on replaces the value,
    an older one is read together with the text before it);
  - Decisions in full, because a decision has no state and stays in force
    until a new decision changes it [A];
  - a section with no row left is the line "None.".
Left out, and named in the JSON: the Error ledger and the Changelog (history,
with no state), the other standing-text sections, and every ### block (notes
and boards). A cell that points to a notes block keeps its pointer.
Which state words close a row: CLOSED below, from the state words of Record
format rule 4 [V] AIUPR-1.41 section 5. A Test record row is open while its
result is Not run, Blocked or Requires hardware test and no later Test record
row names it (rule 20a). A row whose state starts with no known word is shown.
The view is for reading; it is not the record and is never edited.
The record is opened for reading only; the one file written is --out, which
must be new. No clock, no network, standard library only.
"""

import json
import os
import re
import sys

# No __pycache__ beside the scripts: a file there that the manifest does not
# list would be an unlisted file in SCRIPTS/ (rules section 2 rule 20d).
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import record_core as core  # noqa: E402

__version__ = "1.0.0"
NAME = "current_view_build.py"
CORE_NEEDED = (2, 1)
USAGE = 'usage: python3 -I current_view_build.py --out "<PROJECT_X_CURRENT.md>" "<PROJECT_X.md>"'
LEGEND = ("<!--\nFact tags: [V] verified (source named) | [M] from memory, NOT verified | "
          "[A] assumed, NOT verified\nAnything an AI wrote without [M] or [A] is a verified fact.\n-->")
SNAPSHOTS = ("Record header", "Contents", "Current state", "Tests to do", "Safety notes", "Current versions",
             "How it works")
# The state words that close a row, per ledger (Record format rule 4).
CLOSED = {
    "Folders": ("Removed",),
    "Update list": ("Verified", "Rejected", "Reverted", "Superseded"),
    "Request ledger": ("Done", "Declined"),
    "Problems and risks": ("Closed",),
    "Review findings": ("Approved", "Rejected", "Superseded"),
    "Hardware": ("Removed",),
    "PCB boards": ("Retired",),
    "Images and drawings": ("Removed",),
    "Unverified claims": ("Verified", "Wrong"),
    "Fix-the-rules list": ("Done", "Declined"),
}
SHOWN_IN_FULL = ("Decisions",)
TEST_RECORD = "Test record"
OPEN_RESULTS = ("Not run", "Blocked", "Requires hardware test")
STATE_COLUMNS = ("state", "status")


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
        # The pattern's trailing spaces can reach into a blanked code span;
        # the text starts after the spaces that are spaces in the cell itself.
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
    """Return a State or Result cell's current state, as written: the text of
    its last amendment, or its original text (rule 7)."""
    original, parts = split_cell(cell)
    return (parts[-1][1] if parts else original).strip()


def starts_with(text, words):
    """True when the text a reader sees starts with one of the words."""
    shown = core.visible_text(text).strip()
    return any(shown.startswith(word) and not shown[len(word):len(word) + 1].isalpha() for word in words)


def ledger_tables(section):
    """The tables that hold a ledger's rows: the one under its heading, or
    the first table under each ### group heading (Hardware)."""
    tables = section.tables()[:1]
    if not tables:
        for child in section.children:
            if not core._NOTES_HEADING.fullmatch(child.title) and not core._PCB_BLOCK_HEADING.fullmatch(child.title):
                tables += child.tables()[:1]
    return tables


def row_text(header, cells):
    """One table row, pipes escaped."""
    return "| %s |" % " | ".join(cell.replace("|", "\\|") for cell in cells)


def ledger_view(record, section, start):
    """Return (lines under the heading, rows shown, rows in all) of a ledger."""
    tables = ledger_tables(section)
    if not tables:
        return ["None."], 0, 0
    header = tables[0].header
    names = [core.visible_text(cell).strip() for cell in header]
    state_at = next((index for index, name in enumerate(names) if name.casefold() in STATE_COLUMNS), None)
    result_at = names.index("Result") if "Result" in names else None
    rows = [row for table in tables for row in table.rows]
    shown = []
    for position, row in enumerate(rows):
        cells = list(row.cells)
        if section.title == TEST_RECORD and result_at is not None and result_at < len(cells):
            if not starts_with(current_state(cells[result_at]), OPEN_RESULTS):
                continue
            row_id = core.visible_text(cells[0]).strip()
            token = re.compile(r"(?<![\w-])%s(?![\w-])" % re.escape(row_id))
            if any(token.search(core.visible_text(core._without_code(text)))
                   for other in rows[position + 1:] for text in other.cells):
                continue
        elif section.title in CLOSED and state_at is not None and state_at < len(cells):
            if starts_with(current_state(cells[state_at]), CLOSED[section.title]):
                continue
        values = []
        for index, text in enumerate(cells):
            values.append(current_state(text) if index in (state_at, result_at) else current_value(text, start))
        shown.append(row_text(header, values))
    if not shown:
        return ["None."], 0, len(rows)
    lines = [row_text(header, [cell.strip() for cell in header]), "|" + "---|" * len(header)] + shown
    return lines, len(shown), len(rows)


def build(record):
    """Return (the view's text, the JSON list of sections, left-out titles)."""
    start = core.amendment_rules_from(record)
    title = record.title or "PROJECT"
    name = os.path.basename(record.path)
    out = [LEGEND, "# %s_CURRENT" % title, "",
           "A view made by %s %s (record_core %s) from `%s`, SHA-256 `%s`: the snapshots, the rows not closed, and "
           "each cell at its current value. It is not the record; never edit it." % (
               NAME, __version__, core.__version__, name, record.sha256)]
    sections, left_out = [], []
    for section in record.sections(level=2):
        if section.title in SNAPSHOTS:
            body = record.lines[section.line:section.last_line]
            while body and not body[-1].strip():
                body = body[:-1]
            while body and not body[0].strip():
                body = body[1:]
            out += ["", "## %s" % section.title, ""] + body
            sections.append({"section": section.title, "kind": "snapshot"})
        elif section.title in CLOSED or section.title in SHOWN_IN_FULL or section.title == TEST_RECORD:
            lines, shown, total = ledger_view(record, section, start)
            out += ["", "## %s" % section.title, ""] + lines
            sections.append({"section": section.title, "kind": "ledger", "rows_shown": shown, "rows_total": total})
        else:
            left_out.append(section.title)
    return "\n".join(out) + "\n", sections, left_out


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
    text, sections, left_out = build(record)
    output["sections"] = sections
    output["left_out"] = left_out
    if twice:
        output["defined_twice"] = twice
        return 1
    if os.path.exists(options["out"]):
        output["error"] = "the output file %s exists already" % options["out"]
        return 2
    data = text.encode("utf-8")
    with open(options["out"], "xb") as handle:
        handle.write(data)
    output["out"] = options["out"]
    output["out_bytes"] = len(data)
    output["record_bytes"] = record.size
    return 0


def main(argv, out=print):
    """Write the current view of the record named on the command line."""
    output = {"script": NAME, "version": __version__, "core": core.__version__, "exit_code": 2, "error": "",
              "path": None, "sections": [], "left_out": [], "defined_twice": [], "out": None, "out_bytes": None,
              "record_bytes": None}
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
        out("%s: not written: IDs defined twice: %s" % (output["path"], ", ".join(output["defined_twice"])))
    else:
        out("%s: view written to %s, %d bytes (the record is %d)" % (output["path"], output["out"],
                                                                     output["out_bytes"], output["record_bytes"]))
    return code


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    sys.exit(main(sys.argv))
