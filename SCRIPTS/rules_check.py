# Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
# Anything an AI wrote without [M] or [A] is a verified fact.
#
# Name:    rules_check.py
# Version: 1.5.0
# Date:    2026-12-13
# Usage:   python3 -I rules_check.py [--json] [--changelog "<changelog file>"]
#                  [--audit "<RULES_AUDIT.md>"]
#                  [--template "<AIUPR_PROJECT_TEMPLATE.md>"]
#                  [--child "<child file>"]... "<rules file>"
#            --json      line 1 is one JSON object with every result, then
#                        the plain text; without it, only the plain text
#            --changelog the changelog file beside the rules
#                        (UNIVERSAL_AI_PROJECT_RULES_UAPR_CHANGELOG.md), for
#                        CHK-005 and the due check
#            --audit     RULES_AUDIT.md, for CHK-003's growth (per section
#                        and per child file when it holds the | Section |
#                        Bytes | table) and the due check (the rules set
#                        too, when it holds "Rules set bytes")
#            --template  the record template, for CHK-011; without it
#                        CHK-011 is not run
#            --child     a child file of the rules set (section 0 "Rules
#                        set"), once per child; CHK-017 checks it against
#                        the Rules set table, and CHK-001, CHK-002 and
#                        CHK-010 read its rules with the parent's
#            --help      this text and the reference grammar of CHK-001
# Exit:    0 no findings, 1 findings, 2 could not run (a file can't be read,
#          isn't UTF-8, or the rules file has no "Rules version:" line).
# Does:    The Script checks of AIUPR - RULES AUDIT (AIUPR-1.61 section 2
#          rule 26d), IDs as in the CHK- ledger of PROJECT_AIUPR_Rules.md
#          (AIUPR_Rules REQ-003): CHK-001 rule references, CHK-002 commands,
#          CHK-003 section sizes, CHK-004 repeated passages, CHK-005
#          versions, CHK-010 standing approval list, CHK-011 record
#          template, CHK-014 header Date, CHK-015 one section 15 row,
#          CHK-016 counted lists, CHK-017 rules set;
#          then whether an audit is due (rule 26f). Reads every file as
#          bytes; never writes, renames or deletes a file. Standard library
#          only.
# History: 1.0.0  2026-12-08  First version (AIUPR_Scripts UPD-076, AIUPR_Rules
#                             REQ-003). Claude (Opus 5.5)
#          1.1.0  2026-12-09  CHK-003 prints the RULES_AUDIT.md rows (Rules
#                             SHA-256, | Section | Bytes |) and the growth of
#                             each section since the audit; CHK-011 checks the
#                             record template's header keys and sections
#                             against section 5 (--template). AIUPR-1.65 rules
#                             26d and 26e (AIUPR_Scripts UPD-078, Owner
#                             REQ-001). Claude (Opus 5.5)
#          1.2.0  2026-12-12  CHK-015: section 15 holds exactly one version
#                             row; CHK-016: counted exception lists, their
#                             citations and back-links (grammar in --help)
#                             (AIUPR_Scripts UPD-079, Owner REQ-002).
#                             Claude (Opus 5.5)
#          1.3.0  2026-12-13  --child: CHK-017 checks each child file's
#                             version line, size and SHA-256 against the
#                             parent's Rules set table, and every listed child
#                             is given; CHK-001, CHK-002 and CHK-010 read the
#                             children's rules as part of the parent section
#                             their ## heading names; CHK-003 gives each
#                             child's bytes and SHA-256. AIUPR-1.81 section 0
#                             and section 2 rule 26d (AIUPR_Scripts UPD-083,
#                             AIUPR_Rules REQ-006). Claude (Opus 5.5)
#          1.4.0  2026-12-13  The due check also counts the rules set (the
#                             parent's size plus every Size in its Rules set
#                             table) against "Rules set bytes" in
#                             RULES_AUDIT.md; CHK-003 prints the Rules set
#                             bytes row and one section row per child file,
#                             and each child's growth since the audit.
#                             AIUPR-1.84 section 2 rules 26e and 26f
#                             (AIUPR_Scripts UPD-085, AIUPR_Rules REQ-008).
#                             Claude (Opus 5.5)
#          1.5.0  2026-12-13  CHK-017 also checks the Read by column: when a
#                             rule in one child names a rule another child
#                             holds, every command in the first child's Read
#                             by cell is in the second's. AIUPR-1.87 section 2
#                             rule 13l (AIUPR_Scripts UPD-086, AIUPR_Rules
#                             REQ-009). Claude (Opus 5.5)
"""Script checks of the AIUPR rules audit (section 2 rule 26)."""

import datetime
import hashlib
import json
import os
import re
import sys
from collections import defaultdict

__version__ = "1.5.0"

GRAMMAR = """Reference grammar (CHK-001)

A reference is found in the rules text outside code spans, fenced code
blocks, section 15 and the Addendum's changelog-like history. Forms:

  section N                         section N must exist (## N. ...)
  section N rule R                  rule R must be in a numbered list of
  section N, rule R                 section N
  section N rules R and S | R, S and T | R or S | R to S
  [section N,] <list> rule R        <list> is a ### heading of section N
                                    (or of any section without "section
                                    N"), named by its text before any "("
                                    or code span: Record format, Files,
                                    Checkpoint .zip, ...; rule R must be in
                                    that heading's numbered list
  Core Card rule R                  the numbered list of section 1
  rule R, rules R and S, ...        a bare reference: rule R must be in a
                                    numbered list of the section it is
                                    written in

R is a number with an optional sub-rule letter (13, 13a): the number must
be a numbered rule ("13. "), the letter one of its lettered sub-rules
("    a. "). "R to S" checks both ends. "Rules" counts as "rules".
A reference right after a version (AIUPR-1.48 section 10, UAPR-1.20 rule 5)
points into older rules and is not checked.

Counted lists (CHK-016)

Read outside code spans, fenced code blocks and section 15:

  (a) "<two to ten> exceptions ...:"  the rest of the sentence (to ". ")
      lists the items: each rule reference (rule 8e, rules 4l and 4n)
      and each "(b below)" letter is one item; their number must equal
      the count.
  (b) "the <two to ten> exceptions of [<list>] rule X"  rule X's own
      text must hold an (a) count, and the same number.
  (c) "an exception to [section N] [<list>] rule Y", written in rule X:
      when an (a) list's line cites rule Y before its count, rule X
      must be one of that list's items; otherwise rule Y's own text
      must name rule X.
  Section 2 rule 10's "only standing exceptions" list is CHK-010's.

Rules set (CHK-017, --child)

  The parent's section 0 "### Rules set" table lists each child file:
  | File | Holds | Size | SHA-256 |. Each --child must be in the table
  (by file name), carry the parent's "**Rules version:**" line, and have
  the table's size and SHA-256; each child the table lists must be given.
  A child's rules count as part of the parent section its "## N." heading
  names (CHK-001, CHK-002, CHK-010). References in a child are checked
  too; a bare "rule N" there means the parent's section 2 rule N (the
  child's "How to read this file" rule 3). A finding in a child names the
  child file and its line."""

USAGE = ("usage: rules_check.py [--json] [--changelog FILE] [--audit RULES_AUDIT.md] [--template TEMPLATE]"
         " [--child FILE]... RULES_FILE\n"
         "       rules_check.py --help")

AUDIT_ROWS_DUE = 5
AUDIT_GROWTH_DUE = 5.0          # percent
REPEAT_WORDS = 8
REPEAT_TIMES = 3

_SECTION = re.compile(r"^## (?:([0-9]+)\. )?(.+?)\s*$")
_SUBHEAD = re.compile(r"^### (.+?)\s*$")
_RULE = re.compile(r"^([0-9]+)\. ")
_SUBRULE = re.compile(r"^ {3,4}([a-z])\. ")
_CODE_SPAN = re.compile(r"`[^`\n]*`")
_VERSION_LINE = re.compile(r"^\*\*Rules version:\*\* *((?:AI)?UAPR-[0-9]+\.[0-9]+|AIUPR-[0-9]+\.[0-9]+)\s*$", re.M)
_DATE_LINE = re.compile(r"^\*\*Date:\*\* *(.+?)\s*$", re.M)
_VERSION = re.compile(r"\b(?:AIUPR|UAPR)-([0-9]+)\.([0-9]+)\b")
_ROW_VERSION = re.compile(r"^\| *((?:AIUPR|UAPR)-[0-9]+\.[0-9]+) *\| *([0-9]{4}-[0-9]{2}-[0-9]{2}) *\|")
_REF_ITEM = r"[0-9]+[a-z]?"
_REF_LIST = r"%s(?:(?:, | and | or | to )%s)*" % (_REF_ITEM, _REF_ITEM)
_COMMAND = re.compile(r"`(AIUPR - [^`]+)`")
_WORD = re.compile(r"[0-9A-Za-z]+(?:['._-][0-9A-Za-z]+)*")


class Finding:
    """One finding: line (1-based, 0 for the whole file), check ID, text."""

    def __init__(self, line, check, text, file=None):
        self.line, self.check, self.text, self.file = line, check, text, file

    def as_json(self):
        found = {"line": self.line, "kind": self.check, "text": self.text}
        if self.file:
            found["file"] = self.file
        return found


class Rules:
    """The rules file split into sections, lists and rules.

    sections: number (str) or title -> (first line, last line)
    lists: [(section key, list name, {rule number: set of letters},
             first line, last line)]
    rule_at: line -> (section key, rule number, letter or "")
    """

    def __init__(self, text):
        self.text = text
        self.lines = text.split("\n")
        self.sections = {}
        self.section_order = []
        self.section_of = {}
        self.lists = []
        self.rule_at = {}
        self.in_code = set()
        self.children = []          # (file name, Rules) of each --child
        self._parse()

    def _parse(self):
        section, start = "top", 1
        name, rules, list_start = "", None, 1
        rule, letter = None, ""
        fence = False
        for number, line in enumerate(self.lines, 1):
            if line.startswith("```"):
                fence = not fence
                self.in_code.add(number)
                continue
            if fence:
                self.in_code.add(number)
                self.section_of[number] = section
                if rule is not None:
                    self.rule_at[number] = (section, rule, letter)
                continue
            heading = _SECTION.match(line)
            if heading:
                self._close(section, start, number - 1, name, rules, list_start)
                section = heading.group(1) if heading.group(1) is not None else heading.group(2)
                start, name, rules, list_start, rule, letter = number, "", None, number, None, ""
                self.section_order.append(section)
            sub = _SUBHEAD.match(line)
            if sub:
                self._close_list(section, name, rules, list_start, number - 1)
                name, rules, list_start, rule, letter = _list_name(sub.group(1)), None, number, None, ""
            self.section_of[number] = section
            found = _RULE.match(line)
            if found:
                if rules is None:
                    rules = {}
                rule, letter = int(found.group(1)), ""
                rules.setdefault(rule, set())
            sub_rule = _SUBRULE.match(line)
            if sub_rule and rules is not None and rule is not None:
                letter = sub_rule.group(1)
                rules[rule].add(letter)
            if line.startswith("#") or line.startswith("---"):
                if not found:
                    rule, letter = None, ""
            if rule is not None:
                self.rule_at[number] = (section, rule, letter)
        self._close(section, start, len(self.lines), name, rules, list_start)

    def _close(self, section, start, end, name, rules, list_start):
        self._close_list(section, name, rules, list_start, end)
        self.sections[section] = (start, end)

    def _close_list(self, section, name, rules, start, end):
        if rules:
            self.lists.append((section, name, rules, start, end))

    def section_text(self, key):
        first, last = self.sections[key]
        return "\n".join(self.lines[first - 1:last])

    def lists_of(self, section=None, name=None):
        return [item for item in self.lists
                if (section is None or item[0] == section)
                and (name is None or item[1].casefold() == name.casefold())]

    def set_lists(self, section=None, name=None):
        """lists_of, with the children's lists of the same section added
        (their line numbers are the child's own)."""
        found = self.lists_of(section, name)
        for _file, child in self.children:
            found += [item for item in child.lists_of(section, name) if item[0].isdigit()]
        return found


def _list_name(heading):
    """A ### heading's list name: its text before any "(" or code span."""
    text = re.split(r"\(|`", heading, maxsplit=1)[0].strip()
    return text or _CODE_SPAN.sub(lambda match: match.group(0)[1:-1], heading).split("(")[0].strip()


def _blank_code(line):
    return _CODE_SPAN.sub(lambda match: " " * len(match.group(0)), line)


def _items(text):
    """Split "13, 14a and 16 to 18" into [(13, ""), (14, "a"), (16, ""), (18, "")]."""
    return [(int(found.group(1)), found.group(2) or "") for found in re.finditer(r"([0-9]+)([a-z]?)", text)]


def _has(lists, number, letter):
    for _section, _name, rules, _first, _last in lists:
        if number in rules and (not letter or letter in rules[number]):
            return True
    return False


# --------------------------------------------------------------------------
# CHK-001 references
# --------------------------------------------------------------------------

def _ref_pattern(rules):
    """The CHK-001 reference pattern for these rules' list names."""
    list_names = sorted(set(name for _s, name, _r, _f, _l in rules.lists if name), key=len, reverse=True)
    names = "|".join(re.escape(name) for name in list_names + ["Core Card"])
    return re.compile(
        r"(?P<version>(?:AIUPR|UAPR)-[0-9]+\.[0-9]+[,:]? )?"
        r"(?:(?P<sec>\b[Ss]ections? )(?P<secno>[0-9]+)(?![0-9.])(?P<sep>,? ))?"
        r"(?:(?P<list>%s) )?"
        r"(?P<word>\b[Rr]ules?) (?P<refs>%s)\b" % (names, _REF_LIST))


def check_references(rules, scan=None, file=None):
    """CHK-001 on the parent's lines, or on a child's (scan, file): a
    child's bare reference means the parent's section 2 rule."""
    findings = []
    scan = scan or rules
    pattern = _ref_pattern(rules)
    section_only = re.compile(r"(?P<version>(?:AIUPR|UAPR)-[0-9]+\.[0-9]+[,:]? )?\b[Ss]ections? (?P<refs>[0-9]+(?:(?:, | and | or | to )[0-9]+)*)\b(?![.][0-9])")
    for number, line in enumerate(scan.lines, 1):
        section = scan.section_of.get(number, "top")
        if number in scan.in_code or section in ("15", "top") or line.startswith("|") and section == "15":
            continue
        if file:
            section = "2"
        text = _blank_code(line)
        taken = []
        for found in pattern.finditer(text):
            if found.group("version"):
                taken.append(found.span())
                continue
            sec = found.group("secno")
            name = found.group("list")
            if name == "Core Card":
                lists = rules.set_lists("1")
                where = "Core Card"
            elif name:
                lists = rules.set_lists(sec, name) if sec else rules.set_lists(None, name)
                where = ("section %s, " % sec if sec else "") + name
            elif sec:
                if sec not in rules.sections:
                    findings.append(Finding(number, "CHK-001", '"%s" names section %s, which doesn\'t exist'
                                            % (found.group(0).strip(), sec), file))
                    taken.append(found.span())
                    continue
                lists = rules.set_lists(sec)
                where = "section %s" % sec
            else:
                lists = rules.set_lists(section)
                where = "section %s" % section if section.isdigit() else section
            if (name or sec) and not lists:
                findings.append(Finding(number, "CHK-001", '"%s": %s has no numbered rules'
                                        % (found.group(0).strip(), where), file))
            else:
                for rule, letter in _items(found.group("refs")):
                    if not _has(lists, rule, letter):
                        findings.append(Finding(number, "CHK-001", '"%s": %s has no rule %s%s'
                                                % (found.group(0).strip(), where, rule, letter), file))
            taken.append(found.span())
        for found in section_only.finditer(text):
            if any(start <= found.start() < end for start, end in taken) or found.group("version"):
                continue
            for sec, _letter in _items(found.group("refs")):
                if str(sec) not in rules.sections:
                    findings.append(Finding(number, "CHK-001", '"%s" names section %s, which doesn\'t exist'
                                            % (found.group(0).strip(), sec), file))
    if file is None:
        for name, child in rules.children:
            findings += check_references(rules, child, name)
    return findings


# --------------------------------------------------------------------------
# CHK-002 commands
# --------------------------------------------------------------------------

def _command_name(span):
    """A command's name without its arguments: cut at " <", keep a final ":"."""
    name = span.split(" <", 1)[0].strip()
    if name.endswith(" -"):
        name = name[:-2]
    return name.strip()


def check_commands(rules):
    findings = []
    if "4" not in rules.sections:
        return [Finding(0, "CHK-002", "there is no section 4")]
    first, last = rules.sections["4"]
    table = {}
    table_lines = set()
    in_table = False
    for number in range(first, last + 1):
        line = rules.lines[number - 1]
        if line.startswith("| Command |"):
            in_table = True
            continue
        if in_table and line.startswith("|"):
            table_lines.add(number)
            cell = line.split("|")[1]
            for found in _COMMAND.finditer(cell):
                table.setdefault(_command_name(found.group(1)), (number, "<" in found.group(1) or ":" in found.group(1)
                                                                 or found.group(1).rstrip().endswith("-")
                                                                 or " - <" in found.group(1)))
        elif in_table:
            in_table = False
    if not table:
        return [Finding(first, "CHK-002", "section 4 has no command table")]
    named = defaultdict(list)
    unknown = []
    scans = [(None, rules, table_lines)] + [(name, child, set()) for name, child in rules.children]
    for file, scan, skip in scans:
        for number, line in enumerate(scan.lines, 1):
            section = scan.section_of.get(number, "top")
            if number in skip or number in scan.in_code or section == "15":
                continue
            _command_mentions(table, line, number, file, named, unknown)
    for command, (line, _args) in table.items():
        if not named.get(command):
            findings.append(Finding(line, "CHK-002", "`%s` is in the command table but no rule names it" % command))
    seen = set()
    for number, mention, file in unknown:
        if mention not in seen:
            seen.add(mention)
            findings.append(Finding(number, "CHK-002", "`%s` is named here but is not in the section 4 command table"
                                    % mention, file))
    return findings


def _command_mentions(table, line, number, file, named, unknown):
    """Sort each `AIUPR - ...` command named on one line: into named (a
    table command) or unknown."""
    for found in _COMMAND.finditer(line):
        mention = found.group(1).strip()
        bare = _command_name(mention)[len("AIUPR - "):]
        if bare != bare.upper():
            continue    # a near-miss example in small letters, not a command
        match = None
        for command, (_line, takes_args) in table.items():
            if mention == command or (takes_args and (mention.startswith(command + " ")
                                                     or (command.endswith(":") and mention.startswith(command)))):
                if match is None or len(command) > len(match):
                    match = command
        if match is None and _command_name(mention) in table:
            match = _command_name(mention)
        if match is None and _command_name(mention) + ":" in table:
            match = _command_name(mention) + ":"   # named without its colon
        if match is None:
            unknown.append((number, mention, file))
        else:
            named[match].append(number)


# --------------------------------------------------------------------------
# CHK-003 section sizes
# --------------------------------------------------------------------------

def section_sizes(rules, data):
    """Bytes and SHA-256 of the top and each ## section, as written."""
    starts = [(1, "top")] + [(rules.sections[key][0], key) for key in rules.section_order]
    offsets = [0]
    for line in rules.lines:
        offsets.append(offsets[-1] + len((line + "\n").encode("utf-8")))
    sizes = []
    for index, (line, key) in enumerate(starts):
        end_line = starts[index + 1][0] if index + 1 < len(starts) else len(rules.lines) + 1
        begin, end = offsets[line - 1], min(offsets[end_line - 1], len(data))
        if key == "top" and line == end_line:
            continue
        part = data[begin:end]
        title = key if key == "top" else _section_title(rules, key)
        sizes.append({"section": title, "line": line, "bytes": len(part), "sha256": hashlib.sha256(part).hexdigest()})
    return sizes


def _section_title(rules, key):
    line = rules.lines[rules.sections[key][0] - 1]
    return line[3:].strip()


# --------------------------------------------------------------------------
# CHK-004 repeated passages
# --------------------------------------------------------------------------

def check_repeats(rules):
    words = []      # (folded word, word as written, line)
    for number, line in enumerate(rules.lines, 1):
        section = rules.section_of.get(number, "top")
        if number in rules.in_code or section in ("15", "top") or line.startswith("|") or line.startswith("#"):
            continue
        for found in _WORD.finditer(_blank_code(line)):
            words.append((found.group(0).casefold(), found.group(0), number))
    grams = defaultdict(list)
    for index in range(len(words) - REPEAT_WORDS + 1):
        grams[tuple(word[0] for word in words[index:index + REPEAT_WORDS])].append(index)
    repeated = dict((gram, starts) for gram, starts in grams.items() if len(_spread(starts)) >= REPEAT_TIMES)
    if not repeated:
        return []
    # Join overlapping grams with the same starts (shifted by one) into one
    # longest passage.
    by_start = {}
    for gram, starts in repeated.items():
        by_start[starts[0]] = starts
    findings = []
    covered = set()
    for first in sorted(by_start):
        if first in covered:
            continue
        starts = _spread(by_start[first])
        length = REPEAT_WORDS
        while True:
            following = by_start.get(first + length - REPEAT_WORDS + 1)
            if following is None or [start - (length - REPEAT_WORDS + 1) for start in _spread(following)] != starts:
                break
            length += 1
        for offset in range(length - REPEAT_WORDS + 1):
            covered.add(first + offset)
        text = " ".join(word[1] for word in words[first:first + length])
        lines = [words[start][2] for start in starts]
        findings.append(Finding(lines[0], "CHK-004", '%d words repeated %d times (lines %s): "%s"'
                                % (length, len(starts), ", ".join(str(line) for line in lines), text)))
    return findings


def _spread(starts):
    """The starts that don't overlap the one before."""
    kept = []
    for start in starts:
        if not kept or start >= kept[-1] + REPEAT_WORDS:
            kept.append(start)
    return kept


# --------------------------------------------------------------------------
# CHK-005, CHK-014 versions and dates
# --------------------------------------------------------------------------

def section15_newest(rules):
    """The newest row of section 15 as (version, date, line), or None."""
    if "15" not in rules.sections:
        return None
    first, last = rules.sections["15"]
    rows = []
    for number in range(first, last + 1):
        found = _ROW_VERSION.match(rules.lines[number - 1])
        if found:
            rows.append((_version_key(found.group(1)), found.group(1), found.group(2), number))
    if not rows:
        return None
    best = max(rows)
    return best[1], best[2], best[3]


def changelog_rows(text):
    return [(found.group(1), found.group(2)) for found in map(_ROW_VERSION.match, text.split("\n")) if found]


def _version_key(version):
    found = _VERSION.search(version)
    return (int(found.group(1)), int(found.group(2))) if found else (0, 0)


def check_versions(rules, changelog):
    findings = []
    line_found = _VERSION_LINE.search(rules.text)
    version = line_found.group(1)
    line = rules.text[:line_found.start()].count("\n") + 1
    newest = section15_newest(rules)
    if newest is None:
        findings.append(Finding(rules.sections.get("15", (0, 0))[0], "CHK-005", "section 15 has no version row"))
    elif newest[0] != version:
        findings.append(Finding(newest[2], "CHK-005", "the newest section 15 row is %s; the Rules version line says %s"
                                % (newest[0], version)))
    note = ""
    if changelog is None:
        note = "changelog not given (--changelog); not compared"
    else:
        rows = changelog_rows(changelog)
        if not rows:
            findings.append(Finding(0, "CHK-005", "the changelog file has no version row"))
        elif rows[-1][0] != version:
            findings.append(Finding(line, "CHK-005", "the changelog file's last row is %s; the Rules version line says %s"
                                    % (rows[-1][0], version)))
    return findings, version, note


def check_date(rules):
    found = _DATE_LINE.search(rules.text)
    if found is None:
        return [Finding(0, "CHK-014", "the header has no Date line")]
    line = rules.text[:found.start()].count("\n") + 1
    written = found.group(1)
    date = None
    for form in ("%B %d, %Y", "%Y-%m-%d"):
        try:
            date = datetime.datetime.strptime(written, form).date()
            break
        except ValueError:
            continue
    if date is None:
        return [Finding(line, "CHK-014", 'the header Date "%s" is not a date' % written)]
    newest = section15_newest(rules)
    if newest is None:
        return [Finding(line, "CHK-014", "section 15 has no row to compare the header Date with")]
    if date.isoformat() != newest[1]:
        return [Finding(line, "CHK-014", "the header Date is %s; the newest section 15 row (%s) says %s"
                        % (date.isoformat(), newest[0], newest[1]))]
    return []


# --------------------------------------------------------------------------
# CHK-010 standing approval
# --------------------------------------------------------------------------

def check_standing(rules):
    findings = []
    lists = rules.lists_of("2")
    if not lists:
        return [Finding(0, "CHK-010", "section 2 has no numbered rules")]
    listed, list_line = None, 0
    for number, line in enumerate(rules.lines, 1):
        if rules.rule_at.get(number, (None, None, None))[:3] == ("2", 10, ""):
            found = re.search(r"Rules (%s) are the only standing exceptions" % _REF_LIST, _blank_code(line))
            if found:
                listed = found.group(1)
                list_line = number
                break
    if listed is None:
        return [Finding(rules.sections.get("2", (0, 0))[0], "CHK-010",
                        'section 2 rule 10 has no list "Rules ... are the only standing exceptions"')]
    entries = [(int(found.group(1)), found.group(2)) for found in re.finditer(r"([0-9]+)([a-z]?)", listed)]
    saying = {}
    for file, scan in [(None, rules)] + list(rules.children):
        for number, line in enumerate(scan.lines, 1):
            if number in scan.in_code or "standing approval" not in _blank_code(line).casefold():
                continue
            where = scan.rule_at.get(number)
            if where is None:
                findings.append(Finding(number, "CHK-010", 'says "standing approval" outside any numbered rule', file))
                continue
            section, rule, letter = where
            if (section, rule) == ("2", 10) and file is None:
                continue
            saying.setdefault((section, rule, letter), (number, file))
    for (section, rule, letter), (number, file) in sorted(saying.items(), key=lambda item: (item[1][1] or "",
                                                                                            item[1][0])):
        name = "%s%s" % (rule, letter)
        covered = section == "2" and any(entry == (rule, "") or entry == (rule, letter) for entry in entries)
        if not covered:
            place = "rule %s" % name if section == "2" else "section %s rule %s" % (section, name)
            findings.append(Finding(number, "CHK-010", '%s says "standing approval" but is not in section 2 rule 10\'s '
                                    "list" % place, file))
    for rule, letter in entries:
        if not any(section == "2" and found_rule == rule and (not letter or found_letter == letter)
                   for section, found_rule, found_letter in saying):
            findings.append(Finding(list_line, "CHK-010", 'section 2 rule 10 lists rule %s%s, which doesn\'t say '
                                    '"standing approval"' % (rule, letter)))
    return findings


# --------------------------------------------------------------------------
# CHK-017 rules set
# --------------------------------------------------------------------------

_SET_ROW = re.compile(r"^\| *`?([^|`]+?)`? *\| *[^|]*\| *([0-9]+) *\| *`?([0-9a-f]{64})`? *\|")


def rules_set_table(rules):
    """The parent's section 0 "### Rules set" table: [(file name, path,
    size, sha256, line)], or None when there is no such table."""
    if "0" not in rules.sections:
        return None
    first, last = rules.sections["0"]
    rows, in_set, in_table = [], False, False
    for number in range(first, last + 1):
        line = rules.lines[number - 1]
        if line.startswith("### "):
            in_set = line[4:].strip() == "Rules set"
            continue
        if not in_set:
            continue
        if line.startswith("| File |"):
            in_table = True
            continue
        if in_table and line.startswith("|"):
            found = _SET_ROW.match(line)
            if found:
                path = found.group(1).strip()
                rows.append((path.rsplit("/", 1)[-1], path, int(found.group(2)), found.group(3), number))
        elif in_table:
            break
    return rows if in_set or rows else None


def check_rules_set(rules, children, version):
    """CHK-017: each --child against the parent's Rules set table, and each
    listed child given. children: [(path, bytes, text)]."""
    findings = []
    table = rules_set_table(rules)
    if table is None:
        for path, _data, _text in children:
            findings.append(Finding(0, "CHK-017", "%s is given with --child, but the rules have no Rules set table"
                                    % os.path.basename(path)))
        return findings, "no Rules set table (section 0)" if not children else ""
    given = {}
    for path, data, text in children:
        name = os.path.basename(path)
        given[name] = path
        rows = [row for row in table if row[0] == name]
        if not rows:
            findings.append(Finding(0, "CHK-017", "%s is not in the Rules set table" % name, name))
            continue
        _name, _path, size, sha, line = rows[0]
        found = _VERSION_LINE.search(text)
        if not found or found.group(1) != version:
            findings.append(Finding(line, "CHK-017", "%s carries %s, the parent %s" % (
                name, found.group(1) if found else "no Rules version line", version)))
        if len(data) != size or hashlib.sha256(data).hexdigest() != sha:
            findings.append(Finding(line, "CHK-017", "%s is %d bytes, SHA-256 %s; the table says %d bytes, SHA-256 %s"
                                    % (name, len(data), hashlib.sha256(data).hexdigest(), size, sha)))
    for name, _path, _size, _sha, line in table:
        if name not in given:
            findings.append(Finding(line, "CHK-017", "%s is in the Rules set table but not given (--child); its rules "
                                    "are not read" % name))
    return findings, "%d child file%s in the table, %d given" % (len(table), "" if len(table) == 1 else "s",
                                                                 len(children))


def rules_set_read_by(rules):
    """{child file name: Read by cell} from the Rules set table, or None
    when the table has no Read by column."""
    if "0" not in rules.sections:
        return None
    first, last = rules.sections["0"]
    column, cells, in_set = None, {}, False
    for number in range(first, last + 1):
        line = rules.lines[number - 1]
        if line.startswith("### "):
            in_set = line[4:].strip() == "Rules set"
            continue
        if not in_set or not line.startswith("|"):
            continue
        parts = [cell.strip() for cell in re.split(r"(?<!\\)\|", line.strip())[1:-1]]
        if parts and parts[0] == "File":
            column = parts.index("Read by") if "Read by" in parts else None
            continue
        if column is None or len(parts) <= column or set(parts[0]) <= set("-: "):
            continue
        name = parts[0].strip("`").rsplit("/", 1)[-1]
        cells[name] = parts[column]
    return cells if column is not None else None


def _read_by_commands(cell):
    """The `AIUPR - ` commands a Read by cell names, in order, once each."""
    found = []
    for span in _CODE_SPAN.findall(cell):
        name = _command_name(span[1:-1])
        if name.startswith("AIUPR - ") and name not in found:
            found.append(name)
    return found


def _child_targets(rules, child):
    """Each rule reference in a child: (line, text, section, list name,
    rule, letter); a bare reference means the parent's section 2."""
    pattern = _ref_pattern(rules)
    for number, line in enumerate(child.lines, 1):
        if number in child.in_code or child.section_of.get(number, "top") == "top":
            continue
        for found in pattern.finditer(_blank_code(line)):
            if found.group("version"):
                continue
            sec, name = found.group("secno"), found.group("list")
            if name == "Core Card":
                sec, name = "1", None
            elif not sec and not name:
                sec = "2"
            for rule, letter in _items(found.group("refs")):
                yield number, found.group(0).strip(), sec, name, rule, letter


def _holder(rules, sec, name, rule, letter):
    """The child file that holds a rule, or None: with a letter, the child
    whose own lists have it; without one, only when the parent has no rule
    of that number (the parent keeps a moved rule's opening and stub)."""
    for file, child in rules.children:
        lists = [item for item in child.lists_of(sec, name) if item[0].isdigit()]
        if not _has(lists, rule, letter):
            continue
        if letter or not _has(rules.lists_of(sec, name), rule, ""):
            return file
    return None


def check_read_by(rules):
    """CHK-017, Read by (section 2 rule 13l): when a rule in one child
    names a rule another child holds, every command in the first child's
    Read by cell is also in the second child's."""
    cells = rules_set_read_by(rules)
    if cells is None or len(rules.children) < 2:
        return [], ""
    first_ref = {}
    for file, child in rules.children:
        for number, text, sec, name, rule, letter in _child_targets(rules, child):
            other = _holder(rules, sec, name, rule, letter)
            if other and other != file and (file, other) not in first_ref:
                first_ref[(file, other)] = (number, text)
    findings = []
    for (file, other), (number, text) in sorted(first_ref.items(), key=lambda item: (item[0][0], item[1][0])):
        if file not in cells or other not in cells:
            continue
        theirs = _read_by_commands(cells[other])
        for command in _read_by_commands(cells[file]):
            if command not in theirs:
                findings.append(Finding(number, "CHK-017", '"%s" names a rule %s holds; `%s` reads %s but is not in '
                                        '%s\'s Read by' % (text, other, command, file, other), file))
    return findings, "%d child-to-child reference%s checked against Read by" % (
        len(first_ref), "" if len(first_ref) == 1 else "s")


# --------------------------------------------------------------------------
# CHK-015 one section 15 row, CHK-016 counted lists
# --------------------------------------------------------------------------

def check_section15_rows(rules):
    if "15" not in rules.sections:
        return [Finding(0, "CHK-015", "there is no section 15")]
    first, last = rules.sections["15"]
    rows = [(number, _ROW_VERSION.match(rules.lines[number - 1]).group(1)) for number in range(first, last + 1)
            if _ROW_VERSION.match(rules.lines[number - 1])]
    if not rows:
        return [Finding(first, "CHK-015", "section 15 has no version row")]
    newest = max(rows, key=lambda row: _version_key(row[1]))
    return [Finding(number, "CHK-015", "section 15 holds a row for %s; it holds only the newest row (%s)"
                    % (version, newest[1])) for number, version in rows if (number, version) != newest]


_NUMBER_WORDS = {"two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10}
_COUNT = re.compile(r"\b(two|three|four|five|six|seven|eight|nine|ten) exceptions\b[^.:;]{0,40}?:", re.I)
_CITED_COUNT = re.compile(r"\bthe (two|three|four|five|six|seven|eight|nine|ten) exceptions of (?:(%s) )?rule ([0-9]+)([a-z]?)\b",
                          re.I)
_BACK_LINK = re.compile(r"\ban exception to (?:section ([0-9]+),? )?(?:(%s) )?rule ([0-9]+)([a-z]?)\b")


def _list_at(rules, number):
    """The list (as in rules.lists) whose lines hold line number, or None."""
    for item in rules.lists:
        if item[3] <= number <= item[4] and item[0] == rules.section_of.get(number):
            return item
    return None


def _target_list(rules, number, section, name):
    """The list a reference written on line number points into."""
    here = rules.section_of.get(number)
    if name == "Core Card":
        found = rules.lists_of("1")
    elif name:
        found = rules.lists_of(section or here, name) or (rules.lists_of(None, name) if not section else [])
    elif section:
        found = rules.lists_of(section)
    else:
        own = _list_at(rules, number)
        found = [own] if own is not None and own[1] else rules.lists_of(here)
    return found[0] if found else None


def _rule_lines(rules, target, rule, letter):
    """Line numbers of rule (and letter) within one list."""
    section, _name, _rules, first, last = target
    return [number for number in range(first, last + 1)
            if rules.rule_at.get(number, (None, None, None))[0] == section
            and rules.rule_at[number][1] == rule and (not letter or rules.rule_at[number][2] == letter)]


def _names_rule(text, rule_name):
    return re.search(r"\brules? (?:[0-9]+[a-z]?(?:, | and | or | to ))*%s\b" % re.escape(rule_name), text) is not None


def check_counted_lists(rules):
    findings = []
    names = "|".join(re.escape(name) for name in
                     sorted(set(item[1] for item in rules.lists if item[1]), key=len, reverse=True) + ["Core Card"])
    cited = re.compile(_CITED_COUNT.pattern % names, re.I)
    back = re.compile(_BACK_LINK.pattern % names)
    counts = []     # (line, count, items, text before the count)
    for number, line in enumerate(rules.lines, 1):
        if number in rules.in_code or rules.section_of.get(number, "top") in ("15", "top"):
            continue
        text = _blank_code(line)
        for found in _COUNT.finditer(text):
            rest = text[found.end():]
            end = re.search(r"\.( |$)", rest)
            segment = rest[:end.start()] if end else rest
            items = []
            for ref in re.finditer(r"\brules? ((?:[0-9]+[a-z]?)(?:(?:, | and | or | to )[0-9]+[a-z]?)*)|\(([a-z]) below\)",
                                   segment):
                for item in (re.findall(r"[0-9]+[a-z]?", ref.group(1)) if ref.group(1) else [ref.group(2)]):
                    if item not in items:
                        items.append(item)
            count = _NUMBER_WORDS[found.group(1).casefold()]
            counts.append((number, count, items, text[:found.start()]))
            if len(items) != count:
                findings.append(Finding(number, "CHK-016", '"%s" lists %d item%s (%s)' % (
                    found.group(0).rstrip(":").strip(), len(items), "" if len(items) == 1 else "s",
                    ", ".join(items) or "none")))
    for number, line in enumerate(rules.lines, 1):
        if number in rules.in_code or rules.section_of.get(number, "top") in ("15", "top"):
            continue
        text = _blank_code(line)
        for found in cited.finditer(text):
            target = _target_list(rules, number, None, found.group(2))
            lines = set(_rule_lines(rules, target, int(found.group(3)), found.group(4))) if target else set()
            own = [count for count in counts if count[0] in lines]
            claimed = _NUMBER_WORDS[found.group(1).casefold()]
            rule_name = found.group(3) + found.group(4)
            if not own:
                findings.append(Finding(number, "CHK-016", '"%s": rule %s gives no count of its exceptions'
                                        % (found.group(0), rule_name)))
            elif all(count[1] != claimed for count in own):
                findings.append(Finding(number, "CHK-016", '"%s": rule %s counts %s' % (
                    found.group(0), rule_name, " and ".join(str(count[1]) for count in own))))
        for found in back.finditer(text):
            where = rules.rule_at.get(number)
            if where is None:
                continue
            self_name = "%d%s" % (where[1], where[2])
            target = _target_list(rules, number, found.group(1), found.group(2))
            rule, letter = int(found.group(3)), found.group(4)
            target_name = "%d%s" % (rule, letter)
            if target is None:
                continue        # CHK-001 reports a reference that doesn't resolve
            related = []
            for count in counts:
                for ref in re.finditer(r"(?:(%s) )?\brules? ((?:[0-9]+[a-z]?)(?:(?:, | and | or | to )[0-9]+[a-z]?)*)"
                                       % names, count[3]):
                    if (_target_list(rules, count[0], None, ref.group(1)) is target
                            and target_name in re.findall(r"[0-9]+[a-z]?", ref.group(2))):
                        related.append(count)
                        break
            if related:
                for count in related:
                    if self_name not in count[2]:
                        findings.append(Finding(count[0], "CHK-016", 'rule %s (line %d) is "an exception to rule %s", '
                                                "but this list of exceptions doesn't name it" % (self_name, number,
                                                                                                 target_name)))
            else:
                body = " ".join(_blank_code(rules.lines[line_number - 1])
                                for line_number in _rule_lines(rules, target, rule, letter))
                if not _names_rule(body, self_name):
                    findings.append(Finding(number, "CHK-016", 'rule %s is "an exception to rule %s", but rule %s '
                                            "doesn't name rule %s" % (self_name, target_name, target_name, self_name)))
    return findings


# --------------------------------------------------------------------------
# CHK-011 record template
# --------------------------------------------------------------------------

def expected_template(rules):
    """The header keys and ## sections section 5 defines for the template:
    Record format rule 1's keys, and the sections table's rows, without the
    rows for records not yet converted. Returns (keys, sections, problem)."""
    lists = rules.lists_of("5", "Record format")
    if not lists:
        return None, None, 'section 5 has no "Record format" list'
    _section, _name, _rules, first, last = lists[0]
    keys = None
    for number in range(first, last + 1):
        line = rules.lines[number - 1]
        if line.startswith("1. "):
            found = re.search(r"with these keys, in this order: (.+?)\.(?: |$)", _blank_code(line))
            if found:
                text = re.sub(r"\s*\([^)]*\)", "", line[found.start(1):found.end(1)])
                keys = [re.sub(r"^and ", "", key.strip()) for key in text.split(", ") if key.strip()]
            break
    if not keys:
        return None, None, 'section 5 Record format rule 1 has no "with these keys, in this order:" list'
    sections = []
    s_first, s_last = rules.sections["5"]
    in_table = False
    for number in range(s_first, s_last + 1):
        line = rules.lines[number - 1]
        if line.startswith("| Section | Core or optional |"):
            in_table = True
            continue
        if in_table:
            if not line.startswith("|"):
                break
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
            if set(cells[0]) <= set("-: "):
                continue
            if "records not yet converted" in cells[1]:
                continue
            sections.append(cells[0])
    if not sections:
        return None, None, "section 5 has no sections table (| Section | Core or optional | ...)"
    return keys, sections, None


def template_parts(text):
    """The template's ## Record header keys and its ## sections, with lines."""
    keys, sections = [], []
    fence, in_header = False, False
    for number, line in enumerate(text.split("\n"), 1):
        if line.startswith("```"):
            fence = not fence
            continue
        if fence:
            continue
        if line.startswith("## "):
            title = line[3:].strip()
            sections.append((title, number))
            in_header = title == "Record header"
            continue
        if in_header and line.startswith("|"):
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
            if cells and cells[0] not in ("Key", "") and not set(cells[0]) <= set("-: "):
                keys.append((cells[0], number))
    return keys, sections


def _order_findings(kind, expected, found, findings):
    """Missing, extra and out-of-order items of found against expected."""
    names = [name for name, _line in found]
    for name in expected:
        if name not in names:
            findings.append(Finding(0, "CHK-011", "the template has no %s %s" % (kind, name)))
    for name, line in found:
        if name not in expected:
            findings.append(Finding(line, "CHK-011", "the template's %s %s is not one section 5 defines"
                                    % (kind, name)))
    common = [(name, line) for name, line in found if name in expected]
    order = [expected.index(name) for name, _line in common]
    keep = _longest_rising(order)
    for index, (name, line) in enumerate(common):
        if index not in keep:
            findings.append(Finding(line, "CHK-011", "the template's %s %s is out of order (section 5: %s)"
                                    % (kind, name, ", ".join(expected))))


def _longest_rising(values):
    """Indexes of one longest strictly rising subsequence."""
    best = []
    for index, value in enumerate(values):
        chain = max((chain for chain in best if values[chain[-1]] < value), key=len, default=[])
        best.append(chain + [index])
    return set(max(best, key=len)) if best else set()


def check_template(rules, template_text):
    if template_text is None:
        return [], "not run (no --template)"
    keys, sections, problem = expected_template(rules)
    if problem:
        return [Finding(rules.sections.get("5", (0, 0))[0], "CHK-011", problem)], ""
    found_keys, found_sections = template_parts(template_text.replace("\r\n", "\n"))
    findings = []
    if not any(name == "Record header" for name, _line in found_sections):
        findings.append(Finding(0, "CHK-011", "the template has no ## Record header section"))
    else:
        _order_findings("header key", keys, found_keys, findings)
    _order_findings("section", sections, found_sections, findings)
    return findings, "%d header keys and %d sections compared; lines are the template's" % (len(keys), len(sections))


# --------------------------------------------------------------------------
# Due check (rule 26f)
# --------------------------------------------------------------------------

def audit_sections(audit_text):
    """The | Section | Bytes | rows of RULES_AUDIT.md as [(section, bytes)],
    and its Rules SHA-256 (or None for either)."""
    rows, in_table, sha = None, False, None
    for line in audit_text.split("\n"):
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")] if line.startswith("|") else []
        if len(cells) == 2 and cells[0] == "Rules SHA-256":
            found = re.search(r"[0-9a-f]{64}", cells[1])
            sha = found.group(0) if found else None
        if cells == ["Section", "Bytes"]:
            rows, in_table = [], True
            continue
        if in_table:
            if not cells:
                in_table = False
            elif set(cells[0]) <= set("-: ") and set(cells[1]) <= set("-: "):
                continue
            elif len(cells) == 2 and re.fullmatch(r"[0-9]+", cells[1].replace(",", "")):
                rows.append((cells[0], int(cells[1].replace(",", ""))))
    return rows, sha


def section_growth(sizes, audit_text, child_sizes=()):
    """Lines for CHK-003's growth per section, and per child file
    (child_sizes: [(file name, bytes)]), since the audit."""
    if audit_text is None:
        return []
    rows, sha = audit_sections(audit_text)
    lines = []
    if sha is not None:
        lines.append("audited SHA-256 %s: %s" % (sha, "the same as now" if sha == sizes_sha(sizes) else "changed since"))
    if not rows:
        lines.append("per-section growth not available (no section sizes in RULES_AUDIT.md)")
        return lines
    old = dict(rows)
    parts = [(size["section"], size["bytes"], "section") for size in sizes]
    parts += [(name, size, "child file") for name, size in child_sizes]
    now = dict((name, size) for name, size, _kind in parts)
    for name, size, kind in parts:
        if name not in old:
            lines.append("%s: new %s, %d bytes" % (name, kind, size))
        else:
            before = old[name]
            change = size - before
            percent = change * 100.0 / before if before else 0.0
            lines.append("%s: %d -> %d bytes, %+d (%+.1f%%)" % (name, before, size, change, percent))
    for name, before in rows:
        if name not in now:
            lines.append("%s: gone (was %d bytes)" % (name, before))
    return lines


def sizes_sha(sizes):
    return sizes[0].get("file_sha256") if sizes else None


def audit_state(audit_text):
    """Return ("none"|"audit"|"unreadable", version, size)."""
    for line in audit_text.split("\n"):
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) == 2 and cells[0] == "Last rules audit":
            value = cells[1]
            if value.casefold() == "none":
                return "none", None, None
            version = _VERSION.search(value)
            size = re.search(r"([0-9][0-9,]*) bytes", value)
            if version and size:
                return "audit", version.group(0), int(size.group(1).replace(",", ""))
            return "unreadable", None, None
    return "unreadable", None, None


def set_total(rules, data_size):
    """Rule 26e: the parent's size plus every Size in its Rules set table,
    or None when the rules have no Rules set table."""
    table = rules_set_table(rules)
    if table is None:
        return None
    return data_size + sum(row[2] for row in table)


def audit_set_bytes(audit_text):
    """The "Rules set bytes" value of RULES_AUDIT.md, or None."""
    for line in audit_text.split("\n"):
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")] if line.startswith("|") else []
        if len(cells) == 2 and cells[0] == "Rules set bytes":
            found = re.fullmatch(r"([0-9][0-9,]*)( bytes)?", cells[1])
            return int(found.group(1).replace(",", "")) if found else None
    return None


def due_check(data_size, changelog, audit_text, set_bytes=None):
    if audit_text is None:
        return {"due": None, "text": "audit due: not checked (no --audit)"}
    state, version, size = audit_state(audit_text)
    if state == "none":
        return {"due": True, "text": "audit due: no audit yet", "reason": "no audit yet"}
    if state == "unreadable":
        return {"due": None, "text": 'audit due: not checked (RULES_AUDIT.md has no readable "Last rules audit")'}
    reasons = []
    rows_after = None
    if changelog is not None:
        versions = [row[0] for row in changelog_rows(changelog)]
        if version in versions:
            rows_after = len(versions) - versions.index(version) - 1
            if rows_after >= AUDIT_ROWS_DUE:
                reasons.append("%d versions since %s" % (rows_after, version))
    growth = (data_size - size) * 100.0 / size if size else None
    if growth is not None and growth >= AUDIT_GROWTH_DUE:
        reasons.append("%.1f%% larger than at %s" % (growth, version))
    audited_set = audit_set_bytes(audit_text) if set_bytes is not None else None
    set_growth = (set_bytes - audited_set) * 100.0 / audited_set if audited_set else None
    if set_growth is not None and set_growth >= AUDIT_GROWTH_DUE:
        reasons.append("rules set %.1f%% larger than at %s" % (set_growth, version))
    text = "audit due: %s" % ("; ".join(reasons) if reasons else "no")
    detail = []
    if rows_after is not None:
        detail.append("%d changelog rows after %s" % (rows_after, version))
    elif changelog is None:
        detail.append("rows not counted (no --changelog)")
    else:
        detail.append("%s is not in the changelog" % version)
    if growth is not None:
        detail.append("%+.1f%% size since %s (%d bytes)" % (growth, version, size))
    if set_growth is not None:
        detail.append("%+.1f%% rules set since %s (%d bytes, now %d)" % (set_growth, version, audited_set, set_bytes))
    elif set_bytes is not None:
        detail.append('rules set not compared (no "Rules set bytes" in RULES_AUDIT.md)')
    return {"due": bool(reasons), "text": text + " (" + ", ".join(detail) + ")", "audited": version,
            "audited_bytes": size, "rows_after": rows_after,
            "growth_percent": round(growth, 1) if growth is not None else None,
            "set_bytes": set_bytes, "audited_set_bytes": audited_set,
            "set_growth_percent": round(set_growth, 1) if set_growth is not None else None}


# --------------------------------------------------------------------------
# Main
# --------------------------------------------------------------------------

def read_text(path):
    with open(path, "rb") as handle:
        data = handle.read()
    return data, data.decode("utf-8")


def run(path, changelog_path, audit_path, template_path=None, child_paths=()):
    data, text = read_text(path)
    children = []
    for child_path in child_paths:
        child_data, child_text = read_text(child_path)
        children.append((child_path, child_data, child_text))
    changelog = read_text(changelog_path)[1] if changelog_path else None
    audit = read_text(audit_path)[1] if audit_path else None
    template = read_text(template_path)[1] if template_path else None
    if not _VERSION_LINE.search(text):
        raise ValueError('%s has no "**Rules version:** AIUPR-x.y" line' % path)
    rules = Rules(text.replace("\r\n", "\n"))
    rules.children = [(os.path.basename(child_path), Rules(child_text.replace("\r\n", "\n")))
                      for child_path, _child_data, child_text in children]
    result = {"script": "rules_check.py", "version": __version__, "path": path, "bytes": len(data),
              "sha256": hashlib.sha256(data).hexdigest()}
    checks = []
    findings = check_references(rules)
    checks.append(("CHK-001", "rule references", findings, ""))
    findings = check_commands(rules)
    checks.append(("CHK-002", "commands", findings, ""))
    sizes = section_sizes(rules, data.replace(b"\r\n", b"\n"))
    if sizes:
        sizes[0]["file_sha256"] = hashlib.sha256(data).hexdigest()
    child_sizes = [(os.path.basename(child_path), len(child_data)) for child_path, child_data, _t in children]
    growth = section_growth(sizes, audit, child_sizes)
    if sizes:
        del sizes[0]["file_sha256"]
    checks.append(("CHK-003", "section sizes", [], ""))
    findings = check_repeats(rules)
    checks.append(("CHK-004", "repeated passages", findings, ""))
    findings, version, note = check_versions(rules, changelog)
    checks.append(("CHK-005", "versions", findings, note))
    findings = check_standing(rules)
    checks.append(("CHK-010", "standing approval list", findings, ""))
    findings, note = check_template(rules, template)
    checks.append(("CHK-011", "record template", findings, note))
    findings = check_date(rules)
    checks.append(("CHK-014", "header Date", findings, ""))
    findings = check_section15_rows(rules)
    checks.append(("CHK-015", "one section 15 row", findings, ""))
    findings = check_counted_lists(rules)
    checks.append(("CHK-016", "counted lists", findings, ""))
    findings, note = check_rules_set(rules, children, version)
    read_by, read_note = check_read_by(rules)
    findings += read_by
    note = "; ".join(part for part in (note, read_note) if part)
    checks.append(("CHK-017", "rules set", findings, note))
    set_bytes = set_total(rules, len(data))
    due = due_check(len(data), changelog, audit, set_bytes)
    result["rules_version"] = version
    result["checks"] = [{"id": check, "name": name, "findings": [finding.as_json() for finding in found],
                         "note": note} for check, name, found, note in checks]
    result["sections"] = sizes
    result["rules_set_bytes"] = set_bytes
    result["children"] = [{"path": child_path, "bytes": len(child_data),
                           "sha256": hashlib.sha256(child_data).hexdigest()}
                          for child_path, child_data, _child_text in children]
    result["section_growth"] = growth
    result["audit_due"] = due
    result["findings"] = [finding.as_json() for _c, _n, found, _note in checks for finding in found]
    result["exit_code"] = 1 if result["findings"] else 0
    lines = ["rules_check.py %s" % __version__,
             "%s: %s, %d bytes, SHA-256 %s" % (path, version, len(data), result["sha256"]), ""]
    for check, name, found, note in checks:
        lines.append("%s %s: %s" % (check, name, "%d finding%s" % (len(found), "" if len(found) == 1 else "s")
                                    if found else "no findings"))
        if note:
            lines.append("  " + note)
        if check == "CHK-003":
            for size in sizes:
                lines.append("  line %d %s: %d bytes, SHA-256 %s" % (size["line"], size["section"], size["bytes"],
                                                                    size["sha256"]))
            for child in result["children"]:
                lines.append("  child %s: %d bytes, SHA-256 %s" % (child["path"], child["bytes"], child["sha256"]))
            if due.get("growth_percent") is not None:
                lines.append("  whole file: %+.1f%% since %s (%d bytes)" % (due["growth_percent"], due["audited"],
                                                                           due["audited_bytes"]))
            for line in growth:
                lines.append("  " + line)
            lines.append("  RULES_AUDIT.md rows (copy word for word):")
            lines.append("| Rules SHA-256 | %s |" % result["sha256"])
            if set_bytes is not None:
                lines.append("| Rules set bytes | %d |" % set_bytes)
            lines.append("")
            lines.append("| Section | Bytes |")
            lines.append("|---|---|")
            for size in sizes:
                lines.append("| %s | %d |" % (size["section"].replace("|", "\\|"), size["bytes"]))
            for name, size in child_sizes:
                lines.append("| %s | %d |" % (name.replace("|", "\\|"), size))
        for finding in found:
            lines.append("  %sline %d: %s" % (finding.file + " " if finding.file else "", finding.line, finding.text))
        lines.append("")
    lines.append(due["text"])
    lines.append("%s: %s" % (path, "%d findings" % len(result["findings"]) if result["findings"] else "no findings"))
    return result, "\n".join(lines) + "\n"


def main(argv):
    args = argv[1:]
    if "--help" in args or "-h" in args:
        sys.stdout.write(USAGE + "\n\n" + GRAMMAR + "\n")
        return 0
    as_json = False
    changelog = audit = template = None
    children = []
    paths = []
    index = 0
    try:
        while index < len(args):
            arg = args[index]
            if arg == "--json":
                as_json = True
            elif arg == "--child":
                index += 1
                if index >= len(args):
                    raise ValueError("--child needs a file")
                children.append(args[index])
            elif arg in ("--changelog", "--audit", "--template"):
                index += 1
                if index >= len(args):
                    raise ValueError("%s needs a file" % arg)
                if arg == "--changelog":
                    changelog = args[index]
                elif arg == "--audit":
                    audit = args[index]
                else:
                    template = args[index]
            elif arg.startswith("--"):
                raise ValueError("unknown option %s" % arg)
            else:
                paths.append(arg)
            index += 1
        if len(paths) != 1:
            raise ValueError("give exactly one rules file")
        result, text = run(paths[0], changelog, audit, template, children)
    except (OSError, ValueError, UnicodeDecodeError) as error:
        message = str(error)
        if as_json:
            sys.stdout.write(json.dumps({"script": "rules_check.py", "version": __version__, "error": message,
                                         "exit_code": 2, "findings": []}, sort_keys=True) + "\n")
        sys.stdout.write("rules_check.py %s: %s\n%s\n" % (__version__, message, USAGE))
        return 2
    if as_json:
        sys.stdout.write(json.dumps(result, sort_keys=True, ensure_ascii=False) + "\n")
    sys.stdout.write(text)
    return result["exit_code"]


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    sys.exit(main(sys.argv))
