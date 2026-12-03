# Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
# Anything an AI wrote without [M] or [A] is a verified fact.
#
# Name:    record_check.py
# Version: 1.0.1
# Date:    2026-12-03
# Usage:   python3 -I record_check.py [--by "<who>"] [--when "YYYY-MM-DD HH:MM"]
#                  [--archive "<PROJECT_X_ARCHIVE.md>"] "<PROJECT_X.md>" ["<PROJECT_Y.md>" ...]
#            --by      who ran the check, for the Test record row (default Owner)
#            --when    the time of the check, for the Test record row; read it
#                      from a clock and pass it in. Without it no row is given.
#            --archive the record's archive, when it is not beside the record
#                      as PROJECT_<Project>_ARCHIVE.md; only with one record.
#          Needs record_core.py 1.0.0 or later in the same folder.
# Output:  line 1: one JSON object (keys sorted); then a short text summary.
# Exit:    0 passed, 1 findings, 2 could not run (bad arguments, a file that
#          can't be read or is not a project record).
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

__version__ = "1.0.1"
NAME = "record_check.py"
# The oldest record_core.py this file works with.
CORE_NEEDED = (1, 0)
_WHEN = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}")
_RECORD_NAME = re.compile(r"(PROJECT_.+)\.md", re.IGNORECASE)

USAGE = ('usage: python3 -I record_check.py [--by "<who>"] [--when "YYYY-MM-DD HH:MM"] '
         '[--archive "<archive.md>"] "<PROJECT_X.md>" ["<PROJECT_Y.md>" ...]')


def parse_args(args):
    """Split the command line into options and record paths.

    Args:
        args: The arguments after the program name.

    Returns:
        (options dict, paths list, error text or "").
    """
    options = {"by": "Owner", "when": None, "archive": None}
    paths = []
    index = 0
    while index < len(args):
        arg = args[index]
        if arg in ("--by", "--when", "--archive"):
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
    if options["archive"] is not None and len(paths) != 1:
        return options, paths, "--archive works with one record only"
    return options, paths, ""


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
              "test_record_row": None}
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
    findings = core.check_format(record, archive)
    version = core.format_rules_version(record)
    result["rules_version"] = "AIUPR-%d.%d" % version if version else None
    result["template"] = core.template_version(record)
    result["lines"] = record.line_count
    result["ids_defined"] = len(core.id_index(record))
    result["summary"] = core.findings_summary(record, findings)
    result["findings"] = [{"line": f.line, "kind": f.kind, "text": f.text} for f in findings]
    result["status"] = "findings" if findings else "passed"
    if options["when"] is not None:
        result["test_record_row"] = core.test_record_row(record, findings, options["when"], options["by"],
                                                         "%s %s" % (NAME, __version__))
    return (1 if findings else 0), result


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
    output["exit_code"] = max(codes)
    out(json.dumps(output, sort_keys=True, ensure_ascii=False))
    out("%s %s, record_core %s" % (NAME, __version__, core.__version__))
    for result in output["files"]:
        if result["status"] == "not checked":
            out("%s: not checked: %s" % (result["path"], result["reason"]))
            continue
        for finding in result["findings"]:
            out("%s:%d: %s: %s" % (result["path"], finding["line"], finding["kind"], finding["text"]))
        out("%s: %s" % (result["path"], result["summary"]))
        if result["test_record_row"]:
            out(result["test_record_row"])
    return output["exit_code"]


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    sys.exit(main(sys.argv))
