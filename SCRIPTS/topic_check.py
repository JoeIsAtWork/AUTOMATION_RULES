# Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
# Anything an AI wrote without [M] or [A] is a verified fact.
#
# Name:    topic_check.py
# Version: 1.0.0
# Date:    2026-12-12
# Usage:   python3 -I topic_check.py [--json] [--old "<old topic file>"]
#                  [--review] [--first-state WORD] "<topic file>"
#          python3 -I topic_check.py --filter --out "<new file>" "<topic file>"
#            --json        line 1 is one JSON object with every result, then
#                          the plain text; without it, only the plain text
#            --old         the topic file as it was before this save (as
#                          loaded, from main); adds the old-against-new
#                          checks, and the form checks then look only at the
#                          lines this save added or changed
#            --review      with --old: the save is a review (rule 23n), so
#                          it may only add; also checks added ledger rows
#            --first-state with --review: the first state of a ledger table
#                          (default Proposed)
#            --filter      writes the topic without other AIs' parts, for
#                          rule 23n "Own review first", to --out
#            --out         the filter's output file; it must not exist yet
#            --help        this text
# Exit:    0 no findings (or the filter file written), 1 findings, 2 could
#          not run (a file can't be read or isn't UTF-8, a wrong option, or
#          --out exists already).
# Does:    The mechanical parts of AIUPR-1.79 section 2 rule 23 for one
#          brainstorm topic file (Owner REQ-004):
#          23b  tag legend, title, header keys and their order, sections and
#               their order, times in rule 9 form, History lines, the
#               References table;
#          23d  bold Deleted By and Edited By markers with a short AI name;
#               with --old: no text deleted or changed apart from the values
#               rule 23d lets a save replace, a new strike has its marker,
#               struck text is never removed or struck again, History only
#               grows, by one line;
#          23e  Rules at last save in the form AIUPR-x.y, SHA-256 <hash>
#               (or Git blob <sha>), no commit ID; Last saved is the time of
#               the last History line;
#          23n  no heading deeper than ###, review headings and nested
#               replies in their forms, a reply nested under what it
#               answers; with --old --review: the review only adds, its
#               History line, and every added ledger row (at the end, next
#               number, first state, every column filled).
#          Text written before the current rules may stay as written (rule
#          23d), so a check of one file reports it too; --old limits the
#          form checks to what the save adds or changes. Reads the files as
#          bytes; writes only the --filter file. No clock, no network,
#          standard library only.
# History: 1.0.0  2026-12-12  First version (AIUPR_Scripts UPD-081, Owner
#                             REQ-004). Claude (Opus 5.5)
"""Mechanical checks of a brainstorm topic file (AIUPR section 2 rule 23)."""

import datetime
import difflib
import hashlib
import json
import os
import re
import sys

__version__ = "1.0.0"

USAGE = ('usage: topic_check.py [--json] [--old OLD.md [--review [--first-state WORD]]] TOPIC.md\n'
         '       topic_check.py --filter --out NEW.md TOPIC.md')

LEGEND = ["<!--",
          "Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified",
          "Anything an AI wrote without [M] or [A] is a verified fact.",
          "-->"]
KEYS = ["Topic", "Created By", "State", "Started", "Last saved", "Rules at last save", "Affects", "Became"]
REPLACED_KEYS = ("Last saved", "Rules at last save", "State", "Became", "Created By")
STATES = ("Open", "Ready", "Sent", "Done", "Dropped")
REVIEWS = "AI Reviews - Recommendations (not an owner decision)"
OLD_REVIEWS = "AI Reviews"
SECTIONS = ["Idea", "Decided", "Open", REVIEWS, "Next step", "References", "History"]
REFERENCES_HEAD = "| File | Size | SHA-256 | Git SHA | Why |"
AI_NAMES = ("Claude", "ChatGPT", "Grok", "Perplexity", "Gemini", "Copilot")

_TIME = r"[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}"
_AI = r"(?:%s)(?: [A-Z][A-Za-z0-9.-]*)* \((?!not independent\)|reply to )[^()]+\)" % "|".join(AI_NAMES)
_AI_FORM = re.compile(r"^%s$" % _AI)
_TIME_FORM = re.compile(r"^%s$" % _TIME)
_RULES_AT = re.compile(r"^AIUPR-[0-9]+\.[0-9]+, (?:SHA-256 [0-9a-f]{64}|Git blob [0-9a-f]{40})$|^Git blob [0-9a-f]{40}$")
_HISTORY = re.compile(r"^- (%s) by (.+?): (.+)$" % _TIME)
_REVIEW_HEAD = re.compile(r"^### (%s) - (%s) ET(?: \(not independent\))?(?: \(reply to (?:%s - %s ET|[A-Z]+-[0-9]+)\))?$"
                          % (_AI, _TIME, _AI, _TIME))
_LOOSE_REVIEW_HEAD = re.compile(r"^### .*\b[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}\b")
_BULLET = re.compile(r"^( *)(?:[-*+]|[0-9]+\.) ")
_REPLY = re.compile(r"^( *)(?:[-*+]|[0-9]+\.) \*\*Reply by ")
_REPLY_FORM = re.compile(r"^ *(?:[-*+]|[0-9]+\.) \*\*Reply by (%s) - (%s) ET:\*\* \S" % (_AI, _TIME))
_MARKER_ANY = re.compile(r"\((?:Deleted|Edited) By:")
_MARKER_BOLD = re.compile(r"\*\*\((Deleted|Edited) By: ([^ )]+) (%s)\)\*\*" % _TIME)
_MARKER_BOLD_ANY = re.compile(r"\*\*\((?:Deleted|Edited) By:[^)]*\)\*\*")
_MARKER_BOLD_START = re.compile(r"\*\*\((?:Deleted|Edited) By:")
_TOPIC_NAME = re.compile(r"^[A-Za-z0-9_-]+$")
_REF_FILE = re.compile(r"^`?refs/[A-Za-z0-9_.-]+`?$")


class Finding:
    """One finding: line (1-based, 0 for the whole file), rule, text."""

    def __init__(self, line, rule, text):
        self.line, self.rule, self.text = line, rule, text

    def as_json(self):
        return {"line": self.line, "kind": self.rule, "text": self.text}


def _valid_time(text):
    if not _TIME_FORM.match(text):
        return False
    try:
        datetime.datetime.strptime(text, "%Y-%m-%d %H:%M")
    except ValueError:
        return False
    return True


def _cells(line):
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def _indent(line):
    return len(line) - len(line.lstrip(" "))


class Topic:
    """A topic file split into its parts. Line numbers are 1-based."""

    def __init__(self, text):
        self.lines = text.split("\n")
        if self.lines and self.lines[-1] == "":
            self.lines.pop()
        self.in_code = set()
        fence = False
        for number, line in enumerate(self.lines, 1):
            if line.startswith("```"):
                fence = not fence
                self.in_code.add(number)
            elif fence:
                self.in_code.add(number)
        self.title = None           # (text, line)
        self.keys = []              # (key, value, line)
        self.sections = []          # (title, first line, last line)
        heads = []
        for number, line in enumerate(self.lines, 1):
            if number in self.in_code:
                continue
            if line.startswith("# ") and self.title is None and not heads:
                self.title = (line[2:].strip(), number)
            elif line.startswith("## "):
                heads.append((line[3:].strip(), number))
        for index, (title, number) in enumerate(heads):
            last = heads[index + 1][1] - 1 if index + 1 < len(heads) else len(self.lines)
            self.sections.append((title, number, last))
        if self.title is not None:
            end = heads[0][1] if heads else len(self.lines) + 1
            started = False
            for number in range(self.title[1] + 1, end):
                line = self.lines[number - 1]
                if line.startswith("|"):
                    started = True
                    cells = _cells(line)
                    if cells[0] in ("Key", "") or set(cells[0]) <= set("-: "):
                        continue
                    self.keys.append((cells[0], " | ".join(cells[1:]), number))
                elif started:
                    break

    def section(self, name):
        for title, first, last in self.sections:
            if title == name:
                return first, last
        return None

    def section_of(self, number):
        for title, first, last in self.sections:
            if first <= number <= last:
                return title
        return None

    def history(self):
        """The History lines as (line number, text), blank lines left out."""
        found = self.section("History")
        if not found:
            return []
        first, last = found
        return [(number, self.lines[number - 1]) for number in range(first + 1, last + 1)
                if self.lines[number - 1].strip()]


# --------------------------------------------------------------------------
# One file
# --------------------------------------------------------------------------

def check_layout(topic):
    """Rule 23b: legend, title, keys, sections and their order."""
    findings = []
    if topic.lines[:len(LEGEND)] != LEGEND:
        findings.append(Finding(1, "23b", "the file doesn't start with the tag legend (section 7 rule 12)"))
    if topic.title is None:
        findings.append(Finding(0, "23b", "no '# <Topic>' title"))
        return findings
    title, title_line = topic.title
    if not _TOPIC_NAME.match(title):
        findings.append(Finding(title_line, "23b", "the topic name %s uses more than letters, digits, _ and -" % title))
    names = [key for key, _value, _line in topic.keys]
    for key in KEYS:
        if key not in names:
            findings.append(Finding(title_line, "23b", "the header table has no key %s" % key))
    written = set()
    for key, _value, line in topic.keys:
        if key not in KEYS:
            findings.append(Finding(line, "23b", "%s is not a key of rule 23b" % key))
        elif key in written:
            findings.append(Finding(line, "23b", "the key %s is written twice" % key))
        written.add(key)
    known = [(key, line) for key, _value, line in topic.keys if key in KEYS]
    order = [KEYS.index(key) for key, _line in known]
    for index in range(1, len(order)):
        if order[index] < max(order[:index]):
            findings.append(Finding(known[index][1], "23b", "the key %s is out of order (%s)" % (known[index][0],
                                                                                            ", ".join(KEYS))))
    values = dict((key, (value, line)) for key, value, line in topic.keys)
    if "Topic" in values and values["Topic"][0] != title:
        findings.append(Finding(values["Topic"][1], "23b", "Topic is %s, the title %s" % (values["Topic"][0], title)))
    if "Created By" in values and not _AI_FORM.match(values["Created By"][0]):
        findings.append(Finding(values["Created By"][1], "23b", "Created By %s is not '<AI name> (<model>)'"
                                % values["Created By"][0]))
    if "State" in values and values["State"][0] not in STATES:
        findings.append(Finding(values["State"][1], "23b", "State %s is not one of %s" % (values["State"][0],
                                                                                           ", ".join(STATES))))
    for key in ("Started", "Last saved"):
        if key in values and not _valid_time(values[key][0]):
            findings.append(Finding(values[key][1], "23b", "%s %s is not a YYYY-MM-DD HH:MM time" % (key, values[key][0])))
    for key in ("Affects", "Became"):
        if key in values and not values[key][0]:
            findings.append(Finding(values[key][1], "23b", "%s is empty" % key))
    titles = [(name, first) for name, first, _last in topic.sections]
    seen = [name for name, _first in titles]
    for name in SECTIONS:
        if name not in seen and name != REVIEWS:
            findings.append(Finding(0, "23b", "no section ## %s" % name))
    for name, first in titles:
        if name == OLD_REVIEWS:
            findings.append(Finding(first, "23n", "the heading is ## %s; it is ## %s from the next save or review"
                                    % (OLD_REVIEWS, REVIEWS)))
        elif name not in SECTIONS:
            findings.append(Finding(first, "23b", "## %s is not a section of rule 23b" % name))
        if seen.count(name) > 1 and [line for title, line in titles if title == name][0] != first:
            findings.append(Finding(first, "23b", "## %s is written twice" % name))
    known = [(REVIEWS if name == OLD_REVIEWS else name, first) for name, first in titles
             if name in SECTIONS or name == OLD_REVIEWS]
    order = [SECTIONS.index(name) for name, _first in known]
    for index in range(1, len(order)):
        if order[index] < max(order[:index]):
            findings.append(Finding(known[index][1], "23b", "## %s is out of order" % known[index][0]))
    return findings


def check_history(topic):
    """Rule 23b and 23d: each History line's form. Rule 23e: Last saved is
    the time of the last History line."""
    findings = []
    lines = topic.history()
    if topic.section("History") and not lines:
        findings.append(Finding(topic.section("History")[0], "23d", "History has no line"))
    for number, line in lines:
        found = _HISTORY.match(line)
        if not found:
            findings.append(Finding(number, "23b", "not a History line '- YYYY-MM-DD HH:MM by <AI name> (<model>): "
                                                   "<what changed>'"))
            continue
        if not _valid_time(found.group(1)):
            findings.append(Finding(number, "23b", "%s is not a real date and time" % found.group(1)))
        if not _AI_FORM.match(found.group(2)):
            findings.append(Finding(number, "23b", "'%s' is not '<AI name> (<model>)'" % found.group(2)))
    values = dict((key, (value, line)) for key, value, line in topic.keys)
    if lines and "Last saved" in values:
        last = _HISTORY.match(lines[-1][1])
        if last and last.group(1) != values["Last saved"][0]:
            findings.append(Finding(values["Last saved"][1], "23e", "Last saved is %s, the last History line %s"
                                    % (values["Last saved"][0], last.group(1))))
    if "Rules at last save" in values:
        value, line = values["Rules at last save"]
        value = value.replace("`", "")
        if "commit" in value.casefold():
            findings.append(Finding(line, "23e", "Rules at last save names a commit; it holds no commit ID"))
        elif not _RULES_AT.match(value):
            findings.append(Finding(line, "23e", "Rules at last save '%s' is not 'AIUPR-x.y, SHA-256 <full hash>' "
                                                 "(or 'Git blob <sha>')" % value))
    return findings


def check_references(topic):
    """Rule 23b: References is one table of five columns, or 'None.'."""
    findings = []
    found = topic.section("References")
    if not found:
        return findings
    first, last = found
    body = [(number, topic.lines[number - 1]) for number in range(first + 1, last + 1) if topic.lines[number - 1].strip()]
    if not body:
        return [Finding(first, "23b", "References is empty; it holds a table or the line None.")]
    if len(body) == 1 and body[0][1].strip() == "None.":
        return findings
    if body[0][1].strip() != REFERENCES_HEAD:
        findings.append(Finding(body[0][0], "23b", "the References table's head is not %s" % REFERENCES_HEAD))
        return findings
    for number, line in body[1:]:
        if not line.startswith("|"):
            findings.append(Finding(number, "23b", "References holds text outside its table"))
            continue
        cells = _cells(line)
        if set("".join(cells)) <= set("-: "):
            continue
        if cells[0].startswith("~~"):
            continue                # a struck row names no file (rule 23k)
        if len(cells) != 5:
            findings.append(Finding(number, "23b", "a References row has %d cells, not 5" % len(cells)))
            continue
        name, size, sha, git, why = [cell.strip("`") for cell in cells]
        problems = []
        if not _REF_FILE.match(cells[0]):
            problems.append("File is not refs/<name>")
        if not size.isdigit():
            problems.append("Size is not a number of bytes")
        if not re.match(r"^[0-9a-f]{64}$", sha):
            problems.append("SHA-256 is not a full hash")
        if not re.match(r"^[0-9a-f]{40}$", git):
            problems.append("Git SHA is not a full blob SHA")
        if not why:
            problems.append("Why is empty")
        if problems:
            findings.append(Finding(number, "23b", "%s: %s" % (name, "; ".join(problems))))
    return findings


def check_reviews(topic):
    """Rule 23n: heading depth, review headings, nested replies."""
    findings = []
    for number, line in enumerate(topic.lines, 1):
        if number in topic.in_code:
            continue
        if line.startswith("####"):
            findings.append(Finding(number, "23n", "a heading deeper than ###"))
        elif _LOOSE_REVIEW_HEAD.match(line) and not _REVIEW_HEAD.match(line):
            findings.append(Finding(number, "23n", "not a review heading '### <AI name> (<model>) - YYYY-MM-DD HH:MM "
                                                   "ET', with '(not independent)' or '(reply to ...)' after it"))
        reply = _REPLY.match(line)
        if reply is None:
            if "**Reply by" in line:
                findings.append(Finding(number, "23n", "a reply that is not a nested bullet"))
            continue
        form = _REPLY_FORM.match(line)
        if not form:
            findings.append(Finding(number, "23n", "not a reply '**Reply by <AI name> (<model>) - YYYY-MM-DD HH:MM "
                                                   "ET:** ...'"))
        elif not _valid_time(form.group(2)):
            findings.append(Finding(number, "23n", "%s is not a real date and time" % form.group(2)))
        parent = _reply_parent(topic, number)
        if parent is None:
            findings.append(Finding(number, "23n", "a reply that is not nested under the line it answers"))
    return findings


def _reply_parent(topic, number):
    """The line a reply answers: the nearest line above it, in its section,
    that is a bullet less indented than the reply, or a text line when the
    reply is not indented; lines inside earlier replies to the same line are
    passed over. None when there is no such line."""
    depth = _indent(topic.lines[number - 1])
    section = topic.section_of(number)
    for above in range(number - 1, 0, -1):
        line = topic.lines[above - 1]
        if topic.section_of(above) != section or line.startswith("#"):
            return None
        if not line.strip() or above in topic.in_code:
            continue
        bullet = _BULLET.match(line)
        if bullet:
            if _indent(line) < depth:
                return above
            if _indent(line) == depth and not _REPLY.match(line):
                return None     # a bullet beside the reply, not above it
            continue            # an earlier reply, or a line nested under one
        if depth == 0:
            return None if line.startswith("|") else above
        if _indent(line) >= depth:
            continue            # a continuation line of a bullet, or of a reply
        return above
    return None


def check_markers(topic, lines=None):
    """Rule 23d: a bold marker names a short AI name and a time."""
    findings = []
    for number, line in enumerate(topic.lines, 1):
        if lines is not None and number not in lines:
            continue
        for bold in _MARKER_BOLD_START.finditer(line):
            found = _MARKER_BOLD.match(line, bold.start())
            if not found:
                end = line.find(")**", bold.start())
                shown = line[bold.start():end + 3] if 0 < end < bold.start() + 80 else line[bold.start():bold.start() + 40]
                findings.append(Finding(number, "23d", "the marker %s is not '**(Deleted By: <AI name> "
                                                       "YYYY-MM-DD HH:MM)**' or the Edited By form" % shown))
            elif found.group(2) not in AI_NAMES:
                findings.append(Finding(number, "23d", "the marker names %s, not a short AI name (%s)"
                                        % (found.group(2), ", ".join(AI_NAMES))))
            elif not _valid_time(found.group(3)):
                findings.append(Finding(number, "23d", "the marker's time %s is not a real date and time"
                                        % found.group(3)))
        if lines is not None:
            plain = len(_MARKER_ANY.findall(line)) - len(_MARKER_BOLD_START.findall(line))
            if plain > 0:
                findings.append(Finding(number, "23d", "a new marker that is not in bold"))
    return findings


# --------------------------------------------------------------------------
# Old against new
# --------------------------------------------------------------------------

def _is_subsequence(old, new):
    """True when every character of old is in new, in order: the new line
    only adds text (strikes, markers, new text)."""
    position = 0
    for char in old:
        position = new.find(char, position)
        if position < 0:
            return False
        position += 1
    return True


def _key_of(line):
    if line.startswith("|"):
        cells = _cells(line)
        if len(cells) >= 2 and cells[0] in KEYS:
            return cells[0]
    return None


def _same_but_git_sha(old, new):
    """A References row whose only change is its Git SHA (rule 23b)."""
    if not (old.startswith("|") and new.startswith("|")):
        return False
    if old.strip() == "| File | Size | SHA-256 | Why |" and new.strip() == REFERENCES_HEAD:
        return True                 # the Git SHA column added (AIUPR-1.69)
    if old.strip() == "|---|---|---|---|" and new.strip() == "|---|---|---|---|---|":
        return True
    old_cells, new_cells = _cells(old), _cells(new)
    if not _REF_FILE.match(new_cells[0]) or len(new_cells) != 5:
        return False
    if len(old_cells) == 4:         # a row from before the Git SHA column
        return old_cells[:3] == new_cells[:3] and old_cells[3] == new_cells[4]
    return len(old_cells) == 5 and old_cells[:3] == new_cells[:3] and old_cells[4] == new_cells[4]


def _strike_parity_ok(old, new):
    """Every struck passage of the old line is still struck once in the new
    line: never struck again."""
    marks = [found.start() for found in re.finditer(r"~~", new)]
    cursor = 0
    for found in re.finditer(r"~~(.+?)~~", old):
        at = new.find(found.group(0), cursor)
        if at < 0:
            return False
        if sum(1 for mark in marks if mark < at) % 2:
            return False
        cursor = at + len(found.group(0))
    return "~~~~" not in new or "~~~~" in old


def _new_strikes_marked(new, next_line):
    """Every passage newly struck in a line has a bold marker after it on
    the line, or on the line under it."""
    for found in re.finditer(r"~~(.+?)~~", new):
        rest = new[found.end():]
        if not (_MARKER_BOLD_ANY.search(rest) or (next_line is not None and _MARKER_BOLD_ANY.search(next_line))):
            return False
    return True


def _marker_core(line):
    """The line without its markers and bold, spaces collapsed."""
    text = _MARKER_BOLD_ANY.sub("", line)
    text = re.sub(r"\((?:Deleted|Edited) By:[^)]*\)", "", text).replace("**", "")
    return " ".join(text.split())


def compare(old_topic, new_topic, review=False, first_state="Proposed"):
    """Rule 23d (and 23n with review): what changed from old to new.
    Returns (findings, the new line numbers that are added or changed)."""
    findings = []
    old, new = old_topic.lines, new_topic.lines
    changed = set()
    matcher = difflib.SequenceMatcher(None, old, new, autojunk=False)
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "equal":
            continue
        changed.update(range(j1 + 1, j2 + 1))
        if tag == "insert":
            continue
        candidates = list(range(j1, j2))
        for index in range(i1, i2):
            line = old[index]
            if not line.strip():
                continue
            match, how = None, None
            for spot, candidate in enumerate(candidates):
                text = new[candidate]
                key = _key_of(line)
                if key is not None and key == _key_of(text) and key in REPLACED_KEYS:
                    match, how = spot, "key"
                elif line == "## " + OLD_REVIEWS and text == "## " + REVIEWS:
                    match, how = spot, "heading"
                elif _same_but_git_sha(line, text):
                    match, how = spot, "git"
                elif (not review and line.strip() == "None." and text.strip() == REFERENCES_HEAD
                      and old_topic.section_of(index + 1) == "References"):
                    match, how = spot, "references"     # the first reference file added (rule 23k)
                elif _is_subsequence(line, text):
                    match, how = spot, "edit"
                if match is not None:
                    break
            if match is None:
                findings.append(Finding(i1 + 1 if index == i1 else index + 1, "23d",
                                        "old line %d was deleted or changed, not struck through: %s"
                                        % (index + 1, line.strip()[:80])))
                continue
            target = candidates[match]
            text = new[target]
            del candidates[:match + 1]
            if how != "edit" or text == line:
                continue
            if review:
                findings.append(Finding(target + 1, "23n", "a review only adds; old line %d was changed"
                                        % (index + 1)))
                continue
            if not _strike_parity_ok(line, text):
                findings.append(Finding(target + 1, "23d", "struck text is struck again"))
                continue
            added = text
            for found in re.finditer(r"~~(.+?)~~", line):
                added = added.replace(found.group(0), "", 1)
            following = new[target + 1] if target + 1 < len(new) else None
            if not re.search(r"~~(.+?)~~", added) and _marker_core(line) == _marker_core(text):
                findings.append(Finding(target + 1, "23d", "only markers, or their bold, were added inside old line "
                                                           "%d; rule 23d keeps old text as written"
                                        % (index + 1)))
            elif not re.search(r"~~(.+?)~~", added):
                findings.append(Finding(target + 1, "23d", "text was added inside old line %d without striking "
                                                           "anything; a change strikes the old text" % (index + 1)))
            elif not _new_strikes_marked(added, following):
                findings.append(Finding(target + 1, "23d", "newly struck text has no bold Deleted By or Edited By "
                                                           "marker after it"))
    findings += _compare_history(old_topic, new_topic, review)
    if review:
        findings += _compare_review_keys(old_topic, new_topic)
        findings += _compare_ledgers(old_topic, new_topic, first_state)
    return findings, changed


def _compare_history(old_topic, new_topic, review):
    findings = []
    old_lines = [text for _number, text in old_topic.history()]
    new_lines = new_topic.history()
    texts = [text for _number, text in new_lines]
    where = new_topic.section("History")
    line = where[0] if where else 0
    if texts[:len(old_lines)] != old_lines:
        findings.append(Finding(line, "23d", "History doesn't start with the old History lines unchanged; it only "
                                             "grows at its end"))
        return findings
    added = new_lines[len(old_lines):]
    if len(added) != 1:
        findings.append(Finding(added[0][0] if added else line, "23d", "%d History lines added; each save adds one"
                                % len(added)))
    if review and len(added) == 1:
        found = _HISTORY.match(added[0][1])
        if not found or found.group(3).strip() != "Reviewed by %s" % found.group(2):
            findings.append(Finding(added[0][0], "23n", "a review's History line is '- YYYY-MM-DD HH:MM by <AI name> "
                                                        "(<model>): Reviewed by <AI name> (<model>)'"))
    return findings


def _compare_review_keys(old_topic, new_topic):
    findings = []
    old_values = dict((key, value) for key, value, _line in old_topic.keys)
    for key, value, line in new_topic.keys:
        if key in ("State", "Became") and key in old_values and old_values[key] != value:
            findings.append(Finding(line, "23n", "a review never changes %s (%s to %s)" % (key, old_values[key], value)))
    return findings


def _tables(topic):
    """Ledger tables: tables whose first column is ID. Returns a list of
    (head line text, section, [(line number, cells)])."""
    tables = []
    current = None
    for number, line in enumerate(topic.lines, 1):
        if number in topic.in_code or not line.startswith("|"):
            current = None
            continue
        cells = _cells(line)
        if current is None:
            if cells and cells[0] == "ID" and len(cells) > 1:
                current = (line.strip(), topic.section_of(number), [], cells)
                tables.append(current)
            else:
                current = False
            continue
        if current is False or set("".join(cells)) <= set("-: "):
            continue
        current[2].append((number, cells))
    return tables


def _compare_ledgers(old_topic, new_topic, first_state):
    """Rule 23n: a review adds ledger rows only at the end, in the table's
    first state, with the next number and every column filled."""
    findings = []
    old_tables = dict(((head, section), rows) for head, section, rows, _cells_ in _tables(old_topic))
    for head, section, rows, head_cells in _tables(new_topic):
        old_rows = old_tables.get((head, section))
        if old_rows is None:
            continue
        old_texts = [cells for _number, cells in old_rows]
        new_texts = [cells for _number, cells in rows]
        if new_texts[:len(old_texts)] != old_texts:
            findings.append(Finding(rows[0][0] if rows else 0, "23n", "the ledger table's old rows are changed or "
                                                                     "rows were added between them"))
            continue
        numbers = [re.match(r"^([A-Z]+-)([0-9]+)$", cells[0]) for cells in old_texts]
        numbers = [found for found in numbers if found]
        prefix = numbers[0].group(1) if numbers else None
        width = len(numbers[0].group(2)) if numbers else 3
        next_number = max(int(found.group(2)) for found in numbers) + 1 if numbers else 1
        for number, cells in rows[len(old_rows):]:
            problems = []
            found = re.match(r"^([A-Z]+-)([0-9]+)$", cells[0])
            if not found or (prefix and found.group(1) != prefix):
                problems.append("ID %s doesn't take the table's prefix %s" % (cells[0], prefix or "?"))
            elif int(found.group(2)) != next_number or len(found.group(2)) != width:
                problems.append("ID %s is not the next free number (%s%0*d)" % (cells[0], found.group(1), width,
                                                                                next_number))
            next_number += 1
            if len(cells) != len(head_cells):
                problems.append("%d cells, the head %d" % (len(cells), len(head_cells)))
            for name, value in zip(head_cells, cells):
                if not value:
                    problems.append("%s is empty" % name)
                elif name in ("State", "Status") and value != first_state:
                    problems.append("%s is %s, not the first state %s" % (name, value, first_state))
                elif name in ("Date", "Added") and not _valid_time(value):
                    problems.append("%s %s is not a YYYY-MM-DD HH:MM time" % (name, value))
                elif (name == "By" or name.endswith(" by")) and not _AI_FORM.match(value):
                    problems.append("%s %s is not '<AI name> (<model>)'" % (name, value))
            if problems:
                findings.append(Finding(number, "23n", "an added ledger row: %s" % "; ".join(problems)))
    return findings


# --------------------------------------------------------------------------
# Filter
# --------------------------------------------------------------------------

def filtered(topic):
    """The topic's lines without other AIs' parts (rule 23n Own review
    first): the AI Reviews section, every ### review block and every nested
    reply with everything under it. Returns (lines, removed count by kind)."""
    drop = set()
    counts = {"AI Reviews section": 0, "### review blocks": 0, "nested replies": 0}
    for title, first, last in topic.sections:
        if title in (REVIEWS, OLD_REVIEWS):
            drop.update(range(first, last + 1))
            counts["AI Reviews section"] += 1
    total = len(topic.lines)
    for number, line in enumerate(topic.lines, 1):
        if number in drop or number in topic.in_code:
            continue
        if _LOOSE_REVIEW_HEAD.match(line):
            end = number + 1
            while end <= total and not (end not in topic.in_code and topic.lines[end - 1].startswith(("## ", "### "))):
                end += 1
            drop.update(range(number, end))
            counts["### review blocks"] += 1
    for number, line in enumerate(topic.lines, 1):
        if number in drop or number in topic.in_code or not _REPLY.match(line):
            continue
        depth = _indent(line)
        end = number + 1
        last_kept = number
        while end <= total:
            text = topic.lines[end - 1]
            if text.strip():
                if _indent(text) <= depth or text.startswith("#"):
                    break
                last_kept = end
            end += 1
        drop.update(range(number, last_kept + 1))
        counts["nested replies"] += 1
    return [line for number, line in enumerate(topic.lines, 1) if number not in drop], counts


# --------------------------------------------------------------------------
# Running
# --------------------------------------------------------------------------

def read_text(path):
    with open(path, "rb") as handle:
        data = handle.read()
    return data, data.decode("utf-8")


def run_filter(path, out):
    data, text = read_text(path)
    if os.path.exists(out):
        raise ValueError("the output file %s exists already" % out)
    topic = Topic(text.replace("\r\n", "\n"))
    lines, counts = filtered(topic)
    result_text = "\n".join(lines) + ("\n" if text.endswith("\n") else "")
    output = result_text.encode("utf-8")
    with open(out, "xb") as handle:
        handle.write(output)
    result = {"script": "topic_check.py", "version": __version__, "path": path, "bytes": len(data),
              "sha256": hashlib.sha256(data).hexdigest(), "out": out, "out_bytes": len(output),
              "out_sha256": hashlib.sha256(output).hexdigest(), "removed": counts, "findings": [], "exit_code": 0}
    report = ["topic_check.py %s" % __version__,
              "%s: %d bytes, SHA-256 %s" % (path, len(data), result["sha256"]),
              "filter (rule 23n Own review first): removed %s" % ", ".join("%d %s" % (count, kind)
                                                                           for kind, count in counts.items()),
              "%s: %d bytes, SHA-256 %s" % (out, len(output), result["out_sha256"])]
    return result, "\n".join(report) + "\n"


def run(path, old_path=None, review=False, first_state="Proposed"):
    data, text = read_text(path)
    topic = Topic(text.replace("\r\n", "\n"))
    old_topic = Topic(read_text(old_path)[1].replace("\r\n", "\n")) if old_path else None
    result = {"script": "topic_check.py", "version": __version__, "path": path, "bytes": len(data),
              "sha256": hashlib.sha256(data).hexdigest(), "old": old_path, "review": review}
    compared, changed = ([], None)
    if old_topic is not None:
        compared, changed = compare(old_topic, topic, review, first_state)
    form = check_layout(topic) + check_history(topic) + check_references(topic) + check_reviews(topic)
    form += check_markers(topic, changed)
    if changed is not None:
        form = [finding for finding in form if finding.line == 0 or finding.line in changed]
    every = form + compared
    checks = []
    for rule, name in (("23b", "topic file form"), ("23d", "no deletion, strikes and markers, History"),
                       ("23e", "Rules at last save, Last saved"), ("23n", "reviews")):
        found = sorted((finding for finding in every if finding.rule == rule), key=lambda finding: finding.line)
        checks.append((rule, name, found))
    note = ("form checked only on the %d lines this save added or changed (--old)" % len(changed)
            if changed is not None else "whole file checked; text written before the current rules may stay as "
                                        "written (rule 23d); give --old to check only what a save adds")
    result["checks"] = [{"id": rule, "name": name, "findings": [finding.as_json() for finding in found]}
                        for rule, name, found in checks]
    result["findings"] = [finding.as_json() for _rule, _name, found in checks for finding in found]
    result["note"] = note
    result["exit_code"] = 1 if result["findings"] else 0
    report = ["topic_check.py %s" % __version__,
              "%s: %d bytes, SHA-256 %s" % (path, len(data), result["sha256"])]
    if old_path:
        report.append("old: %s%s" % (old_path, ", a review (--review)" if review else ""))
    report.append(note)
    report.append("")
    for rule, name, found in checks:
        report.append("rule %s %s: %s" % (rule, name, "%d finding%s" % (len(found), "" if len(found) == 1 else "s")
                                          if found else "no findings"))
        for finding in found:
            report.append("  line %d: %s" % (finding.line, finding.text))
        report.append("")
    report.append("%s: %s" % (path, "%d findings" % len(result["findings"]) if result["findings"] else "no findings"))
    return result, "\n".join(report) + "\n"


def main(argv):
    args = argv[1:]
    if "--help" in args or "-h" in args:
        sys.stdout.write(USAGE + "\n")
        return 0
    as_json = review = do_filter = False
    old = out = None
    first_state = "Proposed"
    paths = []
    index = 0
    try:
        while index < len(args):
            arg = args[index]
            if arg == "--json":
                as_json = True
            elif arg == "--review":
                review = True
            elif arg == "--filter":
                do_filter = True
            elif arg in ("--old", "--out", "--first-state"):
                index += 1
                if index >= len(args):
                    raise ValueError("%s needs a value" % arg)
                if arg == "--old":
                    old = args[index]
                elif arg == "--out":
                    out = args[index]
                else:
                    first_state = args[index]
            elif arg.startswith("--"):
                raise ValueError("unknown option %s" % arg)
            else:
                paths.append(arg)
            index += 1
        if len(paths) != 1:
            raise ValueError("give exactly one topic file")
        if do_filter:
            if not out:
                raise ValueError("--filter needs --out")
            if old or review:
                raise ValueError("--filter takes no --old or --review")
            result, text = run_filter(paths[0], out)
        else:
            if out:
                raise ValueError("--out is only for --filter")
            if review and not old:
                raise ValueError("--review needs --old")
            result, text = run(paths[0], old, review, first_state)
    except (OSError, ValueError, UnicodeDecodeError) as error:
        message = str(error)
        if as_json:
            sys.stdout.write(json.dumps({"script": "topic_check.py", "version": __version__, "error": message,
                                         "exit_code": 2, "findings": []}, sort_keys=True) + "\n")
        sys.stdout.write("topic_check.py %s: %s\n%s\n" % (__version__, message, USAGE))
        return 2
    if as_json:
        sys.stdout.write(json.dumps(result, sort_keys=True, ensure_ascii=False) + "\n")
    sys.stdout.write(text)
    return result["exit_code"]


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    sys.exit(main(sys.argv))
