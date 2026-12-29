"""FREED's card, 512-byte clusters 2 to 300, and its check.

The root directory has cluster 2, and FREED.COM and PAD.BIN fill 3 to 244. TORN.BIN has 245 and 246,
and the FAT entry of 246 is 0 in place of the end mark.
"""

import datetime
import os
import re
import shutil
import struct
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import mksd  # noqa: E402

FOLDER = os.path.join(ROOT, "build", "tests", "FREED")
PROGRAM = os.path.join(ROOT, "build", "tests", "FREED.COM")
CLUSTER = 512
LAST = 300
TORN = 245


def fats(image):
    """The offsets of the two FATs in image, and their size in bytes."""
    with open(image, "rb") as disk:
        disk.seek(mksd.PARTITION_START * 512)
        boot = disk.read(512)
    size = struct.unpack("<I", boot[36:40])[0] * 512
    first = (mksd.PARTITION_START + struct.unpack("<H", boot[14:16])[0]) * 512
    return first, first + size, size


def card(image):
    shutil.rmtree(FOLDER, ignore_errors=True)
    os.makedirs(FOLDER)
    shutil.copy(PROGRAM, FOLDER)
    used = -(-os.path.getsize(PROGRAM) // CLUSTER)
    for name, clusters in (("PAD.BIN", TORN - 3 - used), ("TORN.BIN", 2)):
        with open(os.path.join(FOLDER, name), "wb") as out:
            out.write(bytes(clusters * CLUSTER))
    mksd.make(FOLDER, image, clusters=LAST - 1, date=datetime.date(2026, 10, 13))
    first, second, _ = fats(image)
    with open(image, "r+b") as disk:
        for fat in (first, second):
            disk.seek(fat + TORN * 4)
            if struct.unpack("<II", disk.read(8)) != (TORN + 1, 0x0FFFFFFF):
                sys.exit("FREED.PY: TORN.BIN is not at cluster %d" % TORN)
            disk.seek(fat + (TORN + 1) * 4)
            disk.write(bytes(4))


def check(image):
    faults = []
    first, second, size = fats(image)
    with open(image, "rb") as disk:
        for fat in (first, second):
            disk.seek(fat)
            entries = struct.unpack("<%dI" % (LAST + 1), disk.read(size)[:(LAST + 1) * 4])
            if entries[0] != 0x0FFFFFF8 or entries[1] == 0:
                faults.append("FAT entries 0 and 1: %08X %08X" % entries[:2])
            if 0 in entries:
                faults.append("free clusters: %s" % [n for n, e in enumerate(entries) if e == 0])
    result = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "fatcheck.py"), image],
                            capture_output=True, text=True)
    text = result.stdout + result.stderr
    if not ("FATs equal: True" in text and re.search(r"lost clusters: \[\] 0", text) and "problems: none" in text):
        faults.append(text)
    return faults
