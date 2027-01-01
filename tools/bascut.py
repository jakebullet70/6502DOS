"""Copy a BASIC program without its comments, for a shorter LOAD.

    bascut.py SOURCE COPY

A line that is only a REM is a comment. The other lines keep their numbers, so a line in an error
message is the same line in SOURCE. The comments at the start become one line that names SOURCE.
Comments further on become one REM of dashes. Its length keeps the place of all that follows the
same modulo 64, because BASIC's cache of jumps goes by that, and a program tuned for it stays as
fast as SOURCE.
A GOTO to the number of a REM line does not work in COPY. A label is never on such a line.
"""
import os
import re
import sys

CACHE = 64      # the entries of BASIC's cache of jumps
EMPTY_REM = 6   # the bytes of a REM with nothing behind it: link, number, token, end


def cut(text, name):
    """Return the lines of text with the comments cut, with CR LF."""
    result = []
    number = None   # the line number of the first comment of a block, else None
    size = 0        # the bytes that the block takes in memory
    for line in text.splitlines() + [""]:
        comment = re.match(r"\s*(\d+)\s+REM\b(.*)", line)
        if comment:
            number = number or comment.group(1)
            size += EMPTY_REM + len(comment.group(2))
            continue
        if number and not result:
            result.append("%s REM THE SOURCE, WITH COMMENTS, IS %s" % (number, name))
        elif number and size % CACHE:
            dashes = (size - EMPTY_REM) % CACHE
            result.append("%s REM%s" % (number, "-" * dashes))
        number, size = None, 0
        if line:
            result.append(line)
    return "\r\n".join(result) + "\r\n"


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding="latin-1", newline="") as source:
        text = cut(source.read(), os.path.basename(sys.argv[1]))
    with open(sys.argv[2], "w", encoding="latin-1", newline="") as copy:
        copy.write(text)
    print("%s: %d bytes" % (sys.argv[2], len(text)))
