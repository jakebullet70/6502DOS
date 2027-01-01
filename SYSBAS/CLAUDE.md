# Working in SysBAS

SysBAS is the native-code BASIC compiler of 6502DOS. pysyb, in Python, is the compiler; it
compiles for the 6502DOS API only. The standing orders of the 6502DOS `CLAUDE.md` apply here.

The design and the to-do list are in `docs/SYSBAS.PLAN.md`. The compiler's state is in
`docs/HANDOFF.md`. `docs/HISTORY.md` holds the old notes; read it only to trace a past decision.
The language reference is `help/SYSBAS-HELP.md`; grep it for a topic.

The GPC UXC, the frozen compiler that pysyb is a port of, is in `../attic/gpc`. Nothing here
uses it.

## Layout

| Path | What it is |
|---|---|
| `pysyb/` | The compiler. `pysyb.py` is the command line; `README.md` maps each module to its GPC source. |
| `tpl/` | The runtime templates in 64tass asm; `tpl/UXDOS/` holds the 6502DOS versions of `API.ASM`, `R-FILE.ASM` and `SYS.ASM`. |
| `help/` | `SYSBAS-HELP.md` and `MKHELP.PY` |
| `tests/` | Each test is `NAME.SYB` and `NAME.OUT`, with `NAME.IN` for typed input. `NAME.X16.OUT` is the output on the stock X16 ROM where it is not that of `NAME.OUT`. |
| `tests/x16/` | The tests of the libraries in `lib/x16/` and of the regions, run with `--target x16` only. `CHECK.SYI`, `FILECHECK.SYI` and `FEEDER.SYI` hold their helpers, `SESSION.SYI` plays the user in the tests of TED, and `card/` the files of their SD card. |
| `samples/` | Sample programs |
| `docs/` | The plan, the handoff, the history, and the 65C02 and X16 references in `asm/` and `x16/` |

## Tools

Run each from the 6502DOS folder.

| Command | What it does |
|---|---|
| `SYSBAS/tests.py NAME` | Compiles one test with pysyb, runs it on `build/6502DOS.ROM` in the emulator, and compares it with `tests/NAME.OUT`. Build the ROM first. |
| `SYSBAS/tests.py` | Runs the whole suite. `RUNSYBTESTS.BAT` wraps it. |
| `SYSBAS/tests.py --target x16` | Compiles for the stock X16 ROM and runs the suite on it, or the tests named. It needs no build. |
| `SYSBAS/pysyb/pysyb.py FILE.SYB` | Compiles one source. |
| `SYSBAS/tpl/MKTPL.PY` | Assembles `tpl/*.ASM` into the template tables with `tools/64tass`. `tools/build.py` runs it when a template is newer than `tpl/UXDOS/SYB.TPL.BIN`. |
| `SYSBAS/help/MKHELP.PY` | Builds the help pages in `help/HELP-TXT/` from `help/SYSBAS-HELP.md`. |
| `tools/sybhelp.py` | Writes the card's `HELPSYSBAS.HLP` from `help/SYSBAS-HELP.md`. `tools/build.py` runs it. A new heading of more than one word needs a name in its `NAMES`. |

The tables `tpl/SYB.TPL.BIN`, `tpl/SYB.TPL.IDS` and `tpl/UXDOS/SYB.TPL.BIN` are kept in the repo.
pysyb reads the ids from `tpl/SYB.TPL.IDS` and the 6502DOS table from `tpl/UXDOS/SYB.TPL.BIN`.
The records of both tables must have the same ids; MKTPL stops when they do not.

A test takes up to 1.1 s; past 5 s is a failure to investigate at once.

## Never read these whole

| File | Lines |
|---|---|
| `docs/SYSBAS.PLAN.md` | 1,730 |
| `help/SYSBAS-HELP.md` | 1,254 |
| `pysyb/syb_str.py` | 1,141 |
| `pysyb/syb_expr.py` | 1,053 |
| `docs/HISTORY.md` | 1,383 |

Find the place first, then read only around it.

## Code

pysyb uses only what SysBAS can express: fixed tables, no recursion, the same passes. A GPC
variable is an attribute of `g`: `CB.N` is `g.cb_n`. A GPC routine is a function of the same
name in lower case: `TP.LOAD` is `tp_load`.
