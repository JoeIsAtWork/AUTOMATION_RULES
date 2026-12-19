# Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
# Anything an AI wrote without [M] or [A] is a verified fact.
#
# Name:    hardware_add.py
# Version: 1.0.0
# Date:    2026-12-19
# Usage:   Step 1, draft a board from its .fzz:
#            python3 -I hardware_add.py draft --fzz "<board.fzz>" [--name "<upload name>"]
#                   [--path "<full path of the .fzz>"] [--board "<old board.fzz>"]...
#                   --data "<DATA folder>" --by "<who>" --out "<draft.json>" "<PROJECT_X.md>"
#          Step 2, the form for the owner, from the draft:
#            python3 -I hardware_add.py form --draft "<draft.json>" [--text] --out "<form.html or .txt>"
#          Step 3, write the rows, from the draft and the owner's answers:
#            python3 -I hardware_add.py write --draft "<draft.json>" --answers "<answers.txt>"
#                   --out "<new PROJECT_X.md>" "<PROJECT_X.md>"
#            --fzz     the board's .fzz as uploaded.
#            --name    the upload's file name when the file on disk has
#                      another name; default: the --fzz file's own name.
#                      A random upload prefix (8 hex digits and "-") is
#                      taken off (Record format rule 4g).
#            --path    the full path the owner gave with the upload; default
#                      N:\_ELECTRONICS\PCB\<name without .fzz>\<name>.
#            --board   the checkpoint copy of another board .fzz of the
#                      record, once per file; asked for by name when a link
#                      needs its values (rule 4j).
#            --data    the folder holding Fritzing_Part_Overrides.md and
#                      Fritzing_Part_ID_LookupTable.md (rules section 2
#                      rule 24).
#            --by      who runs it: "<AI name> (<model>)" or "Owner"; the By
#                      of every row.
#            --text    write the copy box (plain text) instead of the web
#                      form.
#            --answers the owner's answers, word for word: the lines the
#                      form's Send edits posted, or the edited copy box.
#            --now     "YYYY-MM-DD HH:MM": for the test suite only, in place
#                      of the clock. An AI never passes it.
#            --out     the one file written; it must not exist yet.
#          Needs record_core.py 2.6.0 or later in the same folder.
# Output:  line 1: one JSON object (keys sorted); then a short text summary.
# Exit:    0 file written; 1 not written: the problems are listed (a step
#          that stops and asks, such as two board outlines, is one); 2 could
#          not run (bad arguments, a file that can't be read, not a record,
#          --out exists, a board file needed and not given).
# History: 1.0.0  2026-12-19  First version: adding a board from its .fzz
#                             (Owner REQ-005 part 1, AIUPR_Scripts UPD-087,
#                             SCR-1.29). Claude (Opus 5.5)
"""Write Hardware items (HI-) and PCB board parts (BI-) rows: adding a board.

[V] AIUPR-1.88 section 5, Record format rules 4g to 4o, and the topic
BRAINSTORM/Hardware_Tables, Decided (where the rules and the topic differ,
the rules win). This version adds a new board from its .fzz. Parts not on a
board (AIUPR - ADD HARDWARE), board updates and record conversion are not in
1.0.0: a .fzz whose file name is already a PCB board row's Part MFR Number,
and a record whose Hardware or PCB boards section is not frozen, are
refused with exit 2.

Reading the .fzz (rule 4m). The .fzz is a zip with one .fz (XML) file. Only
instances whose pcbView layer is copper0 or copper1 are parts. Skipped, and
never listed: any instance whose Fritzing ID holds "logo" or "silkscreen"
(case and spaces ignored), before anything else of it is read; the board
outline (pcbView layer "board"), which gives the size (its width and height
properties, in mm, written with one decimal) and layers; every instance on
another layer (the breadboard, schematic sub-parts, wires, copper fill);
vias, pads and copper fill by their Fritzing IDs (SKIP_IDS); any part with
"hole" in its Fritzing ID or title, or "jumper" in its Fritzing ID, title or
family. More than one board outline stops: nothing is written and the owner
is asked (exit 1). The title and family come from the lookup file, else
from the part's .fzp in the .fzz.

Each part (rules 4g and 4j):
  - Label: the "part number" property, or none. Part MFR Number: that text
    when it has no spaces and appears in the Fritzing ID or title (case and
    spaces ignored); then the Label is none.
  - Values: the instance's other properties, without "pin spacing",
    "voltageHigh" and the alternative-value lists (a name that ends in a
    number and "mm", such as capacitance5mm). A resistance gets "Ω" unless it
    ends in it. Value test: a capacitance, inductance, voltage or power must
    end in a digit, an optional space, an optional prefix p, n, µ, m, k or M,
    then F, H, V or W; one that doesn't gets a card. The values go into Part
    Description, joined by ", ": resistance, capacitance, inductance,
    voltage, power first, then the rest in file order; none when there are
    none.
  - Part Type: the Overrides file's, else the lookup file's; "ask" or none
    gives a card. Compared ignoring case and spaces; the record's first
    spelling is kept.
  - Part Title: the Overrides Item for a grouped part; otherwise the
    Fritzing title, except that a part with a resistance takes
    "<resistance> Resistor" [A] (Fritzing's title of its resistor part holds
    one fixed value, "220 Ω Resistor", whatever the drawn value).
  - Fritzing ID: word for word; none for a grouped item.
  - Status: In use. Brand, URL and vendor cells: none. Notes: "[V] <file>".
One item per Overrides Item; else per Part MFR Number; else per Fritzing ID,
values and Label. One BI- row per item and Label, Qty and Refs (natural
order, ", ") from the file.

Linking to items already in the record (rule 4j), first match wins: the
same Overrides Item (an HI- row with that Part Title and Fritzing ID none);
the same Part MFR Number; the same Fritzing ID with the same values and
Label, read from the --board file of a board that uses the item. An item
with that Fritzing ID on no board gets the card "Same as HI-0xx?". A board
file that is needed and not given stops the run (exit 2) and names it.

The board's own row: Part Type "PCB board"; Part Title the upload name
without its prefix and .fzz, underscores as spaces; Part MFR Number the name
with .fzz; Part URL --path or the default; Part Description the size,
layers, and what was checked and not; Brand and vendor cells, Fritzing ID:
none; Status picked in the form.

IDs and Date (rules 4i and 4k): each new row takes the next free number,
counting every HI-/BI- ID the record defines or its Changelog names, so a
deleted ID is never used again; Date is the clock in the record's Time zone
at the draft. The draft (JSON, a working file the owner never sees) holds
every ID, Board ID, Part ID, Label, Qty and Refs, and the record's SHA-256.
The form and the copy box (rule 4o) are made from it; "write" refuses a
record whose SHA-256 differs and any line naming an ID the draft doesn't
hold, and writes all rows or none, listing each problem by row and column.
A "Hand-wired parts" line "Same as HI-0xx" adds a BI- row with Refs none;
"New: <name>" adds an HI- row (Part Type none, Status In use) and its BI-
row, numbered after the drafted IDs. The written record must have no
format finding the old one lacked (as record_edit.py checks).

Answers: lines "<ID> <column> = <value>", "<ID> Same as HI-0xx = Yes|No" and
"Hand-wired parts = <none | Same as HI-0xx | New: <name>>"; blank lines,
lines starting with "#" and the "Changed: ..." line are skipped. A value
"n/a" (or another word for not known) in Part Type is written none.

"write" prints the text for the save's Changelog row: the IDs written.
The record is never changed: each run writes one new file named by --out.
No network; standard library only.
"""

import datetime
import html
import json
import os
import re
import sys
import xml.etree.ElementTree as ET
import zipfile

# No __pycache__ beside the scripts (rules section 2 rule 20d).
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import record_core as core  # noqa: E402

__version__ = "1.0.0"
NAME = "hardware_add.py"
CORE_NEEDED = (2, 6)
USAGE = ('usage: python3 -I hardware_add.py draft --fzz "<board.fzz>" [--name "<upload name>"] [--path "<path>"] '
         '[--board "<old.fzz>"]... --data "<DATA folder>" --by "<who>" --out "<draft.json>" "<PROJECT_X.md>"\n'
         '       python3 -I hardware_add.py form --draft "<draft.json>" [--text] --out "<form>"\n'
         '       python3 -I hardware_add.py write --draft "<draft.json>" --answers "<answers.txt>" '
         '--out "<new PROJECT_X.md>" "<PROJECT_X.md>"')
DRAFT_KIND = "hardware_add board draft"
ITEM_COLUMNS = next(l.columns for l in core.TEMPLATE_LEDGERS if l.section == core.ITEMS_LEDGER)
PART_COLUMNS = next(l.columns for l in core.TEMPLATE_LEDGERS if l.section == core.BOARD_PARTS_LEDGER)
STATUS_WORDS = ("Planned", "Have but Waiting", "In use", "Removed")
BOARD_STATUS = "In use"
NONE = "none"
OVERRIDES_FILE = "Fritzing_Part_Overrides.md"
LOOKUP_FILE = "Fritzing_Part_ID_LookupTable.md"
DEFAULT_PATH = "N:\\_ELECTRONICS\\PCB\\%s\\%s"
COPPER_LAYERS = ("copper0", "copper1")
OUTLINE_LAYER = "board"
SKIP_IDS = ("wiremoduleid", "viamoduleid", "padmoduleid", "groundplanemoduleid", "copperblockermoduleid")
LABEL_PROPERTY = "part number"
LEFT_OUT = ("pin spacing", "voltagehigh")
_ALTERNATIVE = re.compile(r"[a-z ]+[0-9.]+mm", re.IGNORECASE)
VALUE_ORDER = ("resistance", "capacitance", "inductance", "voltage", "power")
UNITS = {"capacitance": "F", "inductance": "H", "voltage": "V", "power": "W"}
OHM = "\u03a9"
_UPLOAD_PREFIX = re.compile(r"[0-9a-fA-F]{8}-")
_BY = re.compile(r"Owner|[A-Z][A-Za-z0-9]* \([^()]+\)")
_NOW = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}")
_NUMBER = re.compile(r"[0-9]+")
_ANSWER = re.compile(r"((?:HI|BI)-[0-9]{3,}) (.+?) = (.*)")
_SAME_AS = re.compile(r"Same as (HI-[0-9]{3,})")
_HAND = re.compile(r"Hand-wired parts = (.*)")
# Columns the owner can change (rule 4o).
BOARD_EDITABLE = ("Part Title", "Part Description", "Part URL", "Status", "Notes")
CARD_EDITABLE = ("Part Title", "Part Type", "Part MFR Number", "Part Description", "Part Brand Name", "Part URL",
                 "Part Vendor Name", "Part Vendor Number", "Part Vendor URL", "Notes")
MAX_FZ_BYTES = 100 * 1024 * 1024


class Stop(Exception):
    """The run can't go on: (exit code, message)."""

    def __init__(self, code, message):
        Exception.__init__(self, message)
        self.code = code
        self.message = message


def squash(text):
    """Text compared ignoring case and spaces (rule 4j)."""
    return re.sub(r"\s+", "", text or "").casefold()


def natural(ref):
    """Sort key for designators: R2 before R10."""
    return [(0, int(part), "") if part.isdigit() else (1, 0, part.casefold())
            for part in re.findall(r"[0-9]+|[^0-9]+", ref)]


def id_runs(ids):
    """"HI-001 to HI-003, HI-005, HI-006" for a list of IDs of one prefix: a
    run of three or more is written "<first> to <last>"."""
    if not ids:
        return ""
    prefix = ids[0][:3]
    numbers = sorted(int(record_id[3:]) for record_id in ids)
    runs, start, last = [], numbers[0], numbers[0]
    for number in numbers[1:] + [None]:
        if number is not None and number == last + 1:
            last = number
            continue
        if last - start >= 2:
            runs.append("%s%03d to %s%03d" % (prefix, start, prefix, last))
        else:
            runs += ["%s%03d" % (prefix, number) for number in range(start, last + 1)]
        if number is not None:
            start = last = number
    return ", ".join(runs)


# ---------------------------------------------------------------------------
# Arguments
# ---------------------------------------------------------------------------

STEPS = {
    "draft": (("--fzz", "--name", "--path", "--data", "--by", "--out", "--now"), ("--board",), (), 1),
    "form": (("--draft", "--out"), (), ("--text",), 0),
    "write": (("--draft", "--answers", "--out", "--now"), (), (), 1),
}
NEEDED = {"draft": ("--fzz", "--data", "--by", "--out"), "form": ("--draft", "--out"),
          "write": ("--draft", "--answers", "--out")}


def parse_args(args):
    """Return (step, options, paths, error)."""
    if not args or args[0] not in STEPS:
        return None, {}, [], "name the step first: draft, form or write"
    step = args[0]
    single, repeated, flags, record_count = STEPS[step]
    options = dict((name, None) for name in single)
    options.update((name, []) for name in repeated)
    options.update((name, False) for name in flags)
    paths = []
    index = 1
    while index < len(args):
        arg = args[index]
        if arg in flags:
            options[arg] = True
            index += 1
            continue
        if arg in single or arg in repeated:
            if index + 1 >= len(args):
                return step, options, paths, "%s needs a value" % arg
            if arg in repeated:
                options[arg].append(args[index + 1])
            elif options[arg] is not None:
                return step, options, paths, "%s is given twice" % arg
            else:
                options[arg] = args[index + 1]
            index += 2
            continue
        if arg.startswith("--"):
            return step, options, paths, "unknown option %s for %s" % (arg, step)
        paths.append(arg)
        index += 1
    for name in NEEDED[step]:
        if options.get(name) in (None, []):
            return step, options, paths, "%s needs %s" % (step, name)
    if len(paths) != record_count:
        return step, options, paths, ("name exactly one record" if record_count else "name no record")
    if options.get("--now") is not None and not _NOW.fullmatch(options["--now"]):
        return step, options, paths, '--now is not "YYYY-MM-DD HH:MM"'
    if options.get("--by") is not None and not _BY.fullmatch(options["--by"]):
        return step, options, paths, '--by "%s" is not Owner or <AI name> (<model>)' % options["--by"]
    return step, options, paths, ""


# ---------------------------------------------------------------------------
# The clock
# ---------------------------------------------------------------------------

def _us_eastern_now(utc):
    """America/New_York from UTC by the US rules (second Sunday of March to
    first Sunday of November, 02:00 local), for a Python without zoneinfo
    data."""
    year = utc.year

    def nth_sunday(month, nth):
        day = datetime.datetime(year, month, 1)
        day += datetime.timedelta(days=(6 - day.weekday()) % 7)
        return day + datetime.timedelta(weeks=nth - 1)

    start = nth_sunday(3, 2) + datetime.timedelta(hours=7)   # 02:00 EST = 07:00 UTC
    end = nth_sunday(11, 1) + datetime.timedelta(hours=6)    # 02:00 EDT = 06:00 UTC
    naive = utc.replace(tzinfo=None)
    return naive + datetime.timedelta(hours=-4 if start <= naive < end else -5)


def clock(record, now):
    """"YYYY-MM-DD HH:MM" in the record's Time zone (rule 9)."""
    if now is not None:
        return now
    zone = record_header(record).get("Time zone", "").strip()
    utc = datetime.datetime.now(datetime.timezone.utc)
    try:
        import zoneinfo
        local = utc.astimezone(zoneinfo.ZoneInfo(zone)).replace(tzinfo=None)
    except Exception:  # noqa: BLE001 - no zone data on this computer
        if zone != "America/New_York":
            raise Stop(2, 'the clock can\'t be read in the record\'s Time zone "%s" here' % zone)
        local = _us_eastern_now(utc)
    return local.strftime("%Y-%m-%d %H:%M")


# ---------------------------------------------------------------------------
# The record
# ---------------------------------------------------------------------------

def record_header(record):
    """The Record header table as {key: value}."""
    header = {}
    section = next((s for s in record.sections(level=2) if s.title == "Record header"), None)
    for table in (section.tables()[:1] if section is not None else []):
        for row in table.rows:
            if len(row.cells) >= 2:
                header[core.visible_text(row.cells[0]).strip()] = row.cells[1].strip()
    return header


def read_project(path):
    """Read a record and check this version can work on it."""
    try:
        record = core.read_record(path)
    except OSError as error:
        raise Stop(2, "can't read the file: %s" % (error.strerror or error))
    reason = core.why_not_a_record(record)
    if reason:
        raise Stop(2, reason)
    if core.template_version(record) is None:
        raise Stop(2, "the record has no Template key; Hardware items are in records built from the template")
    frozen = core.frozen_sections(record)
    old = [s.title for s in record.sections(level=2) if s.title in core.FROZEN_SECTIONS and s.title not in frozen]
    if old:
        raise Stop(2, "the record still has ## %s, not frozen: it is not converted; conversion is not in "
                   "hardware_add.py %s (Record format rule 15c)" % (" and ## ".join(old), __version__))
    return record


def used_numbers(record, prefix):
    """Every number of an ID with prefix the record defines or its Changelog
    names (a deleted ID is never used again, rule 5)."""
    numbers = set()
    for record_id in core.id_index(record):
        if record_id.startswith(prefix) and record_id[len(prefix):].isdigit():
            numbers.add(int(record_id[len(prefix):]))
    section = next((s for s in record.sections(level=2) if s.title == "Changelog"), None)
    for table in (section.tables()[:1] if section is not None else []):
        for row in table.rows:
            for record_id in core.changelog_named_ids(" | ".join(row.cells)):
                if record_id.startswith(prefix):
                    numbers.add(int(record_id[len(prefix):]))
    return numbers


def record_part_types(record):
    """{squashed Part Type: the record's first spelling}."""
    types = {}
    for row in core.ledger_rows(record, core.ITEMS_LEDGER):
        value = row["values"].get("Part Type", "")
        if value and value != NONE:
            types.setdefault(squash(value), value)
    return types


# ---------------------------------------------------------------------------
# DATA
# ---------------------------------------------------------------------------

def read_table(path, columns):
    """The rows of the first Markdown table of a DATA file, as dicts."""
    try:
        with open(path, "r", encoding="utf-8") as handle:
            text = handle.read()
    except OSError as error:
        raise Stop(2, "can't read %s: %s" % (path, error.strerror or error))
    record = core.parse_text(text, path)
    for _section, table in record.tables():
        names = [core.visible_text(cell).strip() for cell in table.header]
        if all(column in names for column in columns):
            return [dict((name, core.visible_text(row.cells[index]).strip() if index < len(row.cells) else "")
                         for index, name in enumerate(names)) for row in table.rows]
    raise Stop(2, "%s has no table with the columns %s" % (path, ", ".join(columns)))


def read_data(folder):
    """({squashed ID: Overrides row}, {squashed ID: lookup row})."""
    overrides = read_table(os.path.join(folder, OVERRIDES_FILE), ("Fritzing part ID", "Item", "Part Type"))
    lookup = read_table(os.path.join(folder, LOOKUP_FILE), ("Fritzing part ID", "Fritzing title", "Family",
                                                            "Part Type"))
    over = {}
    for row in overrides:
        over.setdefault(squash(row["Fritzing part ID"]), row)
    look = {}
    for row in lookup:
        look.setdefault(squash(row["Fritzing part ID"]), row)
    return over, look


# ---------------------------------------------------------------------------
# The .fzz
# ---------------------------------------------------------------------------

def upload_name(name):
    """The file name without a random upload prefix."""
    base = os.path.basename(name.replace("\\", "/"))
    return base[_UPLOAD_PREFIX.match(base).end():] if _UPLOAD_PREFIX.match(base) else base


def read_fzz(path):
    """Return (outlines, instances, fzp): outlines as [{property: value}];
    instances on the copper layers as dicts (id, ref, properties as a list
    of pairs); fzp as {squashed Fritzing ID: (title, family)} from the
    .fzp files in the .fzz. Logo and silkscreen instances are passed over
    by their Fritzing ID before anything else of them is read."""
    try:
        archive = zipfile.ZipFile(path)
    except (OSError, zipfile.BadZipFile) as error:
        raise Stop(2, "can't read the .fzz %s: %s" % (path, error))
    with archive:
        members = [info for info in archive.infolist() if info.filename.lower().endswith(".fz")
                   and "/" not in info.filename]
        if len(members) != 1:
            raise Stop(2, "the .fzz holds %d .fz files at its top; one is needed" % len(members))
        if members[0].file_size > MAX_FZ_BYTES:
            raise Stop(2, "the .fz file is over %d bytes" % MAX_FZ_BYTES)
        data = archive.read(members[0])
        fzp = {}
        for info in archive.infolist():
            found = re.fullmatch(r"part\.(.+)\.fzp", info.filename)
            if found and info.file_size <= MAX_FZ_BYTES:
                try:
                    root = ET.fromstring(_no_doctype(archive.read(info)))
                except ET.ParseError:
                    continue
                family = next((p.text or "" for p in root.iter("property") if p.get("name") == "family"), "")
                fzp[squash(found.group(1))] = ((root.findtext("title") or "").strip(), family.strip())
    try:
        root = ET.fromstring(_no_doctype(data))
    except ET.ParseError as error:
        raise Stop(2, "the .fz file is not XML that can be read: %s" % error)
    outlines, instances = [], []
    for instance in root.iter("instance"):
        module = instance.get("moduleIdRef", "")
        key = squash(module)
        if "logo" in key or "silkscreen" in key:
            continue
        pcb = instance.find("views/pcbView")
        layer = pcb.get("layer", "") if pcb is not None else ""
        if layer == OUTLINE_LAYER:
            outlines.append(dict((p.get("name", ""), p.get("value", "")) for p in instance.findall("property")))
            continue
        if layer not in COPPER_LAYERS or key in SKIP_IDS:
            continue
        instances.append({"id": module, "ref": (instance.findtext("title") or "").strip(),
                          "properties": [(p.get("name", ""), p.get("value", "")) for p in instance.findall("property")]})
    return outlines, instances, fzp


def _no_doctype(data):
    """Refuse XML with a DOCTYPE (no entity expansion from an upload)."""
    if b"<!DOCTYPE" in data[:4096].upper() or b"<!ENTITY" in data.upper():
        raise Stop(2, "the .fzz holds XML with a DOCTYPE or ENTITY; not read")
    return data


def board_size(outline):
    """("83.4 x 56.8 mm", "2") from an outline's properties."""
    try:
        width, height = float(outline.get("width", "")), float(outline.get("height", ""))
        size = "%.1f x %.1f mm" % (width, height)
    except ValueError:
        size = NONE
    return size, outline.get("layers", "").strip() or NONE


def value_problem(name, value):
    """The value test (rule 4j): None, or why the value gets a card."""
    unit = UNITS.get(name.casefold())
    if unit is None:
        return None
    if re.search(r"[0-9] ?[pnµmkM]?%s$" % unit, value):
        return None
    return ('%s "%s" does not end in %s with an optional prefix p, n, \u00b5, m, k or M' % (name, value, unit))


def part_facts(instance, over, look, fzp):
    """Everything the draft needs about one copper instance, or None when it
    is skipped (holes and jumpers)."""
    fid = instance["id"]
    key = squash(fid)
    looked = look.get(key, {})
    title, family = looked.get("Fritzing title", ""), looked.get("Family", "")
    if not title:
        title, family = fzp.get(key, ("", ""))
    if "hole" in key or "hole" in squash(title):
        return None
    if any("jumper" in squash(text) for text in (fid, title, family)):
        return None
    label_text = ""
    values, problems = [], []
    for name, value in instance["properties"]:
        lower = name.casefold().strip()
        if lower == LABEL_PROPERTY:
            label_text = value.strip()
            continue
        if lower in LEFT_OUT or _ALTERNATIVE.fullmatch(lower):
            continue
        value = value.strip()
        if lower == "resistance" and value and not value.endswith((OHM, "\u2126")):
            value += OHM
        problem = value_problem(lower, value)
        if problem:
            problems.append(problem)
        values.append((lower, value))
    values.sort(key=lambda pair: VALUE_ORDER.index(pair[0]) if pair[0] in VALUE_ORDER else len(VALUE_ORDER))
    mfr = NONE
    if label_text and " " not in label_text and (squash(label_text) in key or squash(label_text) in squash(title)):
        mfr = label_text
    label = NONE if mfr != NONE or not label_text else label_text
    overrides = over.get(key)
    item = overrides.get("Item", "").strip() if overrides else ""
    item = "" if squash(item) in ("", NONE) else item
    part_type = (overrides.get("Part Type", "").strip() if overrides else "") or looked.get("Part Type", "").strip()
    resistance = next((value for name, value in values if name == "resistance"), "")
    if item:
        part_title = item
    elif resistance:
        part_title = "%s Resistor" % resistance
    else:
        part_title = title or fid
    return {"ref": instance["ref"], "fritzing_id": fid, "title": part_title, "item": item, "mfr": mfr,
            "label": label, "values": values, "value_problems": problems, "part_type": part_type}


def identity(facts):
    """The key that makes two parts one item (rule 4j)."""
    if facts["item"]:
        return ("item", squash(facts["item"]))
    if facts["mfr"] != NONE:
        return ("mfr", squash(facts["mfr"]))
    return ("fritzing", squash(facts["fritzing_id"]), tuple(sorted((n, squash(v)) for n, v in facts["values"])),
            squash(facts["label"]))


# ---------------------------------------------------------------------------
# Step 1: the draft
# ---------------------------------------------------------------------------

def old_board_parts(record, boards, needed_board, cache):
    """{ref: facts} of a board of the record, from its --board file."""
    if needed_board in cache:
        return cache[needed_board]
    wanted = squash(needed_board)
    path = next((given for given in boards if squash(upload_name(given)) == wanted), None)
    if path is None:
        raise Stop(2, "give the checkpoint copy of %s with --board: a link needs its values (Record format rule 4j)"
                   % needed_board)
    _outlines, instances, fzp = read_fzz(path)
    cache[needed_board] = dict((instance["ref"], instance) for instance in instances), fzp
    return cache[needed_board]


def link_existing(record, facts, boards, over, look, cache):
    """(HI- ID linked, or None; HI- ID for a "Same as" card, or None)."""
    items = core.ledger_rows(record, core.ITEMS_LEDGER)
    if facts["item"]:
        for row in items:
            if squash(row["values"].get("Part Title")) == squash(facts["item"]) and \
                    squash(row["values"].get("Fritzing ID")) == NONE:
                return row["id"], None
        return None, None
    if facts["mfr"] != NONE:
        for row in items:
            if squash(row["values"].get("Part MFR Number")) == squash(facts["mfr"]):
                return row["id"], None
    by_id = dict((row["id"], row) for row in items)
    parts = core.ledger_rows(record, core.BOARD_PARTS_LEDGER)
    same_as = None
    for row in items:
        if squash(row["values"].get("Fritzing ID")) != squash(facts["fritzing_id"]):
            continue
        uses = [part for part in parts if part["values"].get("Part ID") == row["id"]
                and squash(part["values"].get("Refs")) != NONE]
        if not uses:
            same_as = same_as or row["id"]
            continue
        for part in uses:
            board = by_id.get(part["values"].get("Board ID"))
            if board is None:
                continue
            instances, fzp = old_board_parts(record, boards, board["values"].get("Part MFR Number", ""), cache)
            ref = part["values"].get("Refs", "").split(",")[0].strip()
            if ref not in instances:
                continue
            old = part_facts(instances[ref], over, look, fzp)
            if old is not None and identity(old) == identity(facts):
                return row["id"], None
    return None, same_as


def blank_item(item_id, date, by):
    return dict((column, NONE) for column in ITEM_COLUMNS) | {"ID": item_id, "Date": date, "By": by}


def make_draft(path, options):
    """Build the draft dict for a new board."""
    record = read_project(path)
    name = upload_name(options["--name"] or options["--fzz"])
    if not name.lower().endswith(".fzz"):
        raise Stop(2, 'the board file name "%s" does not end in .fzz' % name)
    for row in core.ledger_rows(record, core.ITEMS_LEDGER):
        if squash(row["values"].get("Part MFR Number")) == squash(name):
            raise Stop(2, "%s is already %s's Part MFR Number: this is a board update, which is not in "
                       "hardware_add.py %s (Record format rule 4n)" % (name, row["id"], __version__))
    over, look = read_data(options["--data"])
    outlines, instances, fzp = read_fzz(options["--fzz"])
    problems = []
    if len(outlines) != 1:
        problems.append({"id": "board", "column": "Part Description",
                         "problem": "the .fzz has %d board outlines; one board per .fzz: which one is the board? "
                                    "(Record format rule 4m)" % len(outlines)})
        return record, None, problems
    date = clock(record, options["--now"])
    by = options["--by"]
    types = record_part_types(record)
    hi_numbers, bi_numbers = used_numbers(record, "HI-"), used_numbers(record, "BI-")
    next_hi = [max(hi_numbers) + 1 if hi_numbers else 1]
    next_bi = [max(bi_numbers) + 1 if bi_numbers else 1]

    def new_id(counter, prefix):
        value = "%s%03d" % (prefix, counter[0])
        counter[0] += 1
        return value

    size, layers = board_size(outlines[0])
    stem = name[:-4]
    board = blank_item(new_id(next_hi, "HI-"), date, by)
    board.update({"Part Title": stem.replace("_", " "), "Part Type": core.BOARD_PART_TYPE, "Part MFR Number": name,
                  "Part Description": "%s, %s layers; checked: the parts on the copper layers, read by %s %s; "
                                      "not checked: wiring and footprints" % (size, layers, NAME, __version__),
                  "Part URL": options["--path"] or DEFAULT_PATH % (stem, name),
                  "Status": "", "Notes": "[V] %s, read %s" % (name, date)})
    groups = {}
    order = []
    cache = {}
    for instance in instances:
        facts = part_facts(instance, over, look, fzp)
        if facts is None:
            continue
        key = identity(facts)
        if key not in groups:
            groups[key] = {"facts": facts, "refs": [], "labels": {}}
            order.append(key)
        group = groups[key]
        group["refs"].append(facts["ref"])
        group["labels"].setdefault(facts["label"] if facts["item"] else NONE if facts["mfr"] != NONE else
                                   facts["label"], []).append(facts["ref"])
    order.sort(key=lambda key: natural(sorted(groups[key]["refs"], key=natural)[0]))
    items, cards, links, parts = [], [], [], []
    for key in order:
        group = groups[key]
        facts = group["facts"]
        linked, same_as = link_existing(record, facts, options["--board"], over, look, cache)
        refs = sorted(group["refs"], key=natural)
        if linked:
            item_id = linked
            links.append({"refs": refs, "item": linked})
        else:
            item_id = new_id(next_hi, "HI-")
            part_type = facts["part_type"]
            reasons = []
            if squash(part_type) in ("", "ask"):
                reasons.append("Part Type is %s in the DATA files: pick one, or none"
                               % ("ask" if squash(part_type) == "ask" else "missing"))
                part_type = "ask"
            elif squash(part_type) in types:
                part_type = types[squash(part_type)]
            else:
                types[squash(part_type)] = part_type
            reasons += facts["value_problems"]
            if same_as:
                reasons.append("Same as %s? It has the same Fritzing ID and is on no board, so its values can't be "
                               "compared" % same_as)
            row = blank_item(item_id, date, by)
            row.update({"Part Title": facts["title"], "Part Type": part_type, "Part MFR Number": facts["mfr"],
                        "Part Description": ", ".join(value for _name, value in facts["values"]) or NONE,
                        "Status": BOARD_STATUS, "Fritzing ID": NONE if facts["item"] else facts["fritzing_id"],
                        "Notes": "[V] %s" % name})
            items.append({"row": row, "refs": refs})
            if reasons:
                cards.append({"id": item_id, "reasons": reasons, "same_as": same_as})
        for label in sorted(group["labels"], key=lambda label: natural(sorted(group["labels"][label], key=natural)[0])):
            label_refs = sorted(group["labels"][label], key=natural)
            parts.append({"ID": None, "Board ID": board["ID"], "Part ID": item_id, "Label": label,
                          "Qty": str(len(label_refs)), "Refs": ", ".join(label_refs)})
    parts.sort(key=lambda part: natural(part["Refs"].split(", ")[0]))
    for part in parts:
        part["ID"] = new_id(next_bi, "BI-")
        part.update({"Date": date, "Notes": NONE, "By": by})
    draft = {"kind": DRAFT_KIND, "script": NAME, "version": __version__,
             "record": {"name": os.path.basename(path), "sha256": record.sha256},
             "fzz": {"name": name, "sha256": file_sha256(options["--fzz"])},
             "date": date, "by": by, "board": board, "items": items, "parts": parts, "cards": cards,
             "links": links, "next": {"HI-": next_hi[0], "BI-": next_bi[0]},
             "part_types": sorted(set(types.values()), key=str.casefold)}
    draft["drafted"] = [board["ID"]] + [item["row"]["ID"] for item in items] + [part["ID"] for part in parts]
    return record, draft, problems


def file_sha256(path):
    import hashlib
    with open(path, "rb") as handle:
        return hashlib.sha256(handle.read()).hexdigest()


# ---------------------------------------------------------------------------
# Step 2: the form and the copy box (rule 4o)
# ---------------------------------------------------------------------------

def form_fields(draft):
    """[(ID, column, value, editable, kind)] in form order; kind is "status",
    "fixed", "same", "parttype" or "text"."""
    fields = []
    board = draft["board"]
    for column in ITEM_COLUMNS:
        if column in ("ID", "Date", "By"):
            fields.append((board["ID"], column, board[column], False, "fixed"))
        elif column == "Status":
            fields.append((board["ID"], column, board[column], True, "status"))
        else:
            fields.append((board["ID"], column, board[column], column in BOARD_EDITABLE, "text"))
    by_id = dict((item["row"]["ID"], item["row"]) for item in draft["items"])
    for card in draft["cards"]:
        row = by_id[card["id"]]
        for column in ITEM_COLUMNS:
            if column in CARD_EDITABLE:
                fields.append((card["id"], column, row[column], True, "parttype" if column == "Part Type" else "text"))
            else:
                fields.append((card["id"], column, row[column], False, "fixed"))
        if card.get("same_as"):
            fields.append((card["id"], "Same as %s" % card["same_as"], "", True, "same"))
    return fields


def copy_box(draft):
    """The copy box: one "<ID> <column> = <value>" line per field the owner
    can change; card reasons as "#" lines."""
    lines = ["# %s form for %s, drafted %s. Edit the values after \" = \" and send every line back."
             % (NAME, draft["fzz"]["name"], draft["date"])]
    reasons = dict((card["id"], card["reasons"]) for card in draft["cards"])
    shown = set()
    for record_id, column, value, editable, kind in form_fields(draft):
        if record_id in reasons and record_id not in shown:
            shown.add(record_id)
            lines += ["# %s card: %s" % (record_id, reason) for reason in reasons[record_id]]
        if not editable:
            continue
        if kind == "status" and value not in STATUS_WORDS:
            value = " | ".join(STATUS_WORDS)
            lines.append("# %s Status: keep one of the four words" % record_id)
        if kind == "same":
            value = "Yes | No"
            lines.append("# %s: keep Yes or No" % record_id)
        lines.append("%s %s = %s" % (record_id, column, value))
    lines.append("Hand-wired parts = none")
    return "\n".join(lines) + "\n"


FORM_STYLE = """body{font-family:system-ui,sans-serif;margin:16px;max-width:980px}
fieldset{margin:12px 0;border:1px solid #999;border-radius:6px}legend{font-weight:600}
label{display:grid;grid-template-columns:190px 1fr;gap:8px;margin:4px 0;align-items:center}
input,select,textarea{font:inherit;padding:3px}input[readonly]{background:#eee;border:1px solid #ccc}
.changed{outline:2px solid #d80}.reason{color:#a00;margin:4px 0}table{border-collapse:collapse;font-size:90%}
td,th{border:1px solid #bbb;padding:2px 6px;text-align:left}pre{white-space:pre-wrap;background:#f4f4f4;padding:8px}
button{margin:6px 6px 0 0;padding:4px 12px}"""

FORM_SCRIPT = """const fields=[...document.querySelectorAll('[data-col]')];
function mark(){for(const f of fields){f.classList.toggle('changed',f.value!==f.dataset.start);}}
function lines(){const out=[];const changed=[];for(const f of fields){if(f.readOnly||f.disabled)continue;
let v=f.value.trim();if(v==='')v='none';const name=f.dataset.id+' '+f.dataset.col;
if(f.value!==f.dataset.start)changed.push(name);out.push(name+' = '+v);}
let hw=document.getElementById('hand').value.split('\\n').map(s=>s.trim()).filter(s=>s);if(!hw.length)hw=['none'];
for(const h of hw)out.push('Hand-wired parts = '+h);
return 'Changed: '+(changed.length?changed.join(', '):'none')+'\\n'+out.join('\\n');}
function send(){const t=lines();document.getElementById('out').textContent=t;
if(typeof window.sendPrompt==='function'){window.sendPrompt(t);}else if(navigator.clipboard){navigator.clipboard.writeText(t);}}
function copyAll(){const t=lines();document.getElementById('out').textContent=t;if(navigator.clipboard)navigator.clipboard.writeText(t);}
function reset(){for(const f of fields)f.value=f.dataset.start;document.getElementById('hand').value='none';mark();
document.getElementById('out').textContent='';}
for(const f of fields)f.addEventListener('input',mark);"""


def form_html(draft):
    """The web form (rule 4o), with the copy box below it."""
    esc = html.escape
    reasons = dict((card["id"], card["reasons"]) for card in draft["cards"])
    types = draft.get("part_types", [])
    out = ["<!DOCTYPE html>", '<html lang="en"><head><meta charset="utf-8">',
           "<title>Board %s</title><style>%s</style></head><body>" % (esc(draft["fzz"]["name"]), FORM_STYLE),
           "<h1>Board %s</h1>" % esc(draft["fzz"]["name"]),
           "<p>Made by %s %s from the draft of %s. ID, Date and By are set by the script.</p>"
           % (NAME, __version__, esc(draft["date"])),
           '<datalist id="types">%s</datalist>' % "".join('<option value="%s">' % esc(t) for t in types + [NONE])]
    current = None
    for record_id, column, value, editable, kind in form_fields(draft):
        if record_id != current:
            if current is not None:
                out.append("</fieldset>")
            current = record_id
            title = "The board's own row" if record_id == draft["board"]["ID"] else "Card"
            out.append("<fieldset><legend>%s: %s</legend>" % (title, esc(record_id)))
            out += ['<p class="reason">%s</p>' % esc(reason) for reason in reasons.get(record_id, [])]
        attrs = 'data-id="%s" data-col="%s"' % (esc(record_id), esc(column))
        if kind == "status":
            options = "".join('<option%s>%s</option>' % (" selected" if word == value else "", esc(word))
                              for word in STATUS_WORDS)
            start = value if value in STATUS_WORDS else ""
            if not start:
                options = '<option value="" selected>pick one</option>' + options
            out.append('<label>%s<select %s data-start="%s">%s</select></label>' % (esc(column), attrs, esc(start),
                                                                                    options))
        elif kind == "same":
            out.append('<label>%s?<select %s data-start=""><option value="" selected>pick one</option>'
                       "<option>Yes</option><option>No</option></select></label>" % (esc(column), attrs))
        elif not editable:
            out.append('<label>%s<input %s value="%s" data-start="%s" readonly></label>'
                       % (esc(column), attrs if column != "Status" else 'data-fixed="1"', esc(value), esc(value)))
        else:
            extra = ' list="types"' if kind == "parttype" else ""
            out.append('<label>%s<input %s value="%s" data-start="%s"%s></label>'
                       % (esc(column), attrs, esc(value), esc(value), extra))
    if current is not None:
        out.append("</fieldset>")
    out.append('<fieldset><legend>Hand-wired parts</legend><p>none, or one line each: Same as HI-0xx, or New: '
               '&lt;name&gt;</p><textarea id="hand" rows="3" cols="60">none</textarea></fieldset>')
    out.append('<button onclick="send()">Send edits</button><button onclick="copyAll()">Copy</button>'
               '<button onclick="reset()">Reset</button><pre id="out"></pre>')
    added = [item["row"] for item in draft["items"] if item["row"]["ID"] not in reasons]
    out.append("<h2>Rows added with no card</h2><table><tr>%s</tr>" % "".join(
        "<th>%s</th>" % esc(column) for column in ("ID", "Part Title", "Part Type", "Part Description",
                                                   "Fritzing ID")))
    for row in added:
        out.append("<tr>%s</tr>" % "".join("<td>%s</td>" % esc(row[column]) for column in
                                            ("ID", "Part Title", "Part Type", "Part Description", "Fritzing ID")))
    out.append("</table>")
    for link in draft["links"]:
        out.append("<p>%s linked to %s, with no card.</p>" % (esc(", ".join(link["refs"])), esc(link["item"])))
    out.append("<h2>PCB board parts</h2><table><tr>%s</tr>" % "".join("<th>%s</th>" % esc(c) for c in
                                                                      ("ID", "Board ID", "Part ID", "Label", "Qty",
                                                                       "Refs")))
    for part in draft["parts"]:
        out.append("<tr>%s</tr>" % "".join("<td>%s</td>" % esc(part[c]) for c in
                                            ("ID", "Board ID", "Part ID", "Label", "Qty", "Refs")))
    out.append("</table><h2>Copy box</h2><pre>%s</pre>" % esc(copy_box(draft)))
    out.append("<script>%s</script></body></html>" % FORM_SCRIPT)
    return "\n".join(out) + "\n"


# ---------------------------------------------------------------------------
# Step 3: write
# ---------------------------------------------------------------------------

def read_draft(path):
    try:
        with open(path, "r", encoding="utf-8") as handle:
            draft = json.load(handle)
    except (OSError, ValueError) as error:
        raise Stop(2, "can't read the draft %s: %s" % (path, error))
    if not isinstance(draft, dict) or draft.get("kind") != DRAFT_KIND:
        raise Stop(2, "%s is not a %s draft" % (path, NAME))
    return draft


def apply_answers(draft, text, problems):
    """Return (board row, item rows, same-as answers, hand-wired lines)."""
    board = dict(draft["board"])
    items = dict((item["row"]["ID"], dict(item["row"])) for item in draft["items"])
    cards = dict((card["id"], card) for card in draft["cards"])
    drafted = set(draft["drafted"])
    same, hand = {}, []
    for number, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#") or line.startswith("Changed:"):
            continue
        found = _HAND.fullmatch(line)
        if found:
            hand.append(found.group(1).strip())
            continue
        found = _ANSWER.fullmatch(line)
        if not found:
            problems.append({"id": "line %d" % number, "column": "", "problem": 'not "<ID> <column> = <value>": %s'
                             % line[:80]})
            continue
        record_id, column, value = found.group(1), found.group(2).strip(), found.group(3).strip()
        if record_id not in drafted:
            problems.append({"id": record_id, "column": column, "problem": "not an ID of this draft; IDs come from "
                             "the draft only (Record format rule 4i)"})
            continue
        same_column = _SAME_AS.fullmatch(column)
        if same_column:
            card = cards.get(record_id)
            if card is None or card.get("same_as") != same_column.group(1):
                problems.append({"id": record_id, "column": column, "problem": "this draft asks no such question"})
            elif value.casefold() not in ("yes", "no"):
                problems.append({"id": record_id, "column": column, "problem": 'answer Yes or No, not "%s"' % value})
            else:
                same[record_id] = value.casefold() == "yes"
            continue
        row = board if record_id == board["ID"] else items.get(record_id)
        if row is None or column not in ITEM_COLUMNS:
            problems.append({"id": record_id, "column": column, "problem": "not a column the owner can change here"})
            continue
        editable = BOARD_EDITABLE if row is board else CARD_EDITABLE if record_id in cards else ()
        if column not in editable:
            if value != row[column]:
                problems.append({"id": record_id, "column": column, "problem": "can't be changed on this form"})
            continue
        if not value:
            problems.append({"id": record_id, "column": column, "problem": "is empty; write none"})
            continue
        if column == "Part Type" and (core._not_known(value) or squash(value) == NONE):
            value = NONE
        row[column] = value
    return board, items, same, hand


def check_rows(board, items, cards, same, types, problems):
    """The checks of the rows before writing."""
    if board["Status"] not in STATUS_WORDS:
        problems.append({"id": board["ID"], "column": "Status", "problem": "pick one of: %s" % ", ".join(STATUS_WORDS)})
    for card in cards:
        row = items[card["id"]]
        if squash(row["Part Type"]) == "ask":
            problems.append({"id": card["id"], "column": "Part Type", "problem": "still ask: pick a Part Type, or none"})
        if card.get("same_as") and card["id"] not in same:
            problems.append({"id": card["id"], "column": "Same as %s" % card["same_as"], "problem": "answer Yes or No"})
    for row in [board] + list(items.values()):
        if row["Part Type"] not in (NONE, core.BOARD_PART_TYPE):
            row["Part Type"] = types.setdefault(squash(row["Part Type"]), row["Part Type"])
        for column in ITEM_COLUMNS:
            value = row[column]
            if not value.strip() and column != "Status":
                problems.append({"id": row["ID"], "column": column, "problem": "is empty; write none"})
            elif len(value.replace("|", "\\|")) > core.LONG_CELL_CHARS:
                problems.append({"id": row["ID"], "column": column, "problem": "is %d characters; a cell holds at "
                                 "most %d" % (len(value), core.LONG_CELL_CHARS)})


def table_line(columns, row):
    return "| %s |" % " | ".join(row[column].replace("|", "\\|") for column in columns)


def insert_rows(lines, title, columns, rows):
    """Lines with rows added at the end of ## title's table; the section or
    its table is made when missing (template order)."""
    if not rows:
        return lines
    text = "\n".join(lines) + "\n"
    record = core.parse_text(text, "")
    new = [table_line(columns, row) for row in rows]
    section = next((s for s in record.sections(level=2) if s.title == title), None)
    header = ["| %s |" % " | ".join(columns), "|" + "---|" * len(columns)]
    if section is not None:
        tables = section.tables()
        if tables:
            return lines[:tables[0].last_line] + new + lines[tables[0].last_line:]
        block = next((b for b in section.blocks if core._is_none_line(b)), None)
        if block is not None:
            return lines[:block.first_line - 1] + header + new + lines[block.last_line:]
        return lines[:section.line] + [""] + header + new + lines[section.line:]
    order = [name for name, _needed in core.SECTION_NAMES_TEMPLATE]
    place = order.index(title)
    after = next((s for s in record.sections(level=2) if s.title in order and order.index(s.title) > place), None)
    at = after.line - 1 if after is not None else len(lines)
    return lines[:at] + ["## %s" % title, ""] + header + new + [""] + lines[at:]


def write_record(path, options, output):
    """Step 3. Return the exit code."""
    record = read_project(path)
    draft = read_draft(options["--draft"])
    if draft["record"]["sha256"] != record.sha256:
        raise Stop(1, "the record changed since the draft was made (SHA-256 %s, the draft's %s); draft it again"
                   % (record.sha256, draft["record"]["sha256"]))
    try:
        with open(options["--answers"], "r", encoding="utf-8") as handle:
            text = handle.read()
    except OSError as error:
        raise Stop(2, "can't read the answers: %s" % (error.strerror or error))
    problems = output["problems"]
    board, items, same, hand = apply_answers(draft, text, problems)
    types = record_part_types(record)
    check_rows(board, items, draft["cards"], same, types, problems)
    parts = [dict(part) for part in draft["parts"]]
    for card in draft["cards"]:
        if same.get(card["id"]):
            del items[card["id"]]
            for part in parts:
                if part["Part ID"] == card["id"]:
                    part["Part ID"] = card["same_as"]
    known = set(row["id"] for row in core.ledger_rows(record, core.ITEMS_LEDGER)) | set(items) | {board["ID"]}
    next_hi, next_bi = draft["next"]["HI-"], draft["next"]["BI-"]
    hand_counts, new_hand = {}, []
    for line in hand:
        if squash(line) in (NONE, ""):
            continue
        found = re.fullmatch(r"Same as (HI-[0-9]{3,})", line, re.IGNORECASE)
        if found:
            part_id = found.group(1).upper()
            if part_id not in known or part_id == board["ID"]:
                problems.append({"id": "Hand-wired parts", "column": "", "problem": "%s is not a part of the record "
                                 "or this draft" % part_id})
            else:
                hand_counts[part_id] = hand_counts.get(part_id, 0) + 1
            continue
        found = re.fullmatch(r"New: (.+)", line, re.IGNORECASE)
        if not found:
            problems.append({"id": "Hand-wired parts", "column": "", "problem": 'not "none", "Same as HI-0xx" or '
                             '"New: <name>": %s' % line[:80]})
            continue
        row = blank_item("HI-%03d" % next_hi, draft["date"], draft["by"])
        next_hi += 1
        row.update({"Part Title": found.group(1).strip(), "Status": BOARD_STATUS,
                    "Notes": "From the owner's form, %s" % draft["date"]})
        new_hand.append(row)
        hand_counts[row["ID"]] = hand_counts.get(row["ID"], 0) + 1
    for part_id, count in hand_counts.items():
        parts.append({"ID": "BI-%03d" % next_bi, "Date": draft["date"], "Board ID": board["ID"], "Part ID": part_id,
                      "Label": NONE, "Qty": str(count), "Refs": NONE, "Notes": NONE, "By": draft["by"]})
        next_bi += 1
    if problems:
        return 1
    rows = [board] + [items[item["row"]["ID"]] for item in draft["items"] if item["row"]["ID"] in items] + new_hand
    lines = insert_rows(list(record.lines), core.ITEMS_LEDGER, ITEM_COLUMNS, rows)
    lines = insert_rows(lines, core.BOARD_PARTS_LEDGER, PART_COLUMNS, parts)
    new_text = "\n".join(lines) + "\n"
    edited = core.parse_text(new_text, record.path, len(new_text.encode("utf-8")), "")
    edited.bom = False
    before, after = finding_keys(core.check_format(record)), finding_keys(core.check_format(edited))
    for key in sorted(after):
        if after[key] > before.get(key, 0):
            problems.append({"id": "record", "column": "", "problem": "the rows add a finding: %s: %s" % key})
    if problems:
        return 1
    if os.path.exists(options["--out"]):
        raise Stop(2, "the output file %s exists already" % options["--out"])
    data = new_text.encode("utf-8")
    with open(options["--out"], "xb") as handle:
        handle.write(data)
    hi_ids = [row["ID"] for row in rows]
    bi_ids = [part["ID"] for part in parts]
    output.update({"out": options["--out"], "out_bytes": len(data), "written": hi_ids + bi_ids,
                   "changelog": "%s %s wrote %s and %s (board %s)." % (NAME, __version__, id_runs(hi_ids),
                                                                     id_runs(bi_ids), draft["fzz"]["name"])})
    return 0


def finding_keys(findings):
    """Findings as (kind, text with every number N), counted (record_edit.py)."""
    keys = {}
    for finding in findings:
        key = (finding.kind, _NUMBER.sub("N", finding.text))
        keys[key] = keys.get(key, 0) + 1
    return keys


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def write_new(path, text):
    if os.path.exists(path):
        raise Stop(2, "the output file %s exists already" % path)
    data = text.encode("utf-8")
    with open(path, "xb") as handle:
        handle.write(data)
    return len(data)


def run(step, options, paths, output):
    """Do one step; fill output; return the exit code."""
    if step == "draft":
        if os.path.exists(options["--out"]):
            raise Stop(2, "the output file %s exists already" % options["--out"])
        _record, draft, problems = make_draft(paths[0], options)
        output["problems"] = problems
        if problems:
            return 1
        output["out_bytes"] = write_new(options["--out"], json.dumps(draft, indent=1, ensure_ascii=False,
                                                                     sort_keys=True) + "\n")
        output["out"] = options["--out"]
        output["counts"] = {"hardware_items": 1 + len(draft["items"]), "pcb_board_parts": len(draft["parts"]),
                            "cards": len(draft["cards"]), "links": len(draft["links"])}
        output["cards"] = [{"id": card["id"], "reasons": card["reasons"]} for card in draft["cards"]]
        return 0
    if step == "form":
        draft = read_draft(options["--draft"])
        text = copy_box(draft) if options["--text"] else form_html(draft)
        output["out_bytes"] = write_new(options["--out"], text)
        output["out"] = options["--out"]
        return 0
    return write_record(paths[0], options, output)


def main(argv, out=print):
    output = {"script": NAME, "version": __version__, "core": core.__version__, "exit_code": 2, "error": "",
              "step": None, "out": None, "out_bytes": None, "problems": []}
    step, options, paths, error = parse_args(list(argv[1:]))
    output["step"] = step
    if not error and tuple(int(part) for part in core.__version__.split(".")[:2]) < CORE_NEEDED:
        error = "record_core.py is %s; this script needs %d.%d or later" % ((core.__version__,) + CORE_NEEDED)
    code = 2
    if error:
        output["error"] = error
    else:
        try:
            code = run(step, options, paths, output)
        except Stop as stop:
            code = stop.code
            if stop.code == 1:
                output["problems"].append({"id": "record", "column": "", "problem": stop.message})
            else:
                output["error"] = stop.message
    output["exit_code"] = code
    out(json.dumps(output, sort_keys=True, ensure_ascii=False))
    out("%s %s, record_core %s" % (NAME, __version__, core.__version__))
    if code == 2:
        out("could not run: %s" % output["error"])
        if error:
            out(USAGE)
    elif code == 1:
        for problem in output["problems"]:
            out("not written: %s%s: %s" % (problem["id"], " " + problem["column"] if problem["column"] else "",
                                           problem["problem"]))
    elif step == "draft":
        counts = output["counts"]
        out("draft written to %s: %d hardware item, %d board part rows, %d cards, %d links"
            % (output["out"], counts["hardware_items"], counts["pcb_board_parts"], counts["cards"], counts["links"]))
        for card in output["cards"]:
            out("card %s: %s" % (card["id"], "; ".join(card["reasons"])))
    elif step == "form":
        out("%s written to %s, %d bytes" % ("copy box" if options["--text"] else "form", output["out"],
                                           output["out_bytes"]))
    else:
        out("record written to %s, %d bytes; rows %s" % (output["out"], output["out_bytes"],
                                                        ", ".join(output["written"])))
        out("Changelog: %s" % output["changelog"])
    return code


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    sys.exit(main(sys.argv))
