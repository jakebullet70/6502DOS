"""DBMOD's card: DBDOT's, with sys/TED.COM from the card for MODIFY COMMAND, and
sys/HELPXBASE.COM, sys/HELP.COM and sys/xbase/HELPXBASE.HLP for HELP. The card has no HELPXBASE.IDX."""
import os
import runpy

TESTS = os.path.dirname(os.path.abspath(__file__))
DOS = os.path.join(os.path.dirname(TESTS), "card", "sys")
FILES = ("TED.COM", "xbase/XBASE.STR", "HELPXBASE.COM", "HELP.COM", "xbase/HELPXBASE.HLP")

_dbdot = runpy.run_path(os.path.join(TESTS, "DBDOT.PY"))["card"]


def card(image):
    files = {}
    for name in FILES:
        with open(os.path.join(DOS, name), "rb") as source:
            files["sys/" + name] = source.read()
    _dbdot(image, files)
