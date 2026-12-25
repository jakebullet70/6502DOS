"""DBFILT's card: DBDOT's, with CLUB.DB, EMPTY.DB and XBASE.COM, and TWIN.DB, a copy of CLUB.DB."""
import os
import runpy

DBDOT = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "DBDOT.PY"))


def card(image):
    """Writes the card."""
    DBDOT["card"](image)
    with open(os.path.join(DBDOT["FOLDER"], "CLUB.DB"), "rb") as table:
        club = table.read()
    DBDOT["card"](image, {"TWIN.DB": club})
