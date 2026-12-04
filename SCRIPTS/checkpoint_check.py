# Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
# Anything an AI wrote without [M] or [A] is a verified fact.
#
# Name:    checkpoint_check.py
# Version: 1.1.0
# Date:    2026-12-03
# Usage:   python3 -I checkpoint_check.py [--summary] "<Checkpoint_X.zip>"
#          python3 -I checkpoint_check.py [--summary] "<Checkpoint_X folder>"
#            --summary short output: the JSON lists only the files whose
#                      result is not "matches" or "this file", with their
#                      count in "files_matching". The check is the same.
#            The folder is the checkpoint folder itself (the one that holds
#            Handoff_<Project>.md), for example after unpacking the .zip.
#          Needs record_core.py 1.0.0 or later in the same folder.
# Output:  line 1: one JSON object (keys sorted); then a short text summary.
# Exit:    0 passed, 1 findings, 2 could not run (bad arguments, a path that
#          can't be read, not a .zip or folder, or no Handoff_<Project>.md).
# History: 1.0.0  2026-12-03  First version, AIUPR_Scripts SCR-1.0 (UPD-004).
#                             Claude (Opus 5.5)
#          1.0.1  2026-12-03  No __pycache__ left beside the scripts:
#                             sys.dont_write_bytecode before record_core is
#                             imported (UPD-009, P-001).
#                             Claude (Opus 5.5)
#          1.1.0  2026-12-03  --summary (UPD-015). Claude (Opus 5.5)
"""Check a checkpoint against its handoff (AIUPR-1.39 section 10).

[V] AIUPR-1.39 section 10: the handoff's Current files table is
| File | Version | Size | SHA-256 |, File is the path inside the checkpoint
folder with forward slashes, and the handoff lists itself with Version
"this file" and SHA-256 "none"; the .zip's folder is named
Checkpoint_<Project>; the .zip holds every listed file and never the rules
file. This script reports, as findings:
  - a listed file that is missing, or whose size or SHA-256 differs;
  - a file in the checkpoint that the handoff doesn't list (extra);
  - a file listed twice, or in the .zip twice;
  - the handoff not listing itself, or its own row not "this file" / "none";
  - no Current files table, or a row whose Size or SHA-256 is not in form;
  - in a .zip, a file outside one top folder Checkpoint_<Project>;
  - a rules file (AI UNIVERSAL PROJECT RULES) inside the checkpoint.
The .zip is read in memory and never unpacked; a folder is only read.
Nothing is written. No clock, no network, standard library only; files are
taken in sorted order, so the same input gives the same output.
"""

import hashlib
import json
import os
import re
import sys
import zipfile

# No __pycache__ beside the scripts: a file there that the manifest does not
# list would be an unlisted file in SCRIPTS/ (rules section 2 rule 20d).
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import record_core as core  # noqa: E402

__version__ = "1.1.0"
NAME = "checkpoint_check.py"
CORE_NEEDED = (1, 0)
USAGE = 'usage: python3 -I checkpoint_check.py [--summary] "<Checkpoint_X.zip or folder>"'
FILES_COLUMNS = ("File", "Version", "Size", "SHA-256")
_HANDOFF = re.compile(r"Handoff_(.+)\.md", re.IGNORECASE)
_RULES_FILE = re.compile(r"(universal[ _-]*ai|ai[ _-]*universal)[ _-]*project[ _-]*rules", re.IGNORECASE)
_SHA_CELL = re.compile(r"`([0-9a-f]{64})`")
_CODE = re.compile(r"`([^`]+)`")

# Kinds of finding.
MISSING = "missing"
SIZE = "size differs"
SHA = "SHA-256 differs"
EXTRA = "extra"
TWICE = "twice"
SELF = "handoff row"
TABLE = "file table"
FOLDER = "zip folder"
RULES = "rules file"


def read_members(path):
    """Read every file of the checkpoint.

    Returns:
        (kind, {path inside the checkpoint: bytes}, list of paths found twice,
        list of zip top folders, error text or "").
    """
    members, twice, tops = {}, [], []
    if os.path.isdir(path):
        for root, dirs, files in os.walk(path):
            dirs.sort()
            for name in sorted(files):
                full = os.path.join(root, name)
                if os.path.islink(full):
                    continue
                inner = os.path.relpath(full, path).replace(os.sep, "/")
                with open(full, "rb") as handle:
                    members[inner] = handle.read()
        return "folder", members, twice, tops, ""
    if not os.path.isfile(path):
        return "", members, twice, tops, "not a file or folder: %s" % path
    try:
        archive = zipfile.ZipFile(path)
    except zipfile.BadZipFile:
        return "", members, twice, tops, "not a .zip file: %s" % path
    with archive:
        entries = []
        for info in sorted(archive.infolist(), key=lambda item: item.filename):
            if info.is_dir():
                continue
            parts = [part for part in info.filename.replace("\\", "/").split("/") if part and part != "."]
            top = parts[0] if len(parts) > 1 else ""
            if top not in tops:
                tops.append(top)
            entries.append((parts, info))
        # The top folder is taken off only when every file is in the same one.
        strip = len(tops) == 1 and tops[0] != ""
        for parts, info in entries:
            inner = "/".join(parts[1:] if strip else parts)
            if inner in members:
                twice.append(inner)
                continue
            members[inner] = archive.read(info)
    return "zip", members, twice, tops, ""


def file_rows(handoff):
    """Find the handoff's Current files table.

    Returns:
        (list of (line, file, version, size cell, SHA-256 cell), the table's
        line or 0 when there is none).
    """
    for _section, table in handoff.tables():
        names = tuple(core.visible_text(cell).strip() for cell in table.header)
        if names != FILES_COLUMNS:
            continue
        rows = []
        for row in table.rows:
            cells = [cell.strip() for cell in row.cells] + [""] * 4
            spans = _CODE.findall(cells[0])
            name = spans[0].strip() if spans else core.visible_text(cells[0]).strip()
            rows.append((row.line, name.replace("\\", "/"), core.visible_text(cells[1]).strip(), cells[2], cells[3]))
        return rows, table.first_line
    return [], 0


def check(path):
    """Check one checkpoint; return (exit code, output dict)."""
    out = {"path": path, "kind": "", "handoff": None, "project": None, "files": [], "extra": [], "findings": [],
           "summary": "", "error": ""}
    kind, members, twice, tops, error = read_members(path)
    out["kind"] = kind
    if error:
        out["error"] = error
        return 2, out
    handoffs = [name for name in members if "/" not in name and _HANDOFF.fullmatch(name)]
    if len(handoffs) != 1:
        out["error"] = ("no Handoff_<Project>.md at the top of the checkpoint, so it is not a checkpoint"
                        if not handoffs else "more than one handoff: %s" % ", ".join(handoffs))
        return 2, out
    handoff_name = handoffs[0]
    out["handoff"] = handoff_name
    out["project"] = _HANDOFF.fullmatch(handoff_name).group(1)
    handoff = core.read_record_bytes(members[handoff_name], "%s::%s" % (path, handoff_name))
    findings = out["findings"]

    def find(line, what, name, text):
        findings.append({"line": line, "kind": what, "file": name, "text": text})

    rows, table_line = file_rows(handoff)
    if not table_line:
        find(0, TABLE, handoff_name, "the handoff has no table | File | Version | Size | SHA-256 |")
    listed = set()
    self_listed = False
    for line, name, version, size_cell, sha_cell in rows:
        entry = {"file": name, "line": line, "listed_size": None, "listed_sha256": None, "found_size": None,
                 "found_sha256": None, "result": ""}
        out["files"].append(entry)
        if name in listed:
            find(line, TWICE, name, "%s is listed twice" % name)
            entry["result"] = TWICE
            continue
        listed.add(name)
        if name == handoff_name:
            self_listed = True
            if version != "this file" or core.visible_text(sha_cell).strip() != "none":
                find(line, SELF, name, 'the handoff\'s own row is not Version "this file" and SHA-256 "none"')
                entry["result"] = SELF
            else:
                entry["result"] = "this file"
            continue
        size_text = core.visible_text(size_cell).strip()
        sha = _SHA_CELL.fullmatch(sha_cell)
        if not size_text.isdigit() or not sha:
            find(line, TABLE, name, "%s: Size is not whole bytes or SHA-256 is not 64 lowercase hex in a code span"
                 % name)
        entry["listed_size"] = int(size_text) if size_text.isdigit() else None
        entry["listed_sha256"] = sha.group(1) if sha else None
        data = members.get(name)
        if data is None:
            find(line, MISSING, name, "%s is listed but not in the checkpoint" % name)
            entry["result"] = MISSING
            continue
        entry["found_size"] = len(data)
        entry["found_sha256"] = hashlib.sha256(data).hexdigest()
        results = []
        if entry["listed_size"] is not None and entry["listed_size"] != entry["found_size"]:
            find(line, SIZE, name, "%s is %d bytes; the handoff lists %d" % (name, entry["found_size"],
                                                                         entry["listed_size"]))
            results.append(SIZE)
        if entry["listed_sha256"] is not None and entry["listed_sha256"] != entry["found_sha256"]:
            find(line, SHA, name, "%s has SHA-256 %s; the handoff lists %s" % (name, entry["found_sha256"],
                                                                              entry["listed_sha256"]))
            results.append(SHA)
        entry["result"] = ", ".join(results) or ("matches" if entry["listed_sha256"] else "not checked")
    if table_line and not self_listed:
        find(table_line, SELF, handoff_name, "the handoff does not list itself")
    for name in sorted(members):
        if name not in listed and name != handoff_name:
            out["extra"].append(name)
            find(0, EXTRA, name, "%s is in the checkpoint but the handoff doesn't list it" % name)
    for name in sorted(set(twice)):
        find(0, TWICE, name, "%s is in the .zip twice" % name)
    if kind == "zip":
        want = "Checkpoint_%s" % out["project"]
        if tops != [want]:
            find(0, FOLDER, "", "the .zip's files are not all in one folder %s (top folders: %s)"
                 % (want, ", ".join(top or "(none)" for top in tops)))
    for name in sorted(members):
        if _RULES_FILE.search(os.path.basename(name)):
            find(0, RULES, name, "%s looks like a rules file; a checkpoint never holds the rules" % name)
    counts = {}
    for finding in findings:
        counts[finding["kind"]] = counts.get(finding["kind"], 0) + 1
    out["summary"] = "%s (%d files listed, %d in the checkpoint)" % (
        ", ".join("%d %s" % (counts[key], key) for key in sorted(counts)) or "no findings", len(rows), len(members))
    return (1 if findings else 0), out


def main(argv, out=print):
    """Check the checkpoint named on the command line."""
    output = {"script": NAME, "version": __version__, "core": core.__version__, "exit_code": 2, "error": ""}
    args = list(argv[1:])
    summary = "--summary" in args
    args = [arg for arg in args if arg != "--summary"]
    error = ""
    if len(args) != 1 or args[0].startswith("--"):
        error = "name exactly one checkpoint .zip or folder"
    elif tuple(int(part) for part in core.__version__.split(".")[:2]) < CORE_NEEDED:
        error = "record_core.py is %s; this script needs %d.%d or later" % ((core.__version__,) + CORE_NEEDED)
    code = 2
    if not error:
        code, result = check(args[0])
        if summary:
            kept = [entry for entry in result["files"] if entry["result"] not in ("matches", "this file")]
            result["files_matching"] = len(result["files"]) - len(kept)
            result["files"] = kept
        output.update(result)
        error = result["error"]
    output["error"] = error
    output["exit_code"] = code
    out(json.dumps(output, sort_keys=True, ensure_ascii=False))
    out("%s %s, record_core %s" % (NAME, __version__, core.__version__))
    if code == 2:
        out("could not run: %s" % error)
        if len(args) != 1:
            out(USAGE)
        return code
    for finding in output["findings"]:
        out("%s:%d: %s: %s" % (output["handoff"], finding["line"], finding["kind"], finding["text"]))
    out("%s: %s" % (output["path"], output["summary"]))
    return code


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    sys.exit(main(sys.argv))
