# Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
# Anything an AI wrote without [M] or [A] is a verified fact.
#
# Name:    dled_note.py
# Version: 1.0.0
# Date:    2027-01-02
# Usage:   python3 -I dled_note.py [--attached] "<Checkpoint_X.zip>"
#            --attached  the .zip is one the owner uploaded: its file time
#                        is only the upload time, so the time shown is the
#                        handoff's Made time, without seconds.
#            --bytes N   for the test suite only: use N as the size in place
#                        of the file's. An AI never passes it.
#            --mtime "YYYY-MM-DD HH:MM:SS"
#                        for the test suite only: use this America/New_York
#                        time in place of the file's. An AI never passes it.
# Output:  line 1: one JSON object (keys sorted); then exactly three lines:
#            DOWNLOADED: <name>
#            Size:       <size> (<bytes> bytes)
#            Modified:   <Day>, <Month> <d>, <yyyy>, <h>:<mm>[:<ss>] AM|PM
# Exit:    0 the note was printed; 2 could not run (bad arguments, a file
#          that can't be read, not a .zip, not a checkpoint: not exactly one
#          handoff inside, or an attached .zip whose handoff has no Made
#          time). Writes no file.
# History: 1.0.0  2027-01-02  First version (ShopMath_-_Android REQ-001,
#                             AIUPR_Scripts UPD-090, SCR-1.33). Claude (Opus 5.5)
"""Print the download note for a checkpoint .zip.

[V] ShopMath_-_Android REQ-001: the note the owner compares, by eye, with the
Windows Properties box of the file, so every AI shows the same text.

Name: the file name, with a random upload prefix (8 hex digits and "-")
taken off.

Checkpoint: the .zip must hold exactly one file named Handoff_<anything>.md
(in any folder, case ignored); otherwise exit 2, "not a checkpoint: <n>
handoff files in the .zip; one is needed".

Size: under 1,024 bytes, "<n> bytes (<n> bytes)". Otherwise the size in the
first 1,024-based unit (KB, MB, GB, TB) in which it is below 1,000, with
three significant digits, cut off, never rounded: 100 or more shows no
decimals ("418 KB"), 10 to 99 one ("41.7 KB" for 42,800 bytes), below 10
two ("7.23 MB").
From 1,000 to 1,023 of a unit it shows the next unit with two decimals, cut
off ("0.97 MB" for 1,000 KB) [A] the request's [M] note from the owner;
check against the Windows Properties box. Then the exact bytes with commas:
"7.23 MB (7,585,540 bytes)". Integer arithmetic only, so nothing is rounded.

Modified: the .zip file's own modified time (the time the AI made it), in
America/New_York, with seconds. With --attached, the "Made" value of the
handoff's header table ("YYYY-MM-DD HH:MM", already in the owner's time
zone, section 10 of the rules), without seconds; a handoff with no such
value: exit 2, 'the handoff has no "Made" time (YYYY-MM-DD HH:MM)'.
Written "Saturday, January 2, 2027, 1:38:59 PM": English day and month
names whatever the computer's language, no leading zero on the day or the
hour, 12-hour clock (00:05 is 12:05 AM, 12:00 is 12:00 PM).

Read only: the .zip is opened for reading; nothing is written. No network,
standard library only.
"""

import calendar
import datetime
import json
import os
import re
import sys
import zipfile

# No __pycache__ beside the scripts (rules section 2 rule 20d).
sys.dont_write_bytecode = True

__version__ = "1.0.0"
NAME = "dled_note.py"
USAGE = 'usage: python3 -I dled_note.py [--attached] "<Checkpoint_X.zip>"'
ZONE = "America/New_York"
UNITS = ("KB", "MB", "GB", "TB")
DAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")
MONTHS = ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
          "November", "December")
_UPLOAD_PREFIX = re.compile(r"[0-9a-fA-F]{8}-")
_HANDOFF = re.compile(r"handoff_.+\.md", re.IGNORECASE)
_MADE = re.compile(r"^\|\s*Made\s*\|\s*`?([0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2})`?\s*\|", re.MULTILINE)
_MTIME = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}:[0-9]{2}")
MAX_HANDOFF_BYTES = 10 * 1024 * 1024


class Stop(Exception):
    """The note can't be made: the message."""


def upload_name(path):
    """The file name without a random upload prefix."""
    base = os.path.basename(path.replace("\\", "/"))
    found = _UPLOAD_PREFIX.match(base)
    return base[found.end():] if found else base


def size_text(size):
    """"7.23 MB (7,585,540 bytes)" for a size in bytes, cut off, not rounded."""
    exact = "{:,}".format(size)
    if size < 1024:
        return "%s bytes (%s bytes)" % (exact, exact)
    unit = 1
    while unit < len(UNITS) and size >= 1000 * 1024 ** unit:
        unit += 1
    scale = 1024 ** unit
    whole = size // scale
    if whole >= 1000:                     # past TB: no larger unit
        return "%s %s (%s bytes)" % ("{:,}".format(whole), UNITS[unit - 1], exact)
    if whole >= 100:
        shown = str(whole)
    elif whole >= 10:
        tenths = size * 10 // scale
        shown = "%d.%d" % (tenths // 10, tenths % 10)
    else:
        hundredths = size * 100 // scale
        shown = "%d.%02d" % (hundredths // 100, hundredths % 100)
    return "%s %s (%s bytes)" % (shown, UNITS[unit - 1], exact)


def _us_eastern(utc):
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


def local_time(timestamp):
    """A POSIX time as a naive America/New_York datetime."""
    utc = datetime.datetime.fromtimestamp(timestamp, datetime.timezone.utc)
    try:
        import zoneinfo
        return utc.astimezone(zoneinfo.ZoneInfo(ZONE)).replace(tzinfo=None)
    except Exception:  # noqa: BLE001 - no zone data on this computer
        return _us_eastern(utc)


def time_text(moment, seconds):
    """"Saturday, January 2, 2027, 1:38:59 PM" in English, whatever the
    computer's language."""
    hour = moment.hour % 12 or 12
    clock = "%d:%02d" % (hour, moment.minute) + (":%02d" % moment.second if seconds else "")
    return "%s, %s %d, %d, %s %s" % (DAYS[calendar.weekday(moment.year, moment.month, moment.day)],
                                     MONTHS[moment.month - 1], moment.day, moment.year, clock,
                                     "AM" if moment.hour < 12 else "PM")


def read_handoff(path):
    """The text of the one handoff file in the .zip."""
    try:
        archive = zipfile.ZipFile(path)
    except (OSError, zipfile.BadZipFile) as error:
        raise Stop("can't read the .zip %s: %s" % (path, error))
    with archive:
        handoffs = [info for info in archive.infolist() if not info.is_dir()
                    and _HANDOFF.fullmatch(info.filename.replace("\\", "/").rsplit("/", 1)[-1])]
        if len(handoffs) != 1:
            raise Stop("not a checkpoint: %d handoff files in the .zip; one is needed" % len(handoffs))
        if handoffs[0].file_size > MAX_HANDOFF_BYTES:
            raise Stop("the handoff is over %d bytes" % MAX_HANDOFF_BYTES)
        try:
            return handoffs[0].filename, archive.read(handoffs[0]).decode("utf-8", "replace")
        except (OSError, zipfile.BadZipFile, RuntimeError) as error:
            raise Stop("can't read the handoff: %s" % error)


def parse_args(args):
    """Return (options, error)."""
    options = {"--attached": False, "--bytes": None, "--mtime": None, "path": None}
    index = 0
    while index < len(args):
        arg = args[index]
        if arg == "--attached":
            options[arg] = True
            index += 1
        elif arg in ("--bytes", "--mtime"):
            if index + 1 >= len(args):
                return options, "%s needs a value" % arg
            options[arg] = args[index + 1]
            index += 2
        elif arg.startswith("--"):
            return options, "unknown option %s" % arg
        elif options["path"] is not None:
            return options, "name exactly one .zip"
        else:
            options["path"] = arg
            index += 1
    if options["path"] is None:
        return options, "name exactly one .zip"
    if options["--bytes"] is not None and not options["--bytes"].isdigit():
        return options, "--bytes is not a whole number"
    if options["--mtime"] is not None and not _MTIME.fullmatch(options["--mtime"]):
        return options, '--mtime is not "YYYY-MM-DD HH:MM:SS"'
    return options, ""


def run(options, output):
    path = options["path"]
    try:
        stat = os.stat(path)
    except OSError as error:
        raise Stop("can't read the file: %s" % (error.strerror or error))
    handoff, text = read_handoff(path)
    size = int(options["--bytes"]) if options["--bytes"] is not None else stat.st_size
    if options["--attached"]:
        found = _MADE.search(text)
        if not found:
            raise Stop('the handoff has no "Made" time (YYYY-MM-DD HH:MM)')
        moment = datetime.datetime.strptime(found.group(1), "%Y-%m-%d %H:%M")
        modified, source = time_text(moment, False), "handoff Made"
    else:
        if options["--mtime"] is not None:
            moment = datetime.datetime.strptime(options["--mtime"], "%Y-%m-%d %H:%M:%S")
        else:
            moment = local_time(stat.st_mtime)
        modified, source = time_text(moment, True), "file modified time"
    name = upload_name(path)
    lines = ["DOWNLOADED: %s" % name, "Size:       %s" % size_text(size), "Modified:   %s" % modified]
    output.update({"name": name, "bytes": size, "size": size_text(size), "modified": modified,
                   "time_from": source, "handoff": handoff, "lines": lines})


def main(argv, out=print):
    output = {"script": NAME, "version": __version__, "exit_code": 2, "error": ""}
    options, error = parse_args(list(argv[1:]))
    code = 2
    if error:
        output["error"] = error
    else:
        try:
            run(options, output)
            code = 0
        except Stop as stop:
            output["error"] = str(stop)
    output["exit_code"] = code
    out(json.dumps(output, sort_keys=True, ensure_ascii=False))
    if code == 0:
        for line in output["lines"]:
            out(line)
    else:
        out("could not run: %s" % output["error"])
        if error:
            out(USAGE)
    return code


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    sys.exit(main(sys.argv))
