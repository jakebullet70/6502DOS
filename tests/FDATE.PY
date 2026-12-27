"""FDATE's card check: the dates DOS writes in directory entries.

FDATE.IN sets the clock to 2026-12-27 13:45:10, makes files and a folder, sets it to 2031-01-02
00:00:10, and adds to one of the files. The clock runs on during the test.
"""

import datetime
import os
import struct
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import mksd  # noqa: E402

FIRST = datetime.datetime(2026, 12, 27, 13, 45, 10)
SECOND = datetime.datetime(2031, 1, 2, 0, 0, 10)
CARD = datetime.datetime(2026, 10, 13)
MARGIN = datetime.timedelta(minutes=10)


def made(disk, short):
    """The creation time in the entry whose 8.3 name is short, or None when it holds no valid date."""
    at = disk.index(short)
    time, date = struct.unpack("<HH", disk[at + 14:at + 18])
    try:
        return datetime.datetime(1980 + (date >> 9), date >> 5 & 15, date & 31,
                                 time >> 11, time >> 5 & 63, (time & 31) * 2)
    except ValueError:
        return None


def check(image):
    faults = []

    def want(what, when, start):
        if when is None or not start <= when < start + MARGIN:
            faults.append("%s: %s, not from %s" % (what, when, start))

    files = {path: when for path, _, when in mksd.read(image)}
    want("RENAMED.TXT, renamed after the clock moved", files.get("RENAMED.TXT"), FIRST)
    want("COPIED.TXT", files.get("COPIED.TXT"), FIRST)
    want("EMPTY.TXT, 0 bytes", files.get("EMPTY.TXT"), FIRST)
    want("the folder NEWDIR", files.get("NEWDIR"), FIRST)
    want("ADDED.TXT, changed", files.get("ADDED.TXT"), SECOND)
    if files.get("HELLO.TXT").date() != CARD.date():
        faults.append("HELLO.TXT, only read: %s" % files.get("HELLO.TXT"))
    with open(image, "rb") as source:
        disk = source.read()
    want("ADDED.TXT, made", made(disk, b"ADDED   TXT"), FIRST)
    want("NEWDIR, made", made(disk, b"NEWDIR     "), FIRST)
    return faults
