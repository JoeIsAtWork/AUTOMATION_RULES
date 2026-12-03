# Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
# Anything an AI wrote without [M] or [A] is a verified fact.
#
# Name:    contents_build.py
# Version: 1.1.1
# Date:    2026-12-03
# Usage:   python3 -I contents_build.py --out "<new file>" [--archive "<PROJECT_X_ARCHIVE.md>"] "<PROJECT_X.md>"
#            --out     the output file; it must not exist yet. It gets only
#                      the Contents table, header row first, LF line ends.
#            --archive the record's archive, when it is not beside the record
#                      as PROJECT_<Project>_ARCHIVE.md.
#          Needs record_core.py 1.0.0 or later in the same folder.
# Output:  line 1: one JSON object (keys sorted); then a short text summary.
# Exit:    0 table written, 1 not written because the record defines an ID
#          twice (in itself or in its archive), 2 could not run.
# History: 1.0.0  2026-12-03  First version, AIUPR_Scripts SCR-1.0 (UPD-003).
#                             Claude (Opus 5.5)
#          1.1.0  2026-12-03  Layout of the plan's sample, PROJECT_Rotary_Table.md
#                             Contents (UPD-003, owner 14:46): IDs is the
#                             prefix, Count and Highest ID empty for none,
#                             short Holds, archive counts in Holds, the
#                             archive row's form. Claude (Opus 5.5)
#          1.1.1  2026-12-03  No __pycache__ left beside the scripts:
#                             sys.dont_write_bytecode before record_core is
#                             imported (UPD-009, P-001); the header Version
#                             line, 1.0.0 in 1.1.0 (E-003), now matches.
#                             Claude (Opus 5.5)
"""Build the Contents table of a project record (AIUPR-1.39 section 5,
Record format rule 18), in the layout of the sample the AIUPR_Scripts plan
names: the Contents table of PROJECT_Rotary_Table.md ([V] owner's upload
2026-12-03 14:46, save 18, lines 24 to 52).

The table is | Section | Holds | IDs | Count | Highest ID |, one row for each
## section present, in file order, then one row for the archive:
  - Holds: a short text per section (HOLDS, the sample's words); a ledger
    with archived rows adds "(<n> more in the archive)"; Hardware in group
    tables adds ", in <n> groups"; Project notes lists its ### headings.
  - IDs: the ledger's ID prefix (for example "UPD-"), or "none".
  - Count: how many IDs the record defines in that section; empty for none.
  - Highest ID: the highest number used with that prefix in the record or its
    archive; empty for none.
  - The archive row: "`<archive>`: old closed rows, word for word (<prefix>:
    <count>, <lowest> to <highest>; ...)", the prefixes, the total count, and
    an empty Highest ID.
The record and archive are opened for reading only; the one file written is
--out, which must be new. No clock, no network, standard library only.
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

__version__ = "1.1.1"
NAME = "contents_build.py"
CORE_NEEDED = (1, 0)
_RECORD_NAME = re.compile(r"(PROJECT_.+)\.md", re.IGNORECASE)
_NUMBERED = re.compile(r"([A-Z][A-Z]*-)([0-9]{3,})[A-Za-z]?")
USAGE = ('usage: python3 -I contents_build.py --out "<new file>" [--archive "<archive.md>"] '
         '"<PROJECT_X.md>"')

# Holds texts, word for word from the sample [V] PROJECT_Rotary_Table.md
# lines 28 to 51. "Images and drawings" and "How it works" are not in the
# sample; their texts are [A], written to match.
HOLDS = {
    "Record header": "The fixed header table",
    "Contents": "This table, built by script",
    "Current state": "Where the project stands; the Next action line",
    "Tests to do": "What still needs testing, rebuilt at each save",
    "Safety notes": "Hazards and what protects against them",
    "Brief and project rules": "Setup answers 1 to 12; standing preferences",
    "Folders": "Save-to folders",
    "Current versions": "Each file's version, size and SHA-256",
    "Update list": "Planned and built changes",
    "Request ledger": "Every owner request",
    "Decisions": "Owner decisions",
    "Problems and risks": "Problems (P-)",
    "Review findings": "Review findings (F-)",
    "Error ledger": "Corrected AI claims",
    "Hardware": "One row per part",
    "PCB boards": "Board index, notes and blocks",
    "Images and drawings": "Pictures and drawings, and whether each is current",
    "Pin map, wiring, settings": "Pins, wiring and grounding",
    "How it works": "How the software behaves",
    "Test record": "Tests, level and result",
    "Sources": "Links and sources",
    "Unverified claims": "Claims still [M] or [A]",
    "Changelog": "What changed at each save",
    "Fix-the-rules list": "Gaps in the rules",
    "Addendum": "Project-only rules",
    "Project notes": "Only what fits nowhere above",
}
PREFIX_OF = dict((ledger.section, ledger.prefix) for ledger in core.TEMPLATE_LEDGERS)


def parse_args(args):
    """Return (options, paths, error)."""
    options = {"out": None, "archive": None}
    paths = []
    index = 0
    while index < len(args):
        arg = args[index]
        if arg in ("--out", "--archive"):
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


def archive_path(path, given):
    """Return the archive to read: given, or PROJECT_<Project>_ARCHIVE.md
    beside the record when it exists, or None."""
    if given is not None:
        return given
    found = _RECORD_NAME.fullmatch(os.path.basename(path))
    if not found or found.group(1).upper().endswith("_ARCHIVE"):
        return None
    beside = os.path.join(os.path.dirname(path), found.group(1) + "_ARCHIVE.md")
    return beside if os.path.isfile(beside) else None


def numbered(record_id):
    """Return (prefix, number) of an ID such as "UPD-012", or None."""
    found = _NUMBERED.fullmatch(record_id)
    return (found.group(1), int(found.group(2))) if found else None


def ids_by_section(record):
    """Return {section title: [IDs defined in it, file order]} and the list of
    IDs defined twice in the record."""
    index = core.id_index(record)
    twice = []
    seen = set()
    for record_id, _line in core._id_definitions(record):
        if record_id in seen and record_id not in twice:
            twice.append(record_id)
        seen.add(record_id)
    found = {}
    for section in record.sections(level=2):
        found[section.title] = [record_id for record_id, line in sorted(index.items(), key=lambda item: item[1])
                                if section.line <= line <= section.last_line]
    return found, twice


def highest(ids, prefix):
    """Return the ID with the highest number for this prefix, or None."""
    best = None
    for record_id in ids:
        parts = numbered(record_id)
        if parts and parts[0] == prefix and (best is None or parts[1] > numbered(best)[1]):
            best = record_id
    return best


def lowest(ids, prefix):
    """Return the ID with the lowest number for this prefix, or None."""
    best = None
    for record_id in ids:
        parts = numbered(record_id)
        if parts and parts[0] == prefix and (best is None or parts[1] < numbered(best)[1]):
            best = record_id
    return best


def cell(text):
    """Escape a pipe for a table cell."""
    return text.replace("|", "\\|")


def holds_text(section, prefix, archived):
    """Return the Holds text of one section."""
    text = HOLDS.get(section.title, "Not a section of the record format")
    if section.title == "Hardware":
        groups = [child for child in section.children if child.tables()]
        if groups:
            text += ", in %d groups" % len(groups)
    if section.title == "Project notes" and section.children:
        text = "; ".join(child.title for child in section.children)
    count = sum(1 for record_id in archived if prefix and core.id_family(record_id) == prefix)
    if count:
        text += " (%d more in the archive)" % count
    return text


def build(record, archive, archive_name):
    """Build the table rows.

    Returns:
        (list of row dicts, list of IDs defined twice).
    """
    found, twice = ids_by_section(record)
    archived = list(core.id_index(archive)) if archive is not None else []
    if archive is not None:
        _found, twice_archive = ids_by_section(archive)
        twice += [record_id for record_id in twice_archive if record_id not in twice]
        in_record = core.id_index(record)
        twice += [record_id for record_id in archived if record_id in in_record and record_id not in twice]
    all_ids = list(core.id_index(record)) + archived
    rows = []
    order = []
    for section in record.sections(level=2):
        ids = found.get(section.title, [])
        prefix = PREFIX_OF.get(section.title)
        if prefix:
            order.append(prefix)
            top = highest(all_ids, prefix)
            rows.append({"section": section.title, "holds": holds_text(section, prefix, archived), "ids": prefix,
                         "count": str(len(ids)), "highest": top or ""})
        else:
            rows.append({"section": section.title, "holds": holds_text(section, None, archived), "ids": "none",
                         "count": "", "highest": ""})
    if archive is not None:
        prefixes = [p for p in order if any(core.id_family(i) == p for i in archived)]
        for record_id in archived:
            family = core.id_family(record_id)
            if family not in prefixes:
                prefixes.append(family)
        parts = []
        for prefix in prefixes:
            mine = [i for i in archived if core.id_family(i) == prefix]
            parts.append("%s: %d, %s to %s" % (prefix.rstrip("-"), len(mine), lowest(mine, prefix) or mine[0],
                                              highest(mine, prefix) or mine[-1]))
        holds = "`%s`: old closed rows, word for word" % os.path.basename(archive_name)
        if parts:
            holds += " (%s)" % "; ".join(parts)
        rows.append({"section": "Archive", "holds": holds, "ids": ", ".join(prefixes) or "none",
                     "count": str(len(archived)) if archived else "", "highest": ""})
    return rows, twice


def table_text(rows):
    """Return the Contents table as text, LF line ends, ending with one LF."""
    lines = ["| Section | Holds | IDs | Count | Highest ID |", "|---|---|---|---|---|"]
    for row in rows:
        lines.append("| %s | %s | %s | %s | %s |" % tuple(cell(row[key]) for key in
                                                       ("section", "holds", "ids", "count", "highest")))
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
    archive = None
    archive_file = archive_path(path, options["archive"])
    if archive_file is not None:
        output["archive"] = archive_file
        try:
            archive = core.read_record(archive_file)
        except OSError as error:
            output["error"] = "can't read the archive: %s" % (error.strerror or error)
            return 2
    output["record_bytes"] = record.size
    output["required"] = record.size >= core.CONTENTS_FROM_BYTES or archive is not None
    rows, twice = build(record, archive, archive_file or "")
    output["rows"] = rows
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
    """Build the Contents table for the record named on the command line."""
    output = {"script": NAME, "version": __version__, "core": core.__version__, "exit_code": 2, "error": "",
              "path": None, "archive": None, "record_bytes": None, "required": None, "rows": [],
              "defined_twice": [], "out": None, "out_bytes": None}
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
        out("%s: %d rows written to %s (%s)" % (output["path"], len(output["rows"]), output["out"],
                                               "Contents required" if output["required"] else
                                               "Contents not required under %d bytes with no archive"
                                               % core.CONTENTS_FROM_BYTES))
    return code


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    sys.exit(main(sys.argv))
