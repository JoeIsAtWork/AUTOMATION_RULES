# Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
# Anything an AI wrote without [M] or [A] is a verified fact.
#
# Name:    record_core.py
# Version: 2.6.0
# Date:    2026-12-19
# Usage:   import record_core as core   (record_check.py does this)
#          record = core.read_record(r"C:\path\PROJECT_My_Project.md")
#          Not run on its own (2.0.0 has no command line).
# Origin:  ported from md_project_reader_core.py 0.14.0 (141505 bytes,
#          SHA-256 19e9e74a0e6ead44d7ea32d0167d36faad5cf0c309ada99d7aabd5733882a5bf)
#          [V] GitHub JoeIsAtWork/AUTOMATION_RULES commit 38f4ed2.
#          The History lines 0.1.0 to 0.14.0 are that file's, kept as
#          written; the IDs in them belong to the md-Project_Reader record.
# History: 0.1.0  2026-11-28  First version: reads a project record into sections
#                             and blocks, each with its line numbers.
#                             Claude (Fable 5.2)
#          0.2.0  2026-11-28  Added for the window: the record as HTML
#                             (to_html), search (search), the text a reader
#                             sees (visible_text) and a check that a file
#                             looks like a record (why_not_a_record).
#                             The parser itself is unchanged.
#                             Claude (Fable 5.2)
#          0.3.0  2026-11-28  Added for the table grids: the list of a
#                             record's tables (list_tables), a table as
#                             plain rows (table_grid), one row in full as
#                             HTML (row_to_html), a sort order that reads
#                             numbers as numbers (natural_key) and the row
#                             filter (row_matches). The parser itself is
#                             unchanged. Claude (Fable 5.2)
#          0.4.0  2026-11-28  Tables can be shown sorted: to_html takes the
#                             sort chosen for each table, and each column
#                             heading is a link that asks for a sort
#                             (sort_link, parse_sort_link, next_sort,
#                             sorted_rows). Removed, with the Tables view
#                             they served: list_tables, table_grid,
#                             row_matches, row_to_html. natural_key stays.
#                             The parser itself is unchanged.
#                             Claude (Fable 5.2)
#          0.5.0  2026-11-28  Every table is shown with a first column "#"
#                             that numbers its rows in file order; a sort by
#                             it (ORDER_COLUMN) gives file order or its
#                             reverse. The numbers are marked so a viewer can
#                             leave them out of a search (order_anchor_name).
#                             Search now also finds the number of a numbered
#                             list item ("10."), which the view shows.
#                             Claude (Fable 5.2)
#          0.5.1  2026-11-28  The "#" column is drawn only as wide as its
#                             numbers (ORDER_CELL_ATTRIBUTES).
#                             Claude (Opus 5.5)
#          0.6.0  2026-11-28  Record IDs become links to the row that
#                             defines them (id_index, id_link,
#                             parse_id_link). Pipe rows with no header row
#                             above them are a block of their own
#                             (KIND_LOOSE), shown as rows with a note, no
#                             longer as plain text. Claude (Opus 5.5)
#          0.7.0  2026-11-28  Format check (check_format): IDs defined twice,
#                             references to IDs the record doesn't define,
#                             and dates or times that are not real or not in
#                             YYYY-MM-DD HH:MM form. Claude (Opus 5.5)
#          0.8.0  2026-11-28  Amendments: split_amendments, and to_html can
#                             show each amendment on its own line ("What is
#                             current"). Open items (open_items): update
#                             items, requests and problems by their current
#                             state (row_state), and [M] and [A] claims.
#                             Claude (Opus 5.5)
#          0.9.0  2026-11-28  Checkpoint .zip check (check_checkpoint,
#                             checkpoint_report): every file the handoff lists
#                             is hashed inside the .zip, which is read in
#                             memory and never unpacked. Side files: the
#                             handoff and review files that go with a record
#                             (side_files, why_not_markdown). Claude (Opus 5.5)
#          0.9.1  2026-11-28  side_files takes only the record's own project:
#                             Handoff_<Name>.md and <AI>_<Name>_Review_For_...;
#                             files with no project name only when the record
#                             is alone in its folder (UPD-027, E-008).
#                             Claude (Opus 5.5)
#          0.9.2  2026-11-28  Checkpoint check: a note written after the file
#                             name in a handoff's File cell is no longer taken
#                             as part of the name (UPD-028).
#                             Claude (Fable 5.2)
#          0.9.3  2026-11-29  Checkpoint check: a file the handoff lists with
#                             a folder is matched by that folder and name
#                             (inner_path, UPD-029). An amendment counts only
#                             when a YYYY-MM-DD date follows "Amended"
#                             (UPD-030). Claude (Opus 5.5)
#          0.10.0 2026-11-29  Records in the AIUPR-1.33 form and older ones
#                             read alike (UPD-034): "Superseded" is a closed
#                             update state; a time written without a date
#                             takes the newest date written outside
#                             amendments in its row (P-013); the checkpoint
#                             check reads "Made" from a handoff's header
#                             table as well as from a "Made:" line (P-014).
#                             Claude (Opus 5.5)
#          0.11.0 2026-11-29  The format check checks a record in the
#                             AIUPR-1.33 form against Record format rules 1
#                             to 14 (UPD-031): header, section names and
#                             order, ledger columns, ID form, date form,
#                             state words, amendments, tables, values,
#                             Current versions against the files, encoding.
#                             Section names, columns, state words and AI
#                             names come from one settings table
#                             (RECORD_FORMAT), copied from the rules; the
#                             open-item words and columns are built from it.
#                             The record knows whether its file starts with
#                             a byte-order mark. The Version line above now
#                             matches __version__ (it said 0.9.3 in 0.10.0,
#                             E-010). Claude (Opus 5.5)
#          0.12.0 2026-11-29  findings_summary and test_record_row: the
#                             format check's summary, and a Test record row
#                             ready to paste (UPD-032). Claude (Opus 5.5)
#          0.13.0 2026-12-01  Format check: a record under AIUPR-1.34 or
#                             later is checked for the Folders "For" column.
#                             A record whose Record header has a "Template"
#                             key is checked against the record template
#                             (TPL-1.0): header keys, the three Rules source
#                             forms, the template's sections and order, the
#                             new ledgers, one table per ledger, rows in ID
#                             order, notes blocks, PCB blocks, the Brief and
#                             Sources tables, long cells, round closing and
#                             the size triggers. Records with no "Template"
#                             key are checked as before. Claude (Fable 5.2)
#          0.13.1 2026-12-01  Record template: the commit ID in a Rules
#                             source value is written in full, 40 characters
#                             (it was 7 or more), by the owner's answer of
#                             2026-12-01. The comment on round closing names
#                             the owner's answer too. Claude (Fable 5.2)
#          0.14.0 2026-12-01  The "Tests to do" section of AIUPR-1.37 is a
#                             known section, under Current state. In a
#                             record built from the template (TPL-1.1) it
#                             must be there, be one table with its five
#                             columns or the line "None.", and name every
#                             update item that is Applied and not yet
#                             Verified. Claude (Fable 5.2)
#          1.0.0  2026-12-03  AIUPR_Scripts SCR-1.0 (UPD-002): renamed
#                             record_core.py. Rules AIUPR-1.39: the Record
#                             header key "Scripts" after "Rules source" and
#                             its two value forms (Record format rule 1c)
#                             from AIUPR-1.39 on; the three Rules source
#                             forms (rule 1b) and the Tests to do section for
#                             every record from AIUPR-1.36 and 1.37 on (rule
#                             15a); IDs in the record's archive count as
#                             defined, and an ID defined in both is a
#                             duplicate (rule 17c). Claude (Opus 5.5)
#          1.1.0  2026-12-03  Rule 15b, the Converted line (AIUPR_Scripts
#                             UPD-010 to UPD-012): a named ID not used yet
#                             exempts every row, one in the archive the rows
#                             with a lower number; exempt rows lose every
#                             state-word and date finding, not only Date
#                             "unknown"; Hardware's group tables count; a
#                             "Converted" comment outside a ledger is not
#                             checked as this line. Claude (Opus 5.5)
#          2.0.0  2026-12-03  Parsing and the format checks only (AIUPR_Scripts
#                             UPD-023, md-Project_Reader REQ-001): the display
#                             code moved to md-Project Reader's own module.
#                             Removed: to_html and its helpers (inline_to_html,
#                             block_to_html, the table, list, loose-row and
#                             plain-text parts, anchor_name, order_anchor_name,
#                             note_anchor_name), search and Hit, visible_lines,
#                             the table sorting (natural_key, sort_link,
#                             parse_sort_link, next_sort, sorted_rows and their
#                             constants), id_link, parse_id_link, side_files,
#                             outline and the command line (main). The checks'
#                             results are unchanged. Claude (Opus 5.5)
#          2.0.1  2026-12-03  md-Project_Reader REQ-002 (AIUPR_Scripts UPD-029,
#                             D-021): the six private names md-Project Reader
#                             uses stay, with a comment and a test that they
#                             exist; checkpoint_report writes "Made by
#                             record_core.py <version>". The three scripts'
#                             results are unchanged. Claude (Opus 5.5)
#          2.1.0  2026-12-04  Rotary_Table REQ-001 (AIUPR_Scripts UPD-034), rules
#                             AIUPR-1.41 Record format rule 8: amendment_rules_from
#                             (the switch time, rule 8d), partial_amendments (a
#                             warning for an amendment that may not hold its
#                             cell's complete value, rule 8a) and a finding for
#                             an amendment that points to a notes block wrongly
#                             (rule 8c). Records before AIUPR-1.41 are checked
#                             as before. Claude (Opus 5.5)
#          2.1.1  2026-12-04  _cell_amendments keeps code spans: an amendment
#                             text that starts with a code span lost it, so
#                             rule 8a warned wrongly (U-005's Where cell).
#                             The texts now come from the cell as written;
#                             code spans are still blanked to find amendments
#                             (AIUPR_Scripts UPD-047). Claude (Opus 5.5)
#          2.1.2  2026-12-05  AIUPR_Rules REQ-001 (AIUPR_Scripts UPD-062,
#                             UPD-063), rules AIUPR-1.45 Record format rule 9:
#                             in row_state, a time written without a date takes
#                             the date written before it in the same text, and
#                             the row's date only when no date comes before it.
#                             The scripts' results are unchanged apart from the
#                             record_core version they name. Claude (Opus 5.5)
#          2.2.0  2026-12-07  AIUPR-1.50 Record format rules 4b, 4c and 14j
#                             (MediaWiki_Hardware_Page_Creator REQ-004 and
#                             REQ-005, AIUPR_Scripts UPD-073), from a record
#                             naming AIUPR-1.50 or later that was built from
#                             the template: "Have but Waiting" is a Hardware
#                             state word (template_ledgers_for); check item j,
#                             "hardware form", a finding that stops the save
#                             (STOP_KINDS); "board match" between a board and
#                             its own Hardware row. Shared readers for the
#                             Hardware cells: split_maker_part (the part number
#                             in a code span, or plain in a 1.48 or 1.49 row),
#                             split_shop, current_cell_value,
#                             current_cell_state, notes_blocks, notes_value,
#                             hardware_cell_value, previous_save_time and
#                             changelog_times. Claude (Opus 5.5)
#          2.3.0  2026-12-07  MediaWiki_Hardware_Page_Creator REQ-006
#                             (AIUPR_Scripts UPD-074), read within rule 14j:
#                             item j also checks a row whose Date can't be
#                             read, and, given the record as it was at the
#                             previous save, a row whose ID that record
#                             doesn't define, whatever its Date; ten more
#                             words for "not known"; hardware_form_findings
#                             and hardware_standing_problems for
#                             hardware_build.py. Claude (Opus 5.5)
#          2.4.0  2026-12-08  AIUPR_Rules REQ-002 (AIUPR_Scripts UPD-075):
#                             AIUPR-1.60 Record format rule 8c in a State
#                             cell: "<state word>; See ### <ID> notes,
#                             amendment of YYYY-MM-DD HH:MM" is the pointer;
#                             the word must be one of the ledger's state
#                             words, the block and its amendment must exist,
#                             and the value there must start with the same
#                             word; any other State text holding "See ###"
#                             is a finding (_see_notes_findings); only
#                             amendments from the record's switch to
#                             AIUPR-1.60 on (amendment_rules_from with since).
#                             hardware_cell_value follows the State form.
#                             Claude (Opus 5.5)
#          2.5.0  2026-12-12  Owner REQ-003 (AIUPR_Scripts UPD-080): an
#                             amendment whose whole text is a line pointer
#                             ("See line 120", "See lines 120-125", "See
#                             line 120 of PROJECT_X.md") gets its own rule 8a
#                             warning, that it is a pointer and not the
#                             complete value, in place of the shorter or
#                             words-kept warning (_LINE_POINTER). "See ###"
#                             amendments stay skipped. Claude (Opus 5.5)
#          2.6.0  2026-12-19  Owner REQ-005 part 2 (AIUPR_Scripts UPD-087,
#                             SCR-1.28): the Hardware items (HI-) and PCB
#                             board parts (BI-) ledgers and sections of
#                             AIUPR-1.88; the Record format rule 14k checks
#                             ("hardware items"); a Hardware or PCB boards
#                             section frozen at conversion (rule 15c) is
#                             skipped; a deleted HI-/BI- ID named in the
#                             Changelog is not a missing ID; with this_save
#                             and previous, an HI-/BI- row new, changed or
#                             gone since the previous record that this
#                             save's Changelog row doesn't name is a "hand
#                             edit" (rule 4i). Claude (Opus 5.5)
"""Parser and format check shared by the AIUPR scripts.

Reads one project record (a Markdown file) and returns its sections and the
blocks inside them, and checks its format. It holds no display code and uses
only the Python standard library, so every script and md-Project Reader can
share it.

The file is opened for reading only. Nothing in this module writes, renames or
deletes a file.
"""

import datetime
import hashlib
import re
import io
import os
import zipfile
from bisect import bisect_right
from dataclasses import dataclass, field

__version__ = "2.6.0"

# ---------------------------------------------------------------------------
# Settings
# ---------------------------------------------------------------------------

# The kinds of block a record is cut into. Every line of the file that is not
# a heading belongs to exactly one block of one of these kinds.
KIND_BLANK = "blank"          # one or more empty lines
KIND_PARAGRAPH = "paragraph"  # plain text; also any line no other kind claims
KIND_BULLETS = "bullets"      # a list whose first item starts with -, * or +
KIND_NUMBERED = "numbered"    # a list whose first item starts with a number
KIND_TABLE = "table"          # a pipe table: header row, divider row, data rows
KIND_RULE = "rule"            # a divider line such as ---
KIND_COMMENT = "comment"      # an HTML comment, <!-- ... -->
KIND_CODE = "code"            # a fenced code block, ``` ... ```
KIND_LOOSE = "loose rows"     # pipe rows with no header and divider row above them

# A file larger than this is refused by why_not_a_record, so a wrong drop
# (a video, a .zip) can't freeze the window. The largest sample record is
# about a quarter of a megabyte.
MAX_RECORD_BYTES = 20 * 1024 * 1024

# ---------------------------------------------------------------------------
# Line patterns
# ---------------------------------------------------------------------------

# md-Project Reader also uses six private names of this module: _BACKSLASH,
# _FENCE, _ID_FULL, _LINK, _segments and _PCB_BLOCK_HEADING [V]
# md-Project_Reader REQ-002. Keep them under these names; tests/run_tests.py
# fails if one is missing.

_HEADING = re.compile(r"^(#{1,6})[ \t]+(.*?)(?:[ \t]+#+)?[ \t]*$")
# A heading number is taken off only when a dot follows it ("6. Update list"),
# so a title that merely starts with a number ("2026 plan") is left whole.
_HEADING_NUMBER = re.compile(r"^(\d+(?:\.\d+)*)\.[ \t]+(.+)$")
_RULE = re.compile(r"^[ \t]{0,3}([-*_])(?:[ \t]*\1){2,}[ \t]*$")
_DIVIDER = re.compile(r"^[ \t]*\|?[ \t]*:?-+:?[ \t]*(?:\|[ \t]*:?-+:?[ \t]*)*\|?[ \t]*$")
_LIST_ITEM = re.compile(r"^([ \t]*)([-*+]|\d+[.)])[ \t]+(.*)$")
_FENCE = re.compile(r"^[ \t]{0,3}(`{3,}|~{3,})")
_UNESCAPED_PIPE = re.compile(r"(?<!\\)\|")

# A record ID: capital letters, an optional dash, digits and an optional
# letter, for example "UPD-009", "R164", "FL-K01" or "D-051a". Only an ID that
# a table defines (see id_index) is turned into a link.
ID_PATTERN = r"[A-Z][A-Za-z]{0,7}(?:-[A-Z]{1,3})?-?[0-9]+[A-Za-z]?"
_ID_FULL = re.compile(ID_PATTERN)
# The first-column headings of tables that define IDs.
ID_COLUMN_HEADINGS = ("id", "#")

# Patterns for the text inside a line.
_CODE_SPAN = re.compile(r"(`+)(.+?)\1")
_LINK = re.compile(r"\[([^\]\n]+)\]\(([^)\s]+)\)")
_BACKSLASH = re.compile(r"\\([^\w\s])")

# ---------------------------------------------------------------------------
# Data
# ---------------------------------------------------------------------------


@dataclass
class Block:
    """A run of lines of one kind.

    Attributes:
        kind: One of the KIND_ names above.
        first_line: Line number of the block's first line (the file's first
            line is 1).
        last_line: Line number of the block's last line.
        lines: The block's lines exactly as in the file, without line ends.
    """

    kind: str
    first_line: int
    last_line: int
    lines: list


@dataclass
class TableRow:
    """One data row of a table.

    Attributes:
        line: Line number of the row in the file.
        cells: The row's cells, with the spaces around each one removed.
        fits: True when the row has as many cells as the table's header.
    """

    line: int
    cells: list
    fits: bool


@dataclass
class Table(Block):
    """A pipe table.

    Attributes:
        header: The header row's cells.
        align: One entry per divider cell: "left", "right", "center" or "".
        rows: The data rows, in file order.
    """

    header: list = field(default_factory=list)
    align: list = field(default_factory=list)
    rows: list = field(default_factory=list)


@dataclass
class ListItem:
    """One item of a list.

    Attributes:
        line: Line number of the item's first line.
        last_line: Line number of the item's last line.
        indent: Count of spaces and tabs before the marker.
        marker: The marker as written, for example "-" or "3.".
        text: The item's text. Continuation lines are joined with "\\n".
    """

    line: int
    last_line: int
    indent: int
    marker: str
    text: str


@dataclass
class ListBlock(Block):
    """A bullet or numbered list.

    Attributes:
        items: The list's items, in file order.
    """

    items: list = field(default_factory=list)


@dataclass
class Section:
    """A heading and everything under it up to the next heading of the same
    or a higher level.

    Attributes:
        level: 1 for "#", 2 for "##" and so on. The top section, which holds
            whatever comes before the first heading, has level 0.
        title: The heading text as written, without the # marks.
        number: The number in front of the title ("6" in "6. Update list"),
            or "" when there is none.
        name: The title without that number.
        line: Line number of the heading (0 for the top section).
        last_line: Line number of the last line that belongs to the section,
            sub-sections included.
        blocks: The blocks directly under this heading, before any
            sub-section.
        children: The sub-sections, in file order.
    """

    level: int
    title: str
    number: str
    name: str
    line: int
    last_line: int
    blocks: list = field(default_factory=list)
    children: list = field(default_factory=list)

    def walk(self):
        """Yield this section and every section under it, in file order.

        Returns:
            An iterator of Section.
        """
        yield self
        for child in self.children:
            yield from child.walk()

    def tables(self):
        """Return the tables directly under this heading.

        Returns:
            A list of Table, in file order.
        """
        return [block for block in self.blocks if block.kind == KIND_TABLE]


@dataclass
class Record:
    """A project record that has been read.

    Attributes:
        path: The path the record was read from ("" when parsed from text).
        size: Size of the file in bytes.
        sha256: SHA-256 of the file's bytes, as 64 hex characters.
        line_ending: "LF", "CRLF", "CR", "mixed" or "none".
        decode_errors: Count of bytes that were not valid UTF-8. Each one is
            shown as the replacement character.
        lines: Every line of the file, without line ends. lines[0] is line 1.
        top: The level-0 section that holds the whole record.
        bom: True when the file starts with a UTF-8 byte-order mark.
    """

    path: str
    size: int
    sha256: str
    line_ending: str
    decode_errors: int
    lines: list
    top: Section
    bom: bool = False

    @property
    def line_count(self):
        """Number of lines in the file."""
        return len(self.lines)

    @property
    def title(self):
        """Text of the first level-1 heading, or "" when there is none."""
        for section in self.top.walk():
            if section.level == 1:
                return section.title
        return ""

    def sections(self, level=None):
        """List the record's headings in file order.

        Args:
            level: When given, only headings of this level are returned.

        Returns:
            A list of Section. The level-0 top section is never included.
        """
        found = [section for section in self.top.walk() if section.level > 0]
        if level is not None:
            found = [section for section in found if section.level == level]
        return found

    def blocks(self):
        """List every block of the record in file order.

        Returns:
            A list of (Section, Block) pairs.
        """
        pairs = []
        for section in self.top.walk():
            for block in section.blocks:
                pairs.append((section, block))
        pairs.sort(key=lambda pair: pair[1].first_line)
        return pairs

    def tables(self):
        """List every table of the record in file order.

        Returns:
            A list of (Section, Table) pairs.
        """
        return [pair for pair in self.blocks() if pair[1].kind == KIND_TABLE]


# ---------------------------------------------------------------------------
# Small helpers
# ---------------------------------------------------------------------------


def split_table_row(line):
    """Cut one table line into its cells.

    A pipe separates cells unless a backslash comes right before it. The pipe
    at the start of the line and the one at the end are not cells.

    Args:
        line: The table line as written in the file.

    Returns:
        A list of cell texts with the spaces around each one removed.
    """
    text = line.strip()
    if text.startswith("|"):
        text = text[1:]
    if text.endswith("|") and not text.endswith("\\|"):
        text = text[:-1]
    return [cell.strip().replace("\\|", "|") for cell in _UNESCAPED_PIPE.split(text)]


def _alignment(divider_cell):
    """Return the alignment a divider cell such as ":---:" asks for."""
    cell = divider_cell.strip()
    left, right = cell.startswith(":"), cell.endswith(":")
    if left and right:
        return "center"
    if right:
        return "right"
    if left:
        return "left"
    return ""


def _line_ending(text):
    """Name the line ending used in the raw text."""
    crlf = text.count("\r\n")
    lone_cr = text.count("\r") - crlf
    lone_lf = text.count("\n") - crlf
    kinds = [name for name, count in (("CRLF", crlf), ("LF", lone_lf), ("CR", lone_cr)) if count]
    if not kinds:
        return "none"
    return kinds[0] if len(kinds) == 1 else "mixed"


def _is_table_start(lines, index):
    """True when lines[index] is a table header with a divider row under it."""
    if not lines[index].lstrip().startswith("|") or index + 1 >= len(lines):
        return False
    below = lines[index + 1]
    return "-" in below and "|" in below and _DIVIDER.match(below) is not None


def _starts_other_block(lines, index):
    """True when lines[index] ends a paragraph: it is blank or starts a
    heading, rule, table, list, comment or code block."""
    line = lines[index]
    stripped = line.strip()
    return (
        not stripped
        or _HEADING.match(line) is not None
        or _RULE.match(line) is not None
        or _LIST_ITEM.match(line) is not None
        or _FENCE.match(line) is not None
        or stripped.startswith("<!--")
        or _is_table_start(lines, index)
        or _is_loose_row(lines, index)
    )


def _is_loose_row(lines, index):
    """True when lines[index] looks like a table row (it starts with a pipe
    and holds at least one more) but no header and divider row are above it.
    A table's own rows never get here: _read_table takes them first."""
    stripped = lines[index].strip()
    return (stripped.startswith("|") and len(_UNESCAPED_PIPE.findall(stripped)) >= 2
            and not _is_table_start(lines, index))


# ---------------------------------------------------------------------------
# Block readers. Each takes the line list and a start index (0-based) and
# returns the block and the index of the first line after it.
# ---------------------------------------------------------------------------


def _read_table(lines, start):
    """Read the table whose header is lines[start]."""
    header = split_table_row(lines[start])
    align = [_alignment(cell) for cell in split_table_row(lines[start + 1])]
    end = start + 2
    rows = []
    while end < len(lines) and lines[end].lstrip().startswith("|"):
        cells = split_table_row(lines[end])
        rows.append(TableRow(line=end + 1, cells=cells, fits=len(cells) == len(header)))
        end += 1
    table = Table(KIND_TABLE, start + 1, end, lines[start:end], header, align, rows)
    return table, end


def _read_loose(lines, start):
    """Read the run of cut-off table rows that starts at lines[start].

    The result is a Table of kind KIND_LOOSE with no header; each row's
    "fits" is False, because there is no header to fit.
    """
    end = start
    rows = []
    while end < len(lines) and _is_loose_row(lines, end):
        rows.append(TableRow(line=end + 1, cells=split_table_row(lines[end]), fits=False))
        end += 1
    return Table(KIND_LOOSE, start + 1, end, lines[start:end], [], [], rows), end


def _read_list(lines, start):
    """Read the list whose first item is lines[start].

    An indented line that is not itself an item continues the item above it.
    A blank line, or a line that starts at the left edge and is not an item,
    ends the list.
    """
    items = []
    end = start
    while end < len(lines):
        line = lines[end]
        match = _LIST_ITEM.match(line)
        if match and not _RULE.match(line):
            items.append(ListItem(end + 1, end + 1, len(match.group(1)), match.group(2), match.group(3)))
        elif items and line.strip() and line[:1] in (" ", "\t") and not _is_table_start(lines, end):
            items[-1].text += "\n" + line.strip()
            items[-1].last_line = end + 1
        else:
            break
        end += 1
    kind = KIND_NUMBERED if items[0].marker[0].isdigit() else KIND_BULLETS
    return ListBlock(kind, start + 1, end, lines[start:end], items), end


def _read_comment(lines, start):
    """Read an HTML comment that opens on lines[start].

    Returns None when the comment is never closed, so the caller can keep the
    line as plain text and not hide the rest of the file inside a comment.
    """
    opening = lines[start]
    if "-->" in opening[opening.index("<!--") + 4:]:
        return Block(KIND_COMMENT, start + 1, start + 1, lines[start:start + 1]), start + 1
    for end in range(start + 1, len(lines)):
        if "-->" in lines[end]:
            return Block(KIND_COMMENT, start + 1, end + 1, lines[start:end + 1]), end + 1
    return None


def _read_code(lines, start, fence):
    """Read a fenced code block that opens on lines[start].

    The block ends at the next line that starts with the same fence. With no
    such line it runs to the end of the file.
    """
    end = start + 1
    while end < len(lines):
        closing = _FENCE.match(lines[end])
        if closing and closing.group(1)[0] == fence[0] and len(closing.group(1)) >= len(fence):
            end += 1
            break
        end += 1
    return Block(KIND_CODE, start + 1, end, lines[start:end]), end


# ---------------------------------------------------------------------------
# Public functions
# ---------------------------------------------------------------------------


def parse_text(text, path="", size=0, sha256=""):
    """Cut a record's text into sections and blocks.

    Every line ends up either as a heading or inside exactly one block. A line
    that fits no other kind is kept as plain text; nothing is dropped.

    Args:
        text: The whole record as one string, with its original line ends.
        path: Stored on the result; not used for reading.
        size: Stored on the result.
        sha256: Stored on the result.

    Returns:
        A Record.
    """
    ending = _line_ending(text)
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    # A file that ends with a line end has no extra empty line after it.
    if lines and lines[-1] == "" and text:
        lines.pop()
    if not text:
        lines = []

    top = Section(0, "", "", "", 0, len(lines))
    open_sections = [top]
    index = 0
    while index < len(lines):
        line = lines[index]
        stripped = line.strip()
        block = None

        if not stripped:
            end = index + 1
            while end < len(lines) and not lines[end].strip():
                end += 1
            block = Block(KIND_BLANK, index + 1, end, lines[index:end])
        elif stripped.startswith("<!--"):
            found = _read_comment(lines, index)
            if found:
                block, end = found
        elif _FENCE.match(line):
            block, end = _read_code(lines, index, _FENCE.match(line).group(1))
        elif _HEADING.match(line):
            match = _HEADING.match(line)
            level = len(match.group(1))
            title = match.group(2).strip()
            numbered = _HEADING_NUMBER.match(title)
            number, name = (numbered.group(1), numbered.group(2)) if numbered else ("", title)
            # A new heading closes every open section of the same or a deeper level.
            while open_sections[-1].level >= level:
                open_sections.pop().last_line = index
            section = Section(level, title, number, name, index + 1, len(lines))
            open_sections[-1].children.append(section)
            open_sections.append(section)
            index += 1
            continue
        elif _RULE.match(line):
            block, end = Block(KIND_RULE, index + 1, index + 1, [line]), index + 1
        elif _is_table_start(lines, index):
            block, end = _read_table(lines, index)
        elif _is_loose_row(lines, index):
            block, end = _read_loose(lines, index)
        elif _LIST_ITEM.match(line):
            block, end = _read_list(lines, index)

        if block is None:
            # Plain text, and the safe home for any line nothing else claimed.
            end = index + 1
            while end < len(lines) and not _starts_other_block(lines, end):
                end += 1
            block = Block(KIND_PARAGRAPH, index + 1, end, lines[index:end])

        open_sections[-1].blocks.append(block)
        index = end

    return Record(path, size, sha256, ending, text.count("\ufffd"), lines, top)


def read_record(path):
    """Read a project record from disk.

    The file is opened for reading only and is closed before this returns.

    Args:
        path: Path of the Markdown file.

    Returns:
        A Record.

    Raises:
        OSError: The file is missing or can't be read.
    """
    with open(path, "rb") as handle:
        data = handle.read()
    try:
        text = data.decode("utf-8-sig")
        bad_bytes = 0
    except UnicodeDecodeError:
        text = data.decode("utf-8-sig", errors="replace")
        bad_bytes = text.count("\ufffd")
    # newline handling is done in parse_text, so the raw line ends are kept
    # long enough to be named.
    record = parse_text(text, str(path), len(data), hashlib.sha256(data).hexdigest())
    record.decode_errors = bad_bytes
    record.bom = data.startswith(b"\xef\xbb\xbf")
    return record


# ---------------------------------------------------------------------------
# What a reader sees
# ---------------------------------------------------------------------------


def _segments(text):
    """Cut a line into code spans and the text between them.

    Returns:
        A list of (is_code, text) pairs. Code text is without its backticks.
    """
    parts = []
    position = 0
    for match in _CODE_SPAN.finditer(text):
        if match.start() > position:
            parts.append((False, text[position:match.start()]))
        parts.append((True, match.group(2)))
        position = match.end()
    if position < len(text):
        parts.append((False, text[position:]))
    return parts


def visible_text(text):
    """Return a piece of Markdown as a reader sees it once it is displayed.

    Backticks and bold marks are removed, a link is shown as its text, and a
    backslash in front of a punctuation mark is dropped. Text inside a code
    span is kept exactly.

    Args:
        text: One line, or one table cell, as written in the file.

    Returns:
        The displayed text.
    """
    shown = []
    for is_code, part in _segments(text):
        if not is_code:
            part = _LINK.sub(r"\1", part).replace("**", "")
            part = _BACKSLASH.sub(r"\1", part)
        shown.append(part)
    return "".join(shown)


def section_at(record, line):
    """Find the heading a line belongs to.

    Args:
        record: A Record.
        line: A line number.

    Returns:
        The deepest Section whose heading is on or above the line. The
        level-0 top section when the line is above the first heading.
    """
    sections = record.sections()
    position = bisect_right([section.line for section in sections], line)
    return sections[position - 1] if position else record.top


def why_not_a_record(record):
    """Say why a file that was read doesn't look like a project record.

    Args:
        record: A Record from read_record.

    Returns:
        "" when it looks like one, otherwise one sentence for the user.
    """
    if record.size > MAX_RECORD_BYTES:
        return "The file is %d bytes; a project record is far smaller." % record.size
    if any("\x00" in line for line in record.lines):
        return "The file is not a text file."
    if record.decode_errors:
        return "The file is not UTF-8 text (%d bytes can't be read as text)." % record.decode_errors
    if not record.sections(2):
        return 'The file has no "## " section headings, so it is not a project record.'
    return ""


# ---------------------------------------------------------------------------
# Record IDs
# ---------------------------------------------------------------------------


def id_index(record):
    """Find the row that defines each record ID.

    An ID is defined by a table whose first column heading is "ID" or "#",
    in the first cell of a row, when that whole cell is one ID (ID_PATTERN).
    The first cell of a cut-off row (KIND_LOOSE) counts too, because such
    rows belong to a table whose header is out of reach. When an ID is
    defined twice, the first row in the file counts.

    Args:
        record: A Record.

    Returns:
        A dict from ID text (for example "UPD-009") to the line number of the
        row that defines it.
    """
    index = {}
    for _section, block in record.blocks():
        if block.kind == KIND_TABLE:
            if not block.header or visible_text(block.header[0]).strip().casefold() not in ID_COLUMN_HEADINGS:
                continue
        elif block.kind != KIND_LOOSE:
            continue
        for row in block.rows:
            first = visible_text(row.cells[0]).strip() if row.cells else ""
            if _ID_FULL.fullmatch(first) and first not in index:
                index[first] = row.line
    return index


# ---------------------------------------------------------------------------
# Format check
# ---------------------------------------------------------------------------

FINDING_DUPLICATE = "duplicate ID"
FINDING_MISSING = "missing ID"
FINDING_DATE = "bad date"
# Kinds found only in a record in the AIUPR-1.33 form (see check_format).
FINDING_HEADER = "record header"
FINDING_SECTION = "section"
FINDING_COLUMNS = "ledger columns"
FINDING_ID_FORM = "ID form"
FINDING_STATE = "state word"
FINDING_AMENDMENT = "amendment form"
FINDING_TABLE = "table"
FINDING_VERSIONS = "current versions"
FINDING_ENCODING = "encoding"
# Kinds found only in a record built from the record template (see
# _template_findings).
FINDING_TEMPLATE = "template"
FINDING_ONE_TABLE = "one table"
FINDING_ID_ORDER = "ID order"
FINDING_NOTES = "notes block"
FINDING_LONG_CELL = "long cell"
FINDING_ROUND = "round closing"
FINDING_SIZE = "size"
# AIUPR-1.50 (see _hardware_findings). A finding of a kind in STOP_KINDS
# stops the save (Record format rule 14j).
FINDING_HARDWARE_FORM = "hardware form"
FINDING_BOARD_MATCH = "board match"
# AIUPR-1.88 Record format rules 14k and 4i (see _hardware_items_findings and
# hand_edit_findings). Neither stops the save.
FINDING_HARDWARE_ITEMS = "hardware items"
FINDING_HAND_EDIT = "hand edit"
STOP_KINDS = (FINDING_HARDWARE_FORM,)
FINDING_KINDS = (FINDING_DUPLICATE, FINDING_MISSING, FINDING_DATE, FINDING_HEADER, FINDING_SECTION,
                 FINDING_COLUMNS, FINDING_ID_FORM, FINDING_STATE, FINDING_AMENDMENT, FINDING_TABLE,
                 FINDING_VERSIONS, FINDING_ENCODING, FINDING_TEMPLATE, FINDING_ONE_TABLE, FINDING_ID_ORDER,
                 FINDING_NOTES, FINDING_LONG_CELL, FINDING_ROUND, FINDING_SIZE, FINDING_HARDWARE_FORM,
                 FINDING_BOARD_MATCH, FINDING_HARDWARE_ITEMS, FINDING_HAND_EDIT)


@dataclass
class Ledger:
    """One ledger of the record format.

    Attributes:
        section: The ## heading it sits under.
        prefix: Its ID prefix, for example "UPD-".
        columns: Its columns, in order.
        state_column: The column that holds its state word ("" when none).
        states: The state words of the rules ("Superseded" stands for
            "Superseded by UPD-NNN").
        text_column: The column whose text describes a row best.
    """

    section: str
    prefix: str
    columns: tuple
    state_column: str
    states: tuple
    text_column: str


# The record format, copied from [V] rules AIUPR-1.33 section 5 (the section
# table and Record format rules 1 and 4) and section 2 rule 18 (AI names).
# When the rules change these, this table is the one place to change.
RECORD_FORMAT_RULES = "AIUPR-1.33"
# Rows dated before this were written under older rules and stay as written
# (Record format rule 15). [V] GitHub commit 25eeb9f427f35ba145a496efd89025f1e1b8e617,
# which published AIUPR-1.33, 2026-11-29 03:02 America/New_York (T-075).
RECORD_FORMAT_FROM = "2026-11-29 03:02"
HEADER_KEYS = ("Project", "Rules version", "Rules source", "Saved", "Saved by", "Save count", "Mode",
               "Main file and version", "Time zone", "Encoding")
# The Record header key "Scripts" came with [V] rules AIUPR-1.39 (section 5,
# Record format rule 1, and rule 15a: it applies to every record from its
# next save). It goes right after "Rules source".
SCRIPTS_KEY = "Scripts"
SCRIPTS_FROM = (1, 39)
# The three Rules source forms (Record format rule 1b) came with AIUPR-1.36,
# and the Tests to do section with AIUPR-1.37 [V] the rules' own text and
# md_project_reader_core 0.14.0's history; rule 15a applies both to every
# record from its next save.
RULES_SOURCE_FROM = (1, 36)
TESTS_TO_DO_FROM = (1, 37)
# (## heading, True when the section must always be there)
SECTION_NAMES = (
    ("Record header", True), ("Current state", True), ("Tests to do", False), ("Brief and project rules", True),
    ("Folders", False),
    ("Current versions", True), ("Update list", True), ("Request ledger", True), ("Decisions", True),
    ("Problems and risks", True), ("Error ledger", True), ("Pin map, wiring, settings", False),
    ("Test record", True), ("Sources", True), ("Unverified claims", True), ("Changelog", True),
    ("Fix-the-rules list", True), ("Addendum", True), ("Project notes", False),
)
CURRENT_STATE_MAX_LINES = 10
CURRENT_VERSIONS_COLUMNS = ("File", "Version", "Size", "SHA-256")
LEDGERS = (
    Ledger("Folders", "DIR-", ("ID", "Date", "Path", "State", "By"), "State", ("Active", "Removed"), "Path"),
    Ledger("Update list", "UPD-", ("ID", "Date", "Item", "Reason", "Files", "Batch", "State", "Applied",
                                   "Verification", "By"), "State",
           ("Proposed", "Approved", "Applied", "Verified", "Deferred", "Rejected", "Reverted", "Superseded"), "Item"),
    Ledger("Request ledger", "R-", ("ID", "Date", "Request", "State", "By"), "State", ("Open", "Done", "Declined"),
           "Request"),
    Ledger("Decisions", "D-", ("ID", "Date", "Question", "Options", "Choice", "Reason", "By"), "", (), "Question"),
    Ledger("Problems and risks", "P-", ("ID", "Date", "Type", "Severity", "Evidence", "State", "By"), "State",
           ("Open", "Closed"), "Evidence"),
    Ledger("Error ledger", "E-", ("ID", "Date", "Wrong claim", "Fix", "By"), "", (), "Wrong claim"),
    Ledger("Test record", "T-", ("ID", "Date", "What", "Level", "Result", "By"), "Result",
           ("Passed", "Failed", "Partially passed", "Not run", "Blocked", "Requires hardware test"), "What"),
    Ledger("Unverified claims", "U-", ("ID", "Date", "Claim", "Where", "To check", "State", "By"), "State",
           ("Open", "Verified", "Wrong"), "Claim"),
    Ledger("Changelog", "C-", ("ID", "Date", "Version", "Change", "By"), "", (), "Change"),
    Ledger("Fix-the-rules list", "FR-", ("ID", "Date", "Gap", "State", "By"), "State", ("Open", "Done", "Declined"),
           "Gap"),
)
# Review findings (rules section 8) use this prefix in any table.
REVIEW_PREFIX = "F-"
# An older Folders table (Record format rule 15).
OLDER_FOLDERS_COLUMNS = ("Path", "Added", "By")
# The Folders ledger gained the "For" column in [V] rules AIUPR-1.34
# (section 5, Record format rule 4; rules changelog row AIUPR-1.34).
FOLDERS_FOR_FROM = (1, 34)
FOLDERS_LEDGER_1_34 = Ledger("Folders", "DIR-", ("ID", "Date", "Path", "For", "State", "By"), "State",
                             ("Active", "Removed"), "Path")

# ---------------------------------------------------------------------------
# The record template (TPL-1.2)
# ---------------------------------------------------------------------------
# [V] rules AIUPR-1.39 section 5 and AIUPR_PROJECT_TEMPLATE.md TPL-1.2
# (SHA-256 6baac26b54d67ff0f2191baedbf41d75d76d11147ba396a95b6ac61c1da828a8,
# GitHub commit ae2a5de). These checks run only for a record whose Record
# header has a "Template" key (Record format rule 15a). When the template
# changes, this block is the one place to change.
TEMPLATE_KEY = "Template"
_TEMPLATE_VALUE = re.compile(r"TPL-[0-9]+\.[0-9]+")
HEADER_KEYS_TEMPLATE = ("Project", TEMPLATE_KEY) + HEADER_KEYS[1:]
# The three forms of the Rules source value. The commit is written in full,
# all 40 characters ([V] the owner's answer of 2026-12-01, kept in the
# Decisions of PROJECT_AIUPR_Template_Proposal.md).
_RULES_SOURCE_FORMS = (
    re.compile(r"GitHub `[0-9a-f]{40}`, SHA-256 `[0-9a-f]{64}`"),
    re.compile(r"GitHub main `[0-9a-f]{40}` \(last change not checked\), SHA-256 `[0-9a-f]{64}`"),
    re.compile(r"Attached `[^`]+`, SHA-256 `[0-9a-f]{64}`"),
)
# (## heading, True when the section must always be there), in template order.
SECTION_NAMES_TEMPLATE = (
    ("Record header", True), ("Contents", False), ("Current state", True), ("Tests to do", True),
    ("Safety notes", False),
    ("Brief and project rules", True), ("Folders", False), ("Current versions", True), ("Update list", True),
    ("Request ledger", True), ("Decisions", True), ("Problems and risks", True), ("Review findings", False),
    ("Error ledger", True), ("Hardware items", False), ("PCB board parts", False), ("Hardware", False),
    ("PCB boards", False), ("Images and drawings", False),
    ("Pin map, wiring, settings", False), ("How it works", False), ("Test record", True), ("Sources", True),
    ("Unverified claims", True), ("Changelog", True), ("Fix-the-rules list", True), ("Addendum", True),
    ("Project notes", False),
)
TEMPLATE_LEDGERS = tuple(FOLDERS_LEDGER_1_34 if ledger.section == "Folders" else ledger for ledger in LEDGERS) + (
    Ledger("Review findings", "F-", ("ID", "Date", "Review", "Classification", "Severity", "Summary", "Level",
                                     "Disposition", "UPD", "State", "By"), "State",
           ("Open", "Approved", "Deferred", "Rejected", "Superseded"), "Summary"),
    Ledger("Hardware", "HW-", ("ID", "Date", "Part", "Maker / part number", "What it does", "Where", "Power",
                               "Source", "State", "By"), "State", ("Planned", "In use", "Removed"), "Part"),
    Ledger("PCB boards", "PCB-", ("ID", "Date", "File", "Board", "Size (W x H)", "Layers", "State", "By"), "State",
           ("Draft", "Built", "In use", "Retired"), "Board"),
    Ledger("Images and drawings", "IMG-", ("ID", "Date", "File", "What it shows", "For", "State", "By"), "State",
           ("Current", "Out of date", "Removed"), "What it shows"),
    # [V] rules AIUPR-1.88 section 5 (the ledger table, Record format rules
    # 4g and 4h): Status takes the place of State in Hardware items (rule 7).
    Ledger("Hardware items", "HI-", ("ID", "Date", "Part Title", "Part Type", "Part MFR Number", "Part Description",
                                     "Part Brand Name", "Part URL", "Part Vendor Name", "Part Vendor Number",
                                     "Part Vendor URL", "Status", "Fritzing ID", "Notes", "By"), "Status",
           ("Planned", "Have but Waiting", "In use", "Removed"), "Part Title"),
    Ledger("PCB board parts", "BI-", ("ID", "Date", "Board ID", "Part ID", "Label", "Qty", "Refs", "Notes", "By"),
           "", (), "Part ID"),
)
# The one ledger that may be split into group tables under ### headings.
GROUPED_LEDGER = "Hardware"
# AIUPR-1.88 [V] its section 5, Record format rules 4g to 4n, 14k and 15c.
ITEMS_LEDGER = "Hardware items"
BOARD_PARTS_LEDGER = "PCB board parts"
BOARD_PART_TYPE = "PCB board"
BOARD_FILE_END = ".fzz"
# The two sections frozen at conversion, and the comment line directly under
# each heading (rule 15c).
FROZEN_SECTIONS = ("Hardware", "PCB boards")
_FROZEN_MARK = re.compile(r"<!-- Frozen at (C-[0-9]{3,}); converted to HI-/BI- rows -->")
# Changelog text naming a run of IDs, "HI-001 to HI-011" (hand_edit_findings).
_ID_RUN = re.compile(r"(?<![\w-])((?:HI|BI)-)([0-9]{3,}) to \1([0-9]{3,})(?![\w-])")
# AIUPR-1.50 [V] its section 5, Record format rules 4b, 4c and 14j: the
# Hardware state word "Have but Waiting", check item j and the board match.
HARDWARE_1_50_FROM = (1, 50)
HARDWARE_STATES_1_50 = ("Planned", "Have but Waiting", "In use", "Removed")
# A board's state and the state its own Hardware row must have (rule 4c).
BOARD_MATCH = (("Draft", "Planned"), ("Built", "Have but Waiting"), ("In use", "In use"), ("Retired", "Removed"))
# Whole values that stand for "not known" without being a rule 4b default
# [A] the owner's approved plan of UPD-073; any other wording is checked by
# reading. Compared case-blind, with one trailing "." taken off.
NOT_KNOWN_WORDS = ("unknown", "not known", "n/a", "na", "tbd", "?", "-",
                   # MediaWiki_Hardware_Page_Creator REQ-006 (UPD-074).
                   "not sure", "unsure", "unk", "see notes", "ask owner", "to be checked", "to be confirmed",
                   "pending", "missing", "blank")
# Columns where "none" is not a default (rule 4b's defaults table).
NONE_NOT_ALLOWED = ("Part", "What it does")
# The Hardware columns item j reads, besides State.
HARDWARE_VALUE_COLUMNS = ("Part", "Maker / part number", "What it does", "Where", "Power", "Source")
# The ledger whose boards each have a "### PCB-nnn: <name>" block.
BLOCK_LEDGER = "PCB boards"
PCB_BLOCK_COLUMNS = ("Item", "Value")
PCB_BLOCK_ITEMS = ("File", "Design", "What it does", "Parts", "Power in", "Connectors",
                   "Off-board or hand-wired parts", "Checked", "Not checked")
CONTENTS_COLUMNS = ("Section", "Holds", "IDs", "Count", "Highest ID")
TESTS_TO_DO_COLUMNS = ("What to test", "How", "For", "Level", "Who")
BRIEF_COLUMNS = ("#", "Item", "Answer", "By")
BRIEF_ROWS = 12
BRIEF_SAFETY_ROW = 8
BRIEF_SAFETY_POINTER = "See Safety notes"
SOURCES_COLUMNS = ("Source", "Used for", "SHA-256")
REVIEW_DISPOSITIONS = ("Accept with changes", "Accept", "Disagree", "Needs information or testing")
# The two forms of the Scripts value (Record format rule 1c); the commit is
# written in full, 40 characters.
_SCRIPTS_FORMS = (
    re.compile(r"GitHub `[0-9a-f]{40}`, SCR-[0-9]+\.[0-9]+, [0-9]+ of [0-9]+ match"),
    re.compile(r"none loaded, .+"),
)
# A cell longer than this is a finding (Record format rule 10: "at most 500
# characters").
LONG_CELL_CHARS = 500
# Sizes in bytes from which Contents is required and the record is due for
# archiving.
CONTENTS_FROM_BYTES = 100000
ARCHIVE_FROM_BYTES = 150000
# The date written in a converted row whose date is not known.
UNKNOWN_DATE = "unknown"
_NOTES_HEADING = re.compile(r"(%s) notes" % ID_PATTERN)
_PCB_BLOCK_HEADING = re.compile(r"(PCB-[0-9]{3,}): .+")
_ADDENDUM_VERSION = re.compile(r"Version: A-[0-9]+\.[0-9]+")
_ARCHIVE_NAME = re.compile(r"PROJECT_.+_ARCHIVE\.md")
# A review, Disagree or Response file, by its name.
_ROUND_FILE = re.compile(r"_(?:Review_For|Disagree|Response)_", re.IGNORECASE)

# An ID written right after one of these names belongs to that AI's own list
# ([V] rules AIUPR-1.33 section 2 rule 18: "Claude UPD-041"), not to this record.
AI_NAMES = ("Claude", "ChatGPT", "Grok", "Perplexity", "Gemini", "Copilot")
_AI_NAME_BEFORE = re.compile(r"(?:%s)(?:\s*\([^)]*\))?\s+$" % "|".join(AI_NAMES))
_ID_TOKEN = re.compile(r"(?<![\w-])" + ID_PATTERN + r"(?![\w-])")
# A date, and the time written after it if there is one.
_DATE = re.compile(r"(?<![\w-])([0-9]{4})-([0-9]{1,2})-([0-9]{1,2})(?![\w-])"
                   r"(?:(?:[ T]|, ?)([0-9]{1,2}):([0-9]{2})(?![0-9])(\s*[AaPp]\.?[Mm]\.?(?![A-Za-z]))?)?")
_DATE_START = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}(?![0-9])")
# The line above a ledger table that had its ID and Date columns added.
_CONVERTED = re.compile(r"<!-- Converted [0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2} by "
                        r"(?:Owner|(?:%s)(?: [A-Za-z0-9.]+)* \([^()\n]+\)); rows before (%s) are pre-1\.33 -->"
                        % ("|".join(AI_NAMES), ID_PATTERN))


@dataclass
class Finding:
    """One thing the format check found.

    Attributes:
        kind: FINDING_DUPLICATE, FINDING_MISSING or FINDING_DATE.
        line: The line it is on.
        text: One sentence saying what is wrong.
    """

    kind: str
    line: int
    text: str


def id_family(record_id):
    """Return the part of an ID before its first digit, for example "UPD-"
    for "UPD-009", "R" for "R164" and "FL-K" for "FL-K01"."""
    return re.match(r"[^0-9]*", record_id).group(0)


def _checked_text(record):
    """Give the record's text that the format check reads, line by line.

    Headings, paragraphs, list lines and table cells are read, as a reader
    sees them (visible_text), without code spans: text in backticks is
    quoted, not stated. Comments, code blocks and divider lines are skipped.

    Returns:
        A list of (line, column heading or "", text, is_header) in file order.
        is_header is True for a table's header row.
    """
    def plain(text):
        return "".join(" " if is_code else visible_text(part) for is_code, part in _segments(text))

    found = [(section.line, "", plain(section.title), False) for section in record.sections()]
    for _section, block in record.blocks():
        if block.kind in (KIND_BLANK, KIND_RULE, KIND_COMMENT, KIND_CODE):
            continue
        if block.kind == KIND_TABLE:
            for cell in block.header:
                found.append((block.first_line, "", plain(cell), True))
            names = [visible_text(cell).strip() for cell in block.header]
            for row in block.rows:
                for column, cell in enumerate(row.cells):
                    found.append((row.line, names[column] if column < len(names) else "", plain(cell), False))
        elif block.kind == KIND_LOOSE:
            for row in block.rows:
                for cell in row.cells:
                    found.append((row.line, "", plain(cell), False))
        elif block.kind in (KIND_BULLETS, KIND_NUMBERED):
            for item in block.items:
                for offset, text in enumerate(item.text.split("\n")):
                    found.append((item.line + offset, "", plain(text), False))
        else:
            for offset, line in enumerate(block.lines):
                found.append((block.first_line + offset, "", plain(line), False))
    found.sort(key=lambda entry: entry[0])
    return found


def _id_definitions(record):
    """List every row that defines an ID, in file order, the same way
    id_index does but keeping the second and later definitions too.

    Returns:
        A list of (ID, line).
    """
    rows = []
    for _section, block in record.blocks():
        if block.kind == KIND_TABLE:
            if not block.header or visible_text(block.header[0]).strip().casefold() not in ID_COLUMN_HEADINGS:
                continue
        elif block.kind != KIND_LOOSE:
            continue
        for row in block.rows:
            first = visible_text(row.cells[0]).strip() if row.cells else ""
            if _ID_FULL.fullmatch(first):
                rows.append((first, row.line))
    return rows


def _date_problem(match):
    """Say what is wrong with one date (and time) found by _DATE, or ""."""
    year, month, day, hour, minute, half_day = match.groups()
    try:
        datetime.date(int(year), int(month), int(day))
    except ValueError:
        return "%s-%s-%s is not a real date" % (year, month, day)
    if len(month) != 2 or len(day) != 2:
        return "%s is not in YYYY-MM-DD form" % match.group(0)[:len(year) + len(month) + len(day) + 2]
    if hour is not None:
        if half_day:
            return "%s uses AM/PM; write the time as 24-hour HH:MM" % match.group(0).strip()
        if int(hour) > 23 or int(minute) > 59:
            return "%s:%s is not a real time" % (hour, minute)
        if len(hour) != 2:
            return "%s:%s is not in HH:MM form" % (hour, minute)
    return ""


_RULES_VERSION = re.compile(r"AIUPR-([0-9]+)\.([0-9]+)")
_FULL_DATE_TIME = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}")
_ANY_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}(?![0-9])")
_AMENDED_AT = re.compile(r"\*\*Amended\s+([0-9]{4}-[0-9]{2}-[0-9]{2}[^*]*)\*\*")
_AMENDMENT_FORM = re.compile(r"\*\*Amended [0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}\*\* by "
                             r"(?:Owner|(?:%s)(?: [A-Za-z0-9.]+)* \([^()\n]+\)): " % "|".join(AI_NAMES))
_SHA256_CELL = re.compile(r"`[0-9a-f]{64}`")


def format_rules_version(record):
    """Give the rules version a record's Record header names.

    Args:
        record: A Record.

    Returns:
        (major, minor), for example (1, 33), or None when the record has no
        Record header (Record format rule 1) or it names no AIUPR version.
    """
    for section, table in record.tables():
        if section.name != "Record header":
            continue
        for row in table.rows:
            if row.cells and visible_text(row.cells[0]).strip() == "Rules version" and len(row.cells) > 1:
                found = _RULES_VERSION.search(row.cells[1])
                return (int(found.group(1)), int(found.group(2))) if found else None
    return None


def header_keys_for(version, template):
    """Return the Record header keys a record must hold, in order.

    Args:
        version: (major, minor) the record names, or None.
        template: True for a record built from the template.

    Returns:
        HEADER_KEYS or HEADER_KEYS_TEMPLATE, with SCRIPTS_KEY after "Rules
        source" from SCRIPTS_FROM on.
    """
    keys = list(HEADER_KEYS_TEMPLATE if template else HEADER_KEYS)
    if version is not None and version >= SCRIPTS_FROM:
        keys.insert(keys.index("Rules source") + 1, SCRIPTS_KEY)
    return tuple(keys)


def _header_value_findings(record, version, template):
    """Check the Rules source and Scripts values of a record not built from
    the template (the template check does its own Rules source), and the
    Scripts value of every record from SCRIPTS_FROM on."""
    findings = []
    for section, table in record.tables():
        if section.name != "Record header":
            continue
        for row in table.rows:
            key = visible_text(row.cells[0]).strip() if row.cells else ""
            value = row.cells[1].strip() if len(row.cells) > 1 else ""
            if (key == "Rules source" and not template and version >= RULES_SOURCE_FROM
                    and not any(form.fullmatch(value) for form in _RULES_SOURCE_FORMS)):
                findings.append(Finding(FINDING_HEADER, row.line, "the Rules source is not one of: GitHub `<last-change "
                                        "commit>`, SHA-256 `<hash>`; GitHub main `<commit>` (last change not checked), "
                                        "SHA-256 `<hash>`; Attached `<file>`, SHA-256 `<hash>`"))
            if (key == SCRIPTS_KEY and version >= SCRIPTS_FROM
                    and not any(form.fullmatch(value) for form in _SCRIPTS_FORMS)):
                findings.append(Finding(FINDING_HEADER, row.line, "the Scripts value is not GitHub `<commit>`, "
                                        "SCR-<version>, <n> of <m> match; or none loaded, <reason>"))
        break
    return findings


def _without_code(text):
    """Return text with each code span blanked out, keeping every position."""
    return _CODE_SPAN.sub(lambda match: " " * len(match.group(0)), text)


def _starts_with_state(text, ledger):
    """True when text starts with one of the ledger's state words."""
    text = visible_text(text).strip()
    for word in ledger.states:
        if word == "Superseded":
            if re.match(r"Superseded by %s[0-9]+" % re.escape(ledger.prefix), text):
                return True
        elif text.startswith(word) and not text[len(word):len(word) + 1].isalpha():
            return True
    return False


def _bare_times(text):
    """List the times in a cell written with no date before them in that cell
    (Record format rule 9: no time without its date).

    A time that follows a YYYY-MM-DD date earlier in the same cell takes that
    date, so "approved 2026-11-29 09:31; applied 09:35" is not reported
    ([V] AIUPR-1.45 Record format rule 9).
    """
    text = visible_text(_without_code(text))
    found = []
    for match in _BARE_TIME.finditer(text):
        if not _ANY_DATE.search(text[:match.start()]):
            found.append(match.group(0))
    return found


def _written_from_1_33(date):
    """True when a row's Date says it was written from RECORD_FORMAT_FROM on.
    A date without its time counts by its day."""
    if not _ANY_DATE.match(date):
        return False
    if _FULL_DATE_TIME.match(date):
        return date[:16] >= RECORD_FORMAT_FROM
    return date[:10] >= RECORD_FORMAT_FROM[:10]


def _section_findings(record, section_names=SECTION_NAMES, suffix_allowed=True):
    """Check the ## headings against a section list (Record format rule 3).

    Args:
        record: A Record.
        section_names: The list to check against: SECTION_NAMES, or
            SECTION_NAMES_TEMPLATE for a record built from the template.
        suffix_allowed: True when "## Addendum – <Project> (A-1.0)" counts
            as the Addendum heading; the template allows only "## Addendum".

    Returns:
        A list of Finding.
    """
    findings = []
    names = [name for name, _needed in section_names]
    seen = {}
    placed = []   # (index in SECTION_NAMES, section) of each known heading, first time only
    for section in record.sections(level=2):
        title = section.title
        if suffix_allowed and title.startswith(("Addendum – ", "Addendum - ")):
            title = "Addendum"   # the section 13 form of the heading (FR-002)
        if title not in names:
            findings.append(Finding(FINDING_SECTION, section.line, '"## %s" is not a section of the record format; '
                                    "a section of this project alone goes under ## Project notes as ###"
                                    % section.title))
            continue
        index = names.index(title)
        if title in seen:
            findings.append(Finding(FINDING_SECTION, section.line, '"## %s" is there twice; the first is on line %d'
                                    % (title, seen[title])))
            continue
        seen[title] = section.line
        placed.append((index, section))
        if all(block.kind == KIND_BLANK for block in section.blocks) and not section.children:
            findings.append(Finding(FINDING_SECTION, section.line, '"## %s" is empty; write "None."' % title))
    # The headings in the longest run that keeps the format's order are in
    # place; each other heading is reported once.
    best = []
    for position, (index, _section) in enumerate(placed):
        before = [run for run in best[:position] if placed[run[-1]][0] < index]
        best.append(max(before, key=len, default=[]) + [position])
    keep = set(max(best, key=len, default=[]))
    for position, (index, section) in enumerate(placed):
        if position not in keep:
            after = [names[placed[kept][0]] for kept in sorted(keep) if placed[kept][0] < index]
            findings.append(Finding(FINDING_SECTION, section.line, '"## %s" is out of order: it goes %s'
                                    % (names[index], 'after "## %s"' % after[-1] if after else "first")))
    for name, needed in section_names:
        if needed and name not in seen:
            findings.append(Finding(FINDING_SECTION, 1, '"## %s" is missing' % name))
    return findings


def _header_findings(record, header_keys=HEADER_KEYS):
    """Check the start of the record and its Record header (Record format rule 1).

    Args:
        record: A Record.
        header_keys: The keys the header must hold, in order: HEADER_KEYS, or
            HEADER_KEYS_TEMPLATE for a record built from the template.

    Returns:
        A list of Finding.
    """
    findings = []
    first = next((block for _s, block in record.blocks() if block.kind != KIND_BLANK), None)
    if first is None or first.kind != KIND_COMMENT or "Fact tags" not in "\n".join(first.lines):
        findings.append(Finding(FINDING_HEADER, 1, "the file does not start with the tag legend in an HTML comment"))
    titles = record.sections(level=1)
    want = ""
    if record.path and "::" not in record.path:
        want = os.path.splitext(os.path.basename(record.path))[0]
    if not titles or not titles[0].title.startswith("PROJECT_") or (want and titles[0].title != want):
        findings.append(Finding(FINDING_HEADER, titles[0].line if titles else 1,
                                "the title is not # %s" % (want or "PROJECT_<Project>")))
    for section, table in record.tables():
        if section.name == "Record header":
            keys = [visible_text(row.cells[0]).strip() for row in table.rows if row.cells]
            if [visible_text(cell).strip() for cell in table.header] != ["Key", "Value"]:
                findings.append(Finding(FINDING_HEADER, table.first_line, "the Record header table is not | Key | Value |"))
            if tuple(keys) != header_keys:
                findings.append(Finding(FINDING_HEADER, table.first_line, "the Record header keys are not, in order: %s"
                                        % ", ".join(header_keys)))
            break
    for section in record.sections(level=2):
        if section.title == "Current state":
            lines = [line for line in record.lines[section.line:section.last_line] if line.strip()]
            if len(lines) > CURRENT_STATE_MAX_LINES:
                findings.append(Finding(FINDING_HEADER, section.line, "Current state has %d lines; at most %d"
                                        % (len(lines), CURRENT_STATE_MAX_LINES)))
    return findings


def _table_findings(record):
    """Check every table's rows (Record format rule 10)."""
    findings = []
    for _section, block in record.blocks():
        if block.kind == KIND_LOOSE:
            findings.append(Finding(FINDING_TABLE, block.first_line, "rows cut off from their table"))
        if block.kind != KIND_TABLE:
            continue
        for row in block.rows:
            if not row.fits:
                findings.append(Finding(FINDING_TABLE, row.line, "the row has %d cells; its header has %d"
                                        % (len(row.cells), len(block.header))))
        for number in [block.first_line] + [row.line for row in block.rows]:
            if not record.lines[number - 1].rstrip().endswith("|"):
                findings.append(Finding(FINDING_TABLE, number, "text after the row's last pipe"))
    return findings


def ledgers_for(version):
    """Return the ledgers of the rules version a record names.

    Args:
        version: (major, minor), as format_rules_version returns it.

    Returns:
        LEDGERS, with the Folders ledger that has the "For" column from
        FOLDERS_FOR_FROM on.
    """
    if version is None or version < FOLDERS_FOR_FROM:
        return LEDGERS
    return tuple(FOLDERS_LEDGER_1_34 if ledger.section == "Folders" else ledger for ledger in LEDGERS)


def _ledger_tables(section, ledger, template):
    """List the tables of one ledger section that hold its rows.

    Without the template that is the first table under the heading. With it,
    the grouped ledger (GROUPED_LEDGER) also gives the first table under each
    ### group heading.
    """
    tables = section.tables()[:1]
    if template and ledger.section == GROUPED_LEDGER:
        for child in section.children:
            if not _NOTES_HEADING.fullmatch(child.title):
                tables += child.tables()[:1]
    return tables


def _ledger_findings(record, ledgers=LEDGERS, template=False):
    """Check each ledger: columns, ID form, Date form, state words,
    amendments and times (Record format rules 4, 5, 7, 8 and 9). A row dated
    before RECORD_FORMAT_FROM stays as written (rule 15); an amendment dated
    from then on is still checked.

    Args:
        record: A Record.
        ledgers: The ledgers to check: LEDGERS, ledgers_for(version), or
            TEMPLATE_LEDGERS for a record built from the template.
        template: True for a record built from the template. Its ledger
            tables must have exactly the ledger's columns, whatever their
            rows' dates.

    Returns:
        A list of Finding.
    """
    findings = []
    by_section = dict((ledger.section, ledger) for ledger in ledgers)
    for section in record.sections(level=2):
        ledger = by_section.get(section.title)
        if ledger is None:
            continue
        for table in _ledger_tables(section, ledger, template):
            names = [visible_text(cell).strip() for cell in table.header]
            if template and tuple(names) != ledger.columns:
                findings.append(Finding(FINDING_COLUMNS, table.first_line, "%s columns are not: %s"
                                        % (ledger.section, ", ".join(ledger.columns))))
            if "Date" not in names:
                continue
            date_column = names.index("Date")
            new = [row for row in table.rows
                   if len(row.cells) > date_column and _written_from_1_33(visible_text(row.cells[date_column]).strip())]
            if (not template and tuple(names) != ledger.columns
                    and not (ledger.section == "Folders" and tuple(names) == OLDER_FOLDERS_COLUMNS)):
                if table.rows and len(new) == len(table.rows):
                    findings.append(Finding(FINDING_COLUMNS, table.first_line, "%s columns are not: %s"
                                            % (ledger.section, ", ".join(ledger.columns))))
            state_column = names.index(ledger.state_column) if ledger.state_column in names else None
            for row in table.rows:
                is_new = row in new
                if is_new:
                    first = visible_text(row.cells[0]).strip() if row.cells else ""
                    if names[0] == "ID" and not re.fullmatch(re.escape(ledger.prefix) + r"[0-9]{3,}", first):
                        findings.append(Finding(FINDING_ID_FORM, row.line, '"%s" is not %sNNN (3 or more digits)'
                                                % (first, ledger.prefix)))
                    date = visible_text(row.cells[date_column]).strip()
                    if not _FULL_DATE_TIME.fullmatch(date):
                        findings.append(Finding(FINDING_DATE, row.line, 'the Date "%s" is not YYYY-MM-DD HH:MM' % date[:40]))
                for column, cell in enumerate(row.cells):
                    original, amendments = split_amendments(_without_code(cell))
                    if is_new:
                        for time in _bare_times(original):
                            findings.append(Finding(FINDING_DATE, row.line, "%s is written without its date" % time))
                        if column == state_column and not _starts_with_state(original, ledger):
                            findings.append(Finding(FINDING_STATE, row.line, '"%s" does not start with a state word: %s'
                                                    % (visible_text(original).strip()[:40], ", ".join(ledger.states))))
                    for amendment in amendments:
                        if amendment.key < RECORD_FORMAT_FROM:
                            continue
                        for time in _bare_times(amendment.text):
                            findings.append(Finding(FINDING_DATE, row.line, "%s is written without its date" % time))
                        if column == state_column and not _starts_with_state(amendment.text, ledger):
                            findings.append(Finding(FINDING_STATE, row.line, 'the amendment of %s does not start with '
                                                    "a state word: %s" % (amendment.key, ", ".join(ledger.states))))
    return findings


def _amendment_findings(record):
    """Check the form of every amendment dated from RECORD_FORMAT_FROM on
    (Record format rule 8). Amendments in code spans are examples, not
    amendments."""
    findings = []
    for number, line in enumerate(record.lines, 1):
        text = _without_code(line)
        for match in _AMENDED_AT.finditer(text):
            found = _FULL_TIME.search(match.group(1))
            key = _time_key(found.group(1), found.group(2), found.group(3)) if found else ""
            if key >= RECORD_FORMAT_FROM and not _AMENDMENT_FORM.match(text, match.start()):
                findings.append(Finding(FINDING_AMENDMENT, number, "the amendment of %s is not "
                                        "**Amended YYYY-MM-DD HH:MM** by <AI name> (<model>): (or by Owner:)"
                                        % match.group(1).strip()))
    return findings


# Record format rule 8 a to d came with [V] rules AIUPR-1.41 (section 5,
# Record format rule 8): an amendment holds the complete new value (8a); a
# value too long for its cell goes to a notes block, and the cell holds
# exactly "See ### <ID> notes, amendment of YYYY-MM-DD HH:MM" (8c);
# amendments written before the record switched to AIUPR-1.41 stay as
# written (8d). Rotary_Table REQ-001 asked for these checks.
AMENDMENT_RULES_FROM = (1, 41)
# Rule 8a can't be checked exactly, so a possible partial value is a
# warning for a person, never a finding (Rotary_Table REQ-001): the new
# value is under PARTIAL_SHORTER of the old one's length (when the old one
# has PARTIAL_MIN_CHARS or more), or it keeps under PARTIAL_KEPT of the old
# one's words (when the old one has PARTIAL_MIN_WORDS or more different
# words). [A] the four numbers are a first choice, not measured; check them
# against real records.
PARTIAL_MIN_CHARS = 20
PARTIAL_SHORTER = 0.5
PARTIAL_MIN_WORDS = 4
PARTIAL_KEPT = 0.5
# State cells are skipped: a new state word replaces the old one by rule 7.
PARTIAL_SKIP_COLUMNS = ("state", "status", "result")
_WORD = re.compile(r"[0-9a-z]+(?:[._'-][0-9a-z]+)*")
_SEE_NOTES = re.compile(r"See ###")
# Owner REQ-003: an amendment that is only a pointer to a line, which is not
# the pointer form of rule 8c, gets its own warning.
_LINE_POINTER = re.compile(r"(?i)see (?:also )?lines? [0-9]+(?:\s*(?:-|to|and|,)\s*[0-9]+)*"
                           r"(?: (?:of|in) [^\s.;,]+(?:\.[a-z0-9]+)?)?\.?")
_SEE_NOTES_FORM = re.compile(r"See ### (%s) notes, amendment of ([0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2})"
                             % ID_PATTERN)
# AIUPR-1.60 rule 8c: in a State cell the pointer starts with the new state
# word, "<state word>; See ### <ID> notes, amendment of YYYY-MM-DD HH:MM"
# (AIUPR_Rules REQ-002). Amendments written before the record switched to
# AIUPR-1.60 stay as written (rules 8d and 15): there a State cell's pointer
# is checked as any other cell's.
STATE_POINTER_FROM = (1, 60)
_STATE_POINTER = re.compile(r"([^;]+); (See ### .*)", re.S)


def amendment_rules_from(record, since=AMENDMENT_RULES_FROM):
    """Give the time from which Record format rule 8 a and c apply.

    With since (a rules version), the same for that version: from 2.4.0 the
    State cell pointer of AIUPR-1.60 uses it (STATE_POINTER_FROM).

    Rule 8d: amendments written before the record switched to AIUPR-1.41
    stay as written. The switch is the Date of the first Changelog row whose
    Change names AIUPR-1.41 or a later version. [A] a record that names
    AIUPR-1.41 or later but has no such row is taken as written under it
    from the start, so every amendment is checked.

    Args:
        record: A Record.

    Returns:
        None when the record names a rules version before AIUPR-1.41 or
        none; "" when every amendment is checked; otherwise the switch time
        as "YYYY-MM-DD HH:MM".
    """
    version = format_rules_version(record)
    if version is None or version < since:
        return None
    switches = []
    for section, table in record.tables():
        if section.name != "Changelog" or not table.header:
            continue
        names = [visible_text(cell).strip().casefold() for cell in table.header]
        if "date" not in names or "change" not in names:
            continue
        date_at, change_at = names.index("date"), names.index("change")
        for row in table.rows:
            if len(row.cells) <= max(date_at, change_at):
                continue
            named = [(int(major), int(minor)) for major, minor in _RULES_VERSION.findall(row.cells[change_at])]
            found = _FULL_TIME.match(visible_text(row.cells[date_at]).strip())
            if found and any(number >= since for number in named):
                switches.append(_time_key(found.group(1), found.group(2), found.group(3)))
    return min(switches) if switches else ""


def _words(text):
    """The different words of a text, in small letters."""
    return set(_WORD.findall(visible_text(text).casefold()))


def _partial_reason(old, new):
    """Say why new may not be the complete value that replaces old, or ""."""
    old_text, new_text = visible_text(old).strip(), visible_text(new).strip()
    if len(old_text) >= PARTIAL_MIN_CHARS and len(new_text) < PARTIAL_SHORTER * len(old_text):
        return "it has %d characters, the value it replaces %d" % (len(new_text), len(old_text))
    old_words = _words(old_text)
    if len(old_words) >= PARTIAL_MIN_WORDS:
        kept = len(old_words & _words(new_text))
        if kept < PARTIAL_KEPT * len(old_words):
            return "it keeps %d of the %d words of the value it replaces" % (kept, len(old_words))
    return ""


def _cell_amendments(record):
    """List every amendment in a table cell, with what it replaces.

    Code spans are blanked first, so a quoted example is not an amendment;
    the texts are then taken from the cell as written, so a code span in
    them is kept (_split_keeping_code).

    Returns:
        A list of (line, column heading, Amendment, the value it replaces),
        in file order. The value replaced follows rule 8d: an amendment
        written before the switch (amendment_rules_from) adds to the value,
        one written from the switch on replaces it.
    """
    start = amendment_rules_from(record)
    found = []
    if start is None:
        return found
    for _section, table in record.tables():
        names = [visible_text(cell).strip() for cell in table.header]
        for row in table.rows:
            for column, cell in enumerate(row.cells):
                original, amendments = _split_keeping_code(cell)
                value = original.strip()
                for amendment in amendments:
                    text = amendment.text.strip()
                    if amendment.key and amendment.key >= start:
                        found.append((row.line, names[column] if column < len(names) else "", amendment, value))
                        value = text
                    else:
                        value = (value + " " + text).strip()
    return found


def _split_keeping_code(cell):
    """Cut a cell into its original text and its amendments, as
    split_amendments does, but with the texts as written in the cell.

    Amendments are found with code spans blanked (_without_code), so an
    amendment form quoted in a code span is not one. Blanking keeps every
    position, so the texts are cut from the cell itself. The pattern's
    trailing spaces can reach into a blanked code span right after the
    colon; the text starts after the spaces that are spaces in the cell.

    Returns:
        (original, list of Amendment).
    """
    blank = _without_code(cell)
    matches = list(_AMENDED.finditer(blank))
    if not matches:
        return cell, []
    amendments = []
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(cell)
        begin = match.end()
        while begin > match.start() and blank[begin - 1] in " \t":
            begin -= 1
        while begin < end and cell[begin] in " \t":
            begin += 1
        when = match.group(1).strip()
        found = _FULL_TIME.search(when)
        key = _time_key(found.group(1), found.group(2), found.group(3)) if found else ""
        amendments.append(Amendment(cell[match.start():begin], when, (match.group(2) or "").strip(), key,
                                    cell[begin:end]))
    return cell[:matches[0].start()], amendments


def partial_amendments(record):
    """List amendments that may not hold their cell's complete value
    (Record format rule 8a), for a person to look at.

    Only amendments from the record's switch to AIUPR-1.41 on are read
    (rule 8d), and not those in a state column or those that point to a
    notes block (rule 8c). A value can rightly get shorter, so these are
    warnings, never findings (Rotary_Table REQ-001).

    Args:
        record: A Record.

    Returns:
        A list of (line, text), in file order.
    """
    warnings = []
    for line, column, amendment, old in _cell_amendments(record):
        new = amendment.text.strip()
        if column.casefold() in PARTIAL_SKIP_COLUMNS or _SEE_NOTES.match(new):
            continue
        if _LINE_POINTER.fullmatch(visible_text(new).strip()):
            warnings.append((line, "the amendment of %s in the %s cell is only a pointer to a line (\"%s\"), not the "
                                   "complete value (Record format rule 8a); the one pointer form is rule 8c's "
                                   "\"See ### <ID> notes, amendment of YYYY-MM-DD HH:MM\"; check it"
                             % (amendment.when, column or "unnamed", visible_text(new).strip())))
            continue
        reason = _partial_reason(old, new)
        if reason:
            warnings.append((line, "the amendment of %s in the %s cell may not hold the complete value (Record "
                                   "format rule 8a): %s; check it" % (amendment.when, column or "unnamed", reason)))
    return warnings


def _state_cells(record, ledgers, template):
    """Map (row line, column heading) to its Ledger for every State cell of
    the ledgers' tables, found as _ledger_findings finds them."""
    cells = {}
    by_section = dict((ledger.section, ledger) for ledger in ledgers)
    for section in record.sections(level=2):
        ledger = by_section.get(section.title)
        if ledger is None or not ledger.state_column:
            continue
        for table in _ledger_tables(section, ledger, template):
            names = [visible_text(cell).strip() for cell in table.header]
            if ledger.state_column in names:
                for row in table.rows:
                    cells[(row.line, ledger.state_column)] = ledger
    return cells


def _is_state_word(text, ledger):
    """True when text is exactly one of the ledger's state words."""
    text = visible_text(text).strip()
    for word in ledger.states:
        if word == "Superseded":
            if re.fullmatch(r"Superseded by %s[0-9]+" % re.escape(ledger.prefix), text):
                return True
        elif text == word:
            return True
    return False


def _starts_with_word(text, word):
    """True when text starts with word, not followed by a letter."""
    text = visible_text(text).strip()
    return text.startswith(word) and not text[len(word):len(word) + 1].isalpha()


def _see_notes_findings(record, ledgers=(), template=False):
    """Check amendments that point to a notes block (Record format rule 8c):
    the text is exactly "See ### <ID> notes, amendment of YYYY-MM-DD HH:MM",
    the block exists and holds an amendment with that date and time. Only
    amendments from the record's switch to AIUPR-1.41 on (rule 8d).

    In a State cell of one of ledgers (AIUPR-1.60; AIUPR_Rules REQ-002), for
    an amendment from the record's switch to AIUPR-1.60 on, the pointer is
    "<state word>; See ### ...": the word is one of the ledger's state words
    and the value in the block starts with it. Any other text there that
    holds "See ###" outside a code span is a finding."""
    blocks = {}
    for section in record.sections(level=3):
        if _NOTES_HEADING.fullmatch(section.title.strip()):
            blocks.setdefault(section.title.strip(), section)
    state_from = amendment_rules_from(record, STATE_POINTER_FROM)
    state_cells = _state_cells(record, ledgers, template) if ledgers and state_from is not None else {}
    findings = []
    for line, column, amendment, _old in _cell_amendments(record):
        text = amendment.text.strip()
        ledger = (state_cells.get((line, column))
                  if state_cells and amendment.key and amendment.key >= state_from else None)
        word = None
        if ledger is not None:
            if "See ###" not in _without_code(text):
                continue
            pointer = _STATE_POINTER.fullmatch(text)
            if not pointer or not _is_state_word(pointer.group(1), ledger):
                findings.append(Finding(FINDING_AMENDMENT, line, 'the amendment of %s in the %s cell points to a '
                                        'notes block, but its text is not exactly "<state word>; See ### <ID> notes, '
                                        'amendment of YYYY-MM-DD HH:MM" with one of the state words: %s (Record '
                                        'format rule 8c)' % (amendment.when, column, ", ".join(ledger.states))))
                continue
            word = visible_text(pointer.group(1)).strip()
            text = pointer.group(2).strip()
        elif not _SEE_NOTES.match(text):
            continue
        form = _SEE_NOTES_FORM.fullmatch(text)
        if not form:
            findings.append(Finding(FINDING_AMENDMENT, line, 'the amendment of %s points to a notes block, but its '
                                    'text is not exactly "See ### <ID> notes, amendment of YYYY-MM-DD HH:MM" (Record '
                                    'format rule 8c)' % amendment.when))
            continue
        heading = "%s notes" % form.group(1)
        block = blocks.get(heading)
        if block is None:
            findings.append(Finding(FINDING_AMENDMENT, line, "the amendment of %s points to ### %s, which the record "
                                    "doesn't have (Record format rule 8c)" % (amendment.when, heading)))
            continue
        marker = "**Amended %s**" % form.group(2)
        if not any(marker in record.lines[number - 1] for number in range(block.line, block.last_line + 1)):
            findings.append(Finding(FINDING_AMENDMENT, line, "the amendment of %s points to ### %s, which holds no "
                                    "amendment of %s (Record format rule 8c)"
                                    % (amendment.when, heading, form.group(2))))
            continue
        if word is not None:
            value = notes_value(record, blocks, form.group(1), form.group(2))
            if value is None or not _starts_with_word(value, word):
                findings.append(Finding(FINDING_AMENDMENT, line, 'the amendment of %s in the %s cell starts with "%s", '
                                        "but the value under ### %s, amendment of %s, does not (Record format "
                                        "rule 8c)" % (amendment.when, column, word, heading, form.group(2))))
    return findings


def _versions_findings(record):
    """Check the Current versions table, its values and, when the record was
    read from a folder, each row against the file beside it (Record format
    rules 6, 11 and 14)."""
    findings = []
    for section in record.sections(level=2):
        if section.title != "Current versions":
            continue
        table = next((block for block in section.blocks if block.kind == KIND_TABLE), None)
        if table is None:
            continue
        names = tuple(visible_text(cell).strip() for cell in table.header)
        if names != CURRENT_VERSIONS_COLUMNS:
            findings.append(Finding(FINDING_COLUMNS, table.first_line, "Current versions columns are not: %s"
                                    % ", ".join(CURRENT_VERSIONS_COLUMNS)))
            continue
        folder = os.path.dirname(record.path) if record.path and "::" not in record.path else None
        for row in table.rows:
            if len(row.cells) != 4:
                continue
            spans = _CODE_SPAN.findall(row.cells[0])
            name = spans[0][1] if spans else visible_text(row.cells[0]).strip()
            size, sha = row.cells[2].strip(), row.cells[3].strip()
            if size == "none" and sha.startswith("none"):
                continue   # the record itself: a file can't hold its own hash
            if not size.isdigit():
                findings.append(Finding(FINDING_VERSIONS, row.line, '%s: the size "%s" is not whole bytes' % (name, size)))
            if not _SHA256_CELL.fullmatch(sha):
                findings.append(Finding(FINDING_VERSIONS, row.line, "%s: the SHA-256 is not 64 lowercase hex characters "
                                        "in a code span" % name))
                continue
            if folder is None:
                continue
            path = os.path.join(folder, *name.split("/"))
            if not os.path.isfile(path):
                findings.append(Finding(FINDING_VERSIONS, row.line, "%s is not beside the record; not compared" % name))
                continue
            with open(path, "rb") as handle:
                data = handle.read()
            if size.isdigit() and int(size) != len(data) or hashlib.sha256(data).hexdigest() != sha.strip("`"):
                findings.append(Finding(FINDING_VERSIONS, row.line, "%s: the file beside the record is %d bytes, "
                                        "SHA-256 %s; the row does not match" % (name, len(data),
                                                                                hashlib.sha256(data).hexdigest())))
    return findings


def _encoding_findings(record):
    """Check the encoding (Record format rule 12)."""
    findings = []
    if record.bom:
        findings.append(Finding(FINDING_ENCODING, 1, "the file starts with a byte-order mark"))
    if record.line_ending not in ("LF", "none"):
        findings.append(Finding(FINDING_ENCODING, 1, "line ends are %s, not LF" % record.line_ending))
    if record.decode_errors:
        findings.append(Finding(FINDING_ENCODING, 1, "%d bytes are not UTF-8" % record.decode_errors))
    return findings


def template_version(record):
    """Give the value of the "Template" key in a record's Record header.

    Args:
        record: A Record.

    Returns:
        The value as written, for example "TPL-1.0"; "" when the key is
        there with no value; None when the Record header has no such key,
        which means the record was not built from the template.
    """
    for section, table in record.tables():
        if section.name != "Record header":
            continue
        for row in table.rows:
            if row.cells and visible_text(row.cells[0]).strip() == TEMPLATE_KEY:
                return visible_text(row.cells[1]).strip() if len(row.cells) > 1 else ""
        return None
    return None


def _first_cell(row):
    """Return a row's first cell as a reader sees it."""
    return visible_text(row.cells[0]).strip() if row.cells else ""


def _id_number(record_id, prefix):
    """Return the number of an ID with this prefix ("UPD-118" gives 118), or
    None when the ID has another prefix or form."""
    found = re.fullmatch(re.escape(prefix) + r"([0-9]+)", record_id)
    return int(found.group(1)) if found else None


def _converted_rows(record, archive=None):
    """Find the rows that a "Converted" line above their ledger marks as
    written before AIUPR-1.33 (Record format rule 15b).

    A converted ledger had its ID and Date columns added; the line names an
    ID, and the rows before that ID are exempt from rules 7 (state) and 9
    (dates and times). The named ID is read three ways (AIUPR_Scripts
    UPD-010):
      - defined in the ledger's own table: the rows before it, in file order;
      - defined in the record's archive: the rows with a lower number;
      - defined nowhere, and its number higher than every ID with that
        prefix in the record and the archive (the next ID still to be used
        when every row was old): every row.
    Any other named ID is a finding. Only a comment directly under a
    ledger's ## heading counts; a grouped ledger (Hardware) has its rows in
    the tables under its ### group headings (UPD-012). A "Converted" comment
    under a section that is not a ledger (for example Sources) is not this
    line and is not checked (UPD-012).

    Args:
        record: A Record.
        archive: The record's archive as a Record, or None.

    Returns:
        (lines, findings): the line numbers of the exempt rows, and a Finding
        for each "Converted" line that is not in the fixed form, or names an
        ID that is none of the three above.
    """
    lines = set()
    findings = []
    ledgers = dict((ledger.section, ledger) for ledger in TEMPLATE_LEDGERS)
    archived = id_index(archive) if archive is not None else {}
    used = list(id_index(record)) + list(archived)
    for section in record.sections(level=2):
        ledger = ledgers.get(section.title)
        if ledger is None:
            continue
        marker = None
        for block in section.blocks:
            if block.kind == KIND_COMMENT and "Converted" in " ".join(block.lines):
                found = _CONVERTED.fullmatch(" ".join(line.strip() for line in block.lines))
                if found:
                    marker = (found.group(1), block.first_line)
                else:
                    findings.append(Finding(FINDING_TEMPLATE, block.first_line, "the Converted line is not <!-- Converted "
                                            "YYYY-MM-DD HH:MM by <AI name> (<model>); rows before <ID> are pre-1.33 -->"))
            elif block.kind == KIND_TABLE:
                break
        if marker is None:
            continue
        named, marker_line = marker
        rows = [row for table in _ledger_tables(section, ledger, True) for row in table.rows]
        firsts = [_first_cell(row) for row in rows]
        number = _id_number(named, ledger.prefix)
        if named in firsts:
            lines.update(row.line for row in rows[:firsts.index(named)])
        elif number is not None and named in archived:
            lines.update(row.line for row in rows
                         if _id_number(_first_cell(row), ledger.prefix) is not None
                         and _id_number(_first_cell(row), ledger.prefix) < number)
        elif number is not None and all(n is None or n < number for n in
                                        (_id_number(record_id, ledger.prefix) for record_id in used)):
            lines.update(row.line for row in rows)
        else:
            findings.append(Finding(FINDING_TEMPLATE, marker_line, "the Converted line names %s, which is not defined "
                                    "in the table under it or in the archive, and is not higher than every %s ID used"
                                    % (named, ledger.prefix)))
    return lines, findings


def _section_text_lines(record, section):
    """Return the lines of a section, sub-sections included, without its
    heading line."""
    return record.lines[section.line:section.last_line]


def _is_none_line(block):
    """True when a paragraph block is the one line "None."."""
    return block.kind == KIND_PARAGRAPH and [line.strip() for line in block.lines] == ["None."]


def _template_header_findings(record):
    """Check the Template value and the Rules source form."""
    findings = []
    for section, table in record.tables():
        if section.name != "Record header":
            continue
        for row in table.rows:
            key = _first_cell(row)
            value = row.cells[1].strip() if len(row.cells) > 1 else ""
            if key == TEMPLATE_KEY and not _TEMPLATE_VALUE.fullmatch(visible_text(value).strip()):
                findings.append(Finding(FINDING_TEMPLATE, row.line, 'the Template value "%s" is not TPL-<major>.<minor>'
                                        % visible_text(value).strip()[:40]))
            if key == "Rules source" and not any(form.fullmatch(value) for form in _RULES_SOURCE_FORMS):
                findings.append(Finding(FINDING_TEMPLATE, row.line, "the Rules source is not one of: GitHub `<last-change "
                                        "commit>`, SHA-256 `<hash>`; GitHub main `<commit>` (last change not checked), "
                                        "SHA-256 `<hash>`; Attached `<file>`, SHA-256 `<hash>`"))
        break
    return findings


def _tests_to_do_findings(record, sections, section):
    """Check the Tests to do section: one table with its columns or the line
    "None.", and every update item that is Applied and not yet Verified is
    named in it."""
    findings = []
    text = "\n".join(_section_text_lines(record, section))
    tables = section.tables()
    if tables:
        if tuple(visible_text(cell).strip() for cell in tables[0].header) != TESTS_TO_DO_COLUMNS:
            findings.append(Finding(FINDING_COLUMNS, tables[0].first_line,
                                    "Tests to do columns are not: %s" % ", ".join(TESTS_TO_DO_COLUMNS)))
    elif "None." not in [line.strip() for line in text.split("\n")]:
        findings.append(Finding(FINDING_COLUMNS, section.line, 'Tests to do is not one table or the line "None."'))
    update_list = sections.get("Update list")
    for table in (update_list.tables()[:1] if update_list is not None else []):
        names = [visible_text(cell).strip() for cell in table.header]
        if "ID" not in names or "State" not in names:
            continue
        for row in table.rows:
            if len(row.cells) <= max(names.index("ID"), names.index("State")):
                continue
            original, amendments = split_amendments(row.cells[names.index("State")])
            state = visible_text(amendments[-1].text if amendments else original).strip()
            item = visible_text(row.cells[names.index("ID")]).strip()
            if state.startswith("Applied") and not re.search(r"(?<![\w-])%s(?![\w-])" % re.escape(item), text):
                findings.append(Finding(FINDING_TEMPLATE, row.line, "%s is Applied and not yet Verified, but Tests to do "
                                        "does not name it" % item))
    return findings


def _template_section_findings(record, sections):
    """Check the sections that have a fixed shape but are not ledgers:
    Contents, Current state, the Brief, Sources and the Addendum."""
    findings = []
    section = sections.get("Contents")
    if section is not None:
        tables = section.tables()
        if not tables or tuple(visible_text(cell).strip() for cell in tables[0].header) != CONTENTS_COLUMNS:
            findings.append(Finding(FINDING_COLUMNS, tables[0].first_line if tables else section.line,
                                    "Contents columns are not: %s" % ", ".join(CONTENTS_COLUMNS)))
    section = sections.get("Current state")
    if section is not None:
        count = sum(1 for line in _section_text_lines(record, section) if "Next action:" in line)
        if count != 1:
            findings.append(Finding(FINDING_TEMPLATE, section.line, 'Current state has %d "Next action:" lines; '
                                    "exactly one" % count))
    section = sections.get("Tests to do")
    if section is not None:
        findings.extend(_tests_to_do_findings(record, sections, section))
    section = sections.get("Brief and project rules")
    if section is not None:
        tables = section.tables()
        if not tables or tuple(visible_text(cell).strip() for cell in tables[0].header) != BRIEF_COLUMNS:
            findings.append(Finding(FINDING_COLUMNS, tables[0].first_line if tables else section.line,
                                    "the Brief is not one table with the columns: %s" % ", ".join(BRIEF_COLUMNS)))
        else:
            table = tables[0]
            if [_first_cell(row) for row in table.rows] != [str(number) for number in range(1, BRIEF_ROWS + 1)]:
                findings.append(Finding(FINDING_TEMPLATE, table.first_line, "the Brief rows are not numbered 1 to %d"
                                        % BRIEF_ROWS))
            for row in table.rows:
                if _first_cell(row) != str(BRIEF_SAFETY_ROW) or len(row.cells) < 3:
                    continue
                answer = visible_text(split_amendments(row.cells[2])[0]).strip()
                if "Safety notes" in sections and answer != BRIEF_SAFETY_POINTER:
                    findings.append(Finding(FINDING_TEMPLATE, row.line, 'Brief item %d is not "%s", though the record '
                                            "has a Safety notes section" % (BRIEF_SAFETY_ROW, BRIEF_SAFETY_POINTER)))
                if "Safety notes" not in sections and BRIEF_SAFETY_POINTER in answer:
                    findings.append(Finding(FINDING_TEMPLATE, row.line, 'Brief item %d says "%s", but the record has no '
                                            "Safety notes section" % (BRIEF_SAFETY_ROW, BRIEF_SAFETY_POINTER)))
    section = sections.get("Sources")
    if section is not None:
        tables = section.tables()
        if len(tables) > 1:
            findings.append(Finding(FINDING_ONE_TABLE, tables[1].first_line, "a second table under ## Sources"))
        if not tables:
            if not any(_is_none_line(block) for block in section.blocks):
                findings.append(Finding(FINDING_COLUMNS, section.line, "Sources is not one table with the columns: %s"
                                        % ", ".join(SOURCES_COLUMNS)))
        elif tuple(visible_text(cell).strip() for cell in tables[0].header) != SOURCES_COLUMNS:
            findings.append(Finding(FINDING_COLUMNS, tables[0].first_line, "Sources columns are not: %s"
                                    % ", ".join(SOURCES_COLUMNS)))
        else:
            for row in tables[0].rows:
                sha = row.cells[2].strip() if len(row.cells) > 2 else ""
                if sha != "none" and not _SHA256_CELL.fullmatch(sha):
                    findings.append(Finding(FINDING_TEMPLATE, row.line, 'the Sources SHA-256 is not "none" or 64 '
                                            "lowercase hex characters in a code span"))
    section = sections.get("Addendum")
    if section is not None:
        first = next((line.strip() for line in _section_text_lines(record, section) if line.strip()), "")
        if first != "None." and not _ADDENDUM_VERSION.fullmatch(first):
            findings.append(Finding(FINDING_TEMPLATE, section.line, 'the first line under ## Addendum is not '
                                    '"Version: A-<major>.<minor>"'))
    return findings


def _ledger_shape_findings(record, sections):
    """Check how each ledger section is laid out: one table, rows in ID
    order, nothing but the table and its notes blocks, and the PCB blocks."""
    findings = []
    defined = id_index(record)
    for ledger in TEMPLATE_LEDGERS:
        section = sections.get(ledger.section)
        if section is None:
            continue
        direct = section.tables()
        groups = [child for child in section.children
                  if ledger.section == GROUPED_LEDGER and not _NOTES_HEADING.fullmatch(child.title)]
        if len(direct) > 1:
            findings.append(Finding(FINDING_ONE_TABLE, direct[1].first_line, "a second table under ## %s" % ledger.section))
        if direct and any(child.tables() for child in groups):
            findings.append(Finding(FINDING_ONE_TABLE, direct[0].first_line, "## %s has a table under its heading and "
                                    "group tables; use one or the other" % ledger.section))
        for child in groups:
            if len(child.tables()) != 1:
                findings.append(Finding(FINDING_ONE_TABLE, child.line, '"### %s" holds %d tables; a group holds one'
                                        % (child.title, len(child.tables()))))
        tables = _ledger_tables(section, ledger, True)
        for table in tables:
            if not table.rows:
                findings.append(Finding(FINDING_TEMPLATE, table.first_line, '## %s has a table with no rows; an empty '
                                        'section is the one line "None."' % ledger.section))
        # Rows in ID order, across group tables too.
        last = 0
        for table in tables:
            for row in table.rows:
                found = re.fullmatch(re.escape(ledger.prefix) + r"([0-9]+)", _first_cell(row))
                if not found:
                    continue
                if int(found.group(1)) <= last:
                    findings.append(Finding(FINDING_ID_ORDER, row.line, "%s comes after a row with a higher or equal "
                                            "number" % _first_cell(row)))
                last = max(last, int(found.group(1)))
        # Nothing under the heading but comments, the table, or "None.".
        for block in section.blocks:
            if block.kind in (KIND_BLANK, KIND_COMMENT, KIND_TABLE, KIND_LOOSE) or (_is_none_line(block) and not direct):
                continue
            findings.append(Finding(FINDING_NOTES, block.first_line, "text under ## %s that is not its table; an "
                                    "amendment goes in its own row, and long text in a ### <ID> notes block"
                                    % ledger.section))
        # The ### blocks: notes blocks in ID order, then (PCB boards) the board blocks.
        last_note, last_board, board_seen = 0, 0, False
        for child in section.children:
            if child in groups:
                continue
            board = _PCB_BLOCK_HEADING.fullmatch(child.title) if ledger.section == BLOCK_LEDGER else None
            note = _NOTES_HEADING.fullmatch(child.title)
            if board:
                board_seen = True
                number = int(board.group(1)[len(ledger.prefix):])
                if board.group(1) not in defined:
                    findings.append(Finding(FINDING_NOTES, child.line, "%s has a block but no row in the index table"
                                            % board.group(1)))
                if number <= last_board:
                    findings.append(Finding(FINDING_ID_ORDER, child.line, "the block of %s is out of ID order"
                                            % board.group(1)))
                last_board = max(last_board, number)
                tables_in = child.tables()
                items = [_first_cell(row) for row in tables_in[0].rows] if tables_in else []
                if (len(tables_in) != 1 or tuple(visible_text(cell).strip() for cell in tables_in[0].header)
                        != PCB_BLOCK_COLUMNS or tuple(items) != PCB_BLOCK_ITEMS):
                    findings.append(Finding(FINDING_TEMPLATE, child.line, "the block of %s is not one Item | Value table "
                                            "with the rows: %s" % (board.group(1), ", ".join(PCB_BLOCK_ITEMS))))
            elif note:
                record_id = note.group(1)
                digits = re.fullmatch(re.escape(ledger.prefix) + r"([0-9]+)", record_id)
                if not digits or record_id not in defined:
                    findings.append(Finding(FINDING_NOTES, child.line, '"### %s" is under ## %s, which does not define %s'
                                            % (child.title, ledger.section, record_id)))
                    continue
                if board_seen:
                    findings.append(Finding(FINDING_NOTES, child.line, '"### %s" comes after a board block; notes blocks '
                                            "come first" % child.title))
                if int(digits.group(1)) <= last_note:
                    findings.append(Finding(FINDING_ID_ORDER, child.line, '"### %s" is out of ID order' % child.title))
                last_note = max(last_note, int(digits.group(1)))
            else:
                findings.append(Finding(FINDING_NOTES, child.line, '"### %s" under ## %s is not "### <ID> notes"%s'
                                        % (child.title, ledger.section,
                                           ' or "### PCB-nnn: <name>"' if ledger.section == BLOCK_LEDGER else "")))
    return findings


def _ledger_cell_findings(record, sections):
    """Check the cells that only the template's ledgers have: Level,
    Disposition and UPD in Review findings, and the reason of an image that
    is out of date."""
    findings = []
    section = sections.get("Review findings")
    for table in (section.tables()[:1] if section is not None else []):
        names = [visible_text(cell).strip() for cell in table.header]
        for row in table.rows:
            cells = dict((name, row.cells[index].strip()) for index, name in enumerate(names) if index < len(row.cells))
            if "Level" in cells and not re.fullmatch(r"L[0-5]", visible_text(cells["Level"]).strip()):
                findings.append(Finding(FINDING_TEMPLATE, row.line, 'the Level "%s" is not L0 to L5'
                                        % visible_text(cells["Level"])[:20]))
            if "Disposition" in cells and not visible_text(cells["Disposition"]).strip().startswith(REVIEW_DISPOSITIONS):
                findings.append(Finding(FINDING_TEMPLATE, row.line, "the Disposition does not start with one of: %s"
                                        % ", ".join(sorted(REVIEW_DISPOSITIONS))))
            if "UPD" in cells and not re.fullmatch(r"none|UPD-[0-9]{3,}(?:, UPD-[0-9]{3,})*", visible_text(cells["UPD"]).strip()):
                findings.append(Finding(FINDING_TEMPLATE, row.line, 'the UPD cell is not "none" or UPD-NNN'))
    section = sections.get("Images and drawings")
    for table in (section.tables()[:1] if section is not None else []):
        names = [visible_text(cell).strip() for cell in table.header]
        if "State" not in names:
            continue
        for row in table.rows:
            if names.index("State") >= len(row.cells):
                continue
            original, amendments = split_amendments(row.cells[names.index("State")])
            for text in [original] + [amendment.text for amendment in amendments]:
                shown = visible_text(text).strip()
                if shown.startswith("Out of date") and not re.search(r"(?<![\w-])D-[0-9]{3,}(?![\w-])", shown):
                    findings.append(Finding(FINDING_TEMPLATE, row.line, '"Out of date" does not give the reason and '
                                            "the decision ID (D-NNN)"))
    return findings


def _round_and_size_findings(record, sections):
    """Check round closing, long cells and the size triggers."""
    findings = []
    listed = []
    section = sections.get("Current versions")
    for table in (section.tables()[:1] if section is not None else []):
        for row in table.rows:
            spans = _CODE_SPAN.findall(row.cells[0]) if row.cells else []
            listed.append((spans[0][1] if spans else _first_cell(row), row.line))
    # Round closing: the Changelog names each review, Disagree or Response
    # file that Current versions lists. The Request ledger is not searched
    # for the file name ([V] the owner's answer of 2026-12-01, kept in the
    # Decisions of PROJECT_AIUPR_Template_Proposal.md).
    changelog = sections.get("Changelog")
    changelog_text = "\n".join(_section_text_lines(record, changelog)) if changelog is not None else ""
    for name, line in listed:
        if _ROUND_FILE.search(name) and name not in changelog_text:
            findings.append(Finding(FINDING_ROUND, line, "%s is in Current versions, but no Changelog row names it" % name))
    for _section, table in record.tables():
        for row in table.rows:
            for cell in row.cells:
                if len(cell) > LONG_CELL_CHARS:
                    findings.append(Finding(FINDING_LONG_CELL, row.line, "a cell of %d characters; keep a short summary "
                                            "and put the detail in a ### <ID> notes block" % len(cell)))
    archive = any(_ARCHIVE_NAME.fullmatch(os.path.basename(name)) for name, _line in listed)
    if (record.size >= CONTENTS_FROM_BYTES or archive) and "Contents" not in sections:
        findings.append(Finding(FINDING_SIZE, 1, "## Contents is missing; it is required %s"
                                % ("because the record has an archive" if archive
                                   else "from %d bytes (the record is %d)" % (CONTENTS_FROM_BYTES, record.size))))
    if record.size >= ARCHIVE_FROM_BYTES:
        findings.append(Finding(FINDING_SIZE, 1, "the record is %d bytes; from %d it is due for archiving"
                                % (record.size, ARCHIVE_FROM_BYTES)))
    return findings


# ---------------------------------------------------------------------------
# Hardware rows (Record format rule 4b), shared with hardware_build.py
# ---------------------------------------------------------------------------

_PART_SPAN = re.compile(r"([^`]*\S) `([^`]+)`")
_SHOP_SPAN = re.compile(r"`([^`]*)`")
_8C_POINTER = re.compile(r"See ### (%s) notes, amendment of ([0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2})"
                         % ID_PATTERN)
_MOVED_MARK = re.compile(r"\s*\*\*Moved\s+[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}\*\*\s*by\s+.+?\s+to\s+### "
                         r"%s notes\s*$" % ID_PATTERN)
_NOTES_BLOCK_START = re.compile(r"\*\*(?:Amended|Moved)\s+[0-9]{4}-[0-9]{2}-[0-9]{2}")


def template_ledgers_for(version):
    """Return the template's ledgers for the rules version a record names:
    TEMPLATE_LEDGERS, with "Have but Waiting" a Hardware state word from
    HARDWARE_1_50_FROM on."""
    if version is None or version < HARDWARE_1_50_FROM:
        return TEMPLATE_LEDGERS
    return tuple(Ledger(ledger.section, ledger.prefix, ledger.columns, ledger.state_column, HARDWARE_STATES_1_50,
                        ledger.text_column) if ledger.section == "Hardware" else ledger
                 for ledger in TEMPLATE_LEDGERS)


def split_maker_part(value):
    """Cut a rule 4b Maker / part number value.

    Returns:
        (maker, part number, True) for "<maker> `<part number>`" (AIUPR-1.50);
        (maker, part number, False) for a plain part number, cut at the last
        space, as a row written under AIUPR-1.48 or 1.49 may still hold;
        None when it can't be cut.
    """
    value = value.strip()
    found = _PART_SPAN.fullmatch(value)
    if found and found.group(1).strip():
        return found.group(1).strip(), found.group(2), True
    if "`" in value or " " not in value:
        return None
    maker, part = value.rsplit(" ", 1)
    return (maker.strip(), part, False) if maker.strip() and part else None


def split_shop(value):
    """Cut a rule 4b Source value into its Shop part and the rest.

    Returns:
        (list of (shop, item number, URL), the text after the Shop part's
        "; ", or ""), or None when the value doesn't start with a Shop part
        that follows rule 4b.
    """
    if not value.startswith("Shop: "):
        return None
    rest = value[len("Shop: "):]
    if rest == "none" or rest.startswith("none; "):
        return [], rest[len("none; "):] if rest.startswith("none; ") else ""
    items, at = [], 0
    while True:
        span = _SHOP_SPAN.match(rest, at)
        if not span:
            return None
        fields = span.group(1).split("; ")
        if len(fields) != 3 or any(not part.strip() for part in fields):
            return None
        items.append(tuple(part.strip() for part in fields))
        at = span.end()
        if rest.startswith(", `", at):
            at += 2
            continue
        break
    tail = rest[at:]
    if tail == "":
        return items, ""
    if tail.startswith("; "):
        return items, tail[2:]
    return None


def _split_cell_keys(cell):
    """Cut a cell into its original text and (key, text) per amendment,
    keeping code spans as written (an amendment inside a code span is an
    example)."""
    blank = _without_code(cell)
    matches = list(_AMENDED.finditer(blank))
    if not matches:
        return cell, []
    parts = []
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(cell)
        begin = match.end()
        while begin > match.start() and blank[begin - 1] in " \t":
            begin -= 1
        while begin < end and cell[begin] in " \t":
            begin += 1
        found = _FULL_TIME.search(match.group(1))
        key = _time_key(found.group(1), found.group(2), found.group(3)) if found else ""
        parts.append((key, cell[begin:end]))
    return cell[:matches[0].start()], parts


def current_cell_value(cell, start):
    """Return a cell's current value (Record format rules 8b and 8d); start is
    amendment_rules_from(record). The same reading as current_view_build.py
    1.0.0 and hardware_build.py 1.2.0."""
    original, parts = _split_cell_keys(cell)
    value = original.strip()
    for key, text in parts:
        text = text.strip()
        if start is not None and key and key >= start:
            value = text
        else:
            value = (value + " " + text).strip()
    return value


def current_cell_state(cell):
    """Return a State cell's current state: its last amendment's text, or its
    original text (rule 7)."""
    original, parts = _split_cell_keys(cell)
    return (parts[-1][1] if parts else original).strip()


def notes_blocks(record):
    """Map "<name> notes" to its ### section, for every ### heading that ends
    with " notes" (rule 8c names "<ID> notes"; a plain pointer may name any)."""
    blocks = {}
    for section in record.sections(level=3):
        title = section.title.strip()
        if title.endswith(" notes"):
            blocks.setdefault(title, section)
    return blocks


def notes_value(record, blocks, notes_id, when):
    """Return the complete value a rule 8c pointer names, or None when it
    isn't there."""
    block = blocks.get("%s notes" % notes_id)
    if block is None:
        return None
    marker = "**Amended %s**" % when
    lines = record.lines[block.line:block.last_line]
    for index, line in enumerate(lines):
        at = line.find(marker)
        if at < 0:
            continue
        rest = line[at + len(marker):]
        found = re.match(r"\s*by\s+[^:\n]+?\s*:[ \t]*|\s*:[ \t]*", rest)
        first = rest[found.end():] if found else rest
        body = [first]
        for later in lines[index + 1:]:
            if _NOTES_BLOCK_START.match(later.strip()) or later.startswith("#"):
                break
            body.append(later)
        while body and not body[-1].strip():
            body.pop()
        return "\n".join(body).strip()
    return None


def hardware_cell_value(record, blocks, start, cell, state=False):
    """Return (current value, the rule 8c pointer as written or "", found):
    the cell's current value with a "**Moved ...**" mark taken off and an 8c
    pointer followed (with state, also "<state word>; See ### ...", AIUPR-1.60);
    found is False when the pointer names an amendment that isn't there
    (the value is then the pointer as written)."""
    value = current_cell_state(cell) if state else current_cell_value(cell, start)
    value = _MOVED_MARK.sub("", value).strip()
    pointer = _8C_POINTER.fullmatch(value)
    if pointer is None and state:
        # AIUPR-1.60 rule 8c: "<state word>; See ### ..." (AIUPR_Rules REQ-002)
        prefixed = _STATE_POINTER.fullmatch(value)
        pointer = _8C_POINTER.fullmatch(prefixed.group(2).strip()) if prefixed else None
    if not pointer:
        return value, "", True
    found = notes_value(record, blocks, pointer.group(1), pointer.group(2))
    return (value, value, False) if found is None else (found, value, True)


def changelog_times(record):
    """Return [(Changelog ID, "YYYY-MM-DD HH:MM" or "")] in the order written."""
    rows = []
    section = next((s for s in record.sections(level=2) if s.title == "Changelog"), None)
    for table in (section.tables()[:1] if section is not None else []):
        names = [visible_text(cell).strip() for cell in table.header]
        if "Date" not in names:
            continue
        for row in table.rows:
            if not row.cells or names.index("Date") >= len(row.cells):
                continue
            found = _FULL_TIME.match(visible_text(row.cells[names.index("Date")]).strip())
            key = _time_key(found.group(1), found.group(2), found.group(3)) if found and found.group(2) else ""
            rows.append((visible_text(row.cells[0]).strip(), key))
    return rows


def previous_save_time(record, this_save=None):
    """Return the Date of the record's previous save, "YYYY-MM-DD HH:MM", or
    "" when the record has none (Record format rule 14j).

    The newest Changelog row counts, or, when this_save names this save's own
    Changelog row, the newest other row: the record checked before a save
    may already hold that row. Every Changelog row is taken as a save [A] the
    rules' Changelog records saves.
    """
    keys = [key for row_id, key in changelog_times(record) if key and row_id != this_save]
    return max(keys) if keys else ""


def _hardware_rows(record, section):
    """Yield (group table header names, TableRow) for each Hardware row."""
    ledger = next(ledger for ledger in TEMPLATE_LEDGERS if ledger.section == "Hardware")
    for table in _ledger_tables(section, ledger, True):
        names = [visible_text(cell).strip() for cell in table.header]
        for row in table.rows:
            yield names, row


def _not_known(value):
    """True when a whole value is one of NOT_KNOWN_WORDS."""
    shown = visible_text(value).strip().casefold()
    if shown.endswith(".") and len(shown) > 1:
        shown = shown[:-1].strip()
    return shown in NOT_KNOWN_WORDS


def _state_word(value, words):
    """The state word a value starts with, or ""."""
    shown = visible_text(value).strip()
    for word in sorted(words, key=len, reverse=True):
        if shown.startswith(word) and not shown[len(word):len(word) + 1].isalpha():
            return word
    return ""


def _hardware_form_problems(values, state):
    """List what keeps one Hardware row out of the AIUPR-1.50 form (rule 4b)."""
    problems = []
    for column in HARDWARE_VALUE_COLUMNS:
        value = values.get(column, "")
        if not value.strip():
            problems.append("%s is empty; a value that isn't known takes its rule 4b default" % column)
        elif _not_known(value):
            problems.append('%s is "%s"; only the rule 4b defaults stand for a value that isn\'t known'
                            % (column, visible_text(value).strip()))
        elif column in NONE_NOT_ALLOWED and visible_text(value).strip() == "none":
            problems.append('%s is "none"; its default is "not recorded"' % column)
    maker = split_maker_part(values.get("Maker / part number", ""))
    if values.get("Maker / part number", "").strip() and (maker is None or not maker[2]):
        problems.append("Maker / part number is not the maker, a space, then the part number in one code span")
    elif maker is not None and (_not_known(maker[0]) or _not_known(maker[1])):
        problems.append("Maker / part number holds a word for not known; the defaults are none and `none`")
    source = values.get("Source", "")
    shop = split_shop(source)
    if source.strip() and shop is None:
        problems.append("Source does not start with a Shop part that follows rule 4b (Shop: none, or one code "
                        "span per shop item)")
    elif shop is not None and any(_not_known(part) for item in shop[0] for part in item):
        problems.append("a Shop item field holds a word for not known; its default is none")
    if not _state_word(state, HARDWARE_STATES_1_50):
        problems.append("State does not start with a state word (%s); State has no default"
                        % ", ".join(HARDWARE_STATES_1_50))
    return problems


_DATE_TIME_START = re.compile(r"([0-9]{4}-[0-9]{2}-[0-9]{2}) ([0-9]{2}):([0-9]{2})(?![0-9])")


def hardware_row_infos(record, record_section=None):
    """Return one dict per Hardware row, in order: id, line, values (the
    HARDWARE_VALUE_COLUMNS at their current value, pointers followed), state,
    date ("YYYY-MM-DD HH:MM" or "" when the Date cell can't be read that
    way) and times (the Date and every amendment time in the row)."""
    hardware = record_section or next((s for s in record.sections(level=2) if s.title == "Hardware"), None)
    if hardware is None or (record_section is None and "Hardware" in frozen_sections(record)):
        return []
    start = amendment_rules_from(record)
    blocks = notes_blocks(record)
    infos = []
    for names, row in _hardware_rows(record, hardware):
        cells = dict((name, row.cells[index]) for index, name in enumerate(names) if index < len(row.cells))
        values = dict((column, hardware_cell_value(record, blocks, start, cells.get(column, ""))[0])
                      for column in HARDWARE_VALUE_COLUMNS)
        found = _DATE_TIME_START.match(visible_text(cells.get("Date", "")).strip())
        date = _time_key(found.group(1), found.group(2), found.group(3)) if found else ""
        times = [date] if date else []
        for cell in cells.values():
            times += [key for key, _text in _split_cell_keys(cell)[1] if key]
        infos.append({"id": visible_text(row.cells[0]).strip() if row.cells else "", "line": row.line,
                      "values": values, "times": times, "date": date,
                      "state": hardware_cell_value(record, blocks, start, cells.get("State", ""), state=True)[0]})
    return infos


def hardware_form_findings(record, this_save=None, previous=None, archive=None):
    """Item j (Record format rule 14j; FINDING_HARDWARE_FORM) for every
    Hardware row of the record, whatever its rules version, that is:
      - changed since the previous save: its Date or an amendment time is
        later than previous_save_time(record, this_save);
      - dated in a way that can't be read as YYYY-MM-DD HH:MM, so nothing
        shows it came before the save (MediaWiki_Hardware_Page_Creator
        REQ-006, UPD-074); a row a "Converted" line marks as written before
        AIUPR-1.33 may have the Date "unknown" (rule 15b) and is not picked
        for that ("archive" helps find those rows, _converted_rows);
      - new since previous, the record as it was at the previous save, when
        given: an ID that record's Hardware doesn't define, whatever its
        Date. Its Date at or before the previous save is a finding too (rule
        9: a date comes from the clock).
    """
    since = previous_save_time(record, this_save)
    before = None
    if previous is not None:
        before = set(info["id"] for info in hardware_row_infos(previous))
    exempt = _converted_rows(record, archive)[0]
    findings = []
    for info in hardware_row_infos(record):
        new = before is not None and info["id"] not in before
        if new:
            why = "new since the previous record"
        elif not info["date"] and info["line"] not in exempt:
            why = "its Date can't be read as YYYY-MM-DD HH:MM, so it counts as changed"
        elif info["times"] and (not since or max(info["times"]) > since):
            why = "changed since the previous save%s" % (" (%s)" % since if since else "")
        else:
            continue
        problems = _hardware_form_problems(info["values"], info["state"])
        if new and since and info["date"] and info["date"] <= since:
            problems.insert(0, "its Date %s is not after the previous save (%s); a new row's Date comes from the "
                            "clock (rule 9)" % (info["date"], since))
        for problem in problems:
            findings.append(Finding(FINDING_HARDWARE_FORM, info["line"], "%s, %s: %s" % (info["id"], why, problem)))
    return findings


def hardware_standing_problems(values, state, version):
    """What keeps a row that starts with "Shop: " from being read without
    guessing, whatever its Date (hardware_build.py; REQ-006 part 2): an
    empty value or a word for not known (NOT_KNOWN_WORDS), and a State that
    doesn't start with a Hardware state word of the record's rules version.
    A plain part number is allowed (rule 4b, rows of AIUPR-1.48 and 1.49)."""
    problems = []
    for column in HARDWARE_VALUE_COLUMNS:
        value = values.get(column, "")
        if not value.strip():
            problems.append("%s is empty" % column)
        elif _not_known(value):
            problems.append('%s is "%s", a word for not known' % (column, visible_text(value).strip()))
    maker = split_maker_part(values.get("Maker / part number", ""))
    if maker is not None and (_not_known(maker[0]) or _not_known(maker[1])):
        problems.append("Maker / part number holds a word for not known")
    shop = split_shop(values.get("Source", ""))
    if shop is not None and any(_not_known(part) for item in shop[0] for part in item):
        problems.append("a Shop item field holds a word for not known")
    words = next(ledger.states for ledger in template_ledgers_for(version) if ledger.section == "Hardware")
    if not _state_word(state, words):
        problems.append("State does not start with a state word (%s)" % ", ".join(words))
    return problems


def _hardware_findings(record, this_save=None, previous=None, archive=None):
    """AIUPR-1.50 checks of a record built from the template that names 1.50
    or later: item j (hardware_form_findings) and the board match
    (FINDING_BOARD_MATCH, rule 4c), which doesn't stop the save."""
    boards = next((s for s in record.sections(level=2) if s.title == "PCB boards"), None)
    findings = hardware_form_findings(record, this_save, previous, archive)
    own_rows = {}
    for info in hardware_row_infos(record):
        own = re.match(r"(PCB-[0-9]{3,})(?![\w-])", visible_text(info["values"]["Part"]).strip())
        if own:
            own_rows.setdefault(own.group(1), []).append((info["id"], info["line"], info["state"]))
    for table in (boards.tables()[:1] if boards is not None else []):
        names = [visible_text(cell).strip() for cell in table.header]
        if "State" not in names:
            continue
        for row in table.rows:
            board_id = visible_text(row.cells[0]).strip() if row.cells else ""
            rows = own_rows.get(board_id, [])
            if len(rows) > 1:
                findings.append(Finding(FINDING_BOARD_MATCH, row.line, "%s has %d own Hardware rows (%s); a board "
                                        "has one" % (board_id, len(rows), ", ".join(r[0] for r in rows))))
            if not rows or names.index("State") >= len(row.cells):
                continue
            board_word = _state_word(current_cell_state(row.cells[names.index("State")]),
                                     [board for board, _part in BOARD_MATCH])
            needed = dict(BOARD_MATCH).get(board_word)
            for hw_id, line, state in rows:
                part_word = _state_word(state, HARDWARE_STATES_1_50)
                if needed and part_word and part_word != needed:
                    findings.append(Finding(FINDING_BOARD_MATCH, line, "%s is %s, but its board %s is %s; they "
                                            "agree as %s = %s. Raise it with the owner; it doesn't stop the save"
                                            % (hw_id, part_word, board_id, board_word, board_word, needed)))
    return findings


def frozen_sections(record):
    """Return {title: C-ID} for each ## Hardware or ## PCB boards section
    frozen at conversion: its first block, blank lines skipped, is exactly
    the line "<!-- Frozen at <C-ID>; converted to HI-/BI- rows -->"
    (Record format rule 15c). The scripts skip such a section."""
    frozen = {}
    for section in record.sections(level=2):
        if section.title not in FROZEN_SECTIONS:
            continue
        first = next((block for block in section.blocks if block.kind != KIND_BLANK), None)
        if first is not None and first.kind == KIND_COMMENT and len(first.lines) == 1:
            found = _FROZEN_MARK.fullmatch(first.lines[0].strip())
            if found:
                frozen.setdefault(section.title, found.group(1))
    return frozen


def _frozen_lines(record):
    """Return [(first line, last line)] of what is under each frozen
    section's heading."""
    frozen = frozen_sections(record)
    return [(section.line + 1, section.last_line) for section in record.sections(level=2)
            if section.title in frozen]


def _squash(text):
    """Text compared ignoring case and spaces (Record format rule 4j)."""
    return re.sub(r"\s+", "", visible_text(text)).casefold()


def ledger_rows(record, section_title):
    """Return one dict per row of the first table under ## section_title:
    id, line, cells (column name to the cell as written, stripped) and
    values (column name to its current value as shown, Record format rules
    8b and 8d). Empty when the record has no such section."""
    section = next((s for s in record.sections(level=2) if s.title == section_title), None)
    if section is None or section.title in frozen_sections(record):
        return []
    start = amendment_rules_from(record)
    rows = []
    for table in section.tables()[:1]:
        names = [visible_text(cell).strip() for cell in table.header]
        for row in table.rows:
            cells = dict((name, row.cells[index].strip()) for index, name in enumerate(names) if index < len(row.cells))
            values = dict((name, visible_text(current_cell_value(cell, start)).strip()) for name, cell in cells.items())
            rows.append({"id": visible_text(row.cells[0]).strip() if row.cells else "", "line": row.line,
                         "cells": cells, "values": values})
    return rows


def _hardware_items_findings(record):
    """Record format rule 14k (FINDING_HARDWARE_ITEMS): every BI- Board ID
    is the ID of an HI- row whose Part Type is "PCB board"; every BI- Part
    ID is an HI- ID; no two BI- rows have the same Board ID, Part ID and
    Label; a "PCB board" row's Part MFR Number ends in ".fzz". Part Types,
    IDs and Labels are compared ignoring case and spaces (rule 4j)."""
    findings = []
    items = dict((row["id"], row) for row in ledger_rows(record, ITEMS_LEDGER))
    board_type = _squash(BOARD_PART_TYPE)
    for row in items.values():
        if _squash(row["values"].get("Part Type", "")) == board_type:
            number = row["values"].get("Part MFR Number", "")
            if not number.casefold().endswith(BOARD_FILE_END):
                findings.append(Finding(FINDING_HARDWARE_ITEMS, row["line"], '%s is a %s row, but its Part MFR Number '
                                        '"%s" does not end in %s' % (row["id"], BOARD_PART_TYPE, number[:60],
                                                                     BOARD_FILE_END)))
    seen = {}
    for row in ledger_rows(record, BOARD_PARTS_LEDGER):
        board, part, label = (row["values"].get(name, "") for name in ("Board ID", "Part ID", "Label"))
        if board not in items:
            findings.append(Finding(FINDING_HARDWARE_ITEMS, row["line"], '%s: the Board ID "%s" is not an HI- row'
                                    % (row["id"], board[:40])))
        elif _squash(items[board]["values"].get("Part Type", "")) != board_type:
            findings.append(Finding(FINDING_HARDWARE_ITEMS, row["line"], '%s: the Board ID %s is a row whose Part Type '
                                    'is "%s", not %s' % (row["id"], board, items[board]["values"].get("Part Type", "")[:40],
                                                        BOARD_PART_TYPE)))
        if part not in items:
            findings.append(Finding(FINDING_HARDWARE_ITEMS, row["line"], '%s: the Part ID "%s" is not an HI- row'
                                    % (row["id"], part[:40])))
        key = (_squash(board), _squash(part), _squash(label))
        if key in seen:
            findings.append(Finding(FINDING_HARDWARE_ITEMS, row["line"], "%s has the same Board ID, Part ID and Label "
                                    "as %s; they are one row" % (row["id"], seen[key])))
        else:
            seen[key] = row["id"]
    return findings


def changelog_row(record, row_id):
    """Return (line, the row's whole text) of one Changelog row, or None."""
    section = next((s for s in record.sections(level=2) if s.title == "Changelog"), None)
    for table in (section.tables()[:1] if section is not None else []):
        for row in table.rows:
            if row.cells and visible_text(row.cells[0]).strip() == row_id:
                return row.line, " | ".join(row.cells)
    return None


def changelog_named_ids(text):
    """Return the set of HI- and BI- IDs a Changelog text names: each ID
    written out, and every ID of a run written "HI-001 to HI-011"."""
    named = set(match.group(0) for match in _ID_TOKEN.finditer(text) if id_family(match.group(0)) in ("HI-", "BI-"))
    for run in _ID_RUN.finditer(text):
        low, high = int(run.group(2)), int(run.group(3))
        width = len(run.group(2))
        named.update("%s%0*d" % (run.group(1), width, number) for number in range(low, high + 1))
    return named


def hand_edit_findings(record, previous, this_save):
    """FINDING_HAND_EDIT (Record format rule 4i: rows of Hardware items and
    PCB board parts are written only by hardware_add.py). Every HI- or BI-
    row that is new, changed (any cell as written differs) or gone since
    previous, the record as it was at the previous save, must be named in
    this save's own Changelog row, this_save, where hardware_add.py's
    Changelog line names the IDs it wrote, overwrote and deleted. A row not
    named there is a hand edit. An overwrite (rule 4l) and a deletion at a
    board update (rule 4n) that are named are not findings."""
    found = changelog_row(record, this_save)
    if found is None:
        return []
    save_line, text = found
    named = changelog_named_ids(text)
    findings = []
    for title in (ITEMS_LEDGER, BOARD_PARTS_LEDGER):
        before = dict((row["id"], row) for row in ledger_rows(previous, title))
        now = dict((row["id"], row) for row in ledger_rows(record, title))
        changes = []
        for row_id, row in now.items():
            if row_id not in before:
                changes.append((row["line"], row_id, "new"))
            elif row["cells"] != before[row_id]["cells"]:
                changes.append((row["line"], row_id, "changed"))
        changes += [(save_line, row_id, "gone") for row_id in before if row_id not in now]
        for line, row_id, how in changes:
            if row_id not in named:
                findings.append(Finding(FINDING_HAND_EDIT, line, "%s is %s since the previous record, but this save's "
                                        "Changelog row %s does not name it; %s rows are written only by "
                                        "hardware_add.py (rule 4i)" % (row_id, how, this_save, title)))
    return findings


def _template_findings(record, archive=None):
    """Check a record built from the record template for what the template
    adds to Record format rules 1 to 14.

    Args:
        record: A Record whose Record header has a "Template" key.
        archive: The record's archive as a Record, or None (rule 15b).

    Returns:
        A list of Finding.
    """
    sections = {}
    for section in record.sections(level=2):
        sections.setdefault(section.title, section)
    return (_template_header_findings(record) + _template_section_findings(record, sections)
            + _ledger_shape_findings(record, sections) + _ledger_cell_findings(record, sections)
            + _round_and_size_findings(record, sections) + _converted_rows(record, archive)[1])


def check_format(record, archive=None, this_save=None, previous=None):
    """Check a record for mistakes a person or an AI could be misled by.

    Three kinds of finding:
      - duplicate ID: an ID defined by more than one row (see id_index; the
        first row counts, the others are listed).
      - missing ID: an ID written in the text but defined by no row, when
        other IDs of its kind ("UPD-", "R-" ...) are defined, so it is not a
        word of another sort. An ID right after an AI's name ("Claude
        UPD-041") belongs to that AI's own list and is not checked.
      - bad date: a YYYY-MM-DD date that does not exist; a time after it that
        does not exist, has one hour digit or uses AM/PM; and, in a column
        headed "Date", a cell that does not start with a YYYY-MM-DD date.
    Text in code spans, comments and code blocks is not checked.

    A record whose Record header names AIUPR-1.33 or later is also checked
    against Record format rules 1 to 14 of those rules (UPD-031), using the
    settings table RECORD_FORMAT: record header, section, ledger columns,
    ID form, state word, amendment form, table, current versions and
    encoding findings, and bad date for a Date that is not YYYY-MM-DD HH:MM
    or a time written without its date. Rows dated before
    RECORD_FORMAT_FROM stay as written (rule 15) and are checked only for
    the three kinds above, and for table and amendment findings.

    Args:
        record: A Record.
        archive: The record's archive as a Record (Record format rule 17), or
            None. IDs it defines count as defined; an ID defined in both is
            a duplicate (rule 17c).

    From AIUPR-1.41 on, an amendment that points to a notes block is checked
    for its form, its block and the block's amendment (Record format rule
    8c; _see_notes_findings), from the record's switch to AIUPR-1.41 on
    (rule 8d). Rule 8a is a warning, not a finding (partial_amendments).

    From AIUPR-1.34 on, the Folders ledger is checked with its "For" column.
    From AIUPR-1.36 on the Rules source form, from AIUPR-1.37 on the Tests to
    do section, and from AIUPR-1.39 on the Scripts key and its form are
    checked in every record (rule 15a).

    A record whose Record header has a "Template" key was built from the
    record template and is checked against it instead (template_version,
    _template_findings): the template's header keys, sections and ledgers,
    one table per ledger, rows in ID order, notes blocks, PCB blocks, the
    Brief and Sources tables, long cells, round closing and the size
    triggers. In such a record a converted row may have the Date "unknown".

    Such a record is also checked for Record format rule 14k
    (_hardware_items_findings) and, when previous and this_save are both
    given, for HI- and BI- rows changed by hand (hand_edit_findings). What
    is under a Hardware or PCB boards heading frozen at conversion is
    skipped (frozen_sections), apart from IDs defined twice.

    From AIUPR-1.50 on, such a record is also checked by _hardware_findings:
    "Have but Waiting" is a Hardware state word, check item j (a finding of
    a kind in STOP_KINDS stops the save) and the board match. this_save is
    the ID of this save's own Changelog row when the record already holds
    it (previous_save_time); previous is the record as it was at the
    previous save, as a Record, or None (hardware_form_findings).

    Returns:
        A list of Finding, sorted by line.
    """
    findings = []
    template = template_version(record)
    unknown_ok = _converted_rows(record, archive)[0] if template is not None else set()
    first_line = {}
    archived = id_index(archive) if archive is not None else {}
    for record_id, line in _id_definitions(record):
        if record_id in archived:
            findings.append(Finding(FINDING_DUPLICATE, line, "%s is also defined in the archive (line %d)"
                                    % (record_id, archived[record_id])))
        if record_id in first_line:
            findings.append(Finding(FINDING_DUPLICATE, line, "%s is defined again; the row on line %d counts"
                                    % (record_id, first_line[record_id])))
        else:
            first_line[record_id] = line
    families = set(id_family(record_id) for record_id in list(first_line) + list(archived))
    seen_missing = set()
    changelog = next((s for s in record.sections(level=2) if s.title == "Changelog"), None)
    for line, column, text, is_header in _checked_text(record):
        if not is_header:
            # A deleted HI- or BI- ID stays named in its save's Changelog row
            # (Record format rule 4n) and is never reused (rule 5).
            deleted_ok = changelog is not None and changelog.line < line <= changelog.last_line
            for match in _ID_TOKEN.finditer(text):
                token = match.group(0)
                if deleted_ok and id_family(token) in ("HI-", "BI-"):
                    continue
                if (token not in first_line and token not in archived and id_family(token) in families
                        and not _AI_NAME_BEFORE.search(text[:match.start()]) and (line, token) not in seen_missing):
                    seen_missing.add((line, token))
                    findings.append(Finding(FINDING_MISSING, line, "%s is not defined in this record" % token))
        for match in _DATE.finditer(text):
            problem = _date_problem(match)
            if problem:
                findings.append(Finding(FINDING_DATE, line, problem))
        if (column.casefold() == "date" and text.strip() and not _DATE_START.match(text.strip())
                and not (text.strip() == UNKNOWN_DATE and line in unknown_ok)):
            findings.append(Finding(FINDING_DATE, line, 'the "Date" cell "%s" does not start with a YYYY-MM-DD date'
                                    % text.strip()[:40]))
    version = format_rules_version(record)
    if version is not None and version >= (1, 33) and template is None:
        section_names = SECTION_NAMES
        if version >= TESTS_TO_DO_FROM:
            section_names = tuple((name, True if name == "Tests to do" else needed) for name, needed in SECTION_NAMES)
        findings += (_header_findings(record, header_keys_for(version, False))
                     + _header_value_findings(record, version, False) + _section_findings(record, section_names)
                     + _ledger_findings(record, ledgers_for(version))
                     + _amendment_findings(record) + _table_findings(record) + _versions_findings(record)
                     + _encoding_findings(record) + _see_notes_findings(record, ledgers_for(version)))
    elif version is not None and version >= (1, 33):
        findings += (_header_findings(record, header_keys_for(version, True))
                     + _header_value_findings(record, version, True) + _section_findings(record, SECTION_NAMES_TEMPLATE, suffix_allowed=False)
                     + _ledger_findings(record, template_ledgers_for(version), template=True)
                     + _amendment_findings(record) + _table_findings(record) + _versions_findings(record)
                     + _encoding_findings(record) + _template_findings(record, archive)
                     + _see_notes_findings(record, template_ledgers_for(version), template=True))
        if version >= HARDWARE_1_50_FROM:
            findings += _hardware_findings(record, this_save, previous, archive)
        findings += _hardware_items_findings(record)
        if previous is not None and this_save is not None:
            findings += hand_edit_findings(record, previous, this_save)
    # A section frozen at conversion is skipped (Record format rule 15c): no
    # finding inside it counts but an ID defined twice.
    frozen = _frozen_lines(record)
    findings = [f for f in findings if f.kind == FINDING_DUPLICATE
                or not any(first <= f.line <= last for first, last in frozen)]
    # Rows before a Converted line's ID are exempt from rules 7 and 9 as a
    # whole: state words and every date or time finding (Record format rule
    # 15b; AIUPR_Scripts UPD-011).
    findings = [f for f in findings if not (f.line in unknown_ok and f.kind in (FINDING_DATE, FINDING_STATE))]
    # The same finding twice on one line (a time in two cells) is shown once.
    findings = list(dict(((f.kind, f.line, f.text), f) for f in findings).values())
    findings.sort(key=lambda finding: finding.line)
    return findings


def findings_summary(record, findings):
    """Say in one line what the format check found.

    Args:
        record: The Record checked.
        findings: Its check_format findings.

    Returns:
        For example "10 bad date (585 lines, 343 IDs defined)", or
        "no findings (585 lines, 343 IDs defined)".
    """
    counts = {}
    for finding in findings:
        counts[finding.kind] = counts.get(finding.kind, 0) + 1
    summary = ", ".join("%d %s" % (counts[kind], kind) for kind in FINDING_KINDS if kind in counts)
    return "%s (%d lines, %d IDs defined)" % (summary or "no findings", record.line_count, len(id_index(record)))


def next_id(record, prefix):
    """Return the next free ID of a ledger, for example "T-089" after T-088.

    Args:
        record: A Record.
        prefix: The ID prefix, for example "T-".

    Returns:
        The prefix and the highest number in use plus one, with at least
        three digits (Record format rule 5); prefix + "001" when none is used.
    """
    numbers = [int(record_id[len(prefix):]) for record_id in id_index(record)
               if record_id.startswith(prefix) and record_id[len(prefix):].isdigit()]
    return "%s%03d" % (prefix, max(numbers) + 1 if numbers else 1)


def test_record_row(record, findings, when, by, tool):
    """Write a Test record row for one format check, ready to paste
    (AIUPR-1.33 Record format rule 14: "records the result in one Test
    record row").

    Args:
        record: The Record checked.
        findings: Its check_format findings.
        when: The time of the check, "YYYY-MM-DD HH:MM", read from a clock.
        by: Who ran it, for example "Owner" or "Claude (Opus 5.5)".
        tool: What ran it, for example "md_project_reader_check.py 0.3.0".

    Returns:
        One table row with the columns ID, Date, What, Level, Result, By.
        Result is "Passed" with no findings and "Failed" with any, followed
        by findings_summary; the record's own reasons for keeping a finding
        (a decision, rule 15) are the writer's to add.
    """
    name = os.path.basename(record.path.split("::")[-1]) or "the record"
    result = "%s: %s" % ("Failed" if findings else "Passed", findings_summary(record, findings))
    return "| %s | %s | Format check (Record format rule 14): %s, parser %s, on `%s` | L2 | %s | %s |" % (
        next_id(record, "T-"), when, tool, __version__, name, result.replace("|", "\\|"), by.replace("|", "\\|"))


# ---------------------------------------------------------------------------
# Amendments, current state and open items
# ---------------------------------------------------------------------------

# "**Amended 2026-11-28 13:10** by Claude (Fable 5.2): " as records write it
# (AIUPR-1.32 section 5: "corrections are added as dated amendments").
# A YYYY-MM-DD date must follow "Amended", so a quoted example of the form
# ("**Amended <date>** by <AI>: ...") is not taken for an amendment.
_AMENDED = re.compile(r"\*\*Amended\b(\s+[0-9]{4}-[0-9]{2}-[0-9]{2}(?![0-9])[^*]*)\*\*(?:\s*by\s+([^:\n]+?)\s*:|\s*:)?[ \t]*")
_FULL_TIME = re.compile(r"([0-9]{4}-[0-9]{2}-[0-9]{2})(?:[ T]([0-9]{1,2}):([0-9]{2}))?")
_BARE_TIME = re.compile(r"(?<![0-9:])([0-9]{1,2}):([0-9]{2})(?![0-9:])")

def _ledger(section):
    """Return the Ledger of RECORD_FORMAT's LEDGERS under this ## heading."""
    return [ledger for ledger in LEDGERS if ledger.section == section][0]


# Built from the settings table above, plus the words older records use
# (Record format rule 15), so both read alike (UPD-034).
STATE_COLUMNS = ("state", "status")   # "status": older records
# (group, words its section name starts with, state words, the state words that count as open)
OPEN_GROUPS = (
    ("Update items", ("update list",), tuple(w.casefold() for w in _ledger("Update list").states),
     ("proposed", "approved", "applied")),
    ("Requests", ("request",), tuple(w.casefold() for w in _ledger("Request ledger").states) + ("closed", "recorded"),
     ("open",)),
    ("Problems", ("problem",), tuple(w.casefold() for w in _ledger("Problems and risks").states) + ("resolved",),
     ("open",)),
)
CLAIMS_GROUP = "Unverified claims"
# Column headings whose text describes a row best, in order of preference:
# the ledgers' own, then those of older records.
TEXT_COLUMNS = tuple(dict.fromkeys([ledger.text_column.casefold() for ledger in LEDGERS]
                                   + ["problem", "description", "finding"]))
# Tags named in prose ("[M] and [A] claims") or quoted ("\"[A] IDE is VS Code\"") are not claims.
_TAGS_NAMED = re.compile(r"\[[MA]\]\s+(?:and|or)\s+\[[MA]\]|[\"\u201c]\[[MA]\]")


@dataclass
class Amendment:
    """One "**Amended ...**" note inside a cell or line.

    Attributes:
        marker: The note's start as written, for example
            "**Amended 2026-11-28 13:10** by Claude (Fable 5.2): ".
        when: The date and time as written in the note.
        who: The author as written, or "".
        key: "YYYY-MM-DD HH:MM" for sorting, or "" when no date is written.
        text: The note's text up to the next note.
    """

    marker: str
    when: str
    who: str
    key: str
    text: str


def _time_key(date, hour, minute):
    """Return "YYYY-MM-DD HH:MM" for sorting."""
    return "%s %02d:%02d" % (date, int(hour or 0), int(minute or 0))


def split_amendments(text):
    """Cut a cell or line into its original text and its amendments.

    Args:
        text: The text as written in the file.

    Returns:
        (original, amendments): the text before the first "**Amended", and a
        list of Amendment in the order written.
    """
    matches = list(_AMENDED.finditer(text))
    if not matches:
        return text, []
    amendments = []
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        when = match.group(1).strip()
        found = _FULL_TIME.search(when)
        key = _time_key(found.group(1), found.group(2), found.group(3)) if found else ""
        amendments.append(Amendment(match.group(0), when, (match.group(2) or "").strip(), key, text[match.end():end]))
    return text[:matches[0].start()], amendments


def _written_time(text, row_date):
    """Return the newest time written in a text as "YYYY-MM-DD HH:MM", or "".

    A time with no date ("09:35") takes the nearest date written before it in
    the same text, as in "approved 2026-11-29 09:31; applied 09:35" [V]
    AIUPR-1.45 Record format rule 9. A time with no date before it takes
    row_date, or is left out when row_date is "" (see row_state; D-032).
    """
    keys = [_time_key(date, hour, minute) for date, hour, minute in _FULL_TIME.findall(text)]
    dates = [(found.start(), found.group(1)) for found in _FULL_TIME.finditer(text)]
    # Blank each full date and time with spaces of the same length, so the
    # bare times keep their positions and can be set against the dates.
    bare_text = _FULL_TIME.sub(lambda found: " " * len(found.group(0)), text)
    for found in _BARE_TIME.finditer(bare_text):
        before = [date for start, date in dates if start < found.start()]
        date = before[-1] if before else row_date
        if date:
            keys.append(_time_key(date, found.group(1), found.group(2)))
    return max(keys) if keys else ""


def row_state(header, row, words):
    """Work out a row's current state.

    The state column ("State" or "Status") gives the first state word of its
    text, dated by the newest time written in it. Each amendment in that
    column gives its first state word; an amendment in another column counts
    only when its text starts with a state word ("closed: ...", "Verified
    (L4): ..."), because records sometimes note a new state in another
    column. The newest of these wins; on a tie the state column wins.

    A time written without a date ("applied 14:54") takes the nearest date
    written before it in the same text ([V] AIUPR-1.45 Record format rule 9).
    With no date before it, it takes the newest date written outside
    amendments in the row, because it was written with the row, not with a
    later amendment; only a row with no such date lends it the newest date of
    its amendments (P-013).

    Args:
        header: The table's header cells.
        row: A TableRow.
        words: The state words, in lower case.

    Returns:
        (state, source): the state word with a capital first letter, and where
        it was read; or None when the table has no state column or no state
        word is found.
    """
    names = [visible_text(cell).strip().casefold() for cell in header]
    column = next((index for index, name in enumerate(names) if name in STATE_COLUMNS), None)
    if column is None:
        return None
    pattern = re.compile(r"\b(%s)\b" % "|".join(words), re.IGNORECASE)
    dates = [date for cell in row.cells for date in re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", cell)]
    own_dates = [date for cell in row.cells
                 for date in re.findall(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", split_amendments(cell)[0])]
    row_date = max(own_dates) if own_dates else (max(dates) if dates else "")
    candidates = []
    for index, cell in enumerate(row.cells[1:], 1):
        heading = visible_text(header[index]).strip() if index < len(header) else "column %d" % (index + 1)
        original, amendments = split_amendments(cell)
        if index == column:
            found = pattern.search(visible_text(original))
            if found:
                candidates.append((_written_time(original, row_date), 1, found.group(1), 'the "%s" column' % heading))
        for amendment in amendments:
            shown = visible_text(amendment.text).lstrip()
            found = pattern.search(shown) if index == column else pattern.match(shown)
            if found:
                candidates.append((amendment.key, 1 if index == column else 0, found.group(1),
                                   'the amendment of %s in the "%s" column' % (amendment.when, heading)))
    if not candidates:
        return None
    _key, _priority, word, source = max(candidates, key=lambda candidate: (candidate[0], candidate[1]))
    return word[:1].upper() + word[1:].lower(), source


@dataclass
class OpenItem:
    """One open entry of a record.

    Attributes:
        group: "Update items", "Requests", "Problems" or CLAIMS_GROUP.
        state: The current state ("Proposed" ...), or the tags of a claim.
        record_id: The row's ID, or "" for a claim.
        line: The line of the row or claim.
        text: A short text: the row's second cell without amendments, or the
            words around a claim's tag.
        source: Where the state was read (see row_state); "" for a claim.
    """

    group: str
    state: str
    record_id: str
    line: int
    text: str
    source: str


def _short(text, length=90):
    """Return text on one line, cut to about length characters."""
    text = " ".join(text.split())
    return text if len(text) <= length else text[:length - 1].rstrip() + "…"


def open_items(record):
    """List what is still open in a record.

    Update items (Proposed, Approved or Applied), open requests and open
    problems are read from the tables in the sections whose names start with
    "Update list", "Request" and "Problem", in tables whose first column is
    "ID" or "#" and that have a "State" or "Status" column (row_state). Lines
    that hold an [M] or [A] tag are listed as unverified claims, except the
    tag legend above the first heading.

    Args:
        record: A Record.

    Returns:
        (items, counts): the open items in file order, and for each group a
        dict from state to the number of rows in it (all states, open or
        not; "(no state)" for rows where none was found).
    """
    items = []
    counts = dict((group, {}) for group, _names, _words, _open in OPEN_GROUPS)
    tops = record.sections(2)
    for _section, table in record.tables():
        top = [section for section in tops if section.line <= table.first_line <= section.last_line]
        name = top[0].name.casefold() if top else ""
        group = next((entry for entry in OPEN_GROUPS if name.startswith(entry[1])), None)
        if group is None or not table.header:
            continue
        if visible_text(table.header[0]).strip().casefold() not in ID_COLUMN_HEADINGS:
            continue
        title, _names, words, open_words = group
        for row in table.rows:
            found = row_state(table.header, row, words)
            if found is None:
                counts[title]["(no state)"] = counts[title].get("(no state)", 0) + 1
                continue
            state, source = found
            counts[title][state] = counts[title].get(state, 0) + 1
            if state.casefold() in open_words:
                names = [visible_text(cell).strip().casefold() for cell in table.header]
                column = next((names.index(name) for name in TEXT_COLUMNS if name in names), 1)
                text = visible_text(split_amendments(row.cells[column])[0]) if column < len(row.cells) else ""
                items.append(OpenItem(title, state, visible_text(row.cells[0]).strip(), row.line, _short(text), source))
    first_heading = min([section.line for section in record.sections()] or [0])
    claims = {}
    for line, _column, text, _is_header in _checked_text(record):
        text = _TAGS_NAMED.sub(" ", text)
        tags = re.findall(r"\[([MA])\]", text)
        if not tags or line < first_heading:
            continue
        at = text.find("[" + tags[0] + "]")
        # Start up to 10 characters before the tag, at the start of a word.
        start = max(0, at - 10)
        if start and not text[start - 1].isspace():
            space = text.find(" ", start, at)
            start = space + 1 if space >= 0 else at
        entry = claims.setdefault(line, [set(), _short(text[start:], 100)])
        entry[0].update(tags)
    for line in sorted(claims):
        tags, text = claims[line]
        items.append(OpenItem(CLAIMS_GROUP, " ".join("[%s]" % tag for tag in sorted(tags, reverse=True)), "", line, text, ""))
    items.sort(key=lambda item: ([entry[0] for entry in OPEN_GROUPS] + [CLAIMS_GROUP]).index(item.group))
    return items, counts


# ---------------------------------------------------------------------------
# Checkpoint .zip and side files
# ---------------------------------------------------------------------------

# A file inside a .zip larger than this is not read (a .zip can claim any size).
MAX_ZIP_MEMBER_BYTES = 100 * 1024 * 1024
# Names of the files that go with a record, as the rules name them
# (AIUPR-1.32 section 10: Handoff_<Project>.md; section 8: review, Disagree
# and Response files).
HANDOFF_NAME = re.compile(r"^Handoff_.+\.md$", re.IGNORECASE)
RECORD_NAME = re.compile(r"^PROJECT(?:_.+)?\.md$", re.IGNORECASE)
REVIEW_NAME = re.compile(r"^.+_(?:Review_For_v[^_]*_.+|[^_]+_(?:Disagree|Response)_v[^_]*)\.md$", re.IGNORECASE)
_SHA256 = re.compile(r"(?<![0-9a-fA-F])[0-9a-fA-F]{64}(?![0-9a-fA-F])")

CHECK_MATCHES = "matches"
CHECK_DIFFERENT = "DIFFERENT"
CHECK_MISSING = "MISSING from the .zip"
CHECK_NO_HASH = "no hash listed"
CHECK_TOO_LARGE = "too large to check"
CHECK_TWICE = "in the .zip twice"


def why_not_markdown(record):
    """Say why a file can't be shown as Markdown text; "" when it can.

    The same as why_not_a_record, without asking for "## " headings, for
    handoff and review files.
    """
    if record.size > MAX_RECORD_BYTES:
        return "The file is %d bytes; too large to show." % record.size
    if any("\x00" in line for line in record.lines):
        return "The file is not a text file."
    if record.decode_errors:
        return "The file is not UTF-8 text (%d bytes can't be read as text)." % record.decode_errors
    return ""


def read_record_bytes(data, path):
    """Read a record from bytes already in memory, the way read_record does
    from a file.

    Args:
        data: The file's bytes.
        path: The name to keep with it (for a file in a .zip,
            "<zip path>::<name in the zip>").

    Returns:
        A Record.
    """
    try:
        text = data.decode("utf-8-sig")
        bad_bytes = 0
    except UnicodeDecodeError:
        text = data.decode("utf-8-sig", errors="replace")
        bad_bytes = text.count("�")
    record = parse_text(text, path, len(data), hashlib.sha256(data).hexdigest())
    record.decode_errors = bad_bytes
    record.bom = data.startswith(b"\xef\xbb\xbf")
    return record


@dataclass
class CheckpointCheck:
    """What check_checkpoint found in a checkpoint .zip.

    Attributes:
        path: The .zip's path.
        size: Its size in bytes.
        sha256: Its SHA-256.
        handoff: The name of the handoff file inside it, or "".
        made: When and by whom the handoff was made (_handoff_made), or "".
        rows: One (file name, hash the handoff lists or "", hash found in the
            .zip or "", result) per file the handoff lists, in the
            handoff's order. Result is one of the CHECK_ names.
        extra: Names in the .zip that the handoff doesn't list.
        files: The Markdown files inside the .zip that the reader can show:
            a dict from name to bytes (record, handoff, review files).
        problem: Why the .zip couldn't be checked, or "".
    """

    path: str
    size: int
    sha256: str
    handoff: str
    made: str
    rows: list
    extra: list
    files: dict
    problem: str


def inner_path(name):
    """Return a file's path inside a checkpoint, as the handoff names it.

    Back slashes become forward slashes, and a top folder named
    "Checkpoint_..." (rules AIUPR-1.32 section 10: the .zip's folder is
    Checkpoint_<Project>) is taken off, so "Checkpoint_X/libs/a.txt" and
    "libs/a.txt" are the same path.

    Args:
        name: A path from inside the .zip or from the handoff.

    Returns:
        The path, for example "libs/a.txt", or just "a.txt".
    """
    parts = [part for part in name.replace("\\", "/").split("/") if part and part != "."]
    if len(parts) > 1 and parts[0].casefold().startswith("checkpoint_"):
        parts = parts[1:]
    return "/".join(parts)


def _listed_hashes(handoff):
    """Read the files and SHA-256 values a handoff lists in its tables.

    A table counts when one of its column headings says "SHA-256" (or
    "SHA256"). The file name is the first code span of the first cell, so a
    note written after it ("`x.py` (test file)") is not part of the name; a
    first cell with no code span is taken whole. A folder written with the
    name ("`libs/a.txt`") is kept (inner_path). Rows whose hash cell holds
    no 64-character hash are listed with "".

    Returns:
        A list of (file name or path, hash in lower case or "").
    """
    listed = []
    for _section, table in handoff.tables():
        names = [visible_text(cell).replace("-", "").casefold() for cell in table.header]
        column = next((index for index, name in enumerate(names) if "sha256" in name), None)
        if column is None:
            continue
        for row in table.rows:
            first = row.cells[0] if row.cells else ""
            spans = [part for is_code, part in _segments(first) if is_code]
            name = spans[0].strip() if spans else visible_text(first).strip()
            name = inner_path(name)
            if not name or "." not in os.path.basename(name):
                continue
            cell = row.cells[column] if column < len(row.cells) else ""
            found = _SHA256.search(cell)
            listed.append((name, found.group(0).lower() if found else ""))
    return listed


def _handoff_made(handoff):
    """Say when and by whom a handoff was made, as it writes it.

    A handoff in the AIUPR-1.33 form ([V] rules AIUPR-1.33 section 10 item 1)
    holds it in its header table, a "Key | Value" table with the rows "Made"
    and "Made by"; an older handoff writes a "Made:" line near its top.

    Args:
        handoff: The handoff as a Record.

    Returns:
        For example "Made: 2026-11-29 03:34 by Claude (Opus 5.5)", the older
        line as written, or "" when neither is found.
    """
    for _section, table in handoff.tables():
        if not table.header or visible_text(table.header[0]).strip().casefold() != "key":
            continue
        values = {}
        for row in table.rows:
            if len(row.cells) > 1:
                values.setdefault(visible_text(row.cells[0]).strip().casefold(), " ".join(visible_text(row.cells[1]).split()))
        if values.get("made"):
            return "Made: %s%s" % (values["made"], " by %s" % values["made by"] if values.get("made by") else "")
    for line in handoff.lines[:40]:
        if "made:" in visible_text(line).casefold():
            return " ".join(visible_text(line).split())
    return ""


def check_checkpoint(path):
    """Check a checkpoint .zip against the SHA-256 list in its handoff.

    The .zip is opened for reading only and nothing is unpacked to disk: each
    file is read into memory and hashed. A file the handoff lists with a
    folder ("libs/a.txt") is matched by that path inside the checkpoint
    (inner_path); a file listed by name alone is matched by name, whatever
    folder it is in, and is "in the .zip twice" when two files have that
    name.

    Args:
        path: Path of the .zip.

    Returns:
        A CheckpointCheck.
    """
    with open(path, "rb") as handle:
        data = handle.read()
    result = CheckpointCheck(path, len(data), hashlib.sha256(data).hexdigest(), "", "", [], [], {}, "")
    try:
        archive = zipfile.ZipFile(io.BytesIO(data))
    except zipfile.BadZipFile:
        result.problem = "The file is not a .zip file."
        return result
    members = {}      # path inside the checkpoint -> zip entry
    by_name = {}      # file name -> the paths that have it
    twice = set()     # paths that are in the .zip more than once
    for info in archive.infolist():
        if info.is_dir():
            continue
        inner = inner_path(info.filename)
        if inner in members:
            twice.add(inner)
        else:
            by_name.setdefault(os.path.basename(inner), []).append(inner)
        members[inner] = info
    hashes = {}
    for inner, info in members.items():
        if info.file_size > MAX_ZIP_MEMBER_BYTES:
            continue
        content = archive.read(info)
        hashes[inner] = hashlib.sha256(content).hexdigest()
        name = os.path.basename(inner)
        if name.lower().endswith(".md") and (RECORD_NAME.match(name) or HANDOFF_NAME.match(name) or REVIEW_NAME.match(name)):
            result.files[name] = content
    handoffs = sorted(name for name in by_name if HANDOFF_NAME.match(name))
    if not handoffs:
        result.problem = "There is no Handoff_<Project>.md in the .zip, so it is not a checkpoint."
        result.extra = sorted(members)
        return result
    result.handoff = handoffs[0]
    handoff = read_record_bytes(result.files.get(result.handoff, b""), "%s::%s" % (path, result.handoff))
    result.made = _handoff_made(handoff)
    listed = _listed_hashes(handoff)
    seen = set()
    for name, expected in listed:
        paths = ([name] if name in members else []) if "/" in name else by_name.get(name, [])
        seen.update(paths)
        if not paths:
            outcome, found = CHECK_MISSING, ""
        elif len(paths) > 1 or paths[0] in twice:
            outcome, found = CHECK_TWICE, hashes.get(paths[0], "")
        elif paths[0] not in hashes:
            outcome, found = CHECK_TOO_LARGE, ""
        else:
            found = hashes[paths[0]]
            outcome = CHECK_NO_HASH if not expected else (CHECK_MATCHES if found == expected else CHECK_DIFFERENT)
        result.rows.append((name, expected, found, outcome))
    result.extra = sorted(inner for inner in members if inner not in seen)
    if not listed:
        result.problem = "The handoff lists no SHA-256 values in a table, so nothing could be checked."
    return result


def checkpoint_report(check):
    """Write a CheckpointCheck as Markdown, so the reader can show it like a
    record.

    Args:
        check: A CheckpointCheck.

    Returns:
        The report's text.
    """
    counts = {}
    for _name, _expected, _found, outcome in check.rows:
        counts[outcome] = counts.get(outcome, 0) + 1
    passed = bool(check.rows) and not check.problem and all(
        outcome in (CHECK_MATCHES, CHECK_NO_HASH) for _n, _e, _f, outcome in check.rows)
    lines = [
        "# Checkpoint check – %s" % os.path.basename(check.path), "",
        "Made by record_core.py %s from the .zip as it is now. The .zip was read in memory; nothing was unpacked "
        "or changed." % __version__, "",
        "## Result", "",
        "**%s**" % ("Every file the handoff lists is in the .zip and matches its SHA-256."
                    if passed else (check.problem or "Not every file matches; see the table.")), "",
        "- **.zip:** `%s`, %d bytes, SHA-256 `%s`" % (check.path, check.size, check.sha256),
        "- **Handoff:** %s" % ("`%s`" % check.handoff if check.handoff else "none"),
    ]
    if check.made:
        lines.append("- **Handoff says:** %s" % check.made)
    lines.append("- **Counts:** %s" % (", ".join("%s %d" % (outcome, number) for outcome, number in sorted(counts.items()))
                                         or "nothing listed"))
    lines += ["", "## Files the handoff lists", ""]
    if check.rows:
        lines += ["| File | Result | SHA-256 listed | SHA-256 in the .zip |", "|---|---|---|---|"]
        for name, expected, found, outcome in check.rows:
            lines.append("| `%s` | %s | %s | %s |" % (name, "**%s**" % outcome if outcome in (
                CHECK_DIFFERENT, CHECK_MISSING, CHECK_TWICE) else outcome, "`%s`" % expected if expected else "–",
                "`%s`" % found if found else "–"))
    else:
        lines.append("None.")
    lines += ["", "## Files in the .zip the handoff doesn't list", ""]
    lines += ["- `%s`" % name for name in check.extra] or ["None."]
    return "\n".join(lines) + "\n"
