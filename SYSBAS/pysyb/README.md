# pysyb

pysyb is the SysBAS compiler, in Python. It compiles a `.SYB` source into a PRG that calls
the 6502DOS API. It is a port of the GPC UXC in `attic/gpc/src/` of the repo root, and keeps
its passes and its data layout.

Paths below are from `SYSBAS/`, except where they name the repo root.

## Requirements

- Python 3. The repo runs Python 3.13.
- The template tables in `tpl/`: `tpl/UXDOS/SYB.TPL.BIN`, and `tpl/SYB.TPL.IDS` for the record
  ids. Both are kept in the repo. `tpl/MKTPL.PY` rebuilds them with `tools/64tass` of the repo
  root, and the repo's `tools/build.py` runs it when a template is newer than
  `tpl/UXDOS/SYB.TPL.BIN`.

pysyb finds the tables from its own folder, so it runs from any folder.

## Usage

```
python pysyb/pysyb.py FILE.SYB [-I FOLDER]... [-o FOLDER] [--result FILE] [--keep-subs] [--keep-vars]
```

| Option | Effect |
|---|---|
| `-I FOLDER` | An include folder. It may be given more than once. |
| `-o FOLDER` | The folder of the PRG. The default is the source's folder. |
| `--result FILE` | Writes the result line to FILE as well. |
| `--keep-subs` | Keeps every SUB and FUNCTION, as `#KEEP ALL` does. |
| `--keep-vars` | Keeps every global variable, array and string literal. |

Any other option, or a count of sources other than one, prints the usage and exits with
status 1.

## Output

`FILE.SYB` compiles to `FILE.PRG`, the source's name in capitals: `hello.syb` writes
`HELLO.PRG`. pysyb prints the compiler's screen output, then one result line:

```
OK,<prg>,<bytes>[,SECOND <pr2> <bytes>[,THIRD <pr3> <bytes>]][,REGION <slot> <bytes> BYTES]...[,REMOVED <n> SUBS <m> BYTES][,REMOVED <n> VARS <m> BYTES][,REMOVED <n> STRINGS <m> BYTES]
ERROR,<line>,<message>
```

`SECOND` names the second bank's file of a `#ROMBANKS` program, `NAME.PR2`, and its bytes.
`THIRD` names the third bank's file, `NAME.PR3`, and its bytes, when the program has three banks.
A `REGION` field gives the bytes of each `#REGION_SLOT` region, in slot order. A `REMOVED` field counts what the compile left out, and the bytes saved. `VARS` counts the
bytes of both the variables and the array space.

| Exit status | Meaning |
|---|---|
| 0 | The compile succeeded. |
| 1 | A compile error, or a bad command line. |
| 2 | The compile reached a part not ported. No part of pysyb raises it now. |

pysyb does not read `UXC.INPUT` and does not chain to another PRG.

## Include search

`#INCLUDE "NAME"` looks for NAME in the source's folder, then in each `-I` folder in order.

- A name not found stops the compile with `FILE NOT FOUND: NAME`.
- An included file cannot include another: `#INCLUDE IN AN INCLUDED FILE`.
- `tests.py` passes `tests/`. The repo's `tools/syb.py` passes the repo root's `lib/`.

## Calling from Python

```
import pysyb
result, screen = pysyb.compile_file("HELLO.SYB", ["lib"], "build", keep_subs=False,
                                    keep_vars=False)
```

`compile_file(source, include_folders=(), out_folder=None, target="6502dos", keep_subs=False,
keep_vars=False)` returns the result line and the list of screen lines. Each call starts from
a fresh state. The folder `pysyb/` must be on `sys.path`.

## Targets

| `target` | Table | Used by |
|---|---|---|
| `"6502dos"` | `tpl/UXDOS/SYB.TPL.BIN` | the command line, `tests.py`, the repo's `tools/syb.py` |
| `"stock"` | `tpl/SYB.TPL.BIN` | `attic/gpc/pyuxc/compare.py` only |

The stock ROM is not supported. The command line has no target option. For `"6502dos"` only:

- The startup code stores the page of the program's end in `PSP_TOP` (`$0702`), by `T_TOP`.
- `OPEN` passes the mode as one letter, with no `@:` prefix.
- A body before `ELSEIF`, `ELSE`, or a `CASE` of `SELECT CASE` or `ON CASE` has no jump out
  when its last statement is `RETURN`, `GOTO`, `EXIT`, `CONTINUE` or `END`. A statement after
  `IF c THEN` does not count. `sm_jumped` and `sm_unreached` in `syb_stmt.py` do it. The test
  is `JUMPOUT`.

## The files

| File | GPC source |
|---|---|
| `pysyb.py` | `UXC.BASL`: the command line and the compile |
| `syb_state.py` | the global variables, as attributes of `g`; `ER.STOP` and the errors in `UXC.BASL` |
| `syb_defs.py` | `UXC-DEFS.BL`: `K.ORG` is `K_ORG` |
| `syb_tpl.py` | `SYB.TPL.BL`: the record ids, read from `tpl/SYB.TPL.IDS`; `T.STUB.ID` is `T_STUB` |
| `syb_code.py` | `UXC-CODE.BL` |
| `syb_link.py` | `UXC-LINK.BL` |
| `syb_lex.py` | `UXC-LEX.BL`; channel 2 and the drive |
| `syb_sym.py` | `UXC-SYM.BL` |
| `syb_name.py` | `UXC-NAME.BL` |
| `syb_sub.py` | `UXC-SUB.BL` |
| `syb_stmt.py` | `UXC-STMT.BL` |
| `syb_expr.py` | `UXC-EXPR.BL` |
| `syb_fold.py` | `UXC-FOLD.BL` |
| `syb_cond.py` | `UXC-COND.BL` |
| `syb_long.py` | `UXC-LONG.BL` |
| `syb_index.py` | `UXC-INDEX.BL` |
| `syb_str.py` | `UXC-STR.BL` |
| `syb_flow.py` | `UXC-FLOW.BL` |
| `syb_for.py` | `UXC-FOR.BL` |
| `syb_case.py` | `UXC-CASE.BL`: `ON CASE` |
| `syb_select.py` | none: `SELECT CASE` |
| `syb_dead.py` | none: `#KEEP`, and leaving out unused SUBs, variables and string literals |
| `syb_rombank.py` | none: `#ROMBANKS`, a program in two or three ROM banks |
| `syb_ramreg.py` | none: `#REGION_SLOT`, SUBs in RAM banks at `$A000` |
| `syb_record.py` | `UXC-RECORD.BL` |
| `syb_asm.py` | `UXC-ASM.BL` |
| `syb_once.py` | `UXC-ONCE.BL` |

## Conventions

- A GPC variable is an attribute of `g` with the name in lower case and `.` as `_`: `CB.N` is
  `g.cb_n`, and `ER.M$` is `g.er_m`.
- A GPC routine is a function with the same name: `TP.LOAD` is `tp_load`.
- A RAM bank is a `bytearray` of 8192 bytes. `g.ram` is the bank that `BANK` selected, and
  `PEEK($A000 + n)` is `g.ram[n]`. The symbol table, the code buffer and the fixups are such
  banks. `syb_bank` hands them out and stops the compile with `OUT OF RAM BANKS` past
  `K_RAM_BANKS`, 254.
- These differ from the GPC UXC, so that a code offset can pass 65535:
  - The symbol table is `K_SYM_BANKS`, 16 banks of the GPC UXC's layout, and another bank,
    `g.sy_xbank`, with the third byte of each record's value and of each `SUB`'s end.
    `sy_end_get` and `sy_end_set` read and write the end.
  - The code buffer and the fixups take a bank each time they fill one (`cb_put`, `fx_add`,
    `fx_put`).
  - A fixup is 10 bytes: its code offset (3 bytes), kind, section, value (3 bytes) and owner
    (2 bytes). A bank holds `K_FX_BANK`, 819.
  - A link in a list of forward jumps is a 2-byte offset from `g.jp_base` + 1, 0 for the end
    of the list (`jp_encode` in `syb_cond.py`). `g.jp_base` is the start of the current
    `SUB`'s body, or of the main code since the last `END SUB`. An `ON CASE` keeps each target
    as an offset from its jump to the dispatch. Either offset past 65535 stops the compile
    with `PROGRAM TOO BIG`.
- A source line is a `str` of latin-1 characters, one for each byte of the file.
- `ER.STOP` raises `Stop`, and `compile_file` makes the result line from it.
- pysyb uses only what SysBAS can express: fixed tables, no recursion, the same passes.

## pysyb only

The GPC UXC has none of these:

- `SELECT CASE` (`syb_select.py`).
- `LEFT$` and `RIGHT$` as built-ins (`sg_left_right` in `syb_str.py`).
- `END [code]`, the exit code (`T_ENDCODE`).
- `POS(2)` and `POS(3)`, the screen's rows and columns (`T_POSROWS`, `T_POSCOLS`).
- String `CONST`s (`nm_const_string` in `syb_name.py`).
- Line continuation with ` _` (`lx_join_lines` in `syb_lex.py`).
- Escaped strings, `!"..."` (`lx_escaped` in `syb_lex.py`).
- `#KEEP`, and leaving out the SUBs, global variables and string literals nothing uses
  (`syb_dead.py`). It is on by default; `--keep-subs` and `--keep-vars` turn it off.
- `#ORG` and `#DATA`, output for ROM (`dd_place_scan` in `syb_dead.py`, `syb_link.py`).
- `#ROMBANKS`, a program in two or three ROM banks (`syb_rombank.py`).
- `#REGION_SLOT`, SUBs in RAM banks (`syb_ramreg.py`), and `REGION_BYTES(n)`
  and `REGION_BANKS` (`ex_region_bytes` and `ex_region_banks` in `syb_expr.py`, `rg_bytes` in
  `syb_ramreg.py`, a fixup of section `K_SEC_RGSIZE`). For x16 the regions are in a file of their
  own, `NAME.OVL` (`rg_file` in `syb_ramreg.py`).
- Default parameter values (`sb_default_read`, `sb_call_default` in `syb_sub.py`); see below.
- `AS CONST` STRING parameters (`sb_parameter` in `syb_sub.py`, flag `K_SY_READ_ONLY`;
  `sg_writable` and `sg_pass` in `syb_str.py`).
- Pointers to SUBs: `DECLARE SUB`, `DECLARE FUNCTION` and `CALL p WITH (...)` (the Pointers
  part of `syb_sub.py`, `K_SK_SIG`, `K_SK_TARGET`, `K_SY_SIGNATURE`).
- `StringAt(a)` (`sg_string_at` in `syb_str.py`).
- `CURSOR ON` and `CURSOR OFF` (`sm_cursor` in `syb_stmt.py`).

## SUB defaults

A parameter with `= default` in a `SUB` or `FUNCTION` header has a default.
`docs/SYSBAS.PLAN.md` section 1 has the rules.

- The first pass reads each header. `sb_default_read` keeps the default's text, from after
  the `=` to the `,` or `)`, in `g.sb_default_text`, at most `K_SB_DEFAULTS`, 255, in a
  source.
- The parameter's symbol record holds the default's number, 1 up, in byte 27, the byte that
  holds a `SUB`'s parameter count. 0 is no default.
- At a call, `sb_call_default` compiles each argument left out. It reads the default's text
  in place of the line, with names looked up from the namespace of the `SUB` called, through
  the same `sb_call_argument` as an argument written in the call. A call that leaves out a
  default compiles to the same code as one that writes it.
- Trap: one saved line serves, as a default holds no `(` and so no call.

## Differences in arithmetic

Where GPC's arithmetic does not follow its source, the outputs differ:

- GPC compares a number with the constant 268435455 as if the constant were 268435966. A hex
  constant from `$100000000` to `$100001FEF` (4294967296 to 4294975471) passes `LX.RADIX` with
  no error in GPC UXC. pysyb stops with `OVERFLOW`.
