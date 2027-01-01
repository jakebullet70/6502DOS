"""Write docs/REFERENCE.md from the help files on the card.

    python tools/mkref.py

Each topic of HELP.HLP, HELPBAS.HLP and HELPXBASE.HLP becomes a heading with its text as it is. Run this
after a change to one of them. The script stops when docs/GUIDE.md names no topic of that name, so a new
command goes in the tables of the guide too.

HELPSYSBAS.HLP is left out: SYSBAS/help/SYSBAS-HELP.md holds the same text.
"""

import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GUIDE = os.path.join(ROOT, "docs", "GUIDE.md")
REFERENCE = os.path.join(ROOT, "docs", "REFERENCE.md")
# Part, help file, the line under its heading.
PARTS = (
    ("DOS", "card/sys/HELP.HLP", "`HELP NAME` at the DOS prompt shows the same text."),
    ("BASIC", "card/sys/basic/HELPBAS.HLP", "`HELP NAME` in BASIC shows the same text, and so does `HELPBAS NAME` in DOS."),
    ("XBASE", "card/sys/xbase/HELPXBASE.HLP",
     "`HELP NAME` at the dot shows the same text, and so does `HELPXBASE NAME` in DOS. DB is another name of XBASE."),
)
# Topics about the help itself or about a group of topics. The guide does not name them.
GROUPS = {"SCRIPTS", "VARIABLES", "EXPRESSIONS", "REDIRECT", "COLORS", "LABELS", "CHANGING", "DB", "FUNCTIONS", "INDEXES",
          "KEYS", "MACROS", "MOVING", "OPERATORS", "PROGRAMS", "SCOPE", "SCREENS", "SHOWING", "TABLES", "SHELL"}


def topics(path):
    """Return [(name, text)] of the help file at path. A line that starts with : opens a topic."""
    with open(os.path.join(ROOT, path), encoding="ascii", newline=None) as file:
        pieces = re.split(r"(?m)^:", file.read())[1:]
    return [(name.strip(), text.rstrip("\n")) for name, _, text in (piece.partition("\n") for piece in pieces)]


def anchor(heading, used):
    """Return the anchor that GitHub gives heading, after the headings counted in used."""
    name = re.sub(r"[^a-z0-9_ -]", "", heading.lower()).replace(" ", "-")
    used[name] = used.get(name, -1) + 1
    return f"{name}-{used[name]}" if used[name] else name


def main():
    with open(GUIDE, encoding="ascii") as file:
        guide = file.read()
    used, body, index, missing = {}, [], [], []
    anchor("6502DOS: Reference", used)
    for part, path, says in PARTS:
        found = topics(path)
        body.append(f"## {part}\n\n{says}\n")
        anchor(part, used)
        links = []
        for name, text in found:
            heading = f"{part} {name}"
            links.append(f"[`{name}`](#{anchor(heading, used)})")
            body.append(f"### {heading}\n\n```text\n{text}\n```\n")
            if name not in GROUPS and not re.search(rf"(?<![\w$]){re.escape(name)}(?![\w$#])", guide):
                missing.append(heading)
        index.append(f"**{part}:** " + " ".join(links) + "\n")
    if missing:
        sys.exit("docs/GUIDE.md does not name: " + ", ".join(missing))
    with open(REFERENCE, "w", encoding="ascii", newline="\n") as file:
        file.write("# 6502DOS: Reference\n\n"
                   "The help text of every command. [GUIDE.md](GUIDE.md) shows how to use them, step by step.\n\n"
                   "`tools/mkref.py` makes this file from the help files on the card. Change those, not this file.\n\n"
                   + "\n".join(index) + "\n" + "\n".join(body))
    print(f"{REFERENCE}: {sum(len(topics(path)) for _, path, _ in PARTS)} topics, {os.path.getsize(REFERENCE):,} bytes")


if __name__ == "__main__":
    main()
