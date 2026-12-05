# Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
# Anything an AI wrote without [M] or [A] is a verified fact.
#
# Name:    record_edit.py
# Version: 1.0.2
# Date:    2026-12-04
# Usage:   Add a row:
#            python3 -I record_edit.py --when "YYYY-MM-DD HH:MM" --by "<who>" --out "<new file>"
#                   --add "<ledger>" [--cell "<column>" "<value>"]... "<PROJECT_X.md>"
#          Amend one cell:
#            python3 -I record_edit.py --when "YYYY-MM-DD HH:MM" --by "<who>" --out "<new file>"
#                   --amend "<ID>" --column "<column>" --value "<complete new value>" "<PROJECT_X.md>"
#            --when    the time of the change, read from a clock and passed in.
#            --by      "Owner" or "<AI name> (<model>)", for example "Claude (Opus 5.5)".
#                      With --add also "Owner; <AI name> (<model>)" or
#                      "Owner; recorded by <AI name> (<model>)", written as
#                      given; --amend keeps the first two (Record format
#                      rule 8's amendment form).
#            --out     the output file: the whole edited record. It must not
#                      exist yet. The record itself is never changed.
#            --add     the ledger's ## heading, for example "Request ledger".
#                      Give every column with --cell except Date and By,
#                      which come from --when and --by; ID may be left out
#                      to take the next free one.
#            --amend   the ID of the row; --column the column to amend;
#                      --value the cell's complete new value (Record format
#                      rule 8a). Spaces around a value are taken off.
#          Needs record_core.py 2.1.0 or later in the same folder.
# Output:  line 1: one JSON object (keys sorted); then a short text summary.
# Exit:    0 written; 1 refused, nothing written (the JSON lists why); 2
#          could not run (bad arguments, a file that can't be read, not a
#          record, --out exists).
# History: 1.0.0  2026-12-04  First version (AIUPR_Scripts UPD-042,
#                             md-Project_Reader REQ-003 part 1, D-025: the
#                             time passed in, the edited record written as a
#                             new file). Claude (Opus 5.5)
#          1.0.1  2026-12-04  Findings are compared with every number taken
#                             out, so a size finding whose byte count changes
#                             is not taken for a new one; a record over
#                             150,000 bytes can be edited (AIUPR_Scripts
#                             UPD-051, md-Project_Reader REQ-004 part 1).
#                             Claude (Opus 5.5)
#          1.0.2  2026-12-04  --by with --add also takes "Owner; <AI name>
#                             (<model>)" and "Owner; recorded by <AI name>
#                             (<model>)" (AIUPR_Scripts UPD-058,
#                             md-Project_Reader REQ-005). Claude (Opus 5.5)
"""Add one ledger row, or amend one cell, and write the whole record anew.

What it does, by [V] AIUPR-1.41 section 5, Record format rules:
  - Add (rules 4, 5, 7, 9): the row goes at the end of the ledger's table,
    which keeps rows in ID order. ID, if given, must have the ledger's
    prefix, be defined nowhere in the record and be higher than every ID of
    that prefix there; left out, it is the next free one. Date is --when,
    By is --by. A State cell must start with a state word. A ledger that is
    the one line "None." gets its table. A cell over 500 characters is
    refused (rule 10: the cell keeps a short summary, which only a person or
    an AI can write).
  - Amend (rules 7, 8a to 8c): the cell gets "**Amended <when>** by <by>:
    <complete value>". When that would make the cell longer than 500
    characters, the cell gets "See ### <ID> notes, amendment of <when>" and
    the complete value goes at the end of the ### <ID> notes block under the
    same amendment header; a missing block is made, directly under the
    table, in ID order among the other notes blocks (rule 10). The ID and
    Date columns are never amended. A State cell's value must start with a
    state word.
  - Then the record is checked with record_core's format check before and
    after: any finding the edit adds refuses it. Findings are compared with
    every number in their text taken out (1.0.1).
Refused as well: an unknown ledger, column or ID; a value with a line end;
a --by not in a form above (with --add the two Owner forms too); a record whose line ends
are not LF. [A] IDs in the record's archive are not read, so an ID used only
there is not seen; [A] a ledger in ### group tables (Hardware) takes no new
row, only amendments.
Untouched lines are written byte for byte. No clock, no network, standard
library only.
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

__version__ = "1.0.2"
NAME = "record_edit.py"
CORE_NEEDED = (2, 1)
USAGE = ('usage: python3 -I record_edit.py --when "YYYY-MM-DD HH:MM" --by "<who>" --out "<new file>" '
         '(--add "<ledger>" [--cell "<column>" "<value>"]... | --amend "<ID>" --column "<column>" --value "<value>") '
         '"<PROJECT_X.md>"')
_WHEN = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}")
_AI_BY = r"(?:%s)(?: [A-Za-z0-9.]+)* \([^()|\n]+\)" % "|".join(core.AI_NAMES)
_BY = re.compile(r"Owner|" + _AI_BY)
# The By forms the owner's records use on rows they add (md-Project_Reader
# REQ-005); [A] the rules name neither (md-Project_Reader FR-004).
_BY_ROW = re.compile(r"Owner; (?:recorded by )?" + _AI_BY)
_NUMBER = re.compile(r"[0-9]+")
AUTO_COLUMNS = ("Date", "By")
FIXED_COLUMNS = ("ID", "Date")


def parse_args(args):
    """Return (options, paths, error)."""
    options = {"when": None, "by": None, "out": None, "add": None, "amend": None, "column": None, "value": None,
               "cells": []}
    paths = []
    index = 0
    while index < len(args):
        arg = args[index]
        if arg == "--cell":
            if index + 2 >= len(args):
                return options, paths, "--cell needs a column and a value"
            options["cells"].append((args[index + 1], args[index + 2].strip()))
            index += 3
            continue
        if arg in ("--when", "--by", "--out", "--add", "--amend", "--column", "--value"):
            if index + 1 >= len(args):
                return options, paths, "%s needs a value" % arg
            options[arg[2:]] = args[index + 1].strip() if arg == "--value" else args[index + 1]
            index += 2
            continue
        if arg.startswith("--"):
            return options, paths, "unknown option %s" % arg
        paths.append(arg)
        index += 1
    if len(paths) != 1:
        return options, paths, "name exactly one record"
    for key in ("when", "by", "out"):
        if options[key] is None:
            return options, paths, "--%s is needed" % key
    if not _WHEN.fullmatch(options["when"]):
        return options, paths, '--when "%s" is not YYYY-MM-DD HH:MM' % options["when"]
    if (options["add"] is None) == (options["amend"] is None):
        return options, paths, "give either --add or --amend"
    if options["amend"] is not None and (options["column"] is None or options["value"] is None or options["cells"]):
        return options, paths, "--amend needs --column and --value, and no --cell"
    if options["add"] is not None and (options["column"] is not None or options["value"] is not None):
        return options, paths, "--add takes --cell, not --column or --value"
    return options, paths, ""


def ledger_of(record, title):
    """Return the Ledger (record_core) for a ## heading in this record."""
    if core.template_version(record) is not None:
        ledgers = core.TEMPLATE_LEDGERS
    else:
        ledgers = core.ledgers_for(core.format_rules_version(record))
    return next((ledger for ledger in ledgers if ledger.section == title), None)


def cell_text(value):
    """A value as a table cell: a pipe is written \\|."""
    return value.replace("|", "\\|")


def finding_keys(findings):
    """Findings as (kind, text) with every number written N, counted, to
    compare a record before and after an edit. Line numbers shift and byte
    counts change with any edit; a finding the edit adds still adds one more
    of its kind and text (REQ-004 part 1)."""
    keys = {}
    for finding in findings:
        key = (finding.kind, _NUMBER.sub("N", finding.text))
        keys[key] = keys.get(key, 0) + 1
    return keys


def id_number(record_id, prefix):
    found = re.fullmatch(re.escape(prefix) + r"([0-9]{3,})", record_id)
    return int(found.group(1)) if found else None


def add_row(record, options, refused):
    """Return the new lines, or None when refused."""
    title = options["add"]
    section = next((s for s in record.sections(level=2) if s.title == title), None)
    ledger = ledger_of(record, title)
    if section is None or ledger is None:
        refused.append('"%s" is not a ledger of this record' % title)
        return None
    tables = section.tables()
    groups = [child for child in section.children if child.tables() and not core._NOTES_HEADING.fullmatch(child.title)]
    if not tables and groups:
        refused.append("## %s is in ### group tables; add the row by hand" % title)
        return None
    if tables:
        table = tables[0]
        columns = [core.visible_text(cell).strip() for cell in table.header]
    else:
        table = None
        columns = list(ledger.columns)
        if not any(core._is_none_line(block) for block in section.blocks):
            refused.append('## %s has no table and is not the line "None."' % title)
            return None
    given = {}
    for column, value in options["cells"]:
        if column not in columns:
            refused.append('"%s" is not a column of %s: %s' % (column, title, ", ".join(columns)))
        elif column in AUTO_COLUMNS:
            refused.append("%s comes from --when or --by; don't give it" % column)
        elif column in given:
            refused.append("%s is given twice" % column)
        else:
            given[column] = value
    defined = core.id_index(record)
    used = [n for n in (id_number(i, ledger.prefix) for i in defined) if n is not None]
    new_id = given.get("ID")
    if new_id is None and "ID" in columns:
        new_id = core.next_id(record, ledger.prefix)
        given["ID"] = new_id
    elif new_id is not None:
        number = id_number(new_id, ledger.prefix)
        if number is None:
            refused.append('"%s" is not %sNNN (3 or more digits)' % (new_id, ledger.prefix))
        elif new_id in defined:
            refused.append("%s is defined already (line %d)" % (new_id, defined[new_id]))
        elif used and number <= max(used):
            refused.append("%s is out of ID order: %s%03d is used already" % (new_id, ledger.prefix, max(used)))
    if "Date" in columns:
        given["Date"] = options["when"]
    if "By" in columns:
        given["By"] = options["by"]
    for column in columns:
        if column not in given:
            refused.append("%s is not given" % column)
    for column, value in given.items():
        if "\n" in value or "\r" in value:
            refused.append("the %s value has a line end" % column)
        if len(cell_text(value)) > core.LONG_CELL_CHARS:
            refused.append("the %s value is %d characters; a cell holds at most %d: write a short summary"
                           % (column, len(cell_text(value)), core.LONG_CELL_CHARS))
    if ledger.state_column in given and not core._starts_with_state(given[ledger.state_column], ledger):
        refused.append('the %s value does not start with a state word: %s'
                       % (ledger.state_column, ", ".join(ledger.states)))
    if refused:
        return None
    row = "| %s |" % " | ".join(cell_text(given[column]) for column in columns)
    lines = list(record.lines)
    if table is not None:
        lines.insert(table.last_line, row)
    else:
        block = next(block for block in section.blocks if core._is_none_line(block))
        lines[block.first_line - 1:block.last_line] = [
            "| %s |" % " | ".join(columns), "|" + "---|" * len(columns), row]
    return lines


def amend_cell(record, options, refused):
    """Return the new lines, or None when refused."""
    record_id = options["amend"]
    column = options["column"]
    value = options["value"]
    when, by = options["when"], options["by"]
    defined = core.id_index(record)
    if record_id not in defined:
        refused.append("%s is not defined in this record" % record_id)
        return None
    line_number = defined[record_id]
    section = core.section_at(record, line_number)
    while section.level > 2:
        section = next(s for s in record.sections(level=2) if s.line <= section.line <= s.last_line)
    ledger = ledger_of(record, section.title)
    if ledger is None:
        refused.append("%s is defined under ## %s, which is not a ledger" % (record_id, section.title))
        return None
    table = next((block for _s, block in record.blocks() if block.kind == core.KIND_TABLE
                  and block.first_line <= line_number <= block.last_line), None)
    row = next(row for row in table.rows if row.line == line_number)
    columns = [core.visible_text(cell).strip() for cell in table.header]
    if column not in columns:
        refused.append('"%s" is not a column of %s: %s' % (column, section.title, ", ".join(columns)))
        return None
    if column in FIXED_COLUMNS:
        refused.append("the %s column is never amended" % column)
    if "\n" in value or "\r" in value:
        refused.append("the value has a line end")
    if column == ledger.state_column and not core._starts_with_state(value, ledger):
        refused.append("the value does not start with a state word: %s" % ", ".join(ledger.states))
    if not row.fits:
        refused.append("the row of %s has %d cells; its header has %d" % (record_id, len(row.cells), len(columns)))
    if refused:
        return None
    header = "**Amended %s** by %s: " % (when, by)
    raw = record.lines[line_number - 1]
    # Cut the raw line at its unescaped pipes, so each cell keeps its text.
    pipes = [match.start() for match in core._UNESCAPED_PIPE.finditer(raw)]
    stripped = raw.strip()
    starts = 1 if stripped.startswith("|") else 0
    index = columns.index(column)
    left, right = pipes[index + starts - 1], pipes[index + starts]
    old_cell = raw[left + 1:right].strip()
    new_cell = "%s %s%s" % (old_cell, header, cell_text(value))
    lines = list(record.lines)
    if len(new_cell) <= core.LONG_CELL_CHARS:
        lines[line_number - 1] = raw[:left + 1] + " " + new_cell + " " + raw[right:]
        return lines
    pointer = "See ### %s notes, amendment of %s" % (record_id, when)
    lines[line_number - 1] = raw[:left + 1] + " %s %s%s " % (old_cell, header, pointer) + raw[right:]
    entry = header + value
    block = next((child for child in section.children if child.title == "%s notes" % record_id), None)
    if block is not None:
        end = block.last_line
        while end > block.line and not record.lines[end - 1].strip():
            end -= 1
        lines[end:end] = ["", entry]
        return lines
    # A new block, in ID order among the notes blocks under this ledger.
    number = id_number(record_id, ledger.prefix)
    place = None
    for child in section.children:
        found = core._NOTES_HEADING.fullmatch(child.title)
        other = id_number(found.group(1), ledger.prefix) if found else None
        if other is None or (number is not None and other > number):
            place = child.line - 1
            break
    new = ["### %s notes" % record_id, "", entry, ""]
    if place is None:
        end = section.last_line
        while end > section.line and not record.lines[end - 1].strip():
            end -= 1
        lines[end:end] = [""] + new[:-1]
    else:
        lines[place:place] = new
    return lines


def run(path, options, output):
    """Do the work; fill output; return the exit code."""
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
    if os.path.exists(options["out"]):
        output["error"] = "the output file %s exists already" % options["out"]
        return 2
    refused = output["refused"]
    if record.line_ending not in ("LF", "none") or record.bom:
        refused.append("the record's line ends are %s%s; only LF records are edited"
                       % (record.line_ending, " with a byte-order mark" if record.bom else ""))
    if options["add"] is not None and _BY_ROW.fullmatch(options["by"]):
        pass
    elif options["amend"] is not None and _BY_ROW.fullmatch(options["by"]):
        refused.append('--by "%s" is for a new row only; an amendment is by Owner or <AI name> (<model>) '
                       "(Record format rule 8)" % options["by"])
    elif not _BY.fullmatch(options["by"]):
        refused.append('--by "%s" is not Owner or <AI name> (<model>)%s' % (
            options["by"], "" if options["amend"] is not None else
            ', or Owner; <AI name> (<model>), or Owner; recorded by <AI name> (<model>)'))
    if refused:
        return 1
    lines = add_row(record, options, refused) if options["add"] is not None else amend_cell(record, options, refused)
    if lines is None:
        return 1
    text = "\n".join(lines) + "\n"
    edited = core.parse_text(text, record.path, len(text.encode("utf-8")), "")
    edited.bom = False
    old_findings, new_findings = core.check_format(record), core.check_format(edited)
    before, after = finding_keys(old_findings), finding_keys(new_findings)
    old_texts = set((finding.kind, finding.text) for finding in old_findings)
    added = []
    for key in sorted(after):
        if after[key] > before.get(key, 0):
            # Name the finding as written: one whose exact text is new, else the last of its kind.
            same = [f for f in new_findings if (f.kind, _NUMBER.sub("N", f.text)) == key]
            shown = next((f for f in same if (f.kind, f.text) not in old_texts), same[-1])
            added.append("%s: %s (line %d)" % (shown.kind, shown.text, shown.line))
    if added:
        refused.extend("the edit adds a finding: %s" % text for text in added)
        return 1
    data = text.encode("utf-8")
    with open(options["out"], "xb") as handle:
        handle.write(data)
    output["out"] = options["out"]
    output["out_bytes"] = len(data)
    output["first_changed_line"] = next((number + 1 for number in range(len(lines))
                                         if number >= len(record.lines) or lines[number] != record.lines[number]), None)
    added_ids = sorted(set(core.id_index(edited)) - set(core.id_index(record)))
    output["id"] = options["amend"] or (added_ids[0] if added_ids else None)
    return 0


def main(argv, out=print):
    """Make the one edit the command line asks for."""
    output = {"script": NAME, "version": __version__, "core": core.__version__, "exit_code": 2, "error": "",
              "path": None, "refused": [], "out": None, "out_bytes": None, "first_changed_line": None, "id": None}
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
        for reason in output["refused"]:
            out("refused: %s" % reason)
    else:
        out("%s: %s %s, written to %s (%d bytes); first changed line %s" % (
            output["path"], "added" if output["id"] and not options["amend"] else "amended", output["id"],
            output["out"], output["out_bytes"], output["first_changed_line"]))
    return code


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    sys.exit(main(sys.argv))
