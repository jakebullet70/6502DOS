"""DBMOD's card: DBDOT's, with sys/TED.COM from the card for MODIFY COMMAND, and HELPXBASE.COM,
HELP.COM and xbase/HELPXBASE.HLP with its index for HELP. XBASE looks for these in its own folder,
here the root."""
import os
import runpy

TESTS = os.path.dirname(os.path.abspath(__file__))
DOS = os.path.join(os.path.dirname(TESTS), "card", "sys")
# The place on the test card, and the file in card/sys.
FILES = {"sys/TED.COM": "TED.COM", "HELPXBASE.COM": "HELPXBASE.COM", "HELP.COM": "HELP.COM",
         "xbase/HELPXBASE.HLP": "xbase/HELPXBASE.HLP", "xbase/HELPXBASE.IDX": "xbase/HELPXBASE.IDX"}

_dbdot = runpy.run_path(os.path.join(TESTS, "DBDOT.PY"))["card"]


def card(image):
    files = {}
    for place, name in FILES.items():
        with open(os.path.join(DOS, name), "rb") as source:
            files[place] = source.read()
    _dbdot(image, files)
