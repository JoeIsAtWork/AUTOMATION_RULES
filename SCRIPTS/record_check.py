# Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
# Anything an AI wrote without [M] or [A] is a verified fact.
#
# Name:    record_check.py
# Version: 1.5.0
# Date:    2026-12-19
# Usage:   python3 -I record_check.py [--summary] [--lines "<a,b-c>"] [--ids "<ID,ID>"]
#                  [--by "<who>"] [--when "YYYY-MM-DD HH:MM"]
#                  [--archive "<PROJECT_X_ARCHIVE.md>"] [--this-save "<C-nnn>"]
#                  [--previous "<PROJECT_X.md as at the previous save>"]
#                  "<PROJECT_X.md>" ["<PROJECT_Y.md>" ...]
#            --summary short output: the JSON holds counts by kind and only
#                      the findings on rows that are not exempt (Record
#                      format rule 15b); exempt rows get one count line per
#                      ledger; Current versions files not beside the record
#                      get one warning line. The check itself is the same.
#            --lines   report only the findings on these lines, for example
#                      "264,321-330"; only with one record.
#            --ids     report only the findings on the rows that define these
#                      IDs, for example "UPD-118,R-340"; only with one record.
#                      With --lines or --ids the summary line and the exit
#                      code still cover the whole record.
#            --by      who ran the check, for the Test record row (default Owner)
#            --when    the time of the check, for the Test record row; read it
#                      from a clock and pass it in. Without it no row is given.
#            --archive the record's archive, when it is not beside the record
#                      as PROJECT_<Project>_ARCHIVE.md; only with one record.
#            --this-save the ID of this save's own Changelog row, when the
#                      record checked already holds it: check item j then
#                      takes the Changelog row before it as the previous
#                      save; without it the newest Changelog row counts.
#                      Only with one record.
#            --previous the record as it was at the previous save (for
#                      example from the last checkpoint .zip): check item j
#                      also checks every Hardware row whose ID it doesn't
#                      define, whatever its Date. Without it, a record that
#                      gets item j gets one warning line. Only with one
#                      record.
#            --previous and --this-save together: every Hardware items
#                      (HI-) or PCB board parts (BI-) row new, changed or
#                      gone since the previous record that this save's
#                      Changelog row doesn't name is a "hand edit" finding
#                      (Record format rule 4i; record_core 2.6.0). A record
#                      with such rows checked without both gets one warning
#                      line.
#          A record under AIUPR-1.41 or later also gets one warning line for
#          each amendment that may not hold its cell's complete value
#          (Record format rule 8a): "line <n>: ...". Warnings don't change
#          the exit code; --lines and --ids select them as they do findings.
#          Needs record_core.py 2.6.0 or later in the same folder.
# Output:  line 1: one JSON object (keys sorted); then a short text summary.
# Exit:    0 passed, 1 findings, 2 could not run (bad arguments, a file that
#          can't be read or is not a project record), 3 a finding that stops
#          the save (Record format rule 14j, "hardware form"; AIUPR-1.50),
#          whatever else was found. With two or more records, 2 wins, then 3.
#          A record under AIUPR-1.50 or later built from the template also
#          gets check item j and the board match (record_core 2.2.0); the
#          JSON lists item j's findings again under "stops_save".
# History: 1.0.0  2026-12-03  First version, AIUPR_Scripts SCR-1.0 (UPD-002).
#                             Ported from md_project_reader_check.py 0.4.0
#                             (SHA-256 704c4dfb1dbac4d7a0a2f8f0af8ef22fade8d5718318e85f47b75394e891a686)
#                             [V] GitHub commit 38f4ed2: JSON output, the
#                             time passed in (no clock), the archive read.
#                             Claude (Opus 5.5)
#          1.0.1  2026-12-03  No __pycache__ left beside the scripts:
#                             sys.dont_write_bytecode before record_core is
#                             imported (UPD-009, P-001).
#                             Claude (Opus 5.5)
#          1.1.0  2026-12-03  --summary (UPD-013), --lines and --ids
#                             (UPD-014), and warning lines for an archive or
#                             Current versions files not beside the record
#                             (UPD-016); the JSON gains "warnings".
#                             Claude (Opus 5.5)
#          1.2.0  2026-12-04  Rule 8a warnings from record_core 2.1.0
#                             (partial_amendments), one line each with its line
#                             number; needs record_core 2.1.0 (Rotary_Table
#                             REQ-001, AIUPR_Scripts UPD-034). Claude (Opus 5.5)
#          1.3.0  2026-12-07  AIUPR-1.50 (MediaWiki_Hardware_Page_Creator
#                             REQ-004 and REQ-005, AIUPR_Scripts UPD-073):
#                             --this-save, exit code 3 and "stops_save" for
#                             check item j; needs record_core 2.2.0.
#                             Claude (Opus 5.5)
#          1.4.0  2026-12-07  --previous (MediaWiki_Hardware_Page_Creator
#                             REQ-006, AIUPR_Scripts UPD-074); needs
#                             record_core 2.3.0. Claude (Opus 5.5)
#          1.5.0  2026-12-19  Owner REQ-005 part 2 (AIUPR_Scripts UPD-087,
#                             SCR-1.28): the rule 14k checks, frozen
#                             sections skipped and hand edits come from
#                             record_core 2.6.0; a warning when HI-/BI- rows
#                             are checked without --previous and
#                             --this-save; needs record_core 2.6.0.
#                             Claude (Opus 5.5)
"""Format check for project records (AIUPR-1.39 section 5, Record format rule 14).

The files are opened for reading only. Nothing in this program writes,
renames or deletes a file. It uses only the Python standard library, no
network and no clock, so the same input gives the same output.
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

__version__ = "1.5.0"
NAME = "record_check.py"
# The oldest record_core.py this file works with.
CORE_NEEDED = (2, 6)
_WHEN = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}")
_RECORD_NAME = re.compile(r"(PROJECT_.+)\.md", re.IGNORECASE)
_LINES = re.compile(r"[0-9]+(?:-[0-9]+)?(?:,[0-9]+(?:-[0-9]+)?)*")
_ARCHIVE_NAMED = re.compile(r"`(PROJECT_[^`/]+_ARCHIVE\.md)`")
# The end of the text of a Current versions finding for a file that is not
# beside the record (record_core _versions_findings).
NOT_BESIDE = "is not beside the record; not compared"

USAGE = ('usage: python3 -I record_check.py [--summary] [--lines "<a,b-c>"] [--ids "<ID,ID>"] '
         '[--by "<who>"] [--when "YYYY-MM-DD HH:MM"] [--archive "<archive.md>"] [--this-save "<C-nnn>"] '
         '[--previous "<previous PROJECT_X.md>"] "<PROJECT_X.md>" ["<PROJECT_Y.md>" ...]')


def parse_args(args):
    """Split the command line into options and record paths.

    Args:
        args: The arguments after the program name.

    Returns:
        (options dict, paths list, error text or "").
    """
    options = {"by": "Owner", "when": None, "archive": None, "summary": False, "lines": None, "ids": None,
               "this-save": None, "previous": None}
    paths = []
    index = 0
    while index < len(args):
        arg = args[index]
        if arg == "--summary":
            options["summary"] = True
            index += 1
            continue
        if arg in ("--by", "--when", "--archive", "--lines", "--ids", "--this-save", "--previous"):
            if index + 1 >= len(args):
                return options, paths, "%s needs a value" % arg
            options[arg[2:]] = args[index + 1]
            index += 2
            continue
        if arg.startswith("--"):
            return options, paths, "unknown option %s" % arg
        paths.append(arg)
        index += 1
    if not paths:
        return options, paths, "no record named"
    if options["when"] is not None and not _WHEN.fullmatch(options["when"]):
        return options, paths, '--when "%s" is not YYYY-MM-DD HH:MM' % options["when"]
    if options["this-save"] is not None and len(paths) != 1:
        return options, paths, "--this-save works with one record only"
    if options["previous"] is not None and len(paths) != 1:
        return options, paths, "--previous works with one record only"
    if options["archive"] is not None and len(paths) != 1:
        return options, paths, "--archive works with one record only"
    if options["lines"] is not None and not _LINES.fullmatch(options["lines"]):
        return options, paths, '--lines "%s" is not a list such as 264,321-330' % options["lines"]
    if (options["lines"] is not None or options["ids"] is not None) and len(paths) != 1:
        return options, paths, "--lines and --ids work with one record only"
    return options, paths, ""


def selected_lines(record, options, warnings):
    """Return the lines --lines and --ids name, or None when neither is given.

    Args:
        record: The Record checked.
        options: The parsed options.
        warnings: A list; an ID the record does not define adds a line.

    Returns:
        A set of line numbers, or None.
    """
    if options["lines"] is None and options["ids"] is None:
        return None
    chosen = set()
    for part in (options["lines"] or "").split(","):
        if part:
            first, _dash, last = part.partition("-")
            chosen.update(range(int(first), int(last or first) + 1))
    defined = core.id_index(record)
    for record_id in (options["ids"] or "").split(","):
        record_id = record_id.strip()
        if not record_id:
            continue
        if record_id in defined:
            chosen.add(defined[record_id])
        else:
            warnings.append("--ids names %s, which this record does not define" % record_id)
    return chosen


def ledger_of(record, line):
    """Return the ## section title a line is in, or "" above the first one."""
    for section in record.sections(level=2):
        if section.line <= line <= section.last_line:
            return section.title
    return ""


def archive_path(path, given):
    """Return the archive to read for a record, or None.

    Args:
        path: The record's path.
        given: The --archive value, or None.

    Returns:
        given when set; otherwise PROJECT_<Project>_ARCHIVE.md beside the
        record when that file exists; otherwise None.
    """
    if given is not None:
        return given
    found = _RECORD_NAME.fullmatch(os.path.basename(path))
    if not found or found.group(1).upper().endswith("_ARCHIVE"):
        return None
    beside = os.path.join(os.path.dirname(path), found.group(1) + "_ARCHIVE.md")
    return beside if os.path.isfile(beside) else None


def check_file(path, options):
    """Check one record.

    Args:
        path: Path of the record, as given.
        options: The parsed options.

    Returns:
        (exit code, result dict for the JSON output).
    """
    result = {"path": path, "archive": None, "status": "", "reason": "", "rules_version": None,
              "template": None, "lines": 0, "ids_defined": 0, "summary": "", "findings": [],
              "test_record_row": None, "warnings": [], "stops_save": []}
    try:
        record = core.read_record(path)
    except OSError as error:
        result["status"], result["reason"] = "not checked", "can't read the file: %s" % (error.strerror or error)
        return 2, result
    reason = core.why_not_a_record(record)
    if reason:
        result["status"], result["reason"] = "not checked", reason
        return 2, result
    archive = None
    archive_file = archive_path(path, options["archive"])
    if archive_file is not None:
        result["archive"] = archive_file
        try:
            archive = core.read_record(archive_file)
        except OSError as error:
            result["status"] = "not checked"
            result["reason"] = "can't read the archive: %s" % (error.strerror or error)
            return 2, result
    this_save = options["this-save"]
    if this_save is not None and this_save not in [row_id for row_id, _key in core.changelog_times(record)]:
        result["status"] = "not checked"
        result["reason"] = "--this-save %s is not a Changelog row of this record" % this_save
        return 2, result
    previous = None
    if options["previous"] is not None:
        try:
            previous = core.read_record(options["previous"])
        except OSError as error:
            result["status"] = "not checked"
            result["reason"] = "can't read the --previous record: %s" % (error.strerror or error)
            return 2, result
        reason = core.why_not_a_record(previous)
        if reason:
            result["status"], result["reason"] = "not checked", "--previous: %s" % reason
            return 2, result
    findings = core.check_format(record, archive, this_save, previous)
    version = core.format_rules_version(record)
    result["rules_version"] = "AIUPR-%d.%d" % version if version else None
    result["template"] = core.template_version(record)
    result["lines"] = record.line_count
    result["ids_defined"] = len(core.id_index(record))
    result["summary"] = core.findings_summary(record, findings)
    warnings = result["warnings"]
    if archive is None:
        named = sorted(set(found.group(1) for line in record.lines for found in _ARCHIVE_NAMED.finditer(line)
                           if found.group(1).upper() != os.path.basename(path).upper()))
        for name in named:
            warnings.append("the record names %s, but it is not beside the record (give it with --archive); "
                            "IDs kept there count as not defined" % name)
    not_beside = [f for f in findings if f.kind == core.FINDING_VERSIONS and f.text.endswith(NOT_BESIDE)]
    if not_beside:
        warnings.append("%d files listed in Current versions are not beside the record, so they were not compared"
                        % len(not_beside))
    version_found = core.format_rules_version(record)
    if (previous is None and result["template"] is not None and version_found is not None
            and version_found >= core.HARDWARE_1_50_FROM and core.hardware_row_infos(record)):
        warnings.append("check item j can't see a new Hardware row dated before the previous save; give the "
                        "record as it was then with --previous")
    if ((previous is None or this_save is None) and result["template"] is not None
            and (core.ledger_rows(record, core.ITEMS_LEDGER) or core.ledger_rows(record, core.BOARD_PARTS_LEDGER))):
        warnings.append("Hardware items and PCB board parts rows changed by hand can't be seen; give the record as "
                        "it was at the previous save with --previous and this save's Changelog row with --this-save")
    shown = findings
    chosen = selected_lines(record, options, warnings)
    for line, text in core.partial_amendments(record):
        if chosen is None or line in chosen:
            warnings.append("line %d: %s" % (line, text))
    if chosen is not None:
        shown = [f for f in shown if f.line in chosen]
        result["selected_from"] = len(findings)
    if options["summary"]:
        exempt = core._converted_rows(record, archive)[0] if result["template"] is not None else set()
        counts, by_ledger = {}, {}
        for finding in findings:
            counts[finding.kind] = counts.get(finding.kind, 0) + 1
        for finding in shown:
            if finding.line in exempt:
                title = ledger_of(record, finding.line)
                by_ledger[title] = by_ledger.get(title, 0) + 1
        shown = [f for f in shown if f.line not in exempt and f not in not_beside]
        result["counts"] = counts
        result["exempt_rows"] = by_ledger
        result["not_compared"] = len(not_beside)
    result["findings"] = [{"line": f.line, "kind": f.kind, "text": f.text} for f in shown]
    result["status"] = "findings" if findings else "passed"
    stops = [f for f in findings if f.kind in core.STOP_KINDS]
    result["stops_save"] = [{"line": f.line, "kind": f.kind, "text": f.text} for f in stops]
    if options["when"] is not None:
        result["test_record_row"] = core.test_record_row(record, findings, options["when"], options["by"],
                                                         "%s %s" % (NAME, __version__))
    return (3 if stops else 1 if findings else 0), result


def main(argv, out=print):
    """Check every record named on the command line.

    Args:
        argv: The command line, program name first.
        out: The function that prints one line.

    Returns:
        The exit code (see the file header).
    """
    output = {"script": NAME, "version": __version__, "core": core.__version__, "exit_code": 2,
              "error": "", "files": []}
    options, paths, error = parse_args(list(argv[1:]))
    if not error and tuple(int(part) for part in core.__version__.split(".")[:2]) < CORE_NEEDED:
        error = "record_core.py is %s; this script needs %d.%d or later" % ((core.__version__,) + CORE_NEEDED)
    if error:
        output["error"] = error
        out(json.dumps(output, sort_keys=True, ensure_ascii=False))
        out("%s %s: could not run: %s" % (NAME, __version__, error))
        out(USAGE)
        return 2
    codes = []
    for path in paths:
        code, result = check_file(path, options)
        codes.append(code)
        output["files"].append(result)
    output["exit_code"] = 2 if 2 in codes else max(codes)
    out(json.dumps(output, sort_keys=True, ensure_ascii=False))
    out("%s %s, record_core %s" % (NAME, __version__, core.__version__))
    for result in output["files"]:
        if result["status"] == "not checked":
            out("%s: not checked: %s" % (result["path"], result["reason"]))
            continue
        for finding in result["findings"]:
            out("%s:%d: %s: %s" % (result["path"], finding["line"], finding["kind"], finding["text"]))
        for title in sorted(result.get("exempt_rows", {})):
            out("%s: %d findings on converted rows in %s (Record format rule 15b), not listed"
                % (result["path"], result["exempt_rows"][title], title))
        for warning in result["warnings"]:
            out("%s: warning: %s" % (result["path"], warning))
        if "selected_from" in result:
            out("%s: %d of %d findings on the selected rows" % (result["path"], len(result["findings"]),
                                                               result["selected_from"]))
        out("%s: %s" % (result["path"], result["summary"]))
        if result["stops_save"]:
            out("%s: %d findings stop the save (Record format rule 14j): nothing is saved until they are fixed"
                % (result["path"], len(result["stops_save"])))
        if result["test_record_row"]:
            out(result["test_record_row"])
    return output["exit_code"]


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    sys.exit(main(sys.argv))
