"""Write HELPSYSBAS.HLP, the SysBAS help on the card, from SYSBAS/help/SYSBAS-HELP.md.

    python tools/sybhelp.py [FILE]

FILE is the help file to write, card/sys/sysbas/HELPSYSBAS.HLP when left out. tools/build.py calls
write() in each full build and in --only HELPSYSBAS. HELP.COM reads the file through HELPSYSBAS.COM; its
format is in src/dos/HELP.SYB. The topics are in the order of their names. Lines end with LF.

THE TOPICS. A topic name is one word in capitals, as HELP takes one word.

    # Chapter           a topic that lists the names and titles of the chapter's topics
    ## Topic            a topic
    ### Section         a topic of its own, or part of its ## topic when its name is ""

A heading of one word is its own name. NAMES gives the others, a section as "Topic / Section".
KEYWORDS names more words, each with the topic that covers it. The topic of a keyword holds the list
items of that topic on KEYWORD(, when there are any, and the name of the topic. [[Topic title]] in the
text becomes the topic's name.

The script stops with a message on a heading of more than one word that NAMES does not have, on an
entry of NAMES with no heading, on one name for two topics, on a link to no topic, on a keyword that
its topic does not have in its text, on a code line over 76 columns, and on a character outside
printable ASCII.
"""

import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE = os.path.join(ROOT, "SYSBAS", "help", "SYSBAS-HELP.md")
TARGET = os.path.join(ROOT, "card", "sys", "sysbas", "HELPSYSBAS.HLP")
# The columns of a text line after its indent of 2. A line of 80 columns would print an empty line
# after it.
WIDTH = 76
# The most columns of a code block that gets an indent of its own.
CODE_WIDTH = 75
# The columns of the first column of a table.
TABLE_WIDTH = 46

NAMES = {
    "Getting started": "START",
    "What SysBAS is": "SYSBAS",
    "Using this help": "HELP",
    "The language": "LANGUAGE",
    "Types / The types": "",
    "Types / Signed numbers": "SIGNED",
    "Types / LONG and ULONG": "LONG",
    "Types / LONG constants and limits": "LONG-LIMITS",
    "Types / The $ mark": "$",
    "Types / Names": "NAMES",
    "Operators / Width of a result": "WIDTH",
    "Operators / AND and OR as tests": "AND-OR",
    "Operators / Errors with operators": "",
    "Declarations": "DIM",
    "Declarations / DIM ... AT": "",
    "CONST / String CONSTs": "CONST$",
    "Line continuation": "CONTINUATION",
    "Escaped strings": "ESCAPES",
    "Pointers to SUBs": "DECLARE",
    "Pointers to SUBs / Pointers in regions and ROM banks": "DECLARE-BANKS",
    "Pointers to SUBs / Errors with pointers": "DECLARE-ERRORS",
    "SELECT CASE": "SELECT",
    "EXIT and CONTINUE": "EXIT",
    "GETEXTKEY, WAITKEY and KEYMODS": "GETEXTKEY",
    "The STOP key": "STOP",
    "CURSOR ON and OFF": "CURSOR",
    "INPUT and LINPUT": "INPUT",
    "Subroutines": "SUB",
    "Subroutines / STRING results": "FUNCTION$",
    "Subroutines / Default values": "SUB-DEFAULTS",
    "Subroutines / AS CONST parameters": "SUB-CONST",
    "Namespaces": "NAMESPACE",
    "Files / PRINT # and CLOSE": "PRINT#",
    "Files / INPUT #, LINPUT # and EOF": "INPUT#",
    "Files / READ and WRITE": "READ",
    "ASM / Items": "ASM-ITEMS",
    "ASM / Instructions": "ASM-CODE",
    "ASM / Errors": "ASM-ERRORS",
    "The GUI library": "GUI",
    "The GUI library / Forms": "GUI-FORMS",
    "The GUI library / SHOW": "GUI-SHOW",
    "The GUI library / Controls": "GUI-CONTROLS",
    "The GUI library / Fields and INPUT2": "GUI-FIELDS",
    "The GUI library / Memo": "GUI-MEMO",
    "The GUI library / Lists": "GUI-LISTS",
    "The GUI library / Menus": "GUI-MENUS",
    "The GUI library / Dialogs": "GUI-DIALOGS",
    "The GUI library / Drawing": "GUI-DRAWING",
    "The GUI library / Colors and themes": "GUI-COLORS",
    "The GUI library / Keys": "GUI-KEYS",
    "The GUI library / Size": "GUI-SIZE",
    "The GUI library / Example": "GUI-EXAMPLE",
    "The DB library": "DB",
    "The DB library / Tables": "DB-TABLES",
    "The DB library / Fields": "DB-FIELDS",
    "The DB library / Records": "DB-RECORDS",
    "The DB library / Indexes": "DB-INDEXES",
    "The DB library / Example": "DB-EXAMPLE",
    "The float library": "FLOAT",
    "The float library / Example": "",
    "The VERA library": "VERA",
    "The VERA library / The text screen": "VERA-TEXT",
    "The VERA library / VRAM, sprites and the palette": "VERA-VRAM",
    "The VERA library / The mouse and the game pads": "VERA-MOUSE",
    "The VERA library / Screens and drawing": "VERA-DRAWING",
    "The VERA library / Example": "VERA-EXAMPLE",
    "The compiler": "COMPILER",
    "Compiling / Output": "OUTPUT",
    "Compiling / Limits": "LIMITS",
    "Including files": "#INCLUDE",
    "Placing the code and the variables": "#ORG",
    "Two or three ROM banks": "#ROMBANKS",
    "Two or three ROM banks / Errors in ROM banks": "",
    "Code in RAM banks": "#REGION_SLOT",
    "Code in RAM banks / Calls and memory in regions": "REGION-CALLS",
    "Code in RAM banks / Errors in regions": "REGION-ERRORS",
    "ERRORS ON and OFF": "ERRORS",
    "Errors": "MESSAGES",
    "Errors / Run-time errors": "RUNTIME",
    "Errors / Messages, signs to B": "MESSAGES-A",
    "Errors / Messages, C to F": "MESSAGES-C",
    "Errors / Messages, G to M": "MESSAGES-G",
    "Errors / Messages, N to R": "MESSAGES-N",
    "Errors / Messages, S to Z": "MESSAGES-S",
}

KEYWORDS = {
    "TYPES": ("BYTE", "UBYTE", "WORD", "UWORD", "INT", "UINT"),
    "OPERATORS": ("AND", "OR", "XOR", "NOT", "MOD"),
    "LONG": ("ULONG",),
    "DIM": ("VAR",),
    "COMMENTS": ("REM",),
    "STRINGS": ("STRING", "LEN", "ASC", "CHR$", "STR$", "VAL", "LVAL", "MID$", "LEFT$", "RIGHT$",
                "INSTR", "UCASE$", "LCASE$", "TRIM$", "LTRIM$", "RTRIM$", "STR.PADL", "STR.PADR",
                "STR.PADC"),
    "POINTERS": ("ADDROF", "CONTENTSAT", "CONTENTSATW", "PEEK", "POKE"),
    "IF": ("THEN", "ELSE", "ELSEIF", "ENDIF"),
    "SELECT": ("CASE",),
    "DO": ("LOOP", "WHILE", "UNTIL"),
    "FOR": ("NEXT", "STEP"),
    "EXIT": ("CONTINUE",),
    "GETEXTKEY": ("WAITKEY", "KEYMODS"),
    "INPUT": ("LINPUT",),
    "SUB": ("CALL", "RETURN"),
    "PRINT#": ("CLOSE",),
    "INPUT#": ("LINPUT#", "EOF"),
    "OPEN": ("NOFILE",),
    "READ": ("WRITE",),
    "#ORG": ("#DATA",),
}

LINK = re.compile(r"\[\[([^\]]+)\]\]")
# A word of the text: a string in quotes, and words with 2 spaces or more between them, keep their
# spaces and stay on one line.
WORD = re.compile(r'(?:"[^"]*"|\S|(?<=\S)  +(?=\S))+')


class Topic:
    """One topic of the help file: its name, its title line and its text lines. inside is the
    number of its chapter, and parts the names of its sections that are topics of their own."""

    def __init__(self, name, title, inside):
        self.name = name
        self.title = title
        self.inside = inside
        self.lines = []
        self.items = []
        self.parts = []


def fail(message):
    sys.exit("sybhelp: " + message)


def name_of(title, key):
    """The topic name of the heading title, whose key in NAMES is key."""
    if key in NAMES:
        return NAMES[key]
    if " " in title:
        fail('no name in NAMES for the heading "%s"' % key)
    return title.upper()


def wrap(text, first, rest):
    """The words of text as lines of WIDTH columns, first in front of the first line and rest in
    front of the others."""
    lines, line = [], first
    empty = True
    for word in WORD.findall(text):
        if not empty and len(line) + 1 + len(word) > WIDTH:
            lines.append(line)
            line, empty = rest, True
        line += word if empty else " " + word
        empty = False
    lines.append(line)
    return lines


def table_lines(rows):
    """The rows of a Markdown table, less its line of dashes, as lines in two columns."""
    lines = []
    for row in rows:
        cells = [cell.strip() for cell in row.strip("|").split("|")]
        if set(cells[0]) == {"-"}:
            continue
        left, line = [], ""
        for word in re.findall(r"\{[^}]*\}|\S+", cells[0]):
            if line and len(line) + 1 + len(word) > TABLE_WIDTH:
                left.append(line)
                line = ""
            line += (" " if line else "") + word
        left.append(line)
        lines.append(left[0].ljust(TABLE_WIDTH + 2) + cells[1])
        lines += left[1:]
    return lines


def parse(path):
    """The chapters of the Markdown file at path, as Topics, and the topics in them, in the order
    of the file. The links in the text are still [[Topic title]]. Also the name of each ## title."""
    chapters, topics, names = [], [], {}
    keys = set()
    topic = parent = None
    parent_title = ""
    paragraph, table, code = [], [], None

    def flush():
        if table:
            topic.lines += table_lines(table)
            del table[:]
        if paragraph:
            text = " ".join(paragraph)
            topic.lines.append(paragraph_mark + text)
            if text.startswith("- "):
                topic.items.append(text)
            del paragraph[:]

    # A paragraph waits as one line with this mark until the links have their names.
    paragraph_mark = "\0"
    with open(path, encoding="utf-8") as source:
        lines = source.read().split("\n")
    for number, line in enumerate(lines, 1):
        line = line.rstrip()
        if re.search(r"[^ -~]", line):
            fail("line %d holds a character that is not printable ASCII" % number)
        if line.startswith("```"):
            flush()
            topic.lines.append("")
            if code is None:
                code = []
            else:
                indent = "  " if max(map(len, code), default=0) <= CODE_WIDTH else ""
                topic.lines += [indent + text for text in code] + [""]
                code = None
            continue
        if code is not None:
            if len(line) > WIDTH:
                fail("line %d is a code line over %d columns" % (number, WIDTH))
            code.append(line)
            continue
        heading = re.match(r"(#{1,3}) (.+)$", line)
        if heading:
            if topic:
                flush()
            level, title = len(heading.group(1)), heading.group(2).strip()
            key = title if level < 3 else parent_title + " / " + title
            name = name_of(title, key)
            keys.add(key)
            if level == 1:
                topic = Topic(name, title, len(chapters))
                chapters.append(topic)
            elif level == 2:
                topic = parent = Topic(name, title, len(chapters) - 1)
                parent_title = title
                names[title.upper()] = name
                topics.append(topic)
            elif name:
                topic = Topic(name, parent_title + ": " + title, parent.inside)
                parent.parts.append(name)
                topics.append(topic)
            else:
                topic = parent
                topic.lines += ["", title + ":", ""]
        elif not line:
            flush()
            topic.lines.append("")
        elif line.startswith("|"):
            table.append(line)
        else:
            if line.startswith("- "):
                flush()
            paragraph.append(line.strip())
    flush()
    for key in sorted(set(NAMES) - keys):
        fail('NAMES has "%s", which is no heading' % key)
    return chapters, topics, names


def finish(topic, names):
    """Give the links in topic's text their names and wrap its paragraphs."""

    def link(match):
        title = match.group(1)
        if title.upper() in names:
            return names[title.upper()]
        if re.fullmatch(r"\w+\.\w+", title):
            return title
        fail('%s links to "%s", which is no topic' % (topic.name, title))

    lines = []
    for line in topic.lines:
        if not line.startswith("\0"):
            lines.append(line)
            continue
        text = LINK.sub(link, line[1:])
        if text.startswith("- "):
            lines += wrap(text[2:], "- ", "  ")
        else:
            lines += wrap(text, "", "")
    topic.lines = lines
    topic.items = [LINK.sub(link, item) for item in topic.items]


def keyword_topic(word, topic):
    """The Topic of the keyword word, which topic covers: the list items of topic that start with
    word(, else those that hold it, then the name of topic."""
    if not re.search(r"(?<![\w.$])" + re.escape(word.rstrip("#")) + r"(?![\w$])", "\n".join(topic.lines), re.I):
        fail("%s does not have the keyword %s in its text" % (topic.name, word))
    found = Topic(word, word, topic.inside)
    call = re.escape(word) + r"\("
    items = [item for item in topic.items if re.match("- " + call, item, re.I)]
    if not items:
        items = [item for item in topic.items if re.search(r"(?<![\w.$])" + call, item, re.I)]
    for item in items:
        found.lines += wrap(item[2:], "", "")
    found.lines.append("HELPSYSBAS %s gives %s." % (topic.name, "the rest" if items else word))
    return found


def text_of(topic):
    """The bytes of topic in the help file, with no two empty lines together and none at the end."""
    lines = [":" + topic.name, topic.title]
    body = list(topic.lines)
    if topic.parts:
        body += [""] + wrap("More: " + ", ".join(topic.parts) + ".", "", "      ")
    for line in body:
        if line or (lines[-1] and len(lines) > 2):
            lines.append("  " + line if line else "")
    while not lines[-1]:
        lines.pop()
    return "".join(line + "\n" for line in lines).encode("ascii")


def write(target=TARGET):
    """Write the help file target. Return the count of its topics."""
    chapters, topics, names = parse(SOURCE)
    for topic in topics:
        finish(topic, names)
    for number, chapter in enumerate(chapters):
        chapter.lines = ["%-15s %s" % (topic.name, topic.title) for topic in topics if topic.inside == number]
    by_name = {topic.name: topic for topic in topics}
    words = []
    for name, keywords in KEYWORDS.items():
        if name not in by_name:
            fail("KEYWORDS has %s, which is no topic" % name)
        words += [keyword_topic(word, by_name[name]) for word in keywords]
    found = sorted(chapters + topics + words, key=lambda topic: topic.name)
    for before, after in zip(found, found[1:]):
        if before.name == after.name:
            fail("two topics have the name %s" % after.name)
    with open(target, "wb") as out:
        out.write(b"".join(text_of(topic) for topic in found))
    return len(found)


if __name__ == "__main__":
    print("%d topics" % write(*sys.argv[1:2]))
