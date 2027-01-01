# 6502DOS: to-do list

Written 2026-12-22 from a read of the working tree at `edea6b1` plus the uncommitted VOL work.
Nothing was built or run for it. Every item comes from reading the source, `build/6502DOS.MAP`
and `git`. A byte or cycle figure is an estimate unless the item says measured. `docs/REVIEW.md`
is the review of 2026-11-10; this list does not repeat what that review closed.

Free ROM from `tools/romspace.py`: bank 0 5812, bank 1 2682, bank 2 2554, bank 3 0, bank 4
14,370, bank 5 5533, bank 6 3242, bank 7 58, bank 8 2475.

An item's letter is its group: B a bug, R the release and the card, P a prune, S size or speed,
D duplication, F a missing feature, T tools and tests, W docs, Q a decision for the owner.

## B: bugs

The first 10 were read again in the source after the review found them.

- B1. `src/bank6/XBASE.SYB:982`: `IF DOS.ERROR AND FAILED = 0` is a bitwise AND, because the
  first part has no compare. An even error code after a cmdlet `EXEC` prints nothing. The fix is
  `DOS.ERROR <> 0 AND FAILED = 0`, about 3 bytes more. Done.
- B2. `src/bank6/DB_CHANGE.SYI:229`: `DO_EDIT` does not clear the global `TARGET`; `DO_APPEND`
  at line 204 does. After `COUNT TO N` or `SUM x TO T`, `SCOPE_AT_END` (`DB_SCOPE.SYI:116`)
  fails, so EDIT rejects a number answer. Moving `TARGET = 0` into `ASK_FIELDS` costs no bytes.
  Done.
- B3. `src/dos/XCOPY.SYB:234` and `src/dos/TREE.SYB:52`: `FOUND_DIRECTORY` skips every folder
  whose name starts with a dot, not only `.` and `..`. `DELTREE.SYB:123` compares the two names.
  Done: both compare the two names.
- B4. Done. `exec_break` in `src/asm/exec.s` clears `con_cursor`, 3 bytes. A Ctrl+C taken inside
  `con_in` while the cursor showed left `con_cursor` odd, and the next `con_in` left one inverted
  cell.
- B5. Done. `rtc_get` in `src/asm/clock.s` passes the carry of `i2c_read_byte`. With no RTC
  answering, `gettime`, `getdate`, `settime` and `setdate` give error 21. 11 bytes. The error
  path is not tested: x16emu always has an RTC.
- B6. Done, with F8. After a BRK in a program the monitor keeps its stack below the BRK, in
  `mon_stack`, and `Q` ends the program. 32 bytes and 1 KERNELZP byte.
- B7. Done. `DEF_REFILL` in `src/utils/zip/ZIP.SYB` ends ZIP with the error's message and exit
  code 3 when a read fails. The error path is not tested.
- B8. Done. `FINISH` in `src/utils/zip/ZIP.SYB` keeps the old archive as `ZIPLIST.$$$` until the
  work file has the archive's name. The failed renames are not tested.
- B9. Done. `CLEAR_OLD` in `src/dos/EDIT.SYB` renames first and deletes the old `.BAK` only when
  it is in the way.
- B10. Done. XBASE's `WITH_EXTENSION`, UNZIP and HELPED look for the dot after the last `\`.
  13 bytes of ROM.
- B11. Done. UNZIP deletes the target after a write failure, a short read, bad data or a bad CRC.
- B12. Done. `SAVE_FONT`, the sheet and palette saves, `SAVE_THEME` and HELPED's `SAVE_TEXT` check
  the write result, and `GUI.MEMO_SAVE` in `lib/GUI.SYI` returns `MEMO_MISSING` when the file
  takes fewer bytes than it was given: it reads the count that `WRITE` leaves in the zero page
  word at `$04`. Each shows Cannot write on a card with no free cluster, and the font and sheet
  keep `CHANGED`. A short save leaves the short file. Not tested: the palette save of SPRITEEDIT,
  GUIDEMO's Save button (the same call), THEMED's exit question after a failed save, and a write
  that fails with an error and not with a short count.
- B13. Done. The path buffers are 255 characters, the longest path the kernel takes: `FILE_NAME` of
  VIEW, TED and EDIT, EDIT's `PICKED`, `KEPT`, `CHOSEN`, `TEMPORARY` and `BACKUP_NAME`, TED's
  `TEMPORARY`, and the shell's `FROM_PATH`, `TO_PATH`, `SOURCE_PATH`, `TARGET_PATH`,
  `SCRIPT_PATH` and `CALLER_PATH`. HELPED's `FILE_NAME` is 80 characters, its `PATH` and
  `BACKUP_PATH` 90; its field stays 12 characters wide. No ROM change. `EDIT.COM` 34659 to 34834
  bytes. Not changed: EDIT's `RECENT_1` to `RECENT_4`, THEMED's `FILE_NAME` and `TYPED_NAME`,
  the shell's `PROGRAM_NAME`, `PROGRAM_PATH`, `SEARCH_DIRECTORY`, `TAIL_TEXT`, `PIPE_TEXT` and
  `PIPE_PATH`. A path over 127 characters cannot be typed in the shell, so an edit of a long name
  in HELPED's field is not tested.
- B14. Done. VOL reads all its parameters before it reports a bad one, so `SILENT` prints nothing
  wherever it stands. The exit codes are as before. `VOL.SCOM` 2092 to 1968 bytes.
- B15. Done. SUBST gives exit code 4 with Invalid drive for every drive that the kernel refuses, of
  the drive or of the path. The other kernel errors give 1. `SUBST.COM` 2016 to 2041 bytes.
- B16. Done. `END_LOOP` in `src/bank6/DB_DO.SYI` stops at the loops of the file that called this one,
  so a stray `ENDDO` in a called file does nothing. XBASE's code is 19 bytes smaller.
- B17. Done. `CREATE` and `USE` refuse the table of the other area with `Table in use`, by any path.
  `KEEP_PLACE` in `src/bank6/XBASE.SYB` keeps the place of the table's directory entry, 7 bytes an
  area, and `OPEN_ELSEWHERE` compares it. Before, a `CREATE` emptied the open table and its file was
  no table afterwards. `COPY TO` refuses the table of either area the same way, with `OPEN_IN`. 358
  bytes of ROM. Host files are not checked by place.
- B18. Done. `COPY_FILE` in `src/bas/CMDSHELL.SYI` calls `IS_SAME_FILE`, which looks the target
  up and compares the 7-byte directory position in its find buffer with the source's. A target
  that is the source prints File cannot be copied onto itself, however it is named: `A`, `.\A`,
  `C:\A`, `a`, `D\B` from `D`, `..\D\B`, `COPY *.* C:\` in the same folder. A copy that does not
  give all its bytes deletes the target. 430 bytes of ROM: bank 3 0 to 15 free, bank 4 14370 to
  13925. XCOPY needs no change: it refuses a target folder that is the source folder, and checks
  the free space before it copies. HostFS mode works too. With B26 the
  8.3 name of a long name counts as the same file.
- B19. Done. The `SHELL` topic of `src/dos/HELP.HLP` lists `EXIT` and not `END`, as `RUN_LINE` in
  `CMDSHELL.SYI` has them.
- B20. Done. `build.py --only NAME... --force` compiles the named programs, stale or not, and leaves
  the template tables. The GUI's Force tick does the same for "Build selected".
- B21. Done. MSBASIC: `READ` finds a `DATA` that has spaces before it in its line, as in
  `10 X=1: DATA 5`. `IF c THEN name` goes to the label. 40 bytes: bank 2 2554 to 2514 free.
- B22. Done. pysyb: `NEXT` takes only the counter: `ct_next` compares the section of the variable
  too, and refuses a field. `INPUT` and `LINPUT` read into an array element and into a field of a
  record element, from the keyboard and from a file.
- B23. Done. `FDIVT` in `src/asm/fp.s` stored a fifth byte past the 4 of `RESULT`. With `RESULT` at
  the end of the zero page that byte was `$00`, so each division, and each number read with
  decimals, left the caller in another RAM bank. XBASE then lost its memory variables. 2 bytes of
  bank 5. 0.1.3 Beta 3 has the bug.
- B24. Done. `exec` read a path or a tail at `$A000-$BFFF` after its save had selected another RAM
  bank. It selects the caller's bank again.
- B25. Done. A program that ended with interrupts masked left them masked in its parent. An asm
  parent then had no ticks and no keys. SysBAS's `SYS` clears the mask, so the shell went on.
  `exec_quit` clears it. 1 byte of bank 0.
- B26. Done. Every call takes the 8.3 alias of a long name, of a file and of a directory.
  `match_entry` in `src/asm/fat32.s` compares it when the long name does not match, without
  wildcards. `fat32_create` empties a file named by its alias in place, so the long name and the
  alias stay. Before, `LONGTA~1.DB` for `Longtablename.DB` gave error 2, and a create made a second
  file with the same 8.3 name. 176 bytes of bank 1.

## R: the release and the card

- R1. `tools/build.py` copies all of `card` into the release, less the names in `RELEASE_SKIP`.
  `RUNHOST.BAT:6` runs the emulator with `-fsroot card`, so a session writes into that folder.
  The strays of the beta 4 image are deleted or in `RELEASE_SKIP`. A new stray still goes into the
  release. Build the stage from a manifest, or from `git ls-files card` plus the build's outputs.
- R2. `RUNHOST.BAT` runs on the working card. A scratch copy keeps sessions out of `card`.
- R3. `tools/tests.py:299-300` copies all of `card/sys` to the test card, with the INI and the
  history files. A golden then depends on the last session.
- R4. `card/6502DOS.INI` ships a `RECENT=` list that names `C:\SYS\XBASE\T1.CMD`, which does not
  exist. `card/README.TXT` says the card is made "from the sd folder" and describes `WIDE.TXT`.
- R5. The version is typed by hand in `tools/api.py`, `src/bas/CMDSHELL.SYI:1693` and
  `card/startup.cmd`. `genapi.py` can write all three.
- R6. Only the tag `v0.1.0-beta1` exists. Beta 2 and beta 3 have zips and no tag.
- R7. The release step runs no test, checks no clean tree, does not check the emulator is R49,
  and overwrites a zip of the same version.
- R8. `tools/build.py:450-451` truncates `6502DOS.ROM` to two banks, then appends. A failed
  later step leaves a partial ROM beside the old `TEST.ROM`. Write to a temp name and rename.

## P: prune

Card and repository. Sizes are bytes on disk.

- P1. `release/*.zip`: 3 tracked files, 6,766,762 bytes. `build.py` rewrites them.
- P2. Done. `card/help` is empty, as `CARD_FOLDERS` says. It held 6 copies of root files.
- P3. Card root: `BIG.TXT` 40,800, `WIDE.TXT` 41,039, `test.PAL`, `test.SPR`, `gobugs.cmd`. No
  test or tool reads them.
- P4. `card/sys`: `TDCODEMO.TXT` and `xt/*.HIS`. `COPYMOVE.HIS` is tracked and ignored at once.
- P5. `card/TEST`: 70 tracked files the build rewrites; `CLUB.DB`, `EMPTY.DB` and `hellO.PRG`
  are orphans. `card/source/sysbas`: 24 files, a copy of `src/utils` the build rewrites.
  `card/source` strays: `xBASE/bugs/T.PRG`, `T2.PRG`.
- P6. Tracked build outputs: 51 files under `card/sys`, `SYSBAS/tpl/*.BIN`.
- P7. `attic/`: 1356 tracked files, 2,668,655 bytes. No tool reads it.
- P8. `docs/HANDOFF.md`: 815,878 bytes, 8288 lines. About 34 lines are current state. Lines 35
  to 1808 and 3398 to 8288 are a dated log. 261 of 364 commits touch the file.
- P9. `docs/image.png`; `tests/DBSPLASH.IN` and `.PY` with no golden; the 8 repeated
  `COPYMOVE.HIS` lines in `.gitignore`; the dead `tests/*.OUT` line in `.gitattributes`;
  `BUILDGUI.exe`, older than `tools/gui/buildgui.py`.
- P10. `SYSBAS/docs/x16`: 26 tracked files, 752 KB. The KERNAL, BASIC, CMDR-DOS, editor and
  monitor chapters describe the dropped ROM. `SYSBAS/docs/uxcbasic-plan.md` is a memory note
  of the old project.

Kernel.

- P11. `src/asm/fat32.s`: 13 exported routines nothing calls, about 700 bytes of bank 1:
  `fat32_set_attribute`, `fat32_get_free_space`, `fat32_next_sector`, `fat32_get_offset`,
  `fat32_get_vollabel`, `fat32_set_vollabel`, `fat32_get_lba`, `fat32_get_ptable_entry`,
  `fat32_read_byte`, `fat32_get_cluster`, `fat32_get_num_contexts`,
  `fat32_find_dirent`, `fat32_get_context`. Three of them are the library half of F2 and F5;
  decide those first.
- P12. `src/asm/bank1.s:17` `b1_probe`: a test hook in the shipping ROM, 26 bytes. Only
  `tests/FAR.S` names it.
- P13. `src/asm/fat32glue.s:96-97` `sdcard_set_fast_mode`: the comment is stale, and its one
  caller at `fat32.s:1457` does nothing, 5 bytes.
- P14. `src/asm/mem.inc`: constants nothing names: `DIR_ATTR`, `DIR_CLUSTER_HIGH`,
  `DIR_CLUSTER_LOW`, `DIR_FILE_SIZE`, `ATTR_LONG_NAME`, `DEV_CLOCK`, `DRV_NEXT`, `DRV_ABI`,
  `KERNEL_RAM`, `PROGRAM_ZP`. `console.s:69` `ANSI_ESC`.
- P15. `exit_how` 2, disk error, is in `docs/API.md:49` and is never stored.
- P16. "colour" in `console.s` (30 places), `bank1.s`, the call name `con_colour` in
  `tools/api.py`, and `lib/DOS.SYI`, `CONS.SYI`, `GUI.SYI`. The rule is "color".

SysBAS programs. The compiler strips an unused SUB, CONST and DIM (`syb_dead.py`), so these
cost no bytes.

- P17. `SPRITEEDIT.SYB:1022-1043` `SUB DRAW_KEYS` has no caller. `XBASE.SYB:814-815` holds two
  commented-out lines. `XBASE.SYB:1-8` lists the commands and leaves out about 10.
- P18. Unused names: `DB_SCREEN.SYI:352` `BAR_LIMIT`, `UNZIP.SYB:43` `REPLACE_ASK`, `XT.SYB:127`
  `BY_NAME`, `SCOM.SYI:10-11` `SLOT_P6` to `SLOT_P8`, `lib/DOS.SYI:20-28` the four `API_`
  constants of the calls that are not written.
- P19. `XTFILE.SYI:26,121`: `RECORD_ATTR` is written per file and never read.
- P20. Wrong comments: `DB_FUNC.SYI:209` ("EXISTS gives 255"; it gives 1, and the `AND 1` goes
  with it), `XBASE.SYB:762`, `EXIST.SYB:12`, `src/bank3/stub.s:2` (`DB.COM`).

Compiler and MSBASIC. None of these changes a compiled program's bytes but P21.

- P21. `T_STUB`, the `10 SYS 2061` line, is at the front of every program: 12 bytes each, 49
  programs. `find_start` in `exec.s:436` already enters a program without it at `PROGRAM`.
- P22. The stock target: `tpl/SYS.ASM`, `tpl/R-FILE.ASM`, the tracked `tpl/SYB.TPL.BIN`, the
  `.if UXDOS` switches in 7 template files, `TARGETS` and `g.target` in pysyb, the 9 bare-`RTS`
  placeholder records in `tpl/UXDOS/SYS.ASM:62-114`, `write_defines` in `MKTPL.PY:130`.
- P23. `T_NOTW` and `T_NOTB` are never emitted. `NotPorted` is never raised. `g.br_bytes` and
  `g.rg_record` are written and never read. `lx_upper` (`syb_lex.py:320`) folds 193 to 218 to
  letters; in CP437 those are box characters.
- P24. MSBASIC: about 1130 source lines sit under 25 symbols no target defines (KBD, AIM65,
  SYM1, CBM, APPLE and others). `src/cbm_iscntc.s`. The `sim` target, 4 files and
  `tests/run.py`, with no sim65 installed. `m6502.asm`, 168 KB. `DOS_STUB`, unused.

## S: size and speed

Kernel, bank 1 first, since it is the tight bank.

- S1. `sdcard.s:420` `send_cmd`: `bit #$80` / `bne` as `bmi`, and the three `cmp #0` after it go:
  8 bytes. `sdcard.s:105`: a second `deselect` on the success path, 3 bytes.
- S2. `sdcard.s:298-305`: the write loop calls `spi_write` per byte, 36 cycles. Inlined it is
  20: about 1 ms a sector at 8 MHz, for 5 bytes.
- S3. `exec.s:524-534` `parent_copy`: 16 cycles a byte. Unrolled 4 times it is 13.75: 11 ms
  each way on a full save, for 30 bytes of bank 0.
- S4. Bank 0 small cuts: `reg.s:316-329` 6 bytes, `exec.s:286-288` 2, `kernel.s:90-98` 2.
- S5. `console.s:1729-1745` `default_palette`: 512 bytes of bank 0 that can go to bank 5 behind
  `font_stream`. Only worth it when bank 0 is the scarce bank.
- S6. `console.s:925-948`: redirected line input makes one `api_read` a byte.
- S7. `lib/DOS.SYI:105-117` `UPDATE_FOUND` copies the found name in a BASIC loop on every
  `FINDFIRST` and `FINDNEXT`.

XBASE. Banks 6 to 8 have 3242, 58 and 2475 bytes.

- S8. `XBASE.SYB:763-779`: 17 statements zero variables the startup clears already: 80 to 110
  bytes. Not confirmed on a build.
- S9. Shared tails, about 500 to 600 bytes in all: one `IN_USE` test before the `ON CASE` (17
  sites), one SUB for the "n records" lines (7), evaluate plus kind check (8), `DOS.ERROR` then
  `FILE_ERROR` (15), the `TO name` parse (2), `DO_SET`'s two parses.
- S10. A command table in place of the `IS()` chain: 400 to 600 bytes (HANDOFF line 90).
- S11. Cmdlet step 5, `COPY TO` moved to `COPY.COM`: about 990 bytes (`DB.PLAN.md:733`).
- S12. Speed: `DB_MEM.SYI:86-88` compacts the whole pool on every store to an existing
  variable. `DB_DO.SYI:286` `GOSUB` searches from line 1. `PAST_LAST` makes 3 `db` calls a
  scoped record. `DB_EXPR.SYI:301` `NAME_AT` makes 5 calls a character.

Programs.

- S13. `FONTEDIT.SYB:116-122,536-539` moves 2048 bytes to VERA a byte a pass; `VERA.MEMCPYMV`
  exists. `XTFIND.SYI:62-87` and `DELTREE.SYB:120-143` restart `FINDFIRST` per entry.
  `CHKDSK.SYB:140-149` clears its bitmap in BASIC. `EDIT.SYB:198-243` reads `HELP.HLP` from byte
  0; TED seeks by the index. `HDIR.SYB:405-414` is an insertion sort of 256 entries.

Compiler. The site counts are from a regex scan of `src/` and `lib/`.

- S14. Done. `V = 0` is an `STZ` a byte: `sm_zero` in `SYSBAS/pysyb/syb_stmt.py`. 2142 bytes in
  the 52 programs on the card, and in ROM 150 in the shell's SUBs and 393 in XBASE's. A LONG and the
  start of a `FOR` are as before.
- S15. Run-time index checks are on in every program but `GUI.SYI` and `PICKFILE.SYI`: 7 or 12
  bytes at about 700 sites. A release switch takes them out.
- S16. Done. `DIM ... AT ZP` gives a number variable free bytes of `$50-$7F`. Each access to a known
  address below 256 is 1 byte and 1 cycle less, for `R0` to `R5` and any other `DIM ... AT` too: 1463
  bytes in the 52 programs on the card, and in ROM 70 in the shell's SUBs and 125 in XBASE's. Open:
  no program uses `AT ZP`, and `$A9-$FF` is not given out (F39).
- S17. The asm part is done. `T_START`, `T_END` and the cursor calls have the code of `S_INIT`,
  `S_EXIT` and `S_PLOT` in them. `T_PEEK_AW` is `T_IDXB` plus `T_PEEK`, 3 bytes and 9 cycles less at
  55 places. `ContentsAt(P + 5)` is `T_PEEK_WC`, 7 bytes and 15 cycles less at 190 places. A final
  `END` has no second one after it. 1993 bytes in the 52 programs on the card. A SUB with one caller
  goes to its call site, by `SYSBAS/pysyb/syb_inline.py`: 619 SUBs, 2137 bytes and 12 cycles a call.
  In the two ROM programs 79 SUBs go in line, 93 bytes.
- S18. The far call that reads its target after the `JSR`. It lifts the three-bank limit. Skipped
  by the user on 2026-12-31: about 150 bytes less in ROM, and 31 cycles more a call. No code.
- S19. Build time: the 49 programs compile serially in one process. A process pool with a
  private output folder a worker cuts the 19 s rebuild. The asm side is assembled serially and
  always.

## D: duplication

- D1. TED and EDIT outside `TEXTBUF.SYI`, about 300 lines each: `WRITE_PART` (identical), the
  load loop, the save, `FOLLOW_CURSOR`, `IS_WORD`, `SHOW_TEXT`, the key handling.
- D2. The folder walk in XCOPY and TREE. The "resolve by CHDIR and GETCWD" block in XCOPY, TREE
  and DELTREE. The drive-letter parse in 7 programs.
- D3. Decimal and two-digit formatters in about 12 programs. `SPLIT_NUMBERS` in DATE and TIME.
  They belong in `STR.SYI`.
- D4. Seven yes/no prompts: `GUI.YESNO`, XT, TED, DELTREE, the shell, MODSTRU, XCOPY.
- D5. `ARGS.SYI` not used: own `SUB FAIL` in `DIRSTACK.SYI`, FONT, HDIR, `ZIPFILE.SYI`; no ARGS
  at all in FONT, EDIT, HELP, FONTEDIT, SPRITEEDIT, MODSTRU, APPFROM. HEAD and TAIL inline
  `ARGS.NUMBER`. `ARGS` has `SLOT_P1` and `SLOT_P9` only.
- D6. Exit codes: code 2 is `CANCELLED` in `ARGS.EXIT_CODE` and "error" in FONT, EDIT, TED,
  HELP, GREP, REG, WHERE, ZIP, UNZIP, HDIR, MODSTRU, APPFROM.
- D7. Tab completion in `CMDSHELL.SYI:1782-1916` and `DB_LINE.SYI:41-144`. XBASE's list lacks
  GO, GOSUB, PROC, ENDPROC and ON.
- D8. `DB_SCREEN.SYI:239-284` repeats `GUI.SYI:318-363`. The `.IDX` reader is in HELP and TED.
  Two `.GTH` readers remain, `DOS.READ_THEME` and `GUI.THEME_FILE`.
- D9. Four file-copy loops: `DOS.COPY`, the shell's `COPY_HANDLE`, `XTOPS.SYI:120`, XCOPY.
  `MODSTRU` and `APPFROM` share `COPY_FIELD` and the record loop.
- D10. `KEY_F2` to `KEY_F9` are declared in XT, FONTEDIT and SPRITEEDIT; `KEYS.SYI` has F1 and
  F10. `$AC00`, the bank-owner table, is hard-coded in `SI.SYB:29` and `GUIDEMO.SYB:65`.
- D11. Tools: the emulator loop is in `tools/tests.py` and `SYSBAS/tests.py`. The MSBASIC
  flags are in `tools/build.py:277` and `MSBASIC/Makefile:27`.

## F: missing features

Kernel.

- F1. Done. `stamp_entry` in `fat32.s` dates a new file or folder and a file written, from the RTC.
  `.` and `..` of a new folder get no date. A copy takes the time it was made: keeping the
  original's date waits on F2.
- F2. `attrib` (call 8) and `filetime` (call 9) are not written. `fat32_set_attribute` is in
  ROM, uncalled. An `ATTRIB` command, XCOPY's date keep and XT's dates wait on them.
- F3. `getvect` and `setvect` (calls 31, 32). The IRQ hook, vector 0, is done, 169 bytes of bank 0
  and 6 of KRAM. The BRK hook, vector 3, is F40. Open: vector 1, the break handler, and vector 2, the disk error handler with
  "Abort, Retry, Ignore?", which give error 1.
- F4. No truncate. A write of 0 bytes extends a file and never shortens it.
- F5. No call reads or sets the volume label. Both library routines are in ROM, uncalled.
- F6. A card changed after the mount is not seen. The retry and re-init path is not tested on
  real hardware.
- F7. Ctrl+C is seen only when a program reads or polls the console. A program that only
  prints cannot be broken. There is no Ctrl+S pause.
- F8. Done. The monitor's `Q` ends the running program. See B6.
- F9. File names outside ASCII show wrong glyphs: the library keeps ISO-8859-15, the font is
  CP437. By reading; not run.
- F10. Planned and absent: `SYSINIT.COM` and `CONFIG.SYS`, loadable drivers, `CLOCK$`, `AUX`,
  `PRN`, the environment, `xms_alloc` and its calls, a sound API, more than one volume,
  FAT16.
- F11. The call table is full, 64 of 64. A new call needs the Y dispatch grouping.
- F37. Done. The VSYNC interrupt reads the keyboard, so no key is lost while a program works: 39
  keys wait, 8 before. 115 bytes of bank 0. It took about 2.9% of the time, until the fast read of
  F38.
- F38. Done. The mouse, functions 12 and 13 of call 61: position, buttons, wheel and an arrow in
  sprite 0. 670 bytes of bank 0 and 185 of bank 5. The SMC's fast read takes the time of F37 back.
  `lib/VERA.SYI` has `MOUSE` and `MOUSE_READ` for them. Open: no program uses the mouse.
- F39. Done. The kernel uses only `$80-$A8` of the zero page and nothing in `$0400-$07FF`, but for
  the command tail and the byte at `$0701` that `exec` writes before the start. The PSP is at
  `$0200`, the block request at `$02F8`. The drive table and the variables of the settings store
  and the monitor are in RAM bank 0. 307 bytes of bank 0. Open: SysBAS does not give a program
  `$A9-$FF` or `$0400-$077F` for its variables.
- F40. Done. The BRK hook, vector 3 of `getvect` and `setvect`: a routine of the program gets a BRK
  in place of the monitor, with the registers on the stack. 46 bytes of bank 0.
- F41. Done. The free RAM banks follow each other from bank 1. VARBANK is the machine's last bank, 11
  before, the host's bank is the one before it, 12 before, and `exec` saves in the highest free
  banks. `$030A` holds the bank of VARBANK. 42 bytes of bank 0 and 4 of bank 1. Programs that read
  `P1$` to `P9$` must be built again. Open: a program that ended with `keep` holds low banks.
- F42. Done. `exit` gives the console its screen back after a program that changed VERA. Before, such a
  program left its picture, or stopped the machine with a VERA interrupt left on. The setup of the
  screen is in bank 5, 725 bytes, and bank 0 has 622 bytes more. Open: the monitor's text does not
  show after a BRK in such a program.
- F43. Done. The game pads, function 14 of call 61, and `VERA.JOY` in `lib/VERA.SYI`. 108 bytes of bank
  5. Tested with pads made up in a build of the emulator, not with a real one. Open: no program uses
  the pads, and the keyboard is not a pad, as pad 0 of the stock KERNAL is.

Shell.

- F12. No `ELSE`, no `IF NOT`. Bank 3 has 0 bytes free; bank 4 has 14,370.
- F13. No `FOR ... IN ... DO`, no `SHIFT`.
- F14. `DEL` and `REN` take one name, no wildcard. `PLAN.md:378` says `DEL` takes wildcards.
- F15. `COPY` has no `A+B`, no `CON`. `FILES` shows no date, no free space, no `-p` or `-w`.
- F16. `CALL` nests one level. No `ECHO ON`.
- F17. `EDITOR$` has no reader; XBASE and XT hard-code `EDIT.COM`.
- F18. `VOL SILENT` in `card/startup.cmd`. `VOL` also clashes with the MS-DOS name for the
  volume label.

Commands.

- F19. Done. Every program and commandlet takes `-H` and `-?`, but DOSBASIC.COM and ROMSHELL.COM.
  Each has a topic in `HELP.HLP`, and MODSTRU and APPFROM in `HELPXBASE.HLP`. A statement of the shell
  takes `-?` alone.
- F20. MS-DOS 2.0 commands with no counterpart: SORT, FC or COMP, LABEL, ATTRIB, FORMAT, PRINT,
  DEBUG. `DEBUG.COM` is in `PLAN.md` section 2.
- F21. Switches: GREP takes one file and no wildcard. XCOPY has no `-d`. MORE has no line step
  and no quit key. TAIL has no `-f`. CHKDSK repairs nothing.
- F22. ZIP and UNZIP: no date restore, no `-t` test, no delete or update, one compression form.
- F23. XT: no attributes, a copy takes today's date, move is files only, no folder copy, no
  drive change, no hex view, no look inside an archive.
- F44. XT: the mouse. `lib/VERA.SYI`, which XT includes, has `MOUSE` and `MOUSE_READ`, and the main loop
  polls with `GETEXTKEY`, so the kernel does not change. The cell is `MOUSE_X / 8`, `MOUSE_Y / 16`.
  Four steps; the sizes are estimates:
  - Step 1, 500 to 900 bytes: the pointer. The left button highlights a folder or a file and gives its
    pane the focus. The wheel moves the highlight.
  - Step 2, 300 to 600 bytes: a click on `+` or `-`, or a double click on a folder, expands or
    collapses it. The right button flips a file's tag. A double click on a file runs VIEW.
  - Step 3, 500 to 900 bytes: a click on a command of rows 28 and 29, also with Ctrl or Alt held.
  - Step 4, the largest: the answers of the prompts, `PICK_FOLDER` and `PICK_HISTORY`. These wait in
    `WAITKEY` and `GUI.INPUT2`, which do not read the mouse.
  - Trap: `exit` turns the mouse off, so a child leaves XT without one. `RUN_CHILD` turns it off before
    `EXEC` and on after it. The pointer is then in the middle of the screen.
  - With no mouse, `MOUSE` sets error 21, and XT runs with the keys alone.
- F45. The network programs on X16MetalCircle, the new emulator for the Pi. `NETTIME` reads
  the answer of `ATI7` there, `Dec 29 15:05:09.12`, and takes the year from the RTC. It passes
  in the emulator's Pi 3 kernel in QEMU. Open: `NETTIME` on the Pi 4, and `NETSTAT` with a network. It
  asks with `ATI2`, which gives the address.
- F24. SPRITEEDIT: export and the mouse. FONTEDIT: the SPRITEEDIT layout. `GUI.F08` replaces
  `$DB`, which breaks block art.
- F36. Done. CHKDSK prints `Busy...` on handle 2 at the start. The pass over the two FATs reads about
  2,000 sectors on a card of 64 MB.

EDIT, from `docs/EDIT.PLAN.md`; only E1 is built.

- F25. Undo and redo (E7). EDIT's own help on F1. Go to Line, word moves, indent on Enter (E6).
  Select All, Delete Line, the Ins key forms (E5). Find wrap and Change with verify (E8). Three
  documents and a Window menu (E3, E4). The 8192-byte clipboard (E2). A scroll bar (E10).

XBASE.

- F26. First to be met: `EXIT` quits XBASE, where dBASE leaves a loop, and there is no `LOOP`.
  `GO`, `SKIP`, `NEXT n` and `RECORD n` take digits only, not a variable. `<>` is not an
  operator. No `??`, no `PROCEDURE` spelling, no `DO CASE`, no `DO ... WITH`.
- F27. Dates: no check on a `D` field, no `CTOD`, `DTOC`, `YEAR`, `MONTH`, `DAY`, no date
  arithmetic.
- F28. Commands: `REPORT`, `SORT`, `AVERAGE`, `TOTAL`, `SET RELATION`, `SET TALK`, `COLOR`,
  `SAVE TO` and `RESTORE FROM`, `TEXT`, `ON ERROR`, `LIST` with a field list, `PICTURE`.
- F29. Functions: `LOWER`, `LTRIM`, `SPACE`, `REPLICATE`, `CHR`, `ASC`, `AT`, `LEFT`, `RIGHT`,
  `IIF`, `ROUND`, `ABS`, `MOD`, `FOUND()`, `RECCOUNT()`, `INKEY()`, `TIME()`.
- F30. `MODIFY STRUCTURE` and `APPEND FROM` do not forward to their cmdlets. Cmdlet names are
  not in Tab completion.

Compiler.

- F31. Record parameters, a record through a pointer, and an array or string `AT` an address.
  `TYPE` has 0 uses in `src/` and `lib/`; `ContentsAt` has 477.
- F32. String arrays. Recursion. Two-dimensional arrays. Nested `#INCLUDE`. `SUB ... REGS`.
  `DIM ... BANK n`. A `FLOAT` type.
- F33. Warnings, a listing, a map file. The first error stops the compile.
- F34. `ON CASE` has no help topic. `SYSBAS-HELP.md` has no topic for CONS, PICKFILE, ARGS, BANK
  or INI.

MSBASIC, from `MSBASIC/TODO.md`.

- F35. `SUB`, `FUNCTION`, `CALL`, `LOCAL`. `EDIT n` and soft keys. `'` as `REM`. `LOADFONT`.
  `MEMCPY` and `MEMSET` for main RAM. A user reference.

## T: tools and tests

- T1. Each test copies a 268,435,456-byte image (`tests.py:224,328`). A 112-test run writes
  about 30 GB.
- T2. `tests.py` prints "0 tests, 0 failed" and exits 0 when it finds no golden. The goldens
  and the 132 `.IN` files are on one disk and in no archive.
- T3. `STOPPED_TESTS` holds 52 names. None has run in a full suite since 2026-10-27.
- T4. Done. The card files of the tests name `card/sys`, not `build/sys`, which does not exist.
- T4a. Done. `tests/DBDOT.PY` puts `C:\sys\xbase\XBASE.STR` on the card of the XBASE tests.
- T5. No test names DELTREE, VOL, SPRITEEDIT, SPRDEMO, GUIDEMO, CONCOLOR, MODSTRU or APPFROM.
- T6. `tests.py:181` kills the emulator once the output is as long as the golden. Output past
  that length is never seen. An unknown `--flag` is ignored, so a typo runs the full suite.
  `--update` overwrites every golden with no diff.
- T7. `tools/syb.py:62` decides staleness by mtime. A hash manifest also gives the check that a
  committed COM matches its source.
- T8. No clean target. `build/` holds 277 MB in `tests/`. `copy_into` only adds, so a renamed
  program's old file stays on the card.
- T9. `tools/fatcheck.py` has no caller and no exit status. `tools/mkfont.py` has no caller and
  is in no doc. `build.py:112` `SHOWN_TESTS = []` and `build.py:400` are dead.
- T10. `romspace.py` compares with the last local build only. Card program sizes are tracked
  nowhere.

## W: docs

- W1. `HANDOFF.md` cut to a state note, with the log in a `CHANGELOG.md` (P8).
- W2. `PLAN.md` is "Draft 3, 2026-10-14". Stale lines: 110 (`$030B` is `BELL_LEVEL`), 402 (8
  drive letters, not 4), 939 to 945 (the `\DOS` folder, the commandlet list), 1364, 1394, 1424
  (the host file system exists), 1486, 1594 (`LONG` and records exist), section 11 (steps 0 to
  7 are built and unmarked), section 13.
- W3. `PLAN.md` has no entry for REG, CONCOLOR, ZIP, UNZIP, PUSHD, POPD, SI, FONT, FONTEDIT,
  SPRITEEDIT, SPRDEMO, MODSTRU, APPFROM, VOL or `lib/ARGS.SYI`.
- W4. `README.md:157` says `tools/api.py` generates `API.md`; `tools/genapi.py` does. Line 121
  says "Runs every test".
- W5. `DB.PLAN.md:660` (steps 3 and 4 are built), `:788` (`.IDX`; the code uses `.NDX`).
  `XFMGR.PLAN.md:117,99`. `EDIT.PLAN.md:136`.
- W6. `CLAUDE.md` says HANDOFF counts the steps since the last full suite; HANDOFF's working
  rule overrides that order.
- W7. `SYSBAS.PLAN.md`: lines 13, 345, 688 (PETSCII and the stock KERNAL), 718 (dead code
  removal is built), 943 (records are built), 1647 (the exit code is 255).
  `SYSBAS/docs/HANDOFF.md` and `MSBASIC/docs/handoff.md` are dated October.
  `MSBASIC/CLAUDE.md` says not to name the X16 as the target.
- W8. VOL has no PLAN entry.

## Q: decisions for the owner

- Q1. Whether the release is built from a manifest (R1), and what ships of P2 to P5.
- Q2. Whether the build outputs and the zips leave git (P1, P6), and whether `attic/` stays (P7).
- Q3. Whether `hostfs.inc` stays in the shipping ROM. It is in by an earlier decision.
- Q4. Whether file times, `attrib` and the volume label (F1, F2, F5) are built, or the 4
  library routines are pruned with the rest of P11.
- Q5. Whether the stock target leaves the compiler (P22) and `T_STUB` leaves every program
  (P21). The second changes every program's bytes.
- Q6. Whether `con_colour` is renamed (P16). It changes the generated API names.
- Q7. Whether exit code 2 means cancelled in every program (D6).
- Q8. Which MS-DOS 2.0 commands of F20 are wanted.
- Q9. Whether the 52 stopped tests are run, dropped or remade (T3). The test review after beta
  3 is due.
- Q10. Whether to tag beta 2 and beta 3 (R6).
