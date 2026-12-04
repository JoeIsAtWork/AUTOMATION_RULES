# Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
# Anything an AI wrote without [M] or [A] is a verified fact.
#
# Name:    tests_to_do_build.py
# Version: 1.0.0
# Date:    2026-12-04
# Usage:   python3 -I tests_to_do_build.py --out "<new file>" "<PROJECT_X.md>"
#            --out     the output file; it must not exist yet. It gets only
#                      the Tests to do table, header row first, or the one
#                      line "None.", with LF line ends.
#          Needs record_core.py 2.1.0 or later in the same folder.
# Output:  line 1: one JSON object (keys sorted); then a short text summary.
# Exit:    0 table written, 1 not written because the record defines an ID
#          twice, 2 could not run.
# History: 1.0.0  2026-12-04  First version (AIUPR_Scripts UPD-040,
#                             md-Project_Reader REQ-003 part 2, D-026).
#                             Claude (Opus 5.5)
"""Build the Tests to do table of a project record (AIUPR-1.41 section 5,
Record format rule 20).

[V] Record format rule 20a: the table has one row for each update item that
is Applied and not yet Verified; one for each Test record row whose result
is Not run, Blocked or Requires hardware test, unless a later Test record row
names that row; and one for each open item of an AIUPR - TEST checklist. The
owner's rows come first. Rule 20b: For names the UPD- or T- ID the row comes
from; Level is L0 to L5; Who is Owner or AI.

How the rows are made:
  - A row whose For ID already has a row in the current table keeps that
    row's What to test, How, Level and Who as written (D-026), so text a
    person wrote is not replaced at each save.
  - A new row gets What to test from the update item's Item, or the Test
    record row's What, at its current value (Record format rules 8b and
    8d); How "to be written"; Who "AI"; and Level "L2" for an update item or
    the Test record row's own Level (D-026).
  - A current row whose For is not one UPD- or T- ID is kept as written,
    after the others: [A] such a row is an open AIUPR - TEST checklist item,
    which the record holds nowhere else.
  - Order: the owner's rows first; then update items, then Test record rows,
    each in ID order; then the kept rows in their order. [A] rule 20a gives
    no order beyond "the owner's rows come first".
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
NAME = "tests_to_do_build.py"
CORE_NEEDED = (2, 1)
USAGE = 'usage: python3 -I tests_to_do_build.py --out "<new file>" "<PROJECT_X.md>"'
COLUMNS = ("What to test", "How", "For", "Level", "Who")
# Test record results that put a row in the table (Record format rule 20a).
OPEN_RESULTS = ("Not run", "Blocked", "Requires hardware test")
# What a new row gets (D-026).
NEW_HOW = "to be written"
NEW_LEVEL = "L2"
NEW_WHO = "AI"
_ROW_ID = re.compile(r"(UPD|T)-([0-9]{3,})")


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
    spans as written. An amendment form inside a code span is an example,
    not an amendment.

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
    """Return a cell's current value (Record format rules 8b and 8d).

    Args:
        cell: The cell as written.
        start: amendment_rules_from(record): None or "" or a switch time.
            An amendment from the switch on replaces the value; one before
            it, or in a record before AIUPR-1.41, is read together with the
            text before it.
    """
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
    """Return a State or Result cell's current state as a reader sees it:
    the text of its last amendment, or its original text (rule 7)."""
    original, parts = split_cell(cell)
    return core.visible_text(parts[-1][1] if parts else original).strip()


def starts_with(text, words):
    """True when text starts with one of the words, as a whole word."""
    return any(text.startswith(word) and not text[len(word):len(word) + 1].isalpha() for word in words)


def section_table(record, title):
    """Return (header names, rows) of the first table under ## title, or
    (None, [])."""
    for section in record.sections(level=2):
        if section.title == title:
            tables = section.tables()
            if tables:
                return [core.visible_text(cell).strip() for cell in tables[0].header], tables[0].rows
            return None, []
    return None, []


def cell(text):
    """Escape a pipe for a table cell."""
    return text.replace("|", "\\|")


def build(record):
    """Work out the rows of the Tests to do table.

    Returns:
        (rows: list of dicts with what, how, for, level, who, source;
         kept: For values of current rows kept as written;
         dropped: For values of current rows no longer needed).
    """
    start = core.amendment_rules_from(record)
    current = {}
    kept_rows = []
    names, rows = section_table(record, "Tests to do")
    if names is not None and tuple(names) == COLUMNS:
        for row in rows:
            cells = (list(row.cells) + [""] * 5)[:5]
            key = core.visible_text(cells[2]).strip()
            entry = {"what": cells[0], "how": cells[1], "for": cells[2], "level": cells[3], "who": cells[4],
                     "source": "kept"}
            if _ROW_ID.fullmatch(key):
                current.setdefault(key, entry)
            else:
                kept_rows.append(entry)
    found = []
    names, rows = section_table(record, "Update list")
    if names and "ID" in names and "State" in names and "Item" in names:
        for row in rows:
            if len(row.cells) != len(names):
                continue
            item_id = core.visible_text(row.cells[names.index("ID")]).strip()
            if not re.fullmatch(r"UPD-[0-9]{3,}", item_id):
                continue
            if starts_with(current_state(row.cells[names.index("State")]), ("Applied",)):
                found.append((item_id, current_value(row.cells[names.index("Item")], start), NEW_LEVEL))
    names, rows = section_table(record, "Test record")
    if names and "ID" in names and "Result" in names and "What" in names:
        tests = [row for row in rows if len(row.cells) == len(names)]
        for position, row in enumerate(tests):
            test_id = core.visible_text(row.cells[names.index("ID")]).strip()
            if not re.fullmatch(r"T-[0-9]{3,}", test_id):
                continue
            if not starts_with(current_state(row.cells[names.index("Result")]), OPEN_RESULTS):
                continue
            token = re.compile(r"(?<![\w-])%s(?![\w-])" % re.escape(test_id))
            later = any(token.search(core.visible_text(core._without_code(text)))
                        for other in tests[position + 1:] for text in other.cells)
            if later:
                continue
            level = core.visible_text(row.cells[names.index("Level")]).strip() if "Level" in names else NEW_LEVEL
            found.append((test_id, current_value(row.cells[names.index("What")], start),
                          level if re.fullmatch(r"L[0-5]", level) else NEW_LEVEL))
    made = []
    for record_id, what, level in found:
        old = current.get(record_id)
        if old is not None:
            made.append({"what": cell(old["what"]), "how": cell(old["how"]), "for": record_id, "level": cell(old["level"]),
                         "who": cell(old["who"]), "source": "copied"})
        else:
            made.append({"what": cell(what), "how": NEW_HOW, "for": record_id, "level": level, "who": NEW_WHO,
                         "source": "new"})
    kept = [dict(entry, what=cell(entry["what"]), how=cell(entry["how"]), level=cell(entry["level"]),
                 who=cell(entry["who"]), **{"for": cell(entry["for"])}) for entry in kept_rows]

    def order(entry):
        is_owner = core.visible_text(entry["who"]).strip().startswith("Owner")
        found_id = _ROW_ID.fullmatch(core.visible_text(entry["for"]).strip())
        if found_id:
            return (0 if is_owner else 1, 0, 0 if found_id.group(1) == "UPD" else 1, int(found_id.group(2)))
        return (0 if is_owner else 1, 1, 0, 0)

    result = sorted(made + kept, key=order)
    wanted = set(record_id for record_id, _what, _level in found)
    dropped = sorted(key for key in current if key not in wanted)
    return result, [core.visible_text(entry["for"]).strip() for entry in kept_rows], dropped


def table_text(rows):
    """Return the Tests to do table, or the line "None.", ending with one LF."""
    if not rows:
        return "None.\n"
    lines = ["| %s |" % " | ".join(COLUMNS), "|---|---|---|---|---|"]
    for row in rows:
        lines.append("| %s | %s | %s | %s | %s |" % (row["what"], row["how"], row["for"], row["level"], row["who"]))
    return "\n".join(lines) + "\n"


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
    rows, kept, dropped = build(record)
    output["rows"] = [{"for": core.visible_text(row["for"]).strip(), "source": row["source"]} for row in rows]
    output["kept"] = kept
    output["dropped"] = dropped
    if twice:
        output["defined_twice"] = twice
        return 1
    if os.path.exists(options["out"]):
        output["error"] = "the output file %s exists already" % options["out"]
        return 2
    data = table_text(rows).encode("utf-8")
    with open(options["out"], "xb") as handle:
        handle.write(data)
    output["out"] = options["out"]
    output["out_bytes"] = len(data)
    return 0


def main(argv, out=print):
    """Build the Tests to do table for the record named on the command line."""
    output = {"script": NAME, "version": __version__, "core": core.__version__, "exit_code": 2, "error": "",
              "path": None, "rows": [], "kept": [], "dropped": [], "defined_twice": [], "out": None,
              "out_bytes": None}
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
        out("%s: %d rows written to %s (%d copied, %d new, %d kept; %d dropped)" % (
            output["path"], len(output["rows"]), output["out"],
            sum(1 for row in output["rows"] if row["source"] == "copied"),
            sum(1 for row in output["rows"] if row["source"] == "new"), len(output["kept"]), len(output["dropped"])))
    return code


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    sys.exit(main(sys.argv))
