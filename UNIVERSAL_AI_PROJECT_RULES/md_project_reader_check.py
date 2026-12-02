# Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
# Anything an AI wrote without [M] or [A] is a verified fact.
#
# Name:    md_project_reader_check.py
# Version: 0.4.0
# Date:    2026-12-01
# Usage:   python md_project_reader_check.py "<PROJECT_file.md>" ["<file.md>" ...]
#          python md_project_reader_check.py --by "Claude (Opus 5.5)" "<PROJECT_file.md>"
#              (--by names who ran it in the Test record row; default Owner)
#          Needs md_project_reader_core.py in the same folder; no PySide6.
# History: 0.1.0  2026-11-28  First version: format check with no window
#                             (UPD-014). Claude (Opus 5.5)
#                             2026-11-28: [M] tag added to the text below;
#                             wording only (E-007). Claude (Opus 5.5)
#          0.2.0  2026-11-29  A record in the AIUPR-1.33 form is also checked
#                             against Record format rules 1 to 14 (UPD-031);
#                             the summary counts every kind of finding.
#                             Claude (Opus 5.5)
#          0.3.0  2026-11-29  After the summary, one Test record row ready to
#                             paste, with the next T- ID and the time from
#                             the clock; --by names who ran it (UPD-032).
#                             The exit codes stay. Claude (Opus 5.5)
#          0.4.0  2026-12-01  Needs md_project_reader_core.py 0.13.0 or
#                             later: a record under AIUPR-1.34 or later is
#                             checked for the Folders "For" column, and a
#                             record whose Record header has a "Template"
#                             key is checked against the record template.
#                             This file's own code is unchanged but for the
#                             version check. Claude (Fable 5.2)
"""Format check for project records, run in a terminal.

For each file named it prints one line per finding, in the form
"<file>:<line>: <kind>: <what is wrong>", so a terminal that knows file
links can open the file at that line. [M] VS Code's terminal does; not checked. It checks for IDs
defined twice, references to IDs the record doesn't define, and dates or
times that are not real or not in YYYY-MM-DD HH:MM form. A record whose
Record header names AIUPR-1.33 or later is also checked against that
version's Record format rules 1 to 14 (see core.check_format). A record
whose Record header has a "Template" key is checked against the record
template instead (core.template_version).

The files are opened for reading only. Nothing in this program writes,
renames or deletes a file.

After each file's summary line it prints one Test record row for that check,
ready to paste into the record's Test record (Record format rule 14). Its
time comes from this computer's clock.

Exit code: 0 when no file has a finding, 1 when any has, 2 when a file can't
be read or is not a project record.
"""

import datetime
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import md_project_reader_core as core  # noqa: E402

__version__ = "0.4.0"
# The oldest md_project_reader_core.py this file works with: the template
# checks came with it.
CORE_NEEDED = (0, 13)


def check_file(path, out=print, by="Owner"):
    """Check one file and print its findings, its summary and a Test record row.

    Args:
        path: Path of the record.
        out: The function that prints one line (the test passes its own).
        by: Who ran the check, for the Test record row.

    Returns:
        0 when there is no finding, 1 when there is one or more, 2 when the
        file can't be read or is not a project record.
    """
    try:
        record = core.read_record(path)
    except OSError as error:
        out("%s: can't read the file: %s" % (path, error.strerror or error))
        return 2
    reason = core.why_not_a_record(record)
    if reason:
        out("%s: not checked: %s" % (path, reason))
        return 2
    findings = core.check_format(record)
    for finding in findings:
        out("%s:%d: %s: %s" % (path, finding.line, finding.kind, finding.text))
    out("%s: %s" % (path, core.findings_summary(record, findings)))
    out(core.test_record_row(record, findings, datetime.datetime.now().strftime("%Y-%m-%d %H:%M"), by,
                             "md_project_reader_check.py %s" % __version__))
    return 1 if findings else 0


def main(argv, out=print):
    """Check every file named on the command line.

    Args:
        argv: The command line, program name first.
        out: The function that prints one line.

    Returns:
        The program's exit code (see the module text).
    """
    args = list(argv[1:])
    by = "Owner"
    if args[:1] == ["--by"]:
        if len(args) < 2:
            args = []
        else:
            by, args = args[1], args[2:]
    if not args:
        out('Usage: python md_project_reader_check.py [--by "<who>"] "<PROJECT_file.md>" ["<file.md>" ...]')
        return 2
    out("md-Project Reader format check %s, parser %s" % (__version__, core.__version__))
    if tuple(int(part) for part in core.__version__.split(".")[:2]) < CORE_NEEDED:
        out("md_project_reader_core.py is %s; this check needs %d.%d or later" % ((core.__version__,) + CORE_NEEDED))
        return 2
    return max(check_file(path, out, by) for path in args)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
