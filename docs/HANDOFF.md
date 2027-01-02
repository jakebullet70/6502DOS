# Handoff

## Working rule, read first

Make only the change the user asked for. Touch no other files. Add no tests or docs, and run no
test, unless the user asks. Read only what the edit needs, and name anything else in one line.
This overrides the CLAUDE.md orders to run the tests of the code touched and to update HANDOFF
each step.

1. The user names one small change. Make it, and reply in a few lines.
2. When a step of writing code is done, run `tools/build.py` in the background, timed, without
   waiting for the word, and report the time. After the build, update the resume entry in this
   file.
3. The user runs it on the X16 emulator and reports what happened.
4. The user says "commit" when satisfied. Commit locally; the user pushes.

When something needs a decision, state the proposed change in a line or two and wait for "go".
Remind the user to `/compact` when a change is done.

## Open questions

On 2027-01-02, XBASE has `PROCEDURE`, `DO name WITH a, b` and `PARAMETERS`, on the branch `xbase`. It is built, tested and committed:

- `PROCEDURE` is `PROC`. `ENDPROC` may be left out: the next `PROC` line or the file's end is a `RETURN` in a PROC that runs.
- `DO name` runs the file `name.PRG`. In a command file, with no such file, it runs `PROC name` of that file. With neither it prints
  `Proc not found: NAME`, without the line number, where it printed `File not found` with it.
- `READ_ARGUMENTS` in `src/bank6/DB_DO.SYI` keeps value n of `WITH` as a memory variable named `CHR$(n)`, which `DISPLAY MEMORY` leaves out,
  and `DO_PARAMETERS` renames it. `DROP_ARGUMENTS` in `DB_MEM.SYI` drops those not named, at the next `DO` or `GOSUB` and at the last file's end.
- The parameters are values, not references, and are ordinary memory variables. There are no locals.
- `PARAMETERS` is typed in full, so a variable may be named `PARAM`.
- `DB_MEM.SYI` is included before `DB_FUNC.SYI` now. With the old order the compiler stopped with `PROGRAM TOO BIG FOR THREE ROM BANKS`,
  though the program fits: `rb_choose` in `SYSBAS/pysyb/syb_rombank.py` first splits the SUBs in source order, and that split must fit.
- 743 bytes of ROM. Free: bank 6 290, bank 7 2251, bank 8 152. No asm. The ROM and `card/sys/xbase/XBASE.STR` go together.
- `HELPXBASE.HLP` has `PARAMETERS` and `PROCEDURE`. `docs/REFERENCE.md` is made anew. F26 is gone from `docs/TODO.md`.
- The build: 5.58 s, outer 5.83 s, with XBASE compiled.
- Tests in x16emu: `DBDO`, `DBMEM` and `DBFUNC` pass, 1.6, 1.3 and 1.1 s. `DBMOD.OUT` has the new topics in its list. A scratch test, deleted
  after, gives the expected lines. `ON KEY` has no test and was not run.

On 2027-01-02, XBASE has `DO CASE`, `CASE`, `OTHERWISE` and `ENDCASE`, on the branch `xbase`. It is built, tested and committed:

- The lines after the first true `CASE` run, else those after `OTHERWISE`. DO CASEs nest, with no limit of their own.
- `SKIP_CASES` in `src/bank6/DB_DO.SYI` starts the skipping, and `SKIP_LINE` does it, by `CASE_SEARCH` and `CASE_REST`. The
  condition of a `CASE` that is tested has its `&name` expanded.
- `OTHERWISE` is typed in full, so a variable may be named `OTHER`. `CASE` is a command word now: a variable of that name needs `STORE`.
- `LONG_LIST$` in `src/bank6/XBASE.SYB` is `LONGER$` now. Its line has 251 characters, and the compiler refuses 254, so one more word
  there needs a second list.
- 528 bytes of ROM. Free: bank 6 4, bank 7 3220, bank 8 212. No asm. The ROM and `card/sys/xbase/XBASE.STR` go together.
- `HELPXBASE.HLP` has `DOCASE`, `CASE`, `OTHERWISE` and `ENDCASE`. Tab at the prompt gives the three words. `docs/REFERENCE.md` is made anew.
- The build: 5.64 s, outer 5.83 s, with XBASE compiled.
- Tests in x16emu: `DBDO` and `DBDOT` pass, 1.6 and 0.9 s. `DBMOD.OUT` has the new topics in its list. A scratch test, deleted after,
  gives the expected lines: nesting, `LOOP`, `EXIT`, `GOSUB` and `RETURN` in a CASE, macros and the errors.

On 2027-01-02, XBASE has `<>`, `??`, 17 more functions, and `COLORFG` and `COLORBG`, on the branch `xbase`. It is built, tested and committed:

- `<>` is `#`. `??` prints as `?` does, with no line end.
- The functions: `RECCOUNT()` `FOUND()` `TIME()` `INKEY()` `LOWER` `LTRIM` `LEFT` `RIGHT` `SPACE` `REPLICATE` `CHR` `ASC` `AT` `ABS` `MOD` `ROUND` `IIF`.
- `COLORFG(x)` and `COLORBG(x)` set the console's foreground or background, 0 to 15, and give the one before. With no x they set
  nothing and give the color in use. The color stays after `QUIT`.
- A function alone on a line, its ( right after the name, runs and its value is dropped. So `FOO(1)` gives Unknown function, where it gave Unknown
  command.
- `IIF` evaluates both its values. `FIND_HIT` holds what `FOUND()` gives, one for both work areas.
- `BUILT_IN` in `src/bank6/DB_FUNC.SYI` starts at 64 now, and its names are in two lists of 9 characters a name.
- 1695 bytes of ROM. Free: bank 6 82, bank 7 418, bank 8 3464. No asm. The ROM and `card/sys/xbase/XBASE.STR` go together.
- `HELPXBASE.HLP` has a topic for each. `docs/REFERENCE.md` is made anew. F26 of `docs/TODO.md` is cut down, and F29 is gone.
- The build: 5.82 s, outer 6.05 s, with XBASE compiled.
- Tests in x16emu: `DBFUNC`, `DBEXPR`, `DBDOT`, `DBLOGIC`, `DBLOCATE`, `DBIXDOT`, `DBDO`, `DBMENU`, `DBMENUF`, `DBREG` and `DBTOTAL` pass, 0.9 to
  1.5 s. `DBMOD.OUT` has the new topics in its list now; nothing else in it changed. A scratch test of the new forms, deleted after, gives the
  expected lines. The colors were read back with the functions, not seen on a screen.

On 2027-01-02, `NEXT n` and `RECORD n` of a scope in XBASE take a number expression, on the branch `xbase`. It is built, tested and committed:

- `LIST NEXT N`, `DISPLAY RECORD N * 2` and `REPLACE NEXT N ...` work. n is rounded down.
- `WHOLE_AT` in `src/bank6/XBASE.SYB` reads the number at `CURSOR`. `WHOLE_REST` calls it for `GO` and `SKIP`. `MORE_SCOPE` in
  `src/bank6/DB_SCOPE.SYI` calls it for a scope.
- `NEXT` with a negative n gives Number out of range, and with no n an error. `NEXT 0` is still no record.
- 13 bytes of ROM less. Free: bank 6 132, bank 7 5521, bank 8 6. No asm.
- `SCOPE` in `HELPXBASE.HLP` has it, and `docs/REFERENCE.md` is made anew.
- The build: 5.57 s, outer 5.75 s, with XBASE compiled.
- Tests in x16emu: `DBSCOPE`, `DBLOCATE`, `DBCHANGE`, `DBREPLACE`, `DBTOTAL`, `DBIXDOT` and `DBDOT` pass, 0.9 to 1.5 s. A scratch
  test of the new forms, deleted after, gives the expected lines.

On 2027-01-02, `GO n`, `GOTO n` and `SKIP n` in XBASE take a number expression, on the branch `xbase`. It is built, tested and committed:

- `SKIP N`, `GO RECNO() + N` and `SKIP -N` work. n is rounded down. Text after the number is a syntax error.
- `WHOLE_REST` in `src/bank6/XBASE.SYB` reads n without its sign, and `BACKWARD` is 1 for a negative one. 65536 or more gives
  Number out of range. `GO` alone gives Syntax error.
- 256 bytes of ROM. Free: bank 6 157, bank 7 51, bank 8 5438. No asm.
- `HELPXBASE.HLP` has `LOOP`, the new `EXIT`, `GO` and `SKIP`. `docs/REFERENCE.md` is made anew from it.
- The build: 5.57 s, outer 5.73 s, with XBASE compiled.
- Tests in x16emu: `DBDOT`, `DBFILT`, `DBFUNC`, `DBIXDOT`, `DBDO` and `DBMOD` pass, 1.0 to 1.7 s. `DBMOD.OUT` has `LOOP` in the topic list
  now. A scratch test of the new forms, deleted after, gives the expected lines.

On 2027-01-02, XBASE has `LOOP`, and `EXIT` leaves a loop, on the branch `xbase`. It is built, tested and committed:

- `LOOP` goes back to the `DO WHILE` of the innermost loop running in the file, as `ENDDO` does. Without one it does nothing.
- `EXIT` in a loop goes on after its `ENDDO`. At the prompt, and in a file or a `PROC` with no loop of its own, it is still `QUIT`.
- `POP_LOOP`, `SKIP_LOOP`, `DO_EXIT` and `DO_QUIT` in `src/bank6/DB_DO.SYI` have it. Tab completes `LOOP`. No asm.
- **Trap.** `LOOP` is a command word now, so `LOOP = 1` no longer stores a variable. `STORE 1 TO LOOP` does.
- 21 bytes of ROM. Free: bank 6 59, bank 7 456, bank 8 5387. The ROM and `card/sys/xbase/XBASE.STR` go together.
- The build: 7.84 s, outer 8.03 s, with XBASE compiled.
- Tests in x16emu: `DBDO` passes, 1.6 s. A scratch test, deleted after, gives the expected lines: `LOOP` and `EXIT` in nested loops,
  20 loops left by `EXIT`, a loop in a `PROC`, a file with loops called from a loop, and `EXIT` at the prompt and in a `PROC` with no loop.
  The other XBASE tests were not run.
- `docs/DB.PLAN.md`, `docs/GUIDE.md` and F26 of `docs/TODO.md` do not have it yet.

On 2027-01-02, Alt-X in XT runs `.SCOM` and `.CMD` files as well as `.COM`. It is built and committed:

- `RUN_PROGRAM_KEY` in `src/utils/xt/XTRUN.SYI` has it. A `.CMD` file runs as `C:\sys\ROMSHELL.COM -C RUN "NAME.CMD" parameters`, from its
  folder. **Trap.** The shell gives a syntax error for a line that starts with a quote, so a quoted name needs `RUN`.
- `XT.HLP` and the comment in `XT.SYB` name the three. `XT.COM` is 242 bytes longer. No asm and no ROM change.
- The build: 4.98 s, outer 5.18 s, with XT compiled.

On 2027-01-02, Tab on the first word of the prompt gives runnable files first. The user tested it. It is committed:

- The order is the built-in statements, the `.SCOM`, `.COM` and `.CMD` files of the directory, its other files and directories, then the
  programs on `PATH$`. It holds for a word with a directory part and for an empty line too. Later words are as before.
- `RUN_RANK`, `TAKE_FILES`, `FIND_MATCH` and `COMPLETE_WORD` in `src/bas/CMDSHELL.SYI` have it. No asm.
- 19 bytes of bank 3, 5 bytes free, and 105 of bank 4, 13703 free. 2 bytes of the shell's RAM.
- The build: 4.37 s, outer 4.54 s, with the shell compiled.
- "Tab completion" in `docs/PLAN.md` and the Tab text in `src/dos/HELP.HLP` have the old order.

On 2027-01-02, CABLE, a game like Net and Pipes in DOSBASIC, is made. It is committed:

- `card/games/cable` has the game, and `card/source/basic` the source `CABLE.bas` and 3 PNG files. `docs/GAMES.md` tells how they are
  made. GAMEKIT has its title, scores, options and about text. No asm and no ROM change, so no build.
- The left button or Space turns a piece to the right, the right button or Enter to the left. The options are Network size, Spare turns and
  Sound.
- From `LOAD` to the first text 2.6 s, then 1.8 s. A new network takes 1.0, 1.9 or 3.8 s by size. A turn takes 2 frames on average, and one
  that darkens 33 pieces 18. The light goes 4 pieces in 3 frames.
- Seen in x16emu: 437 turns on the 3 sizes, each board, its light and its count of PCs checked by a script, and the turns given for 9
  networks. A copy playing itself to game over, and one to a score in GAMEKIT. The mouse code with positions from a script. With key messages
  to the window: the title, the options, turns both ways, Esc, and the shell.
- Not seen: the mouse by hand, the sound by ear, a network solved by a person, so whether the spare turns are too many or too few, real
  hardware.

On 2027-01-02, DEFRAG, a game like SameGame in DOSBASIC, is made. It is committed:

- `card/games/defrag` has the game, and `card/source/basic` the source `DEFRAG.bas` and 3 PNG files. `docs/GAMES.md` tells how they are
  made. GAMEKIT has its title, scores, options and about text. No asm and no ROM change, so no build.
- The left button or Space takes a group, the right button or Enter shows it in white with its points. The options are Disk size, Colors
  and Sound.
- `tools/png2bmx.py` has `--tiles`: the tiles, the colors and a map, for a layer of tiles. Its other two ways give the same files as before.
- From `LOAD` to the first text 1.9 s, then 0.4 s. A move takes 7 frames on average, and one of 19 blocks 25.
- Seen in x16emu: 122 random moves on the 3 sizes with 3, 4 and 5 colors, each board, score and end of a disk checked by a script. A copy
  playing itself to the score in GAMEKIT. Game over and a new game without GAMEKIT. The mouse code with positions from a script. With key
  messages to the window: the title, the options, the about text, show, take, Esc, and the shell with its letters and colors.
- Not seen: the mouse by hand, the sound by ear, an empty disk, real hardware.

On 2027-01-01, `docs/MDVIEW.PLAN.md` is the plan of MDVIEW, a viewer for Markdown files. It is committed. Nothing is
built. The user chose colors only, a program that `VIEW` starts, and tables, links, contents and pictures in the first version.
Still open: which `.MD` files go on the card. Step 1 waits for the user's "go".

On 2027-01-01, `card/games/GAMEKIT-README.TXT` tells what GAMEKIT is and how a game uses it. It is committed. Its examples in BASIC and
in SysBAS ran in x16emu. No build.

On 2027-01-01, BAD SECTOR, a game like Minesweeper in DOSBASIC, is made. It is committed:

- `card/games/badsector` has the game, and `card/source/basic` the source `BADSECTOR.bas` and 3 PNG files. `docs/GAMES.md` tells how they
  are made. GAMEKIT has its title, scores, options and about text. No asm and no ROM change, so no build.
- The left button or Space reads a sector, the right button or Enter marks it. A number with all its marks reads the rest around it. The
  first sector read and the 8 around it are good.
- A bad sector costs a head. A saved disk leads to one with more bad sectors, at most 22%. The options are Disk size, Bad sectors, Heads
  and Sound.
- `tools/png2bmx.py` has `--raw`: no header, the pixels and then the colors, for `VLOAD`.
- From `LOAD` to the first text 3.8 s, then 1.0 s. 71 sectors are read in 1.0 s, a large disk is made in 1.6 s.
- Seen in x16emu: the numbers of 4 large disks checked by a script, a copy playing itself through 3 disks to the end of the game, reading
  around a number with right and wrong marks, 14 disks in a row, 1 head, the new score in GAMEKIT. With key messages to the window: the
  title, the options, the about text, play, marks, Esc, and the shell with its letters and colors.
- Not seen: the mouse by hand, the sound by ear, real hardware.

On 2027-01-01, RATRACE has its own rule, the levers and the doors, and its own 8 mazes. It is committed:

- Each maze has a red and a yellow lever, and each lever has 2 doors of its color, one open and one shut. The rat pulls a lever when it runs
  over it, and the two doors change places. No key and no points. Cats pull no levers.
- A shut door stops the rat and the cats. A ball of yarn rolls under it, so it gets to the basket however the levers stand. A cat that is in a
  door when it shuts walks out.
- The levers stay as they are when the rat loses a life. A new maze sets them back.
- In the source a door in a hall is a gate, since `DOOR` is the door of the basket. `PULL_LEVER` changes the gates, and `MAKE_LEVERS` has the
  pictures and the colors, 192 to 223 of the palette. The comment of `MAKE_MAZE` has the letters and the checklist for a maze.
- A script made the mazes and checked each with the 4 ways the levers can stand: all cells in reach, no dead ends, the yarn gets home.
- The about text has a part on the levers.
- Seen in x16emu, copies steering themselves with the cats on and no lives lost: all 8 mazes cleared, no cat through a shut door, none
  turned back in a dead end, yarn under a shut door, peak 24%, 0 missed. Both levers of each maze pulled. The game itself for 16 s: peak 16%,
  0 missed. Not seen: the keys by hand, the sound of the lever by ear, the about text, real hardware.
- The build: 1.55 s, outer 1.72 s. No asm and no ROM change.

On 2027-01-01, RATRACE, the second maze game in SysBAS, has its theme. It is committed:

- `C:\games\ratrace\RATRACE.COM`, source `src/utils/ratrace/RATRACE.SYB`, made from the source of MOONBASE. The player is a lab rat, and
  4 cats hunt it. It has its own tiles, sprites, colors, tunes and sounds, the title and score pictures, the options and the about text. No asm.
- The mines and the laser of MOONBASE are not in it. Catnip makes the cats dozy, and a dozy cat that the rat touches goes back to the
  basket as a ball of yarn.
- The rat has 2 shapes in place of 8. `SHOW_PLAYER` turns a shape over for each step.
- `GAME_PROGRAMS` in `tools/build.py` has the name. `tools/png2bmx.py` makes the two pictures from the PNG files beside the source. Run it by
  hand when a PNG changes.
- Seen in x16emu, a scratch copy steering itself: dozy and blinking cats, a tag, the yarn, the cheese, a catch, maze 2, GAME OVER to the high
  scores. The title and the scores over their pictures. The game itself for 4 s: peak 16%, 0 missed. Not seen: the about text, the options,
  the keys by hand, the sound by ear, real hardware.
- The build: 2.57 s, outer 2.71 s.

On 2027-01-01, the BASIC interpreter is named DOSBASIC. It is built and committed:

- `C:\sys\DOSBASIC.COM` starts it, in place of `BASIC.COM`. Its banner is `DOSBASIC V0.1 -`, in place of `UX6502BASIC V0.1 -`.
- The help topic is `HELP DOSBASIC`. `HELPBAS`, `C:\sys\basic` and the folder `MSBASIC` keep their names.
- A script with `BASIC NAME.BAS` must be changed to `DOSBASIC NAME.BAS`. `CHOMPJR.CMD` is.
- The older entries of this file, of `MSBASIC/docs/changes.md` and of the README's release notes have the old names.
- 3 bytes of bank 2 less, 1727 bytes free.
- Seen in x16emu: the start by its name, `HELP` in it and in the shell, and CHOMPJR with GAMEKIT, with Esc and with two games. The tests
  `arith` on the ROM and `HELPSW2` pass. Not run: the tests of `sim`, since `sim65` is not on this PC.
- The build: 2.25 s, outer 2.41 s, with GAMEKIT compiled.

On 2027-01-01, CHOMPJR has a title picture, options and an about text. It is committed:

- `CHOMPJR-TITLE.BMX`, `CHOMPJR-OPT.DEF` and `CHOMPJR-ABOUT.TXT` are in `card/games/chompjr`. `tools/png2bmx.py` makes the picture from
  `card/source/basic/CHOMPJR-TITLE.PNG`. Run it by hand when the PNG changes.
- `CHOMPJR-HS.BMX`, from `card/source/basic/CHOMPJR-HS.PNG`, is the picture behind the scores and the options. Both screens are seen in
  x16emu.
- The options are Lives, Scared time and Sound. `OPTIONS` in `card/source/basic/CHOMPJR.bas` reads the choices. There is none for the speed of
  the ghosts: the main loop has 10 fixed frames for each of their cells.
- Trap: `OPEN` of a missing file ends the program. `OPTIONS` opens `CHOMPJR-OPT.DAT` with mode 2 first, which makes an empty one.
- The new code is behind the main loop, and the loop is at the same place modulo 64. The game misses as many frames as before.
- `README.md` names CHOMPJR as the demo of how a BASIC program calls GAMEKIT.
- Seen in x16emu: the title, the options with the choices of a file, the about text, the values read from 3 files and with no file, two
  games with scores, Esc, and the game on its own. Not seen: the keys by hand, the sound by ear, real hardware.
- No ROM change, so no build.

On 2027-01-01, MSBASIC finds keywords faster, and `LOAD` takes half the time. It is built and committed:

- 31 bytes of bank 2, 1724 bytes free, no RAM. `MSBASIC/docs/changes.md` has it, under "Quick keyword search".
- `CHOMPJR-GAME.BAS` loads in 3.8 s in place of 7.7 s at 8 MHz, and its source with comments in 4.2 s in place of 8.3 s.
- Trap: no keyword may begin with a character from `!` to `)`, or with a comma.
- Seen in x16emu, the old ROM beside the new: 35 programs, with each keyword and 400 lines of random text, have the same size in memory
  and the same text after `SAVE`. So has CHOMPJR after 15 edits. Then `COMMAND$`, `HELP`, and the rounds of CHOMPJR. Not seen: real
  hardware.
- The build: 1.52 s, outer 1.67 s.

On 2027-01-01, CHOMPJR's game file has no comments. It is committed:

- `card/source/basic/CHOMPJR.bas` is the source, with comments. `tools/bascut.py` makes `CHOMPJR-GAME.BAS` from it. `docs/GAMES.md` has
  the command.
- It loads in 7.9 s in place of 8.4 s at 8 MHz, and leaves 5 KB more free.
- Trap: comments taken out move the jumps in BASIC's cache of jumps, and the game then misses 76 frames in place of 63. `bascut.py`
  leaves a REM of dashes, which keeps each place the same modulo 64. The game then misses 58.
- Seen in x16emu: the same picture, shapes and ways as the source, the tunnel, the maze filled again, Esc, and the rounds with GAMEKIT.
  Not seen: real hardware.

On 2027-01-01, CHOMPJR sets up in half the time. It is committed:

- From the first line to the first frame: 4.0 s in place of 7.6 s at 8 MHz. 0.7 s of it is the pause before the ghosts start.
- `CHOMPJR-GAME.BAS` reads the map once, and finds the ways, the walls and the dots in that one pass. The dots are in a list, which also
  fills the maze again. The player is drawn with boxes in place of `SQR` and `LINE`.
- Seen in x16emu, the old file beside the new: the same picture to the pixel, the same shapes, the same ways, and as many frames missed.
  Then the ways of the ghosts, the tunnel, the maze filled again, Esc, 3 lives, a new game, and the rounds with GAMEKIT. Not seen: real
  hardware.
- No ROM change, so no build.

On 2027-01-01, MSBASIC has `COMMAND$`, the command line past the name of the program file. It is built and committed:

- 51 bytes of bank 2, 1755 bytes free, and 1 byte of `IORAM`. `MSBASIC/docs/changes.md` has it.
- `CHOMPJR.BAS` and `CHOMPJR-GAME.BAS` use it in place of a loop of `PEEK`. They need this ROM.
- Seen in x16emu: no name, no parameters, several words, 70 characters, strings made from it, `LIST`, `SAVE`, `HELP`, after `LOAD` and after
  a `CHAIN` that fails; then the rounds of CHOMPJR with GAMEKIT, with Esc, and on its own. Not seen: real hardware.
- The build: 1.59 s, outer 1.80 s.

On 2027-01-01, CHOMPJR uses GAMEKIT. It is built and committed:

- It has its own folder, `card/games/chompjr`: `CHOMPJR.CMD`, the short starter `CHOMPJR.BAS`, and the game, `CHOMPJR-GAME.BAS`, which was
  `card/source/basic/CHOMPJR.bas`. `docs/GAMES.md` tells why there is a starter.
- After GAME OVER it shows GAMEKIT's scores, and after Esc the title. `BASIC C:\games\chompjr\CHOMPJR-GAME.BAS` plays it without GAMEKIT,
  with its own new game on Space.
- Seen in x16emu, with the copy of GAMEKIT that does not drop the keys typed ahead: 2 games to their end with a name for each score, then
  the title and the end; Esc in 2 games; and the game on its own. Not seen: the keys by hand, the sound by ear, real hardware.

On 2027-01-01, MSBASIC loads a program in half the time. It is built and committed:

- `LE33D` in `MSBASIC/src/program.s` makes the links again from the line entered, not from the start of the program, 0 bytes.
  `MSBASIC/docs/changes.md` has it.
- Seen in x16emu, the old ROM beside the new: `CHOMPJR.bas` loads in 8.1 s in place of 16.2 s at 8 MHz. After the same 15 edits of it, `SAVE`
  writes the same file. A line that does not fit in memory gives ?OUT OF MEMORY, and `LIST` shows the others.
- The build: 1.71 s, outer 1.88 s.

On 2027-01-01, MSBASIC has `CHAIN`, GAMEKIT starts a game with a `.CMD`, and CHOMPJR has lives. It is built and committed:

- `CHAIN "name.COM"[,tail$]` runs a program in place of BASIC, 47 bytes of bank 2, 1806 bytes free. `MSBASIC/docs/changes.md` has it.
- GAMEKIT starts `GAME.COM`, and without one the program of the first line of `GAME.CMD`. It does not run the script. `docs/GAMES.md` has it.
- `card/source/basic/CHOMPJR.bas` has 3 lives, GAME OVER, and a new game with Space. It did not use GAMEKIT then.
- Seen in x16emu: `CHAIN` with and without a tail and with a missing file, `NAME`, and 7 games in a row from a small BASIC game through
  `.CMD`, with a copy of GAMEKIT that does not drop the keys typed ahead. In CHOMPJR: 2 games to their end, Esc, the tunnel, the maze filled
  again, and 603 cells of the ghosts without a fault. Not seen: the arrow keys by hand, the sound by ear, real hardware.
- CHOMPJR misses about 5 percent of the frames. Trap: a change before its main loop moves the jumps in BASIC's cache of jumps, and can make
  it slower. New code goes behind the main loop.
- CHOMPJR takes 4 s to load at 8 MHz and 4 s to set up.
- The build: 2.43 s, outer 2.60 s, with GAMEKIT compiled.

On 2027-01-01, MSBASIC has the words that a game needs. They are built and committed: `PRINT#` with its `#` apart, the second keyword
list behind `$FF`, `SOUND` for effects and for a tune, and `PALETTE`. `MSBASIC/docs/changes.md` has each of them. `CHOMPJR.bas` is the
maze game made with them.

On 2027-01-01, MOONBASE has its own folder, `C:\games\moonbase`. It is built and committed:

- `GAMEKIT.COM` stays in `C:\games`. `targets()` in `tools/build.py` puts each other one of `GAME_PROGRAMS` in `card/games/NAME`, in
  lower case. The pictures, the texts and the saved options are in the new folder too.
- No code of the two programs is changed, only the paths in their comments and in `docs/GAMES.md`.
- Seen in x16emu from the new folder: the title, the options saved, a game to its end, a high score saved, and the about text.
- The build with `--card`: 4.00 s, outer 4.18 s. `MOONBASE.COM` stays at 24.0 KB.

On 2027-01-01, MOONBASE tells about its boss keys, and a game with one has no end. It is built and committed:

- After a boss key `GO_ON` takes no life, so there is no GAME OVER, and Esc goes to the title. `SHOW_SCORES` has no case for it.
- A boss key shows "No high score" on row 1, columns 16 to 28, until the next game. `MOONBASE-ABOUT.TXT` has a part BOSS MODE.
- Seen in x16emu: the text in play, gone in the next game with and without GAMEKIT, and the new part of the about text. A boss
  game of 60 s with the rover left alone keeps its 3 lives, and a game without a boss key ends with the high scores.
- The builds with `--card`: 3.60 s, outer 3.75 s, then 3.36 s, outer 3.52 s. `MOONBASE.COM` stays at 24.0 KB.

On 2027-01-01, MOONBASE has 8 mazes, its aliens get faster, and it has boss keys. It is built and committed:

- The boss keys are 1 to 8: in play, that maze starts at once, with the score and the lives as they are. `BOSS_USED` is then 1 until the
  next game.
- Seen in x16emu: keys 5, 7 and 8, the high scores after a game without a boss key, and Esc and Ctrl+C after a
  boss key.
- Mazes 5 to 8 are new, in `MAKE_MAZE` of `src/utils/moonbase/MOONBASE.SYB`. Maze 9 is maze 1 again.
- Each time the 8 mazes start again the aliens are faster by 2 sixteenths of a pixel a frame, `REPEAT_SPEED`. `START_MAZE` puts the speed
  in `ROAM_SPEED`. A scared alien and the pod stay as they are. There is no highest speed.
- `PLAYER_SPEED` is 22, 21 before.
- Checked by a script for all 8 mazes: no dead ends, every cell can be reached, and a shot alien is home from every cell and every way in at
  most 46 cells, in maze 6.
- Seen in x16emu, 25 s of random play in each of mazes 5 to 9 and 17: no alien or rover in a wall, the longest frame 43 percent, none
  missed. With the option at Normal the speed is 19, 21 and 23 in mazes 5, 9 and 17.
- The builds with `--card`: 3.36 s, outer 3.54 s, then 3.30 s, outer 3.49 s. `MOONBASE.COM` is 24.0 KB, 22.6 KB before.

On 2027-01-01, MOONBASE has new speeds. It is built and committed:

- In sixteenths of a pixel a frame: the rover 21 (24 before), the aliens 14, 19 and 23 for Slow, Normal and Fast (18, 22 and 25 before),
  and a scared alien 10 (12 before). The escape pod stays at 48. They are constants in `src/utils/moonbase/MOONBASE.SYB`.
- Measured in x16emu over 600 frames: the rover 787 pixels, an alien 525, 712 and 862, and a scared one 375. No frame was missed.
- The build with `--card`: 3.23 s, outer 3.40 s. `MOONBASE.COM` stays at 22.6 KB.

On 2027-01-01, the rover of MOONBASE has a laser. It is built and committed:

- Space fires it while the aliens are scared, and lays a mine at other times. The beam goes to the next wall and hits the first scared
  alien. To touch a scared alien does nothing now; it shot the alien before. `FIRE_LASER` in `src/utils/moonbase/MOONBASE.SYB`. No asm.
- The beam is sprites 6 to 24, one a cell, for 6 frames. Its shapes are at VRAM $0A700, and its edge is color 9 of the rover's paint.
- `card/games/MOONBASE-ABOUT.TXT` tells about it.
- Seen in x16emu: beams each way, a hit, a real charge, a mine after it. The longest frame is 41 percent, 20 before, and none was missed.
- The builds with `--card`: 3.43 s, outer 3.59 s, then 3.32 s, outer 3.47 s. `MOONBASE.COM` is 22.6 KB, 21.4 KB before.

On 2027-01-01, GAMEKIT has an about text. It is built and committed:

- The title's menu has About when `NAME-ABOUT.TXT` is beside the game. `ABOUT_SCREEN` in `src/utils/gamekit/GAMEKIT.SYB` scrolls it. The
  format is in `docs/GAMES.md`. The text of MOONBASE is `card/games/MOONBASE-ABOUT.TXT`, with no name in the credits. No asm.
- Layer 1 has the text and layer 0 the headings, each on a map of 2048 pixels in VRAM $00000 to $0AFFF, over the picture.
- The menu starts at row 9, 10 before, and its message is on row 19, 18 before.
- Seen in x16emu: the whole scroll, Space, Up, Down, a held Esc, the text twice, the options and the game after it, no about file.
  Not seen: Ctrl+C in the text.
- A blank row is between the lines since then, built and committed. The text of MOONBASE has 75 rows and takes 70 s. Seen in x16emu.
- The builds with `--card`: 2.95 s, outer 3.11 s, then 2.91 s, outer 3.06 s, then 2.99 s, outer 3.17 s. `GAMEKIT.COM` is 11.9 KB, 10.4 KB before.

On 2027-01-01, `BMXVIEW.COM` shows BMX pictures, and XT runs it. It is built and committed, and the user saw it work:

- The source is `src/utils/bmxview/BMXVIEW.SYB`, the program `C:\sys\BMXVIEW.COM`, 4189 bytes. No asm.
- `BMXVIEW FILE` takes a picture, or a text file with the name of a picture a line. Left and Right go through the names, Esc ends.
- A picture is 320 or 640 wide, at most 480 high, not compressed, at most 76,800 bytes of pixels. The loader is `SHOW_PICTURE` of GAMEKIT
  with more sizes and 256 colors.
- V and Ctrl-V in XT run it in place of VIEW on a `.BMX` file: `RUN_ON_NAME` in `XTRUN.SYI`.
- The build with `--card`: 5.90 s, outer 6.11 s.
- `RUN_CHILD` in `XTRUN.SYI` has `CURSOR ON` before the `EXEC`, since a child starts with the cursor of its parent: TED from XT
  had none. Seen by the user, and committed. The build with `--card`: 4.76 s, outer 4.94 s.
- `-T N` ends BMXVIEW after N seconds, and `-K` at any key, for other programs to run it. Seen by the user, and committed: 4970 bytes.
  The build with `--card`: 2.64 s, outer 2.82 s.
- `HELP BMXVIEW` is a topic of `HELP.HLP`, and the XT topic, `XT.HLP`, `GUIDE.md` and `REFERENCE.md` name it. Committed.
- `BMXVIEW -?` and `-H` run that topic: `ARGS.HELP_SWITCH`. 5254 bytes. Both seen in x16emu, and committed.
- The examples in `HELP.HLP`, `REFERENCE.md` and `BMXVIEW.SYB` name the picture in `C:\games\moonbase`. Seen in x16emu, and committed.
  The build with `--card`: 2.96 s, outer 3.19 s.

On 2027-01-01, the maze of MOONBASE looks like the inside of a base. It is built and committed:

- The user picked this look from 2 mock-ups. The floor is steel plates in 2 tones, the walls are bulkheads with blue lamps, and the nest has
  yellow and black stripes. All is in `src/utils/moonbase/MOONBASE.SYB`. No asm, no new file.
- The light comes from the top left, so a corner is no longer one picture turned over. `WRITE_CORNERS` writes the 4 corners of each
  picture from `FIGURE`, its top left corner. There are 100 pictures of 32 bytes, in VRAM from $00100.
- A maze must have no wall but the nest's in columns 7 to 14 of rows 5 to 7. The checklist above `MAKE_MAZE` has it.
- Seen in x16emu: the 4 mazes, mines, scared aliens, the longest frame at 16 to 18 percent, 16 before. The start takes 7 frames more.
- The lamps are dimmer since then, built and committed: they have the blue of the edge of a laser charge, color 14, which is $018B now.
- The builds with `--card`: 3.27 s, outer 3.44 s, then 3.36 s, outer 3.52 s. `MOONBASE.COM` is 21.4 KB.

On 2027-01-01, one `AS` in a DIM or VAR types the names before it that have none. It is built and committed:

- `DIM NOW, LINES, LATE AS UWORD` makes three UWORDs. `DIM A, B AS UBYTE, C AS UWORD` makes two UBYTEs and a UWORD. A `$` name between them
  stays a string. The code is `sm_dim_shared_type` in `SYSBAS/pysyb/syb_stmt.py`.
- `MISSING AS: name` still stops a name with no `AS` after it, a name whose next `AS` has an `AT`, and a parameter of a SUB or FUNCTION with
  no `AS` of its own. `DIM A, B AS STRING * 20` stops with `NO SIZE FOR A`.
- Ten short forms, compiled beside their long forms, give the same program byte for byte. No test of the suite was run, and no new test covers
  the short form.
- 32 DIM lines of `CHOMP.SYB` have the short form, and `CHOMP.COM` is the same byte for byte as with the long form. `CHOMP.SYB` does not
  compile without this change of `syb_stmt.py`, so this is committed before step 4 of CHOMP.
- The rules are in the help, "Declarations" and "Types", and in "Declarations" of `SYSBAS/docs/SYSBAS.PLAN.md`. `--only HELPSYSBAS`: 0.10 s,
  outer 0.30 s.
- The build with `--card`, every program compiled: 30.79 s, outer 30.96 s. No program on the card changed but `CHOMP.COM`, whose source
  changed too.

On 2027-01-01, GAMEKIT has the high scores of the games. It is built and committed:

- The user asked for one program in place of `HISCORE.COM`, `GAMEOPT.COM` and `GAMETITLE.COM`, and not in `C:\sys`. It is
  `C:\games\GAMEKIT.COM`, source `src/utils/gamekit/GAMEKIT.SYB`, 7138 bytes. The design is in `docs/GAMES.md`. No asm.
- MOONBASE chains to it 2 s after GAME OVER with the score. It shows the 10 best over `MOONBASE-HS.BMX`, asks a name for a new one,
  and saves `MOONBASE-HS.DAT`. Space chains back to the game, Esc ends. Without GAMEKIT, MOONBASE starts a new game with Space as before.
- `tools/png2bmx.py` makes the picture from `src/utils/moonbase/MOONBASE-HS.PNG`. Run it by hand when the PNG changes.
- Seen in x16emu on the host folder: a game to its end, a name typed, a score in the middle of a full table, one too low, no `.DAT`, no
  picture, no GAMEKIT, the game in another folder than GAMEKIT, and the way back to the game. Not seen: a card that cannot be written.
- The build with `--card`: 3.68 s, then 3.15 s.
- The options are committed. `MOONBASE-OPT.DEF` names them: the lives, the speed of the aliens and the sound. O on the scores
  or the word `OPTIONS` in the tail shows them, and leaving them saves `MOONBASE-OPT.DAT`, which MOONBASE reads at its start.
  `GAMEKIT.COM` is 9.6 KB. Seen in x16emu: each key, the file written and read again, a file with unknown lines, a game without options,
  4 lives in the game, and no sound at all in a recording with `SOUND=Off`. Not seen: how the slow and fast aliens play.
- The builds with `--card`: 2.8 to 3.8 s.
- The title screen is committed. MOONBASE chains to GAMEKIT at its start, which shows `MOONBASE-TITLE.BMX` and the menu Play,
  Options, High scores, Quit. Play chains back with the tail `PLAY`. Esc on the scores and the options goes to the title, and so
  does Esc in the game, which is committed. Ctrl+C in the game ends at the prompt. `tools/png2bmx.py` makes the picture from `src/utils/moonbase/MOONBASE-TITLE.PNG`.
  Seen in x16emu: each line of the menu, both ways around it, a score and back to the title, the game from it, no GAMEKIT, no title
  picture, no options file, and a game that is not there. Not seen: a card that cannot be written, real hardware.
- The build with `--card` with the title: 3.74 s, outer 3.91 s, then 2.84 s, outer 3.01 s, then 3.26 s, outer 3.43 s.

On 2027-01-01, a program can chain: end, and run another in its place. It is built and committed:

- `DOS.CHAIN(PATH, TAIL)` in `lib/DOS.SYI` sets `PSP_CHAIN`, $020A, and calls `exec`. `exec` clears the byte, opens the file, ends the caller
  (`chain_close` in `src/asm/exec.s`), and runs the new program as a child of the caller's parent. It takes no level and no save. `exec` is
  used since all 64 call numbers are taken. Bank 0 has 4667 bytes free, 80 fewer than before.
- It returns to the caller only when the file does not open, or is under 3 bytes. A bad file past that gives the parent `exec`'s error 11.
- The new program gets the handles of the caller's parent, so a `>` of the shell still holds. Variables do not carry over.
- **Trap.** `lib_open` with carry set empties the file. `api_exec` clears carry before it.
- Seen in x16emu, on the host folder and, but for the last 2, on a card image: 200 chains in a row lose no bank and no heap, a file left open is closed,
  a chain at the 4th level works, a program of 57862 bytes with 3 regions chains to itself, and a chain out of MOONBASE gives a clean screen.
  No test of the suite was run, and none covers the chain. PLAN section 7 does not have it yet; `docs/API.md` has it at `exec`.
- The build with `--card`, every program compiled: 30.49 s, outer 30.65 s. The ROM alone: 2.03 s.

On 2027-01-01, CHOMP is MOONBASE, with a theme of its own. The theme is built and committed:

- The source is `src/utils/moonbase/MOONBASE.SYB`, and the program is `C:\games\MOONBASE.COM`, 17861 bytes, 16102 as CHOMP. `CHOMP.COM` and
  `C:\source\sysbas\CHOMP` are gone from the card. The entries below have the old name and the old names in the source: a ghost is an
  alien, a dot is ore, a pellet is a laser charge, a fruit is a crystal, and the pen is the nest.
- The player is a rover, 8 shapes at VRAM $0A000. The 4 aliens have a shape each at $0A400, and the program turns it over for the next step
  of the legs. A shot alien goes back to the nest as an escape pod, $0A600. The crystal is at $0A680. The rover has paint 11.
- New tiles, colors, tunes and sounds. The rules, the speeds and the 4 mazes are as before. No asm.
- Seen in x16emu, 4 games of 42 s with random keys: the rover, the aliens, the scared aliens, the pod and the crystal. The peak of the
  meter is 21% in the pictures looked at, with 0 missed. Nobody has listened to the sounds. Only maze 1 was reached.
- The build with `--card`: 3.15 s.
- The mines are built and committed. Space lays one in the cell that the rover leaves, 3 in each maze, and `Mines` on row 1 shows how many
  are left. An alien that comes to a mine scores 200 and goes back to the nest as an escape pod. A mine does nothing to the rover or to a
  pod, and stays when the rover is caught. It is the cell kind `MINE` in `CELLS`, and `LAY_MINE` and `BLOW_MINE` are its code. No asm.
  `MOONBASE.COM` is 18671 bytes. The build with `--card`: 3.04 s.
- Seen in x16emu, 4 games of 42 s with random keys and Space: never more than 3 mines, an alien on a mine leaves as a pod, and the score
  goes up by 200 each. The peak of the meter is 21% in the pictures looked at, with 0 missed.
- The ideas for more games are in `docs/GAMES.md`.

On 2027-01-01, CHOMP is begun, a maze game in SysBAS. Steps 1 to 5 are committed.
CHOMP is a working name:

- The source is `src/utils/chomp/CHOMP.SYB`, and the program is `C:\games\CHOMP.COM`, 16102 bytes. `GAME_PROGRAMS` in `tools/build.py` names
  the programs that go to `card/games`.
- Step 1, done: the maze of 20 by 13 cells, its 120 dots and pellets, the frame meter, and Esc. It has no asm of its own, and the kernel is as
  before. `TILES` and `PUT_TILE` are in the program. They go to `lib/VERA.SYI` once they have proved good.
- Step 1 is right by the user's report.
- Step 2, done: the player, sprite 0, with its 6 shapes at VRAM $0A000. An arrow key gives the way, and the player takes it at the next cell
  that is open that way. It turns back anywhere, goes through the tunnel, and eats dots and pellets. No asm. `STEP_PLAYER` moves it one
  pixel, and `PLAYER_SPEED` is 1.5 pixels a frame.
- **Trap.** The cells past the two ends of the tunnel, columns 0 and 21, are EMPTY all around. `CAN_TURN` keeps the player and the ghosts
  from a turn there.
- Step 3, done: four ghosts, sprites 1 to 4, with 6 shapes at VRAM $0A300. No asm. `AIM` gives each its target: the
  player, 4 cells ahead of the player, the far side of the player from the first ghost, and the player from afar only. They go to their
  corners for 5 s, then hunt for 20 s. They leave the pen 3 s apart. `GHOST_SPEED` is 1.375 pixels a frame.
- A ghost that catches the player stops all for 1 s, and then all start again. The dots eaten stay eaten.
- Step 4, done: power pellets, a fruit, 3 lives, 4 mazes and a score. No asm.
  - A pellet scares the ghosts for 6 s in maze 1, 1 s less in each maze after it, and 2 s from maze 5 on. They turn back, go slowly to random
    cells, and blink for the last 1.5 s. `ERRAND` is what a ghost does: an eaten one goes to the cell above the door and into the pen, and
    comes out as a new ghost.
  - The fruit, sprite 5 with its shape at VRAM $0A600, shows for 10 s below the pen with 80 and with 40 dots left.
  - Points: a dot 10, a pellet 50, the ghosts of one pellet 200 to 1600, a fruit 100 times the number of the maze. `SCORE` counts in tens.
  - With no life left, GAME OVER shows, and Space starts a new game. Maze 5 is maze 1 again. The ghosts do not get faster.
  - Ghosts, scared ghosts, eaten ghosts and the fruit have the paints 3 to 10 of the palette, colors 48 to 175.
- Step 5, done: sound on VERA's voices 0 to 3. No asm. The BEL of the DOS keeps voice 15.
  - `NOTE(voice, tone, volume, wave)` plays until `QUIET(voice)`. A tone counts in steps of 0.3725 Hz. They are in the program, and go to
    `lib/VERA.SYI` with `TILES` once they have proved good.
  - `ENUM SOUND_VOICE` gives each kind of sound its voice: DOTS, EVENTS for a ghost or a fruit eaten and a catch, TUNE, and HUM for the
    ghosts. `SWEEP` starts a tone that changes in each frame, `PLAY_TUNE` a tune from a string of letters, and `PLAY_SOUNDS` plays one frame.
  - The 3 tunes are at the start of a game, at the end of a maze and at GAME OVER. The game does not wait for them.
  - The hum is slow up and down, low and fast while the ghosts are scared, and high and fast while one is eaten. `HUM_VOLUME` is 50 of 63.
  - Ctrl+C ends the game as Esc does, by `DOS.STOP_KEY(CATCH)`. In the mode ENDS it would end the program with its voices on.
- **Trap.** `TURN_GHOST` can send an eaten ghost round in a ring for ever in a maze of another form. The checklist is at `MAKE_MAZE`. The 4
  mazes have been checked from every cell and every way: an eaten ghost is home in at most 31 cells.
- Step 6, the comparison with Chase Vault, is done on the PC. In x16emu R49 at its normal speed, Chase Vault ran on the stock ROM and then
  CHOMP on `build/6502DOS.ROM`, 3 games of 45 s each, with random arrow keys sent to the window. Each picture was recorded and compared
  with the one before it:

  | | CHOMP | Chase Vault |
  |---|---|---|
  | Pictures in play | 6,229 | 5,199 |
  | Pictures in play where nothing moved | 0 | 0 |
  | CHOMP's own meter: peak, missed | 19% to 22%, 0 | none |

  - Both games stop on purpose after a catch and at a new game. Those pictures are not counted as play.
  - **Trap.** Arrow keys sent before Chase Vault starts go into BASIC's `LOAD` line and stop the start. Wait 3 s.
- The same comparison by cycles: the cycles of each frame are counted in a scratch
  copy of the core of `C:\dev\X16BareMetal`, with the same random arrow keys in both games, 3 runs each:

  | | CHOMP | Chase Vault |
  |---|---|---|
  | Busy part of a frame, mean | 10.1% to 10.6% | 10.9% to 11.0% |
  | 99 of 100 frames are at or below | 17% | 16% |
  | The longest frame in play | 21% | 28% |
  | Frames missed in play | 0 | 0 |
  | Frames that stand still or are nearly full | 8 at each new maze | 1 at 96%, 3 times a run, as many as the lives lost |
  | Steps of the sprites | 1 or 2 pixels a frame | 1 pixel a frame |

  - CHOMP writes its sprites before VERA draws the first line of the maze, so no step is shown late.
  - The time of CHOMP has its own frame meter in it. Chase Vault has none.
  - The kit for the Pi is `build/pi-compare`, which git ignores: `CHASE.IMG` starts Chase Vault by itself on the stock ROM, `CHOMP.IMG` is the
    card of this build, and `r49/rom.bin` and `6502dos/rom.bin` are the two ROMs. Both games start and take keys in X16MetalCircle's
    Pi 3 kernel in QEMU. QEMU says nothing about the speed of the Pi.
  - On the Pi 4, "Log" in F12, System writes `x16/temp.csv` with a line each 10 s. `late frames`, `repeated frames`, `not drawn` and `sound
    gaps` are the columns to compare. **Trap.** While the picture moves, the log reaches the card after 10 minutes only. Open F12 for
    10 s after each game.
  - The Pi 4 was not tested.
- The game to compare with is Chase Vault 1.0 by SlithyMatt, in `C:\8bitProgramming\chasevault\game`. It runs on the stock ROM R49 only. It is
  GPL-3.0, and 6502DOS is MIT: take no code and no pictures from it.
- Seen in x16emu, on a scratch copy of the card, with a script in place of the keys: each part of step 4, and the meter at 13% to 18%
  with 0 missed, 12% to 16% before it. In two runs of 40,000 frames over the 4 mazes no ghost is where it must not be, the score is
  right in each frame, and the dots left are right at each restart. They have 61 catches and 71 ghosts eaten. The pictures take 37 ticks at the start, and a maze 9.
- Seen in x16emu for step 5, with a script in place of the keys and each voice recorded to a WAV file by itself: every sound has its pitch
  and its length, and all voices are quiet after the end. The peak of the meter is 20% with 0 missed. Nobody has listened to it.
  The arrow keys work in x16emu, in QEMU and in the PC core. Not tested: Ctrl+C in the game, and the Pi 4.
- `CHOMP.SYB` has the short form of DIM in 32 lines, and the program is the same byte for byte. It does not compile without
  `sm_dim_shared_type`, which is committed.
- CHOMP has no topic in `HELP.HLP` and does not take `-?`. README says that `C:\games` is empty. A release would hold CHOMP as it is.
- The build with `--card`, with CHOMP compiled in it: 2.98 s, outer 3.15 s. CHOMP alone, with `--only CHOMP`: 0.87 s, outer 1.03 s.

On 2027-01-01, the compiled BASIC is named SysBAS, UXCBASIC before. All 3 steps are built, tested and committed:

- The user chose the name. SysBASIC is the BASIC of another system, SINO OS. No programming language named SysBAS was found.
- Step 1, done: the help, the manual, README, GUIDE, PLAN and the card. `C:\source\xcbasic` is `C:\source\sysbas`, and the empty
  `C:\source\uxcbasic` is gone from `CARD_FOLDERS` in `tools/build.py`. `C:\sys\uxcbasic` is `C:\sys\sysbas`. `HELPUXC` is `HELPSYSBAS`.
- Step 2, done: a source ends in `.SYB`, `.UXB` before, and an included file in `.SYI`, `.UXI` before. 489 files have a new name, with each
  `#INCLUDE`, the build, the tests, the help and the docs. The compiler takes a source of any ending.
- **The entries below this one have the old names and endings.** `XT.UXB` there is `XT.SYB` now, and `UXCBASIC/pyuxc/uxc_lex.py` is
  `SYSBAS/pysyb/syb_lex.py`.
- HOTDIR shows `.SYB` and `.SYI` in the color of sources, and no longer `.UXB` and `.UXI`: `SOURCE_TYPES$` in `HDIR.SYB`.
- Step 3, done:

  | Before | Now |
  |---|---|
  | `UXCBASIC/` | `SYSBAS/` |
  | `pyuxc`, `uxc_*.py` | `pysyb`, `syb_*.py` |
  | `tools/uxb.py`, `tools/uxchelp.py` | `tools/syb.py`, `tools/sybhelp.py` |
  | `UXC-HELP.md`, which the release holds | `SYSBAS-HELP.md` |
  | `UXC.TPL.*` | `SYB.TPL.*` |
  | `UXCBASIC.PLAN.md` | `SYSBAS.PLAN.md` |
  | `RUNUXCTESTS.BAT` | `RUNSYBTESTS.BAT` |
  | `build/uxc`, `build/uxctests` | `build/syb`, `build/sybtests` |

- The compiler prints `SysBAS 0.1`. `ARGS.COM` and the test `SKEL` print `HELLO FROM SYSBAS`. The expected outputs of `EXEC`, `ROM3`,
  `SHREDIR`, `SHRUN`, `SHSCRIPT` and `SKEL` have that text, edited by hand.
- The comments of the asm, `src/bank3/bank.cfg`, both `CLAUDE.md` files and `.claude/agents` have the new names too.
- `UXC` is still a reserved word of the language. UXC is also the name of the old GPC compiler in `attic`, in the comments and docs.
- These keep the old names and endings: `attic`, `docs/REVIEW.md`, `HISTORY.md`, `HANDOFF.md` and `uxcbasic-plan.md` in `SYSBAS/docs`, the
  README's notes of the old betas, and the entries below.
- `sd-tools/mkfiles.py` of `C:\dev\X16BareMetal` calls `UXCBASIC/pyuxc/pyuxc.py`, which is gone.
- The expected outputs of `HELPSW3` and `ERRINCLUDE` have the new endings, edited by hand.
- The expected outputs of `HELPSYSBAS` (the test `HELPUXC` before), `HELPSW2`, `CMDLETS` and `TED` have the new name. Git does not hold them. They
  are edited by hand, and the tests pass.
- Step 1 leaves the ROM and every program the same but `HELPSYSBAS.COM`. The build with `--card --force`: 32.61 s, outer 32.80 s.
- Step 2 leaves the ROM and every program the same but `HDIR.COM`, which has the same size. The build with `--card --force`: 30.36 s, outer
  30.59 s. With `--card` after the comments of the asm, which compiles every program: 32.21 s, outer 32.39 s, and every built file the same.
- Step 3 leaves the ROM and every program the same but `ARGS.COM`, 251 bytes, 253 before. The build with `--card --force`: 35.41 s, outer
  35.85 s. With `--card` after the comments of the asm: 40.42 s, outer 40.79 s, and every built file the same. HandBrake used 8 cores
  in both.
- Tests, on the build of step 2: all 171 DOS tests, with the 52 that the full run leaves out, all 31 MSBASIC, all 220 compiler tests and all
  297 of the x16 target on R49 pass. EDIT2 and GUIPICK go past the limit of 5 s with six emulators at work. Alone EDIT2 takes 5.0 s and
  GUIPICK 4.8 s.
- Tests, on the build of step 3: all 220 compiler tests, all 297 of the x16 target on R49, all 31 MSBASIC and 170 of the 171 DOS tests pass.
- **Open: EDIT2 is at the limit of 5 s.** Alone it takes 4.9 s to 5.1 s, and passes 2 runs of 4. With a limit of 15 s its output is right.
- Ten tests have a `NAME.X16.OUT` of their own now: ARRAYW, FILEBERR, FILEERR, FILEINCLOSED, RUNDIV0, RUNDIVL, RUNDIVS, RUNDIVUL, RUNRECSUB and
  RUNSUB. The address of the run-time error is one lower on the x16 target.
- **Trap.** `SYSBAS/tests.py --update` for 6502DOS writes the `NAME.OUT` that the x16 target reads too. Run the same tests with
  `--target x16` after it.

On 2027-01-01, `NETTIME` on X16MetalCircle (F45), built, tested on the PC, committed:

- `READ_TIME` in `src/scom/NETTIME.UXB` also reads `Jan  1 15:05:09.12`, the answer of X16MetalCircle to `ATI7`. The hours are 0 to 23.
- This form has no year. `FIND_YEAR` takes the year that puts the date nearest to the date of the RTC. With the RTC before 2026,
  `NETTIME` prints `No time: the clock has no year`.
- Tested in X16MetalCircle's Pi 3 kernel in QEMU, without a network and with the date set in its F12 menu: a wrong date and hour of the
  RTC, 31 December to 1 January and back, midnight, noon, a day below 10, `SILENT`, no time yet, and the RTC in 2000. All are right.
  The form with the year was not run. It is right in a copy of the logic by hand, with 60 sample answers of both forms.
- It works in QEMU by the user's report too, on 2027-01-01.
- Not tested: the Pi 4, and the time from a time server. `NETSTAT` there prints `No network: the card has no address` without a network.
- `NETTIME.SCOM` is 3808 bytes, 3099 before. No asm, and the ROM is the same.
- X16MetalCircle sets the RTC from the network by itself, once a minute. It stops when a program sets the date or the hour, as `NETTIME`
  does, until the Pi starts again: `rtc_user_set` in its `x16core/rtc.c`. The date of its F12 menu does not reach the X16 then either.
- Before the Pi has the time, `ATI7` there gives the time since the start, `00:01:23.45`. `NETTIME` prints `the card cannot tell it`.
- `docs/PLAN.md` line 1096 still says that NETTIME reads one form only.
- The build with `--card`, one program stale: 4.40 s, outer 4.63 s.

On 2026-12-30, smaller code from the compiler, on the branch `compiler-size-speed`:

- The user asked for S14, S16, S17 and S18 of `docs/TODO.md`, one commit each.
- S14: the constant 0 into a BYTE or a WORD is an `STZ` a byte, by `sm_zero` in `UXCBASIC/pyuxc/uxc_stmt.py`. It uses the record `T_STZ`,
  so there is no new asm. `POKE`, `ContentsAt`, a `DIM ... AT` and an array element at a constant index have it too. 2142 bytes in
  the 52 programs on the card, 323 of them in EDIT and 253 in XT. In ROM, 150 in the shell's SUBs and 393 in XBASE's.
- S16: `DIM I AS UBYTE AT ZP` gives a number variable free bytes of `$50` to `$7F`, by `nm_zero_page` in `uxc_name.py`. It passes over the
  bytes of each `DIM ... AT` above it, and `ZERO PAGE FULL` stops the compile. No program uses it yet.
- S16: an instruction on a known address below 256 is 2 bytes, by `em_short` in `uxc_code.py`. It has no new asm. `R0` to `R5` and the
  variables of ZIP at `$50` and up have it. A value just stored there is not loaded again, and `V = V + 1` is an `INC`, by `em_plain`.
  `$00` and `$01` are left out of that. 1463 bytes in the 52 programs, and in ROM 70 in the shell's SUBs and 125 in XBASE's.
- **Trap.** The free bytes of ROM banks 3 and 4, and 6 to 8, move by hundreds of bytes from build to build. `rb_improve` in `uxc_rombank.py`
  looks for the split of the SUBs with random moves, and any change of the code gives another split. After S14 the shell had 26
  far call veneers, and after S16 it has 35, as before S14.
- **Trap.** A power cut in a build leaves files of zeros with a new date in `card/sys` and `build`. The next build takes them for fresh. Delete
  `build/space.json` when it is all zeros, and build with `--force`.
- The build with `--card`, every program compiled: 28.30 s, outer 28.48 s, beside nothing else, with S14. With S16 and `--force`:
  28.21 s, outer 28.36 s. The baseline is 28.30 s.
- S14 and S16 pass, by the user's report of 2026-12-31.
- S17, the asm part, passes by the user's report: on 6502DOS `T_START` sets `ZP_OUT` and `T_END` is `lda #0`, `jmp API_EXIT`. `S_INIT` and `S_EXIT` are a
  bare RTS there. Both are as before in the stock table.
- S17: the cursor calls are `jsr SYS_PLOT`, a constant in both `SYS.ASM` files. The record `S_PLOT` is gone from both tables, so the ids
  after it are 1 lower.
- S17: `T_PEEK_AW` in `UXC.TPL.ASM` reads a BYTE array element at a WORD index, 12 bytes and 19 cycles for the 15 and 28 of
  `T_IDXB` and `T_PEEK`. 567 bytes in the 52 programs on the card, 5 to 46 each. The shell in ROM is 364 bytes smaller, and 3 of
  them are in its SUBs. The rest is another split.
- S17: the build with `--card --force` is 30.62 s, outer 30.85 s. The programs and the ROM banks are the ones of the size check.
- After S17, passes by the user's report, no new asm: `ContentsAt(P + 5)`, a WORD plus a constant, is one `T_PEEK_AW`, by `ex_peek` in `uxc_index.py`.
  190 places. The program's own `T_END` is left out after a final `END`, by `finish` in `uxc_once.py`, in 40 programs. 725 bytes in the 52
  programs on the card, and 45 in XBASE's SUBs. XBASE as a whole is 35 larger, by another split.
- **Trap.** `finish` leaves `T_END` out when `g.em_end` is `g.cb_n`. Every place that makes a jump go to `g.cb_n` sets `g.em_end` to -1, as `em_rts`
  needs too. One that does not would let the program run on past its end.
- The build with `--card --force`: 30.39 s, outer 30.60 s.
- `T_PEEK_WC`, passes by the user's report: the read of `ContentsAt(P + 5)` with the constant in Y, 8 bytes and 13 cycles for the 12 and 19 of `T_PEEK_AW`.
  It is the last record of `UXC.TPL.ASM`. `ex_peek` takes it for a constant below 256, which all 190 places have. An address or a
  larger constant stays `T_PEEK_AW`. 701 bytes in the 52 programs on the card, and 63 in XBASE's SUBs. XBASE as a whole is 167
  smaller.
- The build with `--card --force`: 31.26 s, outer 31.46 s.
- The SUBs with one caller, tested on the PC: the code of the SUB goes to the place of the call, by the new
  `UXCBASIC/pyuxc/uxc_inline.py`. `lk_link` calls `il_subs` after `ds_strip` and before `br_relax`. No new asm. 619 SUBs in the 52
  programs on the card, 218 of them into the main code, 2137 bytes and 12 cycles a call. No program grew.
- The module's docstring has the rules. A `RETURN` in the middle becomes a branch to the end, and `IF c THEN RETURN` is one branch. A SUB
  stays when the program would not get smaller, which 102 of the 739 that fit do. `#KEEP NAME` keeps one out of line.
- **Trap.** `il_write` moves every code offset that the compiler keeps past the first pass. A new table of code offsets needs a line there.
- A walk of the old and the new code side by side, through every branch and call, found the same instructions and operands in the
  programs on the card and in the compiler's test sources, 344 compiles. The walk is a script outside the repository.
- The build with `--card --force`: 30.69 s, outer 30.89 s.
- Tests, on the build of the SUBs with one caller: 210 of 220 compiler tests, 295 of 297 on the x16 target and 168 of 171 DOS tests pass.
  The 31 MSBASIC tests were not run, as UXCBASIC does not compile MSBASIC.
- The expected outputs of the other 15 were out of date, and `b69eb5b` fails the same 15. 14 print the address of a run-time error, which moves
  with the size of the code: ARRAYW, FILEBERR, FILEERR, FILEINCLOSED, RUNDIV0, RUNDIVL, RUNDIVS, RUNDIVUL, RUNRECSUB, RUNSUB, ENDCODE,
  TARGET, and on x16 DOSENDS and RGROOM. CHKDSK prints the bytes and the number of the files on the test card. The rest of each output is right.
  On 2027-01-01 the 15 were written again with `--update`, and pass. They are local files, as git ignores `tests/*.OUT`.
- The ROM programs, tested on the PC: `il_subs` leaves only a `#ROMBANKS` with a name alone, and no program has one. 34 SUBs of
  `ROMSHELL` and 45 of `XBASE` go in line, of the 48 and 84 that fit. No new asm. The banks have 43 and 50 bytes less. Over 8 seeds of
  `rb_improve` the mean is 142 and 131 less. The calls that cross banks are 63 for the 68 before in `ROMSHELL`, and 368 for the 343 in `XBASE`.
- The 52 programs on the card do not change. The walk finds the same instructions in both ROM programs.
- Free ROM: bank 3 24, bank 4 13808, bank 6 45, bank 7 4990, bank 8 888. The build with `--card --force`: 30.03 s.
- Tests, on that build: 168 of 171 DOS tests and all 31 MSBASIC tests pass. CHKDSK, ENDCODE and TARGET failed on their old expected outputs. EDIT2 and GUIPICK
  went past the limit of 5 s with six emulators at work, and pass alone, EDIT2 in 4.7 s and GUIPICK in 4.3 s.
- The user skipped S18.

Also on 2026-12-30, the User's Guide:

- `docs/GUIDE.md` has the DOS, BASIC, XBASE, the user's own settings and tables of all commands. `docs/pics` has its six pictures,
  from x16emu R49.
- `docs/REFERENCE.md` has the 310 topics of `HELP`, `HELPBAS` and `HELPXBASE`. `tools/mkref.py` makes it from the help files. Run it
  after a change to one of them. It stops when the guide does not name a command.
- The examples in gray boxes ran in x16emu R49 with the ROM and the card of 0.1.7 Beta 7. The keys of `XT`, `BROWSE` and
  `MODSTRU`, and F5 and F8 at power on, are from the help and the source. The ball and the mouse program ran without a held
  key, a joystick or a moved mouse.
- Neither book is in the release zip.

Also on 2026-12-29, the release 0.1.7 Beta 7, built, tested on the PC, committed:

- It has the changes since Beta 6: `NETTIME`, `-?` for the statements of the shell, `MOUSE` in MSBASIC, the cursor of overwrite mode
  and the sample `mmenu.prg`. They pass on the Pi 4, by the user's report. The ROM of the release differs from the one there
  in the 4 bytes of the version.
- The version is in `tools/api.py`, `src/bas/CMDSHELL.UXI`, `src/dos/HELP.HLP`, `card/startup.cmd` and `README.md`.
- `release/6502DOS-0.1.7-beta7-win.zip`, 14 files, is built from `7d7ac60` and this change. The ROM's md5 is
  `78e9298a4d8e13ffbc8721c6407a1cb0`. The programs in `card` are the ones of the release.
- Tests: all 171 DOS tests pass, with the 52 that the full run leaves out, all 31 MSBASIC and all 220 compiler tests. 38 expected outputs
  have the new version, and `CHKDSK` has three more files on the test card. DBIXEDIT, EDIT, EDIT2, EDITBIG, GUIPICK and GREP went
  past the limit of 5 s with eight emulators at work, and pass alone. EDIT2 takes 4.9 s.
  All 297 tests of the x16 target pass on R49.
- The unpacked zip was started with the command line of its `RUN.BAT`: `VER`, `-?`, `NETTIME` without a network card, `HELPBAS MOUSE`,
  `MOUSE` in MSBASIC, XBASE and `CHKDSK`.
- **Trap.** A clone with `core.autocrlf=input` gives `tools/release/RUN.BAT` LF line ends, and the zip gets them. Change them to CR LF
  before `--release`. `tools/release/RUN.BAT text eol=crlf` in `.gitattributes` would do it; it is not there.
- A real X16 and a real network card are not tested.
- The build ran on a copy of the repository: 33.22 s with `--release --card --force`, next to nothing else. The baseline stays 28.71 s.

Also on 2026-12-29, `-?` for the statements of the shell, the cursor of overwrite mode, `MOUSE` in MSBASIC and the sample
`mmenu.prg`, built, tested on the PC, committed:

- `NAME -?` of a statement runs `HELP NAME`, in `RUN_LINE` of `src/bas/CMDSHELL.UXI`. An alias of a statement does too, and `| MORE` and
  `TO` work. `-H` does not, as `PRINT -H` prints a number. The script statements are in `SCRIPT_NAMES$` for it.
- The cursor of the line editor is a half block, `$DC`, in overwrite mode, at the prompt and at XBASE's dot prompt. `cursor_flip` in
  `src/asm/console.s` shows it when bit 7 of `con_shape` is set. `api_con_edit` sets `con_shape` for each key only, so `INPUT` and the
  others have the block. 41 bytes of bank 0, which has 4747 free, and 2 bytes of KRAM, which has 21.
- `MOUSE n` and `MOUSE(n)` in MSBASIC, with the topic `MOUSE` in `HELPBAS`. `MSBASIC/docs/changes.md` has the rest. `INPUT#` has no
  token any more: it is `INPUT` and a `#`. 133 bytes of bank 2, which has 2369 free.
- `card/source/xBASE/bugs/mmenu.prg` runs. XBASE's `IF` takes its command on the next line, and `MENU TO` drops the prompts, so they are
  in the loop now.
- `tools/build.py` puts more of the shell in bank 4: bank 3 has 11554 bytes free and bank 4 1623. A script of 4000 loops takes
  1% more time.
- Tests in x16emu: `-?` of all 38 statements against `HELP.HLP`, and 25 other lines; the cursor frame by frame in 12 cases; `MOUSE`
  against a model of the pointer with 40 moves on each of 5 screens, without a mouse, with 8 wrong uses, and the example of its help;
  each choice of `mmenu.prg`. 31 of 31 MSBASIC tests pass. HELPIDX, HELPBIDX, HELPSW, HELPSW2, HELPSW3, SHELL, SHTAB, SHREDIR, SHBIND,
  CMDLETS, CONSLIB, TED, HELPED, DBGET and DBMENU pass, HELPBIDX and HELPSW2 with new expected outputs. The other tests were not run.
- The Pi 4 and a real X16 are not tested.
- **Trap.** MSBASIC's test `deek` pokes 900 to 909 and 1000 to 1009, which are call entries of the API, `con_status` too. It failed once in
  10 runs here, and may fail with any ROM. To do: other addresses, such as 40000.
- The build ran on a copy of the repository: 28.91 s with `--card --force`. The baseline stays 28.71 s.

Also on 2026-12-29, `NETTIME`, the clock from the network, built, tested on the PC, committed:

- `src/scom/NETTIME.UXB` compiles to `C:\sys\NETTIME.SCOM`, 3,224 bytes. It sets the RTC to the time of the network and prints
  `Clock set to 2026-12-29 15:05:09`, or `No time:` and why. `HELP NETTIME` has the rest. It has no asm, and the ROM is the same.
- It asks the modem of the network card with `ATI7`. Zimodem gives the time in its own time zone, UTC until `AT&T"EST"` or another
  name sets it. X16BareMetal's card answers `ATI7` from its next version on, in the zone of `timezone=` in `x16bm.txt`. The version
  before answers `ERROR`, and `NETTIME` prints `No time: the card cannot tell it`.
- `src/scom/NETCARD.UXI` has the card's registers, the check for the card and the read of an answer. `NETSTAT` uses it too, and
  is 2,148 bytes.
- Tests, in X16BareMetal's PC build and x16emu R49: 22 cases of `NETTIME` and `NETSTAT` with no card, a card that sends nothing, an
  open connection, no time yet, answers in another form, 12 am and 12 pm, 29 February, and 2, 8 and 14 MHz. In X16BareMetal's
  kernel in QEMU, `NETTIME` sets the time of a time server. HELPIDX, HELPSW, HELPSW2, HELPSW3, CMDLETS and TED pass, four of
  them with the new name in their expected outputs. The other tests were not run. The Pi 4 and a real card are not tested.
- **Trap.** A clone of this repository with `core.autocrlf` on gives `TED.HLP` CRLF line ends, and TED's help then has an empty line
  after each line. Clone with `core.autocrlf=input` to build a card or a release.
- The build ran on a copy of the repository: 31.44 s with `--card --force`, next to another build.

Also on 2026-12-29, the release 0.1.6 Beta 6, with help for every program, built, tested on the PC, committed:

- `-?` and `-H` show the help of CHKDSK, FONT, EDIT, FONTEDIT, SI, SPRDEMO, SPRITEEDIT, GUIDEMO, XBASE, MODSTRU, APPFROM and the
  12 commandlets, through `ARGS.HELP_SWITCH`. It adds about 300 to 500 bytes to each program. BASIC.COM and ROMSHELL.COM do not
  take the switch. There is no new asm.
- `HELP.HLP` has 12 new topics, 97 in all: `CHKDSK`, `SI`, `CONCOLOR`, `FONT`, `FONTEDIT`, `SPRITEEDIT`, `SPRDEMO`, `GUIDEMO`, `BASIC`,
  `XBASE`, `ROMSHELL` and `CMDSHELL`. `HELPXBASE.HLP` has `MODSTRU` and `APPFROM`, and names the keys of the dot prompt in `KEYS`.
  `HELP HELPED` and `HELP VERSION` had a wrong line each.
- The version is in `tools/api.py`, `src/bas/CMDSHELL.UXI`, `card/startup.cmd` and `README.md`.
- `release/6502DOS-0.1.6-beta6-win.zip`, 14 files, is built from `origin/main` (`1ea4bbc`), the change of `src/asm/fat32.s` of
  `b304532` and this change. The x16 target is not in it. The ROM's md5 is `ffbf7f377a552dc9368ccc26fc84e61e`. The programs
  in `card` are the ones of the release.
- Tests: all 117 DOS, 31 MSBASIC and 217 compiler tests pass, and the 52 tests that the full run leaves out, with 38
  expected outputs renewed. Most of them had only the old version line or list of topics. `ABSIO`, `CHKDSK`, `CMDLETS`, `DISK`,
  `DOSAPI`, `EDIT2`, `ENDCODE`, `HELPSW3`, `RGRUN`, `TARGET`, `TEDBIG`, `THEMED` and `VIEW` were out of date. Each gives the same on
  the build before this change, but for the help texts, the version and the file sizes. EDIT2 takes 4.8 to 5.0 s, and the limit is 5 s.
- `NAME -?` prints its topic, line for line, for each of the programs above. The zip's `RUN.BAT` was driven with keys: SPRDEMO,
  SPRITEEDIT, GUIDEMO, the help, the line editor and SHUTDOWN.
- `card/source/xbase/bugs/mmenu.prg`, a sample, stops at its line 11 with Syntax error: XBASE's `IF` takes
  no statement on its line.
- Not run on the Pi 4 or on a real X16. The build on the Pi before it has the same ROM code but for the version and `XBASE -?`.
- The build ran on a copy of the repository: 31.34 s with the release, 28.62 s without, every program compiled. The baseline stays
  28.71 s.

Also on 2026-12-29, the line editor at the DOS prompt and shorter lines in the help, built, tested on the PC, committed:

- `api_con_edit` in `src/asm/console.s`, when it gets the lines kept: Left, Right, Home and End move the cursor in the line, Del
  deletes at it, and Ins changes between insert and overwrite. Each new line starts in insert mode. Enter takes the whole line.
  Tab still completes the last word. XBASE's dot prompt has it too, through the same call.
- The routines are `con_type`, `con_close`, `con_left`, `con_right`, `con_move` and `con_to_end`. 250 bytes of bank 0, which has
  4788 free, and 2 bytes of KRAM, which has 23.
- Backspace goes over the end of a screen row, for `con_line` too. Before, it stopped at column 0 and left the character on screen.
- `con_edit` without the lines kept, as TED's help row calls it, still ends on Left, Right and the others.
- The cursor looks the same in both modes.
- Five lines of `HELP.HLP` over 78 characters are shorter. The topic `PROMPT`, PLAN sections 4 and 8 and `API.md` have the keys.
- Tests: 192 lines with random edits against a model, each with its output and the 30 rows of the screen; Tab, Up, Down, F1 and
  XBASE's prompt with the cursor inside the line; 7 lines with real key presses in an emulator window. HELPIDX, SHELL, SHTAB,
  CONSLIB, HELPED, DBGET, DBMENU, EDITSET, the FONT and 10 GUI tests pass. The other tests were not run.
- `tests/THEMED.OUT` is out of date: it still names V0.1.1 Beta 2. The test fails with the old kernel too. Its output changes from
  run to run. To do before the release, with `CHKDSK.OUT` and `ABSIO.OUT`.
- The build ran on a copy of the repository: outer 28.04 s, every program compiled. The baseline stays 28.71 s.

Also on 2026-12-29, the redirect symbols `>`, `>>` and `<`, and `HELP TO`, built, tested on the PC, committed:

- In `src/bas/CMDSHELL.UXI`, `START_REDIRECT` takes `>` as `TO`, `>>` as `APPEND` and `<` as `FROM`, outside quotes. They need no
  space around them. `START_PIPE` and it read the line with `NEXT_UNQUOTED`. There is no new asm.
- In the condition of `IF`, `>` and `<` still compare. In quotes they are text: `GREP ">" NOTES.TXT`.
- A redirect word at the end of the line, or before `>` or `<`, is an argument. So `HELP TO`, `HELP APPEND` and `HELP FROM` print
  their topics. `PRINT 1 TO` prints 1 before its Syntax error, as `PRINT 1 X` does.
- A statement still takes one redirect: `GREP 8 < A > B` is a syntax error.
- The topics `REDIRECT`, `TO`, `APPEND` and `FROM` of `HELP.HLP` and PLAN section 8 have the symbols.
- The shell takes 13 bytes more of bank 3 and 238 of bank 4. Its code goes on in bank 4, so the bytes free in bank 3 are no limit.
- Tests, in the ROM shell and in CMDSHELL.COM: 66 lines, each with what it prints. SHELL, SHIF, SHRUN, SHFILES, SHVARS, SHREDIR,
  GREP, MORE and HELPIDX pass, SHREDIR with a new golden. The other tests were not run.
- The build ran on a copy of the repository: 30.89 s, outer 31.16 s, every program compiled. The baseline stays 28.71 s.

Also on 2026-12-29, `absread` and `abswrite` with a file's bytes waiting to be written, a kernel bug, built, tested on the PC,
committed:

- `abs_io` in `src/asm/fat32dos.s` calls `sync_sector_buffer` before it sets `BLK_COUNT` and `BLK_UNIT`. 4 bytes of bank 1.
- Before, the sync left 0 in both. A count of 0 is 256 sectors, so the call went on past its buffer to the I/O registers.
  A program met it when it printed to a file and then read a sector: `CHKDSK TO FILE` on a card with a problem.
- `CHKDSK TO FILE` on a card with a problem lists the file itself too, as the file is still open.
- Tests, on the ROM before and after: a program that writes to a file, then calls `absread` and `abswrite`, with the 512 bytes
  after its buffer checked; and `CHKDSK` with its output in a file, on a card with a wrong file size. Both fail before and
  pass after. FREED, WRITE and the first of them pass on a ROM that has the change of `src/asm/fat32.s` too.
- `tests/ABSIO.OUT` is out of date: it has 0 for `A` after a call without an error. ABSIO prints the same on both ROMs.
- The build ran on a copy of the repository: 3.36 s, with SHUTDOWN, RESTART and CHKDSK compiled.

Also on 2026-12-29, `CHKDSK` prints `Busy...` while it works, built, tested on the PC, committed:

- `src/dos/CHKDSK.UXB` writes the line to handle 2 before the check starts. So it shows on the screen with `CHKDSK TO FILE`
  and `CHKDSK | MORE` too, and the file does not hold it. There is no new asm. CHKDSK.COM is 12,247 bytes, +148.
- On the 64 MB card of the Pi 4, in x16emu R49 at 8 MHz, `Busy...` shows 0.2 s after Enter and the result 8.2 s after that.
- Tests: CHKDSK on the screen, to a file and to `MORE`, and `CHKDSK Q:`. The test CHKDSK prints the right lines, but fails on
  the file counts of `tests/CHKDSK.OUT`, which are out of date. It also takes 5.9 s beside other emulators, and the limit is
  5 s. No other test was run.
- `build.py --only CHKDSK` 0.73 s, on a copy of the repository.

Also on 2026-12-29, `SHUTDOWN -?` and `RESTART -?` show their help, built, tested on the PC, committed:

- `src/dos/SHUTDOWN.UXB` and `src/dos/RESTART.UXB` call `ARGS.HELP_SWITCH` first. `-H` and `-?` run `HELP SHUTDOWN` and
  `HELP RESTART`, and the computer runs on. There is no new asm. `HELP.HLP` is as before.
- SHUTDOWN.COM is 2,128 bytes, +447. RESTART.COM is 1,549 bytes, +373.
- When `HELP.COM` is missing they print File not found and give exit code 1. The power stays on.
- Tests, in x16emu R49: 28 command lines with their text and exit code, the 30-second count to its end, `SHUTDOWN -NOW`,
  and `RESTART`. They pass with the ROM of this step, and with the ROM of `da28b94`, which the Pi 4 has. The other tests
  were not run.
- The build ran on a copy of the repository: 34.40 s, outer 34.82 s, every program compiled. The baseline stays 28.71 s.

Also on 2026-12-29, the BASIC help of the video words, built, tested on the PC, committed:

- `card/sys/basic/HELPBAS.HLP` has 14 new topics, 111 in all: `CHAR`, `CIRCLE`, `FRAME`, `KEYHELD`, `LINE`, `MEMCPYMV`,
  `MEMCPYVM`, `POINT`, `PSET`, `RECT`, `SPRITE`, `SPRITEHIT`, `VLOAD` and `VMEMSET`.
- `VPEEK` and `VPOKE` show one address, 0 to $1FFFF. `SCREEN` lists its four modes.
- Two limits are in the topic `SCREEN`. On screens 2 and 3 BASIC cuts a typed line at 39 characters. A text
  background other than 0 hides the bitmap, so `COLOR 1,6` before `SCREEN 2` hides every drawing.
- The code is as before, and the ROM has the same bytes.
- Tests, in x16emu R49: every example of the 17 topics but the key presses of `KEYHELD`, each with its result read back, and
  the text of each topic from `HELP` in BASIC and from `HELPBAS`. HELPBIDX, with a new golden, HELPSW, HELPSW2 and HELPSW3
  pass. The other tests were not run.
- The build ran on a copy of the repository: 59.02 s with every program compiled, right after a restart of the PC, and
  5.29 s with `--card`. The baseline stays 28.71 s.

Also on 2026-12-29, `NETSTAT`, the state of the network, built, tested on the PC, committed:

- `src/scom/NETSTAT.UXB` compiles to `C:\sys\NETSTAT.SCOM`, 1,751 bytes. It has no asm, and the ROM is the same.
- It prints `Network on, address 192.168.1.23`, `Network on, a connection is open`, or `No network:` and why. It sets
  `P1$` to the address. The exit code is 0 with the network on and 1 with no network. `HELP NETSTAT` has the rest.
- It asks the modem of the network card at `$9FE0` with `ATI2`. X16BareMetal has the card with `network=on` in
  `x16bm.txt`, and its PC build with `-serialcard`.
- The card gives no network name and no signal strength. X16BareMetal's card gives 127.0.0.1 while it joins and when
  the join failed, so `NETSTAT` prints the same line for both.
- Tests, in X16BareMetal's PC build and x16emu R49: no card, a card at another address, the PC's own address, the longest
  address, no address, a card that does not answer, and an open connection, to which `NETSTAT` sends nothing. 2, 8 and
  14 MHz. HELPIDX, HELPSW, HELPSW2 and HELPSW3 pass, HELPIDX and HELPSW2 with new goldens. The other DOS tests
  were not run. The Pi and a real card are not tested.
- The build ran on a copy of the repository: 7.69 s, `NETSTAT`, `TED` and `EDIT` compiled, and 4.54 s with `--card`.

Also on 2026-12-29, `JOY` in MSBASIC and the new end of `startup.cmd`, built, tested on the PC, committed:

- `JOY(n)` in MSBASIC gives the buttons held on game pad n, 1 to 4, or -1 when there is no such pad. `HELP JOY`
  and `HELPBAS JOY` list the numbers. `MSBASIC/docs/changes.md` has the rest.
- `GO TO` is gone from MSBASIC, and `GOTO` stays. The keyword table had no token left for `JOY`, and it is full
  again: `POINT` has $FF.
- `card/startup.cmd` ends with `VER`. Its joke is gone.
- Tests: `JOY` gives the right number on 30 steps of made-up pads: all 12 buttons, pads 1 to 4, NES pads and empty
  ports. 31 of 31 MSBASIC tests pass; `errors` has the golden `errors.rom.out`, as `print go` gives 0 now.
  HELPBIDX, HELPSW, HELPSW2, HELPSW3 and PADS pass. The other DOS tests were not run.
- The game pads of 0.1.5 Beta 5 work on the Pi 4 with the USB joystick of THEC64 Mini and `PADTEST`, by the
  user's report. No SNES pad was tried.
- The build ran on a copy of the repository: 47.57 s with every program compiled, beside other programs, and 4.69 s
  for the second. The baseline stays 28.71 s.

Parked by the user (2026-12-29): the x16 target of UXCBASIC. No work on it until the user brings it up. Steps 1, 2, 3 and 5
are done. Step 4, the libraries, has KEYS, CONS, BANK, DOS, HEAP, ARGS, VERA and VLOAD.

- Left of step 4: `GUI.UXI`.
- Left, step 6: the help and the docs. They lack the x16 regions, `REGION_BANKS`, the x16 libraries, `SYS NAME` and the rule
  for ASM labels. Some texts still say that the stock ROM is not supported.
- Left in `lib/x16/DOS.UXI`: the calls for directories, the date and the time, `TICKS_LONG`, `REG_SET`, `CON_LINE` and
  `CON_PROMPT`.
- Open: `OPEN` gives a dead handle for a fifth file on an SD card.
- The target was not tested on a real X16.

The last step before that (2026-12-29), `DOS.TICKS` for x16, part of step 4, built, tested on the PC, committed:

- `DOS.TICKS()` in `lib/x16/DOS.UXI`, new, is the low word of the KERNAL's VSYNC count, from `RDTIM`. It is the low word of
  BASIC's `TI`, which BASIC can set. `TICKS_LONG` is not there: the KERNAL's count has 24 bits.
- `SPRDEMO` compiles unchanged for x16, 3477 bytes. Not as on 6502DOS: after Esc the ball stays on BASIC's screen.
  Enter hides the ball on every text background but 0. BASIC starts with blue, 6.
- Test: `tests/x16/DOSTICKS.UXB`, new. It sets the count, and compares 90 ticks with 90 frames of VERA's scan line. It sees
  each of 7 faults put into `TICKS`.
- Also run on R49: `SPRDEMO` with keys put in by frame number. Its place, colors and depth were right after 121 passes and
  120 ticks.
- From the main tree: 22 of 22 tests, all of `DOS*`, `KEYHELD`, `VERALOAD` and `VERASPR`. No compiler file changed.
- Build on a copy of the repository, every program compiled: 35.69 s with `--force`, outer 35.97 s, beside four
  QEMU emulators that this work did not start. The baseline stays 28.71 s.
- Not tested: a real X16.

Before that (2026-12-29), the VERA library for x16, part of step 4, built, tested on the PC, committed:

- `lib/x16/VERA.UXI`, new, has the names of `lib/VERA.UXI`: the text screen, the saved boxes, VRAM, sprites, the palette,
  the mouse, the game pads, and screens 0 to 3 with their drawing. It needs no other include, and `GFXDEMO` runs unchanged.
- `lib/x16/VLOAD.UXI`, new, has `VERA.VLOAD`. It needs `DOS.UXI` and `VERA.UXI` before it.
- The drawing is the code of `src/asm/gfx.s` as SUBs of the library, with VERA's effects where VERA has them. The bitmaps
  have the same bytes as on 6502DOS.
- The code goes where the `#INCLUDE` stands, in low RAM or in the region of the `#REGION_SLOT` line above it. A program with
  every drawing SUB has 2416 bytes. `SCREEN` takes 480 bytes of RAM for a table of the rows.
- Not as on 6502DOS: `SPRITE_HITS` sees the last frame only; `MOUSE` counts in steps of 8 pixels, up to 1016 by 504; the end
  of a program leaves the screen, the sprites and the mouse as they are. After `SCREEN(0)` BASIC has 80 by 30.
- `CONS.NORMAL$` on screens 1 to 3 hides the bitmap behind the text, as it sets the background color too.
- `lib/VERA.UXI` has one comment more. No compiler file changed.
- Tests: nine in `tests/x16`, `VERA*.UXB`. Four stand for tests in `tests/`, two of them new: `VERADRAW`, 15 checksums of
  bitmaps drawn on, and `VERASPR`. They give the output of 6502DOS, where the four pass too.
- Also run on R49: `VERADRAW` with the mouse on, with the library in a region, and with VERA's effects taken as missing,
  against a model of its own in Python.
- 55 faults put into the libraries one at a time: the tests see all of them.
- From the main tree: 94 of 94 tests, all of `tests/x16` and 18 general ones.
- Build on a copy of the repository, every program compiled: 27.96 s, outer 28.20 s. The baseline stays 28.71 s.
- `CMDSHELL`, `SI` and `UPTIME` in `card/sys` are 2 to 7 bytes shorter than this build's. Release 0.1.6 was built without the
  local commit `f87872b`, the address of a division by zero.
- Not tested: a real X16, a real pad, a machine with no mouse.
- Not done: `UXC-HELP.md` has the VERA library of 6502DOS only. That is part of step 6.

Before that (2026-12-29), the regions on the x16 target, step 5, built, tested on the PC, committed:

- `#REGION_SLOT` compiles for x16. `NAME.PRG` has the low code. `NAME.OVL`, new, has the regions, 8192 bytes each. The
  two files go together: the program loads `NAME.OVL` at every RUN, from the current directory of unit 8.
- One KERNAL `LOAD` fills the RAM banks from 1 up, in the order of the slots, about 0.1 s a region from an SD card. The
  program then starts in the bank after them.
- A region holds 8190 bytes, 2 less than on 6502DOS. The last two bytes of the file are a stamp made from both files.
- `?NAME.OVL ERROR AT $0815` at the start: the file is missing, does not load or is of another build.
  `?OUT OF MEMORY` there: the machine has too few RAM banks.
- `REGION_BANKS`, a new word for both targets, is the number of the program's regions. `BANK.ALLOC` and
  `BANK.FREE_COUNT` of `lib/x16/BANK.UXI` start after them. A program that calls either grows by 2 bytes.
- `lib/x16/BANK.UXI`, `DOS.UXI` and `KEYS.UXI` start with `#REGION_SLOT 0`, as their code has to be in low RAM.
- The code: `T_RGGATE`, `T_RGFROM`, `T_RGLOAD` and `R_RGCALL` in `tpl/UXC.TPL.ASM`, `rg_load` and `rg_file` in
  `uxc_ramreg.py`.
- 15 tests in `tests/x16`, `RG*.UXB`. Eight of them stand for the tests `RG*` in `tests/` and give the output of
  6502DOS, but for the bank and the address in the error of `RGRUN`.
- Also run on R49: 39 general tests and samples with their SUBs moved into one region, then into three, all the same; TED with
  its SUBs in two regions, its 22 sessions; 63 regions; regions of 8190 bytes; 8 KB to 2 MB of RAM. TED differs only
  where a session counts RAM banks or the space on the card.
- 19 faults put into the code one at a time: the tests see all of them.
- All 219 programs of 6502DOS that compile have the same bytes. For x16 so do the programs without regions, but for the
  five that use `BANK`.
- Build on a copy of the repository, every program compiled: 28.17 s, outer 28.40 s. The baseline stays 28.71 s.
- Not done: `UXC-HELP.md` has the regions of 6502DOS only, and not `REGION_BANKS`. That is part of step 6.

Before that (2026-12-29), the tests of TED on the stock X16 ROM, the last part of step 2, built, tested on the PC,
committed:

- `UXCBASIC/tests/x16` has 22 tests of TED: the cursor keys, wide lines, editing, line ends, the selection, the
  clipboard, the characters 0 to 255, the help and its index, 30 rows, the colors, the RAM banks, saving, a full card
  and the question for the file name.
- They run `src/dos/TED.UXB` as it is. A line `' #PROGRAM TED.UXB` in a test stands for its text, and `tests.py` joins
  the two before it compiles.
- `SESSION.UXI` plays the user. It hooks the KERNAL's GETIN, so a key comes when TED waits for one. It prints the
  screen, with the colors and the place of the cursor, and the files that TED saved. Shift goes through the KERNAL's
  keyboard code.
- Trap: the SUBs of one level of the call graph share the memory of their locals. The compiler does not see that the
  hook runs inside a SUB of TED, so `SESSION.UXI` has 20 SUBs that never run and put the hook below TED's 10 levels.
- `tests/x16/card` has the folder `T` with the texts, and `HELP.HLP`, `HELP.IDX` and `TED.HLP` in `sys`.
- The goldens were checked: 140 screens and files are those of a model of TED, written apart from it. `TEDNAME` and
  `TEDNOMEM` were read by hand.
- 43 faults put into TED one at a time: the tests see 42. The other changes nothing on the screen.
- TED has no fault that these tests show. On the stock ROM a file in a folder that is not there is a new file, and the
  save says Path not found. A save under the name of a folder says Access denied, and the text stays in `TED.$$$`.
- A help file with CR LF ends shows an empty row after each line on the stock ROM. The ones in `card/sys` have LF.
- All 52 tests in `tests/x16` are ok on R49, the 22 of TED in 37 s. Of the other tests 4 were run on both targets, and
  they are ok.
- Build on a copy of the repository, every program compiled: 29.22 s, outer 29.52 s. The programs in `card` have the same
  bytes. The baseline stays 28.71 s.

Before that (2026-12-29), the free clusters after a deletion, built, tested on the PC, committed:

- A deleted or emptied file gives all its clusters back at once. Before, the search for a free cluster could start
  past them, and a card with free clusters was full until it was mounted again.
- `unlink_cluster_chain` in `src/asm/fat32.s` compares the search start with the cluster it frees, as one 32-bit
  number. It compared the cluster after that one, byte by byte.
- A chain that ends in the 0 of a free entry, as a write cut short can leave it, ends at the 0. Before, deleting such a
  file gave cluster 0 to the next file written. Cluster 0 does not exist, and its sectors are in the second FAT.
- ROM bank 1 has 2466 bytes free, 6 less. No program in `card` changed.
- New test: `FREED`, with a card of 299 clusters from `tests/FREED.PY`. It fails on the ROM from before.
- 4 runs of random creates, appends and deletes on small cards, one of them around cluster 65536: the card was full 111
  times, each time with 0 clusters free. On the ROM from before it was 162 times, 159 of them with clusters free.
  `tools/fatcheck.py` finds no fault on the cards.
- `DIRS`, `DUP`, `LFN`, `OPENMANY`, `SHFILES` and `WRITE` pass. `XCOPY` takes 4.8 to 5.1 s with and without the change,
  so the 5 s limit fails it at times. The full suite was not run.
- The stock ROM's DOS has the same two faults, and programs for x16 run on it.
- Build on a copy of the repository: 44.60 s, outer 45.12 s, every program compiled, on a busy PC. The baseline stays
  28.71 s. The ROM in `build` is from before the change: run `BUILD.BAT`.

Before that (2026-12-29), the tests of the x16 libraries, step 2, second part, built, tested on the PC,
committed:

- `UXCBASIC/tests/x16` holds 30 tests of `KEYS`, `CONS`, `BANK`, `DOS`, `HEAP` and `ARGS` in `lib/x16`.
  `tests.py --target x16` runs them after the others, and on 6502DOS they do not run.
- Each test runs from an SD card image of its own, made from `tests/x16/card`. `tools/fatcheck.py` reads the card after
  the run, and a fault is a line of the output.
- A test with `NAME.IN` goes on in BASIC after its first run. The lines of `NAME.IN` are typed there, and a `POKE1024`
  picks the case of the next `RUN`. So the end of a program by Ctrl+C, an error or `END` is tested, and what BASIC
  finds after it.
- Trap: x16emu fills RAM with random bytes at power-on. The runner types `POKE1024,0` before the first `RUN`.
- Trap: the ROM's DOS leaves the last 2048 sectors of a card unused. It takes the sectors before the partition off the
  cluster count. On a card with no more than that it writes past the end of the FAT. The test cards have 2560 clusters.
- Trap: the ROM's DOS misses free clusters after a deletion, until the card is mounted again. `unlink_cluster_chain`
  compares its search start with the cluster after the freed one, and byte by byte. `src/asm/fat32.s` does not have
  this fault.
- `DOSENDS` prints an address, so a change of the runtime or of `lib/x16/DOS.UXI` can change its golden.
- The goldens were checked: the keys against the rules of `kbd_key` in 11 sets of modifiers, the 131 constants of
  `KEYS` against `lib/KEYS.UXI`, and the colors and places by hand.
- 27 faults put into the libraries one at a time: the tests see 26. The other, 256 for 255 in `CON_EDIT`, changes
  nothing, as no key has the code 256.
- `tests.py --target x16`: all 250 tests ok on R49 in 79 s. The 220 tests on 6502DOS are ok.
- Build on a copy of the repository: 1.94 s, as no program changed. The baseline stays 28.71 s.

Before that (2026-12-29), the address of a division by zero, on both targets, built, tested on the PC,
committed:

- `/` and `MOD` by zero print the address of the program's statement for every type. BYTE, WORD, ULONG and LONG printed
  an address inside the runtime. In a region the bank is there too: `$01:A018`.
- `UXCBASIC/tpl/R-MATH.ASM`: `R_DIVS` and `R_SDIVL` test the divisor before they push. `R_UDIVL` and `R_SDIVL` drop their
  caller's address before the jump to `R_EDIVZ`, so a new caller of them has to be a routine that user code called,
  with nothing pushed.
- `R_DIVS` is 7 bytes longer, `R_UDIVL` 2 and `R_SDIVL` 15. Only a program that divides these types grows.
- In `card/sys`, `CMDSHELL.COM` is 7 bytes longer, and `HDIR.COM`, `SI.COM`, `UPTIME.SCOM` and `ZIP.COM` 2. The shell in the
  ROM changed as well: bank 3 has 14 bytes free, 1 less, and bank 4 13976, 51 more.
- New tests: `RUNDIVS`, `RUNDIVUL` and `RUNDIVL`.
- Compiler suite: all 220 tests ok on 6502DOS and on R49. 34 more programs name the right address, and 422 quotients and
  remainders of 6 types are right on both targets.
- DOS tests of the shell and of the changed programs: 26 of 27 ok. `CMDLETS`, a stopped test, has the word list of `HELP`
  from before `NETSTAT`, `REG` and `VOL`. The full DOS suite was not run.
- No test runs on R48 any more.
- Build on a copy of the repository, every program compiled: 29.41 s, outer 29.64 s, and later 47.81 s on a busy PC. The
  baseline stays 28.71 s.

Before that (2026-12-29), the address of a `READ` or `WRITE` error on x16, built, tested on the PC,
committed:

- `READ` and `WRITE` on a handle that is not open print the address of the program's statement on the stock ROM.
- `R_FREAD` and `R_FWRITE` in `UXCBASIC/tpl/R-FILE.ASM` test the handle themselves, as the 6502DOS ones do. They
  called `R_FIN.chkin` and `R_FILE.chkout`, and the error stub took that call for the site.
- `R_FREAD` is 16 bytes longer and `R_FWRITE` 14. A program with `WRITE` and no `OPEN` no longer holds `R_FILE` and
  is 175 bytes shorter. TED for x16 has the same bytes.
- The 6502DOS table `tpl/UXDOS/UXC.TPL.BIN` has the same bytes. The next build compiles every program again, as
  `MKTPL.PY` wrote the file anew.
- `tests.py --target x16`: all 217 tests ok on R48 and R49, `FILEBERR` too. 26 more programs ok on both ROMs, 5 of
  them on an SD card image too.
- Build on a copy of the repository: 32.72 s, outer 33.05 s, every program compiled, beside other programs. The 42
  programs in `card` have the same bytes. The baseline stays 28.71 s.

Before that (2026-12-29), the test runner on the stock X16 ROM, step 2, first part, built, tested on the PC,
committed:

- `UXCBASIC/tests.py --target x16` compiles the tests for x16 and runs them on the stock ROM, four emulators at a
  time. It takes `NAME` and `--update` as before. The environment variable `X16ROM` names another ROM.
- A test whose output is not that of `NAME.OUT` has `NAME.X16.OUT`, local as the other goldens. 10 tests have one.
  `--update --target x16` writes only these.
- x16emu's `-echo` reports the bytes sent to `CHROUT`. The output holds what a program writes to a file, and not
  the lines typed.
- `ASMBYTES`, `ASMOPS`, `DIMADDR` and `SYSREGS` call `CHROUT` on x16 in place of `con_out`. For 6502DOS they
  compile to the same bytes.
- All 217 tests run on R48 and R49, 42 s on R49. `FILEBERR` failed on a fault of the x16 runtime, corrected above.
- 6502DOS: all 217 tests ok.
- The change is in no file the build reads. Build on a copy of the repository: 2.88 s, outer 3.16 s, nothing to recompile.
- Left of step 2: tests of the x16 libraries and of TED.

Before that (2026-12-29), TED for x16 shows the letters 128 to 159, part of step 4, built, tested on the PC,
committed:

- The KERNAL obeys the codes 128 to 159 as it does 0 to 31. After code 128 it prints the next byte as a character.
  In `src/dos/TEXTBUF.UXI`, `PUT_RUN` sends code 128 before each such byte. That part is asm, under
  `IF TARGET_X16`.
- The characters 32 to 255 show as on 6502DOS, in the CP437 font. A character below 32 shows as "." on both.
- UTF-8 text shows two or three characters for each accented one, on both.
- TED for x16 is 17758 bytes, -293. TED and EDIT for 6502DOS have the same bytes as before.
- A page of 59 rows of 70 characters takes 0.50 s to draw, and 0.64 s when nearly all are from 128 to 159.
- Tests: 40 sessions of random keys on R48 and R49 with such characters in the text, the characters 32 to 255 on
  the screen, the SD card runs, and files of 58300 and 70300 bytes. Six deliberate faults are caught. Real hardware
  is not tested.
- The build ran on a copy of the repository: 27.01 s, outer 27.20 s, every program recompiled. The 42 programs
  in `card` are the same as the committed ones.

Before that (2026-12-27), TED for x16 showed the characters 128 to 159 as ".", committed. The change above takes
its place.

Before that (2026-12-27), TED on the whole X16 screen and its help from `/SYS`, part of step 4, built, tested on
the PC, committed:

- `CONS.LAST_ROW` is the number of the screen's last row, counted from 0. It is the constant 29 in `lib/CONS.UXI`
  and the KERNAL's byte `$0389` in `lib/x16/CONS.UXI`. ROM R48 and R49 have it there, right in all 12 text modes.
- `DOS.SYS_FOLDER$` is `C:\sys\` in `lib/DOS.UXI` and `/SYS/` in `lib/x16/DOS.UXI`.
- In `src/dos/TED.UXB`, `TEXT_ROWS` and `STATUS_ROW` are `BIND`s of `CONS.LAST_ROW`, and the help paths start with
  `DOS.SYS_FOLDER$`. `TEXTBUF.UXI` takes `TEXT_ROWS` as a constant or a variable.
- TED has 59 rows of text in the 60-row modes and 29 in the 30-row modes. It needs 80 columns.
- `TED.HLP` says one page in place of 29 lines. `card/sys/TED.HLP` and the golden `tests/TED.OUT` have it too.
- TED for x16 is 18051 bytes, +98. TED and EDIT for 6502DOS have the same bytes as before.
- Tests: 96 sessions of random keys on R48 and R49, 60 and 30 rows, with every cell of the screen compared with a
  model of TED: the cursor keys, typing, the selection, the clipboard and the file saved. Three deliberate faults
  are caught. 32 runs of F1, Ctrl+G and Shift+F1, also with `HELP.IDX`, a help file or `/SYS` missing. An SD card
  image on R48 and R49. The program itself edits a file of 58300 bytes right, and turns down one of 70300 bytes.
- A page of 59 rows of 70 characters takes 0.51 s to draw, one of 20 characters 0.17 s. 29 rows of 70 take 0.25 s.
- The sessions ran a test copy of TED, with a test key in place of Shift. Shift on a real keyboard and real hardware
  are not tested.
- The build ran on a copy of the repository: 40.38 s, outer 40.72 s, every program recompiled, with 11 emulators
  of another session running. It is no new baseline; that stays 28.71 s. The ROM and all 52 programs are the same
  as without the change.

Before that (2026-12-27), `HEAP` and `ARGS` for the x16 target, part of step 4, built, tested on the PC,
committed. TED compiles for x16 from its source as it is, and runs:

- The user's decision: a program on the stock ROM has no command line, so the calls for it give empty text.
- `lib/x16/HEAP.UXI` has `SYS_STRINGS_GET` only, which gives `""` for every slot. The other names of
  `lib/HEAP.UXI` work on the 6502DOS string heap and are not there.
- `lib/x16/ARGS.UXI` has every name of `lib/ARGS.UXI` but `HELP_TAIL`. `PARAMETER` gives `""` and `HELP_SWITCH`
  does nothing. `SWITCH` and `NUMBER` are the same text in both libraries. The stock ROM has no exit code, so
  `FAIL` drops it.
- `HELP_SWITCH` adds 14 bytes to a program, `SYS_STRINGS_GET` 26, `PARAMETER` 27 and `FAIL` 58. The includes add
  none.
- Tests: 11 programs on R48 and R49, three of them with TED's own first lines: a name typed, a name in quotes,
  and Enter alone, which ends the program. 5 of the other 8 print the same on 6502DOS.
- `src/dos/TED.UXB` compiles for x16 to 17953 bytes, 12637 for 6502DOS. A first look on R49 from the host folder:
  it loads a file, takes typed text, saves with Ctrl+S and ends with Ctrl+Q. The file saved has the right bytes.
- x16emu takes Ctrl+S and more for itself without the switch `-noemucmdkeys`.
- The build ran on a copy of `b53e495` with the change: 3.54 s, outer 3.93 s. It compiled no program. The ROM and
  every program file are the same.

Before that (2026-12-27), the game pads and the release 0.1.5 Beta 5, built, tested on the PC, committed:

- `vera`, call 61, has function 14, `joyget`: X = pad 1 to 4 gives the buttons held in `r0`. It is
  `vera_joyget` in `src/asm/joy.s`, 108 bytes of bank 5. No pad gives 0 and error 21.
- `lib/VERA.UXI` has `MOUSE`, `MOUSE_READ` and `JOY`. The manual has the section "The mouse and the game
  pads", which is the topic `VERA-MOUSE` of `HELPUXC`. The test is `tests/PADS.UXB`.
- `RUN.BAT` of the release has `-joy1` to `-joy4`.
- `release/6502DOS-0.1.5-beta5-win.zip`, 14 files, is built from `origin/main` and the commits `325250f`,
  `37366f6`, `7fe405f`, `5af66f4`, `05c0b7f`, `a07c19d` and this change. The x16 target is not in it. The
  ROM's md5 is `17be7fc56de20c50e68cf8ae69e66f0a`.
- The version is in `tools/api.py`, `src/bas/CMDSHELL.UXI`, `card/startup.cmd` and `README.md`.
- Tests: all 116 DOS, 31 MSBASIC and 217 compiler tests give their golden on a build that differs from the
  release in the version and the manual's text only. DBIXEDIT, GUIPICK, HELPDBIDX and ZIPS needed more than
  the limit of 5 s, 6 to 10 s, on the previous build too, as other programs had the PC at 100% load. The
  24 tests whose golden holds the version ran on the release's ROM; TED, a stopped test, differs from its
  golden there and on the previous build.
- Pads: a build of the emulator with made-up pads gives each of the 12 buttons, on pads 1 to 4, with SNES
  and NES pads and empty ports; 35,408 reads with the mouse on, none wrong. A real pad was not tried.
- The zip's `RUN.BAT` was driven with keys: TED, XT, XBASE, the dates, SHUTDOWN, RESTART.
- Not run on the Pi 4 or on a real X16.
- The build took 51.32 s with every program compiled, beside other programs. The baseline stays 28.71 s.
- `git push` of `main` would publish the x16 target. The release goes to GitHub as commits on top of
  `origin/main`, in a worktree of its own.

Before that (2026-12-27), `REG_GET` and the theme names of `DOS` for the x16 target, part of step 4, built, tested
on the PC, committed:

- `lib/x16/DOS.UXI` has `REG_GET`, `THEME_PATH`, `READ_THEME`, `THEME_SIZE`, `THEME_STATUS` and `THEME_CONSOLE`,
  with the forms and results of `lib/DOS.UXI`. There is no ASM in them. `READ_THEME` of TED compiles as it is.
- The user's decision: settings, themes and help files are in the folder `/SYS` of the X16's card, with the file
  names of 6502DOS. The settings store is `/SYS/6502DOS.REG` and a theme is `/SYS/THEMES/DARK.GTH`. Both files
  have the form that 6502DOS writes. Folder and file names match in any case.
- `REG_GET` gives the fallback and error 2 when the key, the store or `/SYS` is missing, and error 13 for a bad key.
- `REG_SET` is not there, so the x16 target only reads the settings.
- TED has the paths of its help files in constants, `C:\sys\TED.HLP` and two more. They stay until TED is brought
  over.
- `REG_GET` adds 645 to 734 bytes to a program that reads files, the theme names 234. With a store of 20 bytes a
  `REG_GET` takes 12 ms from the host folder and 45 ms from an SD card image, with 980 bytes 28 and 77 ms.
- Tests on R48 and R49, on the host folder and an SD card image: the store that `REGLIB` writes, every key rule,
  values of 0 to 255 characters over the ends of the 64-byte buffer, stores that are empty, cut off or have
  another header, a card with no `/SYS`, the drive's 4 open files, the current directory, the RAM bank, the three
  theme files in folders of either case, and TED's own SUB. The user ran the theme demo on R49: good. Not
  tested: real hardware.
- 54 programs that do not use the new names compile to the same bytes as before.
- The build ran on a copy of `025233a` with the change: 4.23 s, outer 4.85 s. It compiled no program, as the 6502DOS
  programs do not use `lib/x16`. The ROM and the programs are the same.

Before that (2026-12-27), an ASM label may have the name of a SUB, both targets, built, tested on the PC,
committed:

- pyuxc: in an ASM block `JMP name` and `JSR name` go to the block's label of that name, above or further down,
  and to the SUB when the block has none. `as_jump` keeps such a jump in `g.as_calls`, and `as_calls_resolve`
  settles it at `END ASM`. Before, a label that named a SUB stopped the compile with `DUPLICATE LABEL` or `ASM
  CALLS A SUB WITHOUT PARAMETERS`.
- So a program may have a SUB with the name of a label in the ASM of a library it includes, such as `STATUS`,
  `OUT` or `DONE`. Reserved words such as `READ` and `NEXT` stay reserved.
- A jump to a label is no call: it does not keep the SUB in the program.
- The messages and line numbers of the errors that remain are the same.
- `UXCBASIC/help/UXC-HELP.md` still has the old rule in two places, under Errors of ASM and at `DUPLICATE LABEL` in
  the messages. A test in `UXCBASIC/tests/` is not written. Both are left for step 6.
- Tests: 26 small programs for both targets against the compiler before; the 77 programs and libraries with ASM
  labels, each with SUBs of all its label names added, give the bytes they give with other names. A program with
  such SUBs runs on R48 and R49, one on 6502DOS. The 11 ASM and `SYS` tests of UXCBASIC pass, and on R49 the tests
  of the `API_CON` calls and of `CON_EDIT`.
- The build ran on a copy of `f1b5854` with the change: 30.21 s, outer 30.42 s, with tests running beside it. The
  baseline stays 28.71 s. The next build of this folder compiles every program once.
- The 103 files that the build makes are the same, the ROM among them. The entries below say 241: the other 138
  are old test programs in `build/uxc` that no build makes.

Before that (2026-12-27), `API_CON_OUT` and `API_CON_STATUS` of `DOS` for the x16 target, part of step 4,
built, tested on the PC, committed:

- pyuxc: `SYS NAME` calls a SUB without parameters, with the registers of `SYS`. `as_sys_sub` in `uxc_asm.py`
  does it. The SUB gets X from `$030D`, not the expression stack, so it may hold only ASM. It works for both
  targets. Before, the compile stopped with `SUB NAME HAS NO VALUE`. The help and a test in `tests/` are not
  written, step 6.
- `lib/x16/DOS.UXI` has the two calls as such SUBs, so `SYS DOS.API_CON_OUT` and `SYS DOS.API_CON_STATUS` of TED
  compile as they are. They have no value: `W = DOS.API_CON_OUT` compiles only for 6502DOS.
- `API_CON_OUT` turns the KERNAL's quote mode off and jumps to CHROUT. LF, Tab, Backspace and Esc print nothing. TED
  prints a CR before each LF, so its text looks as on 6502DOS.
- `API_CON_STATUS` gives A = $FF or 0 and X = the modifiers, and leaves the key. A Ctrl+C at the front of the
  queue obeys the mode of `STOP_KEY`.
- `API_CON_OUT` adds 10 bytes over a `SYS $FFD2`, `API_CON_STATUS` about 75. The first `SYS` of a program adds 55. The
  include adds none.
- Tests on R48 and R49: every printable code, CR LF, quotes, color codes, the last row; a key, an extended key
  and its scan code, the three modes of the STOP key, Ctrl+2, input from a file, the RAM bank, all 32 values of
  the KERNAL's modifier byte. On R49 `TED.HLP`, `HELP.HLP` and `XT.HLP` through TED's loop.
- The 241 program files and the ROM are the same. Build of all programs 28.71 s, outer 28.93 s. This is the
  new baseline.

Before that (2026-12-27), dates on the files DOS writes, and the Ctrl keys in the release's `RUN.BAT`, built,
tested on the PC, committed:

- `stamp_entry` in `src/asm/fat32.s` writes the RTC's time in a directory entry: a new file or folder, a file
  emptied by `create`, and a file written, at its close. `read_clock` in `src/asm/fat32glue.s` reads the RTC with
  `api_gettime` and `api_getdate`. With no RTC the entry has no date, as before. `fat32_set_time` is gone.
- 35 bytes of bank 1, 2472 free. A copy takes the time it was made. Keeping the original's waits on `filetime`, F2.
- With a clock never set, the date is 2000-01-01.
- `tests/FDATE` checks a new file, a copy, an empty file, a folder, a file added to and a renamed one.
- `tools/release/RUN.BAT` passes `-noemucmdkeys`. Without it x16emu takes Ctrl+S, writes `dump.bin` and TED does
  not save. The published 0.1.4 has the fault. The test suite pastes its keys, so it cannot show it.
- On a copy of `5b916d4` with the change, 115 tests of `tests` and 31 of MSBASIC: all pass but `GUIPICK`, which
  needs 5.2 s of its 5 s on this ROM and the one before, and passes with a limit of 20 s. The compiler's tests did
  not run. The build took 32.29 s.
- `build/trial-2026-12-27/6502DOS-trial-2026-12-27-win.zip`, local, has both changes. Driven through `RUN.BAT` with
  real key events: TED saves with Ctrl+S, XT shows the dates, `SHUTDOWN -NOW` ends the emulator.

Before that (2026-12-27), `CON_EDIT` of `DOS` for the x16 target, part of step 4, built, tested on the PC,
committed:

- `lib/x16/DOS.UXI` has `CON_EDIT` and `CON_EDIT_MODS`, with the form and the results of `lib/DOS.UXI`. It is
  written with `WAITKEY`, `PRINT` and `KEYMODS`, with no ASM.
- Backspace prints the code 157, a blank and 157 again, so text to the right of the line stays. 157 goes from
  column 0 to the end of the row above.
- `CON_EDIT` obeys the mode of `STOP_KEY`, as its keys come through GETIN. Esc and the other control codes do
  nothing, as on 6502DOS.
- A line that grows past the last column goes on over the row below it, and that row does not move.
- On R48 `CON_EDIT` shows no cursor, as `WAITKEY` shows none there.
- `CON_EDIT` adds 344 bytes to a program that has `WAITKEY`. The include adds none.
- Tests on R48 and R49: Enter, Tab and the extended keys; a string of size 1, 5, 20 and 255; a field of a record;
  every code from 1 to 255; quotes; a line over the right edge, over the last row and of 254 characters, typed and
  deleted; the text to the right and the color of the cells; the three modes of the STOP key; keys at four
  points of the cursor's blink. On R49 also keycodes from an IRQ with Shift and Ctrl held.
- The 241 program files and the ROM are the same. The build compiles no program again, as the 6502DOS programs do
  not use `lib/x16`: 6.12 s, outer 6.52 s. The baseline of a build of all programs stays 28.79 s.

Before that (2026-12-27), the console color and the STOP key of `DOS` for the x16 target, part of step 4,
built, tested on the PC, committed:

- `lib/x16/DOS.UXI` has `SET_COLOR`, `GET_COLOR`, the 16 color constants, `ENUM STOP`, `STOP_KEY` and
  `STOP_PRESSED`, with the forms and values of `lib/DOS.UXI`.
- `SET_COLOR` sets the KERNAL's color byte `$0376` and the runtime's `ZP_COLOR`, so `NORMAL$` of `CONS` gives the
  color set last.
- `STOP_KEY` puts `READ_KEY` at the KERNAL's vector of GETIN, `$032A`, and its own exit at the stack place that
  `S_EXIT` returns to. The exit puts the vector back after `END`, a runtime error and Ctrl+C.
- Not as on 6502DOS: a program starts in `STOP.OFF`. `INPUT` and `LINPUT` drop a Ctrl+C pressed while they read, in
  every mode, as the KERNAL's line editor does not call GETIN.
- `SET_COLOR` adds 24 bytes, `GET_COLOR` 18, `STOP_KEY` 230, with `STOP_PRESSED` 256. The include adds none.
- `KEYS.UXI`, `R-KEY.ASM` and `ZP.ASM` have changed comments only.
- Tests on R48 and R49, each program run twice: the colors with `NORMAL$` and the tags; the three modes with
  `GETKEY`, `GETEXTKEY`, `WAITKEY` and `HELD_KEYS`; Ctrl+2, whose scan code is 3; bytes 3 of a file; Ctrl+C with a
  RAM bank selected and with the output in a file; the vectors, the ROM bank and the clock after each kind of end.
  On R49 also Ctrl+C as keycodes from an IRQ while the cursor of `WAITKEY` blinks.
- The 241 program files and the ROM are the same. Build of all programs 28.79 s, outer 29.03 s. This is the
  new baseline.

Before that (2026-12-27), the file calls of `DOS` for the x16 target, part of step 4, built, tested on the
PC, committed:

- `lib/x16/DOS.UXI` has `CREATE_FILE`, `OPEN_FILE`, `CLOSE_FILE`, `READ_FILE`, `WRITE_FILE`, `SEEK`, `DELETE`,
  `RENAME`, `ERRMSG`, `POSITION_LOW`, `POSITION_HIGH`, `DISK_FULL`, the `ACCESS_` and the `ERR_` constants. The 32
  names it shares with `lib/DOS.UXI` have the same form and value. `lib/DOS.UXI` has a checklist line more.
- The calls go through CMDR-DOS on unit 8. A path is `FILE`, `DIR/FILE` or `/DIR/FILE`. A path with one of
  `* ? : , =` gives error 3, so `DELETE("*")` deletes nothing.
- Facts of CMDR-DOS on R48 and R49 that the library works around: it drops a file at its last byte, so `SEEK`
  fails after that; a command that ends in a CR has the CR in its file name; a delete of a file that is locked
  or not there answers `01,FILES SCRATCHED`; a fifth open file answers `00, OK` and opens nothing; a full card
  shows only in READST; `,S,M` on an empty file loses the first byte written.
- Not as on 6502DOS: the handle of `CREATE_FILE` only writes; the console has no handle; a write past the end
  gives error 1; a locked file opens for writing; the end of a program closes no file. The file calls need R48.
- The include adds no bytes. Reading a file adds 2814 bytes, writing one 2317, all the calls 4790.
- A file of 100000 bytes on an SD card image in the emulator: `READ_FILE` with 9000 bytes a call takes 1.1 s,
  `READ` of the language 14.7 s.
- Tests on R48 and R49, on the host folder and an SD card image: reads in runs and whole, seeks from all three
  places, a file past 64 KB, an empty file, long names, RAM banks, VERA's data port, writes, both ways on one
  handle, each error, a full card, a locked file, no drive, and 4 RUNs with files left open. `fatcheck.py` finds
  no fault on the cards.
- Found, not changed: `OPEN` of the language gives a handle for a fifth file on the SD card, and `READ` from it
  gives 0 bytes. `R_FILE` in `UXCBASIC/tpl/R-FILE.ASM` reads only the drive's answer.
- The 241 program files and the ROM are the same. Build of all programs 27.26 s, outer 27.45 s, the new
  baseline.

Before that (2026-12-26), `BANK` for the x16 target, part of step 4, built, tested on the PC, committed:

- `lib/x16/BANK.UXI`, new, has every name of `lib/BANK.UXI`, and `LAST_BANK`. The stock ROM has no bank
  manager, so the array `TAKEN`, 256 bytes of low RAM, keeps the banks that are taken. `ALLOC` hands out the
  banks from 1 to the last that MEMTOP gives. Every bank is free again at the next RUN.
- `lib/x16/DOS.UXI`, new, has only what `BANK` needs: `REG_A`, `REG_X`, `REG_Y`, `REG_P`, `ERROR`,
  `ERR_NO_MEMORY` and `ERR_BAD_BLOCK`. The names of `DOS` for TED go into this file.
- The includes add no bytes. `ALLOC` adds 176 bytes, with `FREE` 228. The compiler did not change.
- `lib/BANK.UXI` has a checklist line more.
- Tests on R48 and R49: runs taken, freed and taken again, with 8, 16, 128, 512, 1024 and 2048 KB; both
  ends of every bank; `FAR_CALL`; the program's end and a runtime error with bank 7 selected; a second RUN.
  With a bank selected, `PRINT`, the calls of `CONS`, `HELD_KEYS`, `GETEXTKEY`, `WAITKEY`, `INPUT`, and `READ`
  and `WRITE` of 8192 bytes at `$A000` keep the bank and its bytes. The file test ran on the host folder and on
  an SD card image.
- For step 5: the loader of the regions has to mark its banks in `TAKEN`, or `ALLOC` hands them out again.
- The 241 program files and the ROM are the same. Build 19.04 s, outer 19.37 s, with the 10 programs that use
  `BANK.UXI` compiled. The baseline of a full compile stays 28.72 s.
- Next: the names of `DOS` that TED uses, in `lib/x16/DOS.UXI`. TED also includes `HEAP` and `ARGS`.

Before that (2026-12-26), the tags in strings on the x16 target, the last part of step 3, built, tested on
the PC, committed:

- `"{RED}Error{NORMAL}{CLEAR EOL}"` works on x16. `LX_TAGS` in `UXCBASIC/pyuxc/uxc_lex.py` has the bytes of
  each tag for both targets. The x16 bytes are those of the constants of `lib/x16/CONS.UXI`.
- On x16, tags next to each other are not joined: `{BLACK}{ON WHITE}` is 4 bytes, `LEN("{RED}")` is 1. A
  program that prints a tag gets shorter, as an escape sequence is 3 to 5 bytes.
- Tests: for each of the 21 tags the program with the tag and the program with the constant are the same
  bytes, on both targets. On R48 and R49: the 8 text and 8 background colors, `{REVERSE}`, `{NORMAL}`, `{CLS}`, `{CURSOR HOME}`,
  `{CLEAR EOL}`, a tag after a quote, in `!"..."`, in a CONST, a string variable and an argument, and `{{`.
  `BAD TAG` stops the compile as on 6502DOS.
- Of the 107 tests and samples that compile for x16, only `TAGS` changed. Its `.OUT` has the bytes of
  6502DOS, so the runner of step 2 needs a second `.OUT` for it, or has to leave it out.
- For 6502DOS the 108 tests and samples that compile, the program files the build writes and the ROM are the
  same. Build of all programs, with nothing beside it, 28.60 s, outer 28.83 s.
- UXC-HELP.md, section Tags, has the sequences of 6502DOS only. The x16 bytes belong to step 6.

Before that (2026-12-26), the KERNAL's cursor on the x16 target, built, tested on the PC, committed:

- The cursor of `WAITKEY`, `INPUT` and `CURSOR ON` is the full block, `$DB`. `S_INIT` sets it with the
  extapi call `iso_cursor_char`, which needs ROM R47, after code `$0F`. `S_EXIT` sets it back to `$9F`.
- `PRINT CHR$(15)` in a program sets the cursor to `$9F` again, the florin sign of CP437. The cursor does not
  show over a full block of its own color.
- Each x16 program grows by 16 bytes.
- Tests on R48 and R49: the cell under the cursor over a blank, a letter and a full block; BASIC's cursor after
  the end, `END` in a SUB, a runtime error and a second RUN, started in PETSCII and in ISO mode. Of the suite,
  84 tests run twice after one LOAD give their `.OUT` both times, but for the code address in `FILEBERR`. The 20
  tests with keys, files or typed input print the same as before.
- For 6502DOS the 108 tests and samples that compile, the program files the build writes and the ROM are the
  same. Build 37.67 s, outer 37.88 s, every program compiled, with tests running beside it. The baseline stays
  28.72 s.

Before that (2026-12-26), `CLEAR_EOL$`, `NORMAL$` and quotes on the x16 target, built, tested on the PC,
committed:

- `PRINT` obeys two codes on x16 that the KERNAL ignores: `$1A` blanks from the cursor to the end of the
  row, and `$0C` gives the color from the start of the program. `lib/x16/CONS.UXI` has them as `CLEAR_EOL$`
  and `NORMAL$`. Of the names of `lib/CONS.UXI`, only `CSI$` is left out.
- `R_PRCHR`, new, at the end of `UXC.TPL.ASM`, prints each character of a string and of `CHR$`. It turns
  the KERNAL's quote mode off first, so a color code after a `"` works. A file, and the byte after code
  `$80`, get every code as it is. `WRITE` and the numbers do not go through it.
- `S_INIT` keeps the color in `ZP_COLOR`, `$2F`. `DOS.SET_COLOR` for x16 has to set it too, with `$0376`.
- An x16 program that prints strings grows by 98 bytes, any other by 5. Printing 12000 characters takes 57
  ticks in place of 53.
- Found, not changed: on 6502DOS the last 18 bytes of `R_PRSTR` before its RTS, the loop for the stock
  ROM, are never reached. Each program that prints a string has them.
- Tests on R48 and R49: both codes at the start, in and at the end of a row, in a wrapped line, in the last
  cell, in 5 screen modes and in a string variable, with two start colors; quotes; each byte after `$80`; a
  file. With the compiler from before, all but the last two fail. Of the suite, 84 tests run twice after one LOAD
  give their `.OUT` both times, but for the code address in `FILEBERR`. The 20 tests with keys, files or
  typed input print the same as before.
- For 6502DOS the 108 tests and samples that compile, the 99 program files the build writes and the ROM
  are the same. Build 34.17 s, outer 34.41 s, every program compiled, with tests running beside it. The
  baseline stays 28.72 s.

Before that (2026-12-26), `CONS` for the x16 target, part of step 4, built, tested on the PC,
committed:

- `lib/x16/CONS.UXI`, new, has the names of `lib/CONS.UXI` but for `CSI$`, `CLEAR_EOL$` and `NORMAL$`. A
  program that uses one of those stops with `UNDECLARED NAME`. The include alone adds no bytes.
- The strings hold KERNAL codes. The colors are the palette entries of 6502DOS. `REVERSE$` is code 1, swap
  colors, as code 18 does nothing in ISO mode. `PRINTAT` sets the KERNAL's color byte at `$0376`.
- `lib/CONS.UXI` has a line more in its checklist.
- Tests: each color, the SUBs, wrapped lines and quotes print the same on ROM R48 and R49. R47 is not
  tested, as this PC has no ROM file of it.
- The 241 program files and the ROM are the same. Build 22.08 s, outer 22.35 s, with the 13 programs that
  use `CONS.UXI` compiled. The baseline of a full compile stays 28.72 s.

Before that (2026-12-26), the variables at a second RUN on the x16 target, built, tested on the PC,
committed:

- On x16 the variables start at 0 at each RUN. Before, a second RUN without a LOAD started with the values
  of the run before, as the variables are in the file. In `lk_link` the clear at startup now covers the
  variables and the array space for x16, as it does with `#DATA`.
- Of the 107 tests and samples that compile for x16, 51 grow by 50 or 51 bytes: those with variables and
  no array space. The others keep their size.
- Tests on R49: 84 tests of the suite, each RUN twice after one LOAD, print the same both times. With the
  compiler from before, `DEADSUB`, `NS1` and `NS2` did not. The first RUN gives the `.OUT` in all but
  `ARRAYW` and `FILEBERR`, as before. The 20 tests with keys, files or typed input print the same as with
  the compiler from before.
- For 6502DOS the 108 tests and samples that compile are byte-identical, and so are the 99 program files
  the build writes and the ROM. The target `stock` is not changed.
- Build 43.83 s, outer 44.28 s, every program compiled, while another session worked in this repo. The
  baseline stays 28.72 s.

Before that (2026-12-26), `KEYS` for the x16 target, part of step 4, built, tested on the PC,
committed:

- `lib/x16/KEYS.UXI`, new, has every name and value of `lib/KEYS.UXI`. A compile for x16 takes
  `--target x16 -I lib/x16`. Constants alone add no bytes.
- `HELD_KEYS` hooks `WATCH_KEY` in at `$032E` at its first call, in front of `R_KEYHOOK`. It uses `GETKEY`,
  so `R_KEYINIT` is linked, and the unhook at the program's end takes both out. No template and no part
  of pyuxc changed.
- As on 6502DOS, the first key that waits stays for `GETKEY` and the others are lost. A key held since
  before the first call shows when it repeats.
- `lib/KEYS.UXI` and `R-KEY.ASM` have a line more in their checklists.
- `HELD_KEYS` adds 218 bytes to a program that has `GETKEY`.
- Tests on R49: each keycode alone and with Shift, Ctrl, Alt and the right Alt, two and three keys held,
  a full queue, `LINPUT` and `WAITKEY` next to `HELD_KEYS`, and the vector after END, an error and a second
  RUN. No real keyboard for this part.
- The 99 program files the build writes and the ROM are the same. Build 28.72 s, outer 28.97 s, every
  program compiled.

Before that (2026-12-26), `POS`, `CURSOR` and `GETKEY` of the x16 target, part of step 3, built, tested
on the PC, committed:

- `POS(2)` and `POS(3)` give the rows and columns of the KERNAL's screen mode: 60 and 80 in mode 0.
- `CURSOR OFF` hides the cursor of `WAITKEY`, and `CURSOR ON` shows it. `R_POSSETROW` keeps the value in
  `R_CURHIDE`, 0 at the start, and `S_BLINK` tests it. `INPUT` and `LINPUT` still show the cursor, as the
  KERNAL reads the line.
- `GETKEY` gives 0 and then the scan code for an extended key, as on 6502DOS. `lk_link` hooks the key
  handler in for `R_GETKEY` too. A program with `GETKEY` and no other key function grows by about 450
  bytes.
- The byte before a scan code in the queue is `$8F`, no more `$80`, which is the scan code of Alt+9. None
  of the 28 layouts of ROM R49 types `$8F` in ISO mode.
- Fixed, a fault of 1e719b5: in a program with a key function, Backspace and the arrows did not edit in
  `INPUT` and `LINPUT`. The handler now takes no key while they read, `R_LINEON`. `R_LINEIN` first puts
  the keys that wait in the KERNAL's codes and drops the extended ones, and the unhook does the same for
  BASIC. A program with `INPUT` or `LINPUT` grows by 55 bytes.
- Not as on 6502DOS: Ctrl+C gives 3 and does not end the program.
- Tests on R49: `GETKEY` with each keycode and 5 sets of modifiers, the 11 sets of `GETEXTKEY` again,
  `CURSOR` with keys from an IRQ and with random RAM at the start, `INPUT` with and without the key
  functions, keys typed ahead, and the unhook. Of 86 tests of the suite, 84 give their `.OUT`; `ARRAYW`
  and `FILEBERR` differ as before. No real keyboard for this part.
- The 99 program files the build writes and the ROM are the same, and so are the 107 tests and samples
  that compile for 6502DOS. Build 32.80 s, outer 33.03 s, every program compiled.

Before that (2026-12-26), the keys of the x16 target, part of step 3, built, tested on the PC,
committed:

- `WAITKEY`, `GETEXTKEY` and `KEYMODS` give on the stock ROM the codes they give on 6502DOS.
  `UXCBASIC/tpl/R-KEY.ASM`, new, holds the key handler, and `R_KEY` in `T-ARRAY.ASM` takes the keys.
- The KERNAL queues one byte a key, and Down and Ctrl+Q are both `$11`. So the handler, at the vector
  `$032E`, takes the special keys and queues a prefix and a scan code. Letters go on to the KERNAL and its
  keyboard layout. Ctrl+letter with Shift or Caps Lock is taken too, as the KERNAL drops it.
- `lk_link` hooks the handler in at the startup of a program that uses `R_KEY`. The keys take about 500
  bytes. `S_EXIT`'s last RTS unhooks the handler, also after a run-time error.
- Not as on 6502DOS: the keypad gives its digits, Pause gives 3, and the right Alt types the layout's
  characters. The KERNAL's joystick 0 does not see the keys the handler takes.
- The cursor of `WAITKEY` blinks from ROM R49 on. An older ROM waits with no cursor; not tested.
- Tests on R49: each keycode with 11 sets of modifiers against the rules of `kbd_key`, keys from an IRQ,
  the vector after END, END in a SUB and an error, and `KEYEXT1` and `KEYEXT2`. The user's keyboard
  works.
- The 99 program files the build writes and the ROM are the same. Build 56.31 s, outer 56.98 s, every
  program compiled, with 18 emulators of another project running.

Before that (2026-12-26), the x16 target of pyuxc, step 1 of 6, built, tested on the PC, committed:

- The user wants UXCBASIC programs for the stock X16 ROM. This reverses the decision of 2026-10-15 and
  answers `docs/TODO.md` Q5: the stock table stays, so P22 falls. TED is the program to bring over first.
- `pyuxc.py FILE.UXB --target x16` compiles with the stock table, `tpl/UXC.TPL.BIN`. The default is still
  6502dos. The target `stock` is for `attic/gpc/pyuxc/compare.py` only.
- `#TARGET 6502DOS` or `#TARGET X16` stops the compile for the other target with `NEEDS TARGET`. Every
  library in `lib/` but `STR.UXI` has `#TARGET 6502DOS`.
- `TARGET_X16` is a built-in CONST, 1 for x16 and 0 for 6502dos. An `IF` on it leaves the other branch out,
  but that branch must compile.
- `#ROMBANKS` and `#STRINGFILE` stop the compile for x16, as `#REGION_SLOT` does.
- Of the 219 tests and samples, 106 compile for x16. 112 give an error for both targets, and `GFXDEMO`
  needs `VERA.UXI`.
- On the stock ROM R49 in x16emu, 81 of the 83 tests that use no keys, files or 6502DOS calls give their
  `.OUT`. `ARRAYW` and `FILEBERR` differ only in the code address of an error message.
- The 99 program files the build writes and the ROM are the same as before, md5
  `b045febc01c3364a3d81100dded705f1`. Build 32.14 s with every program compiled, outer 32.55 s.
- The other steps: 2 a test runner on the stock ROM, 3 the runtime gaps (asm), 4 the libraries in
  `lib/x16/`, 5 regions, 6 the help and the docs. `UXC-HELP.md`, `pyuxc/README.md`, `UXCBASIC/CLAUDE.md`
  and `UXCBASIC/docs/` still say that the stock ROM is not supported.
- TED needs the keys of step 3, then `KEYS`, `CONS`, `BANK` and about 20 names of `DOS` from step 4.

Before that (2026-12-26), a trial release zip of `7fe405f`, booted headless, not tried by the user:

- `build/trial-2026-12-26/6502DOS-trial-2026-12-26-win.zip`, local. It is not in `release/` or on GitHub.
- It holds the card without the leftovers, `6502DOS.IMG` and `UXC-HELP.md`. `VER` gives 0.1.4 Beta 4, as in
  the release before, so a release needs a new version first.
- To build from a commit, unpack it with `git -c core.autocrlf=false -c core.eol=lf archive`. Without that the
  sources get CR LF, and the build copies some of them to the card. Build with `--force`: all files have one
  date, so the build skips programs.
- Build 41.12 s, outer 41.55 s, every program compiled, while another session worked on this PC. An earlier
  one took 30.51 s, outer 30.73 s. The baseline stays 28.72 s.

Before that (2026-12-26), the full suite, and the outdated tests brought up to date, committed:

- The full suite ran on a copy of `37366f6`: 113 tests of `tests`, 31 of MSBASIC and 217 of the compiler.
  309 passed. None of the 52 that failed shows a fault in a program. The 52 `STOPPED_TESTS` did not run.
- `tests/DBDOT.PY` puts `XBASE.STR` on the card of the XBASE tests. `tests/DBMOD.PY` puts HELPXBASE, HELP
  and the index of the help beside `XBASE.COM`; the test takes 1.8 s.
- New goldens, local: BOOT, ROM3, SHBIND, SHBOOT, SHREDIR, SHTAB, SI and DBSHELL for the version, and
  BANKTRAP, DBLOGIC, DBMEM, DBMOD, FP, HEAP, HELPBIDX, HELPDBIDX, HELPIDX, HELPSW2, SHELL, SHRUN, ARRAYW,
  `linein.rom.out` and `screen.rom.out`. DBLOGIC and HELPBIDX have new keys too. The files from before are
  in `build/goldens-2026-12-26`.
- All 52 pass with a limit of 20 s on a PC under full load.
- PUSHD took 4.6 to 5.0 s on a quiet PC, at its limit of 5 s, so it is two tests now, local: PUSHD, the
  moves and the list, 2.2 s, and PUSHD2, wrong parameters, the full stack and `POPD -c`, 3.4 s. Together they
  hold each command and each line of the old test.
- The `STORE` topic of HELPXBASE gives 5888 bytes for the variables. `HELPXBASE.IDX` does not change.
- Build in the copy 40.23 s, outer 40.57 s, every program compiled, on the loaded PC. Not a baseline.

Before that (2026-12-26), the leftovers of the release card, tested on the PC, committed:

- Deleted from `card`: the 6 files of `help`, `sys/h3.cmd`, `sys/xbase/h.cmd`, `t2.prg` and `cmds.bin`,
  `source/xBASE/bugs/BUGS.BAK`, `source/basic/temp.bas`, `Utils/test_zip.ZIP` and `themes.ZIP`.
- `RELEASE_SKIP` leaves `BIG.TXT`, `test.PAL`, `test.SPR`, `gobugs.cmd` and `cmds.bin` out too. They stay
  in `card`.
- `card/README.TXT` is new text for the user of the card. `card/6502DOS.INI` has no recent files.
- A trial release card has 140 entries, 18 fewer than before, and no faults. It starts in x16emu. XBASE
  makes `cmds.bin` again at `QUIT`, and EDIT opens a file. No release is made. The Pi 4 has the card from before.

Before that (2026-12-26), help topics `VOL`, `SHUTDOWN` and `RESTART`, built, tested on the PC, sent to
the Pi 4, committed:

- `src/dos/HELP.HLP` has the three topics, and `EDIT` tells that EDIT is in `C:\source\xcbasic\EDIT`, off
  the path. HELP has 84 topics, 28,547 bytes.
- Each of the 84 topics prints as it is in the file, in x16emu on a 64 MB card. `HELPSW` and `HELPSW3`
  pass. `HELPSW2` fails: its `.OUT` is older than the change of the `TED` topic.
- `SHUTDOWN -?` and `RESTART -?` print Invalid switch. The two programs do not call `ARGS.HELP_SWITCH`.
- The Pi 4 has the card of `X16BareMetal/build/card-dos-2026-12-26d`, with this help and the new UXCBASIC
  manual. `X16BareMetal/payload/6502DOS.IMG` has the help from before.
- `build.py --only HELP` 0.54 s, outer 1.05 s. No program changed.

Before that (2026-12-26), the gaps in the UXCBASIC manual, built, tested on the PC, committed:

- `UXC-HELP.md` has new topics Operators and PRINT, and Options and Errors have their text. Options gives
  each # line of the source, with `#KEEP` and `#STRINGFILE`. Errors gives each message of pyuxc and of the
  running program.
- `HELPUXC` has 174 topics, 138,498 bytes. New: `OPERATORS`, `WIDTH`, `AND-OR`, `#KEEP`, `#STRINGFILE`,
  `RUNTIME`, `BLOCKS`, `MESSAGES-A`, `-C`, `-G`, `-N` and `-S`. `PRINT` is the screen, and `PRINT#` the file.
- The text follows the compiler of commit `d9312fa`. A small program gave each message, except those that
  name a fault in pyuxc, the four with ACROSS, and a few limits. The examples ran on the ROM.
- Each of the 174 topics prints as it is in the file, in x16emu on a 64 MB card. The test `HELPUXC` passes.
- `build.py --only HELPUXC` 0.21 s, outer 0.63 s. The ROM and the programs are the same. The card image in
  X16BareMetal and the one on the Pi 4 have the help from before.
- Bug fixed: pyuxc stopped with an `AttributeError` for `sm_n` when a source had an ASM label, or a call of
  an unknown name such as `PRINT TAB(5)`, before its first name. `uxc_state.dim()` sets `sm_n` to "". The
  tests are `ASMFIRST` and `ERRCALLFIRST`. The 328 other sources give the same result lines and the same
  bytes as before. The full suite was not run.

Before that (2026-12-26), `HELPUXC` and the manual in the release zip, built, tested on the PC
and by the user on the Pi 4, committed:

- `HELPUXC [topic]`, `src/dos/HELPUXC.UXB`, prints the UXCBASIC help from
  `C:\sys\uxcbasic\HELPUXC.HLP`, as `HELPBAS` does for BASIC. `tools/uxchelp.py` makes that file from
  `UXCBASIC/help/UXC-HELP.md` in each full build and in `--only HELPUXC`: 160 topics, 117,151 bytes.
- `NAMES` in `uxchelp.py` gives each heading of more than one word its topic name, and `KEYWORDS` the
  words such as `MID$` and `ELSEIF`. The build stops when a new heading has no name.
- `make_release` puts `UXC-HELP.md` in the zip, beside `6502DOS.IMG`. A trial zip in a scratch folder has
  it. No release is made.
- The ROM is the same, md5 `b045febc01c3364a3d81100dded705f1`. Build 2.29 s, outer 2584 ms.
- Each of the 160 topics prints as it is in the file, in x16emu on the 64 MB card. `HELPUXC -R` writes the
  index the build writes, in 5.7 s at the X16's speed. A topic takes 0.5 to 1.4 s.
- Tests: `HELPUXC`, new, 3.3 s, `HELPSW` and `HELPSW3` pass. `HELPIDX`, `HELPBIDX` and `HELPDBIDX` fail on
  goldens from before this change: old topic counts, and the old place of `HELPBAS.IDX`.

Before that (2026-12-26), TED in place of EDIT, built, tested on the PC and by the user on the
Pi 4, committed:

- The key E of `XT` and `MODIFY COMMAND` of XBASE run `C:\sys\TED.COM`. To go back to `EDIT`, change
  `XT.UXB`, `DO_MODIFY` in `src/bank6/DB_DO.UXI`, and the texts in `XT.HLP`, `HELP.HLP` and `HELPXBASE.HLP`.
- `TED` with no file name asks `File name: `. `ASK_NAME` in `src/dos/TED.UXB` reads the line; spaces need no
  quotes. An empty line ends it with exit code 2. It gave `Required parameter missing` before. `TED.COM`
  12179 to 12637 bytes.
- The ROM and `card/sys/xbase/XBASE.STR` go together. The ROM's md5 is `b045febc01c3364a3d81100dded705f1`,
  only banks 6 to 8 differ from Beta 4.
- Build 7.34 s with XBASE and XT compiled; `--only TED HELP` 0.71 s.
- The 49 tests of XBASE, the help and TED, on the committed system and on this one: the same but for TED's
  prompt, `DBMOD`, and the lists of the card's files in `DBIXEDIT` and `DBIXMAKE`.
- `tests/DBMOD.PY` puts `TED.COM` and `XBASE.STR` on its card. `DBMOD` still fails: XBASE runs from the root
  there, so its `HELP` finds no `HELPXBASE.COM`. On the real card it does.

Before that (2026-12-26), EDIT and FONTEDIT off the path, and the card's new name, built, tested on the
PC, committed:

- `TRIAL_PROGRAMS` in `tools/build.py` names the programs still in test, `EDIT` and `FONTEDIT`. The build
  puts each in `card/source/xcbasic/NAME` beside its source. A name taken out goes back to `card/sys`, or
  to `card/sys/themes` for `FONTEDIT`. `card/sys/FONTEDIT.CMD`, which started it there, is deleted; commit
  `b8f0502` has it.
- `tools/tests.py` puts both in the test card's `sys`, at `TRIAL_PLACES`, so the tests find them. `EDIT`
  and `FONTED` pass, 4.1 s and 1.2 s. No other test is run.
- `HELP EDIT` is still there.
- The card image is `6502DOS.IMG`, not `SD.IMG`: `build/6502DOS.IMG`, the release's, `RUN.BAT` and
  `RUNCARD.BAT`. An old `build/SD.IMG` stays as it is. The release zip is not made again and has the old
  name and places.
- The ROM is the same, md5 `6a12562c61bc2a6d6b09032754d1a410`. Build 3.89 s.
- `C:\dev\X16BareMetal\payload\6502DOS.IMG` is made from `card` as the release makes it.

Before that (2026-12-25), the release 0.1.4 Beta 4, built, tested on the PC, committed. On the Pi 4
`VERSION`, `XBASE`, `SHUTDOWN` and `RESTART` pass, by the user's report. Not run on a real X16:

- `release/6502DOS-0.1.4-beta4-win.zip`, 13 files, from `build.py --release --force`. The ROM's md5 is
  `6a12562c61bc2a6d6b09032754d1a410`. A build that compiles every program takes 28 s; with `--release`
  alone 6.9 s, other programs running beside it. The forced build changed no program but `CMDSHELL.COM`,
  which holds the version.
- The version is in `tools/api.py`, `src/bas/CMDSHELL.UXI`, `card/startup.cmd` and `README.md`.
- `RELEASE_SKIP` leaves `ss111` and the history files of `XT` off the release card, `*.HIS`.
- All 164 tests on this ROM: 128 give their golden, and the other 36 differ from the ROM of `855d8d3` in
  the version only.
- One session of the shell, `XBASE`, `BASIC`, `XCOPY`, `DELTREE` and `CHKDSK` on the zip's files gives the
  same in x16emu R49 and in `C:\dev\X16BareMetal\build\x16bm.exe`, the PC build of the Pi's core. The
  Pi's kernel boots it in QEMU and writes files. The card has no fault after any of them.
- `C:\dev\X16BareMetal\payload` holds the four files of the release, committed there.
  `C:\dev\X16BareMetal\build\card-dos-0.1.4` holds the ROM and the card as a 64 MB image, for the Pi's
  card.

Before that (2026-12-25), `docs/TODO.md` item B26, the short name of a long name, and `COPY TO` of
B17, built, tested, committed. No bug of the list's section B is open:

- `match_entry` in `src/asm/fat32.s` compares the entry's 8.3 name when the long name does not match,
  for every call: `LONGTA~1.DB` finds `Longtablename.DB`. A pattern with `*` or `?` takes the long name
  only. Trap: it skips an entry with no long name, or `..` would match the entry `.`.
- A create that names a file by its alias empties it in place, so the long name and the alias stay.
  Of a name over 32 characters the long name is lost, as before.
- `COPY TO` refuses the table of either area with `Table in use`, by any path: `OPEN_IN` in
  `src/bank6/XBASE.UXB`.
- The ROM and `card/sys/xbase/XBASE.STR` go together.
- Build 4.67 s with XBASE compiled, 1.50 s without. Free ROM: bank 1 2507, it was 2683; banks 6 to 8
  5430, it was 5511. 50 searches of a folder with 40 long names take 146 ticks, 143 before.
- Scratch scripts on the old and the new ROM: 12 runs of the shell with aliases, the card's file system
  checked after each, and 10 of `COPY TO`. All 164 tests of the repo: 128 give their golden, and the
  other 36 give the same output with the old ROM. `tests/LFN` and `tests/DBCOPY` have new lines.
- Open: host files are not checked by place. Not run on the Pi or on a real X16.

Before that (2026-12-25), `docs/TODO.md` item B17, built, tested, committed. It was the last bug of
XBASE on the list. The Veranda work is parked by the user, the 63-character names with it:

- `CREATE` and `USE` refuse the table of the other work area with `Table in use`, by any path to it.
  `KEEP_PLACE` and `OPEN_ELSEWHERE` in `src/bank6/XBASE.UXB`; `DO_PACK` calls `KEEP_PLACE` too.
- The ROM and `card/sys/xbase/XBASE.STR` go together.
- Build 5.04 s, with XBASE compiled; the last one without it is 2.24 s. Free ROM: bank 6 63, bank 7
  5380, bank 8 68, total 5511; it was 5788.
- 15 runs of a scratch script on the old and the new ROM: other paths, a substituted drive, `PACK`,
  `ZAP`, `SET PATH`, a changed directory, `CLOSE`, `PUSH`. The old `CREATE` left a file that is no
  table. The 40 XBASE tests and 7 help tests: only DBAREA and DBFILT change, and their `.IN` and
  `.OUT` have the new lines. DBFILT's card has `TWIN.DB`.
- These goldens fail with the old ROM too: DBIXEDIT, DBIXMAKE, DBLOGIC, DBMEM, DBMOD, DBSHELL,
  HELPBIDX, HELPDBIDX, HELPIDX, HELPSW2.
- Host files are not checked. Not run on the Pi or on a real X16.

Before that (2026-12-25), `docs/TODO.md` item F42, the screen after a program, built, tested,
committed. It is the seventh of the features that Veranda needs:

- `src/asm/screen.s`, new, in ROM bank 5: `screen_init` sets up VERA for the console, and
  `screen_back` runs at the end of each program. PLAN section 6 has its rules.
- `con_init` calls `screen_init`. The palette's table is in bank 5 now.
- `gfx_mode` sets the window's left and right side too.
- `exec_quit` clears the decimal mode before it calls anything.
- Build 2.13 s, with other programs running beside it. Free: bank 0 5038, bank 5 4621.
- A scratch program leaves VERA in 15 states, one a run, and a second one reads the registers, the
  font, the palette, the sprites and the text's colors: all as after a reset, also in a program under
  another one and after a BRK and `Q`. A font and a palette changed alone stay. With F41's system the
  same program stopped the machine or left its picture.
- 85 tests of the repo, the ones for the console, the graphics, the shell and `exec`: the same output
  as with F41's system. The tests of the mouse and of both hooks: as before.
- Not run on the Pi or on a real X16.

Before that (2026-12-25), `docs/TODO.md` item F41, the RAM banks, built, tested, committed. It is
the sixth of the features that Veranda needs:

- VARBANK is the machine's last bank. `bank_init` finds it and stores it at `SHARED_HEAP`, `$030A`, so
  it runs before `heap_init`. `lib/HEAP.UXI` reads the byte; the constant `VARBANK` is gone.
- `host_peek` and `host_poke` in `src/asm/hostfs.inc` use the bank before VARBANK.
- `bank_top` in `src/asm/banks.s` takes the highest free run, for the saves of `exec`.
- Programs built before this that read `P1$` to `P9$` say "Too many parameters". `build.py` compiled
  the 39 on the card again. The ROM and `card/sys` go together.
- Build 32.0 s with those programs, other emulators running beside it. Free: bank 0 4416, bank 1
  2683, KRAM 25.
- A scratch program on 512 KB, 1 MB and 2 MB, from the card and from host files: the free banks are
  one run from bank 1, 59, 123 and 251 of them, one less with host files. It fills them all, with a
  file search open, and the shell goes on with its strings. `exec` 4 programs deep.
- All 164 tests of the repo, 68 of them again with host files, and the 31 of MSBASIC, old against
  new: only bank numbers differ. The goldens of `BANKS`, `EXEC`, `KEEP` and `RGERR` have the new ones.
- Not run on the Pi or on a real X16.

Before that (2026-12-25), `docs/TODO.md` item F40, the BRK hook, built, tested, committed. It is
the fifth of the features that Veranda needs:

- `setvect` and `getvect` take vector 3. `vector_slot` in `src/asm/exec.s` checks the vector and gives
  the offset of its hook from `PSP_HOOK`. The hook is in `PSP_BRK`, `$0207-$0209`.
- `irq` in `src/asm/boot.s` calls it with `RTI`, after it has cleared the hook in the PSP.
- B25 of `docs/TODO.md`, found on the way and fixed: `exec_quit` clears the interrupt mask.
- Build 1.97 s for the ROM. Free: bank 0 4458, KRAM 25.
- A scratch program, 9 runs from the shell: 256 BRKs in a row with A, X, Y, P, S, `r0` and the RAM
  bank as they were; a BRK in the IRQ hook in each of 64 frames; a hook in a RAM bank; `exit` from
  the hook with interrupts masked; a hook that sets a new stack and goes on, 100 times; a BRK in the
  hook, then `Q`; a BRK without a hook; a child's BRK under a parent with a hook; vectors 1, 2, 4,
  `$80` and `$FF` give error 1.
- 24 tests of the repo, the ones for the monitor, `exec`, `exit`, `keep`, the banks and the shell:
  the same output as with F38's system. The tests of the IRQ hook: as with F39.
- Not run on the Pi or on a real X16.

Before that (2026-12-25), `docs/TODO.md` item F39, the kernel's memory out of `$A9-$FF` and
`$0400-$07FF`, built, tested, committed. It is the fourth of the features that Veranda needs:

- `docs/PLAN.md` sections 3 and 7 have the new map. `src/asm/rom.cfg` and `src/asm/mem.inc` define it.
- The ROM and `card/sys` go together: the program template and `lib/HEAP.UXI` changed, so every
  program was compiled again. Programs built before it still run, see the trap in section 7.
- Two bugs found on the way and fixed, B23 and B24 of `docs/TODO.md`. B23 is in the release of
  0.1.3 Beta 3: `STORE 12.5 TO N` in XBASE loses all memory variables.
- Build 28.14 s with every program compiled again, 1.57 to 1.98 s for the ROM. Free: bank 0 4505,
  bank 5 5346, KRAM 25, BANK0RAM 771, no byte of the zero page.
- All 164 tests give the same output with the last commit's system and with this one, but for r0
  after a monitor command in DBPACK, X after a call of `fp` in FP, UPTIME's time in CLOCKCMD, the
  card's own files in CHKDSK, DBIXEDIT and DBIXMAKE, and DBGET, which B23 made fail. DBPACK's golden
  has the new byte.
- The same 164 with the old programs on the new ROM: the same, but for 1 RAM bank less free.
- 120 tests from a folder with `-fsroot`, and MSBASIC's 31: the same on both.
- A copy of x16emu logged each access of the kernel to `$A9-$FF` and `$0400-$07FF` in the 164
  tests: only `exec` and the clear at reset. The same runs had junk written to `$91-$A8` before
  each call.
- A program that fills `$42-$7F`, `$A9-$FF` and `$0400-$07FF` and makes 45 calls, 3 deep under the
  shell, with its paths, tails and buffers in a RAM bank, finds every byte as it was.
- Mouse, keys and free stack as with F38. Calls of `ticks` in 240 frames: 158732, 155646 before.
- The tests' own XBASE cards, made by `tests/DBDOT.PY` and the hooks that use it, lack
  `sys\xbase\XBASE.STR`, so XBASE does not start on them. The runs above add the folder `sys`.
  With it DBDO passes, on the older ROMs too. `tests/DBMOD.PY` asks for `build\sys\EDIT.COM`, which
  no build makes. The hooks are not changed.
- Not run on the Pi or on a real X16.

Before that (2026-12-25), `docs/TODO.md` item F38, the mouse, built, tested, committed. It is the
third of the features that Veranda needs:

- `vera`, call 61, has the functions `mouse`, 12, and `mouseget`, 13. The driver is `src/asm/mouse.s`
  in bank 0; `vera_mouse` in `src/asm/vera.s` draws the arrow.
- `smc_read` in `src/asm/i2c.s` takes a keycode and a mouse packet in one transfer. `kbd_fill` is now
  `smc_fill`. The keycode ring holds 63, `$A810-$A84F`, so 39 keys wait, 32 with the mouse on; the
  mouse's variables are at `$A850-$A863`.
- `exec_quit` turns the mouse off. `$FF68` holds `mouse_config`, which x16emu looks for.
- Build 3.08 s for the ROM, 1.54 to 1.65 s for a change of one file. Free: bank 0 4812, bank 5 5348,
  KRAM 56.
- Tests on a copy of x16emu that plays mouse packets from a script: moves, edges, buttons, wheel, a
  press and a release in one frame, a range of 1016 by 504, no mouse. The same places come out with
  firmware 47, with firmware 45, with an SMC that does not answer when it has nothing, and with a
  mouse with no wheel.
- Lines, boxes and dots on screens 1 to 3 give the same bitmap with the pointer moving at each frame.
  They do not when `mouse_point` leaves out the address or `FX_CTRL`.
- x16emu R49 with real mouse and key messages: the pointer moves, both buttons show, and 16 characters
  typed at a program that does not read keys all reach the shell. The key tests of F37 pass.
- Speed, calls of `ticks` in 240 frames: 151352 with F37, 155646 now, 154668 with the mouse on and
  148064 with it moving at each frame.
- The stack has 150 bytes free at the least, in EDIT, 148 before.
- 36 repo tests give the same output with the old and the new ROM, but for UPTIME's time in CLOCKCMD.
- Not run on the Pi or on a real X16.

Before that (2026-12-25), `docs/TODO.md` item F37, the keys read in the interrupt, built, tested,
committed. It is the second of the features that Veranda needs:

- `irq` in `src/asm/boot.s` calls `kbd_fill` in `src/asm/console.s` at each VSYNC, before the hook.
  It moves the SMC's keycodes to the ring `KBD_CODES`, `$A810-$A82F` in RAM bank 0, with
  `KBD_HEAD`, `KBD_TAIL` and `KBD_LAST` at `$A80B-$A80D`.
- `kbd_get` and `api_con_keys` take keycodes with `kbd_code`. It calls `kbd_fill` itself for a
  caller that masks interrupts.
- `i2c_read_byte` and `i2c_write_byte` mask interrupts for the transfer. RESTART and SHUTDOWN, which
  drive the bus themselves, turn the VSYNC interrupt off for theirs.
- Build 2.06 s, with RESTART and SHUTDOWN compiled. Free: bank 0 5482, KRAM 56.
- Tests with real key messages to a hidden x16emu window, `SDL_WINDOW_NO_ACTIVATION_WHEN_SHOWN=1`,
  `-opacity 0`, `PostMessage` of `WM_KEYDOWN` and `WM_KEYUP`. 16 characters, Up, Ctrl+A and Enter
  typed at a program that works for 4 s: the old ROM kept 5, the new one all, with the right
  modifiers. 26 keys: 8 and 23. A key held for 60 repeats, then `y` and `Z`: the old ROM gave the
  key 15 times and lost the rest, the new one gave the three keys.
- `con_keys`, a caller with interrupts masked, Ctrl+C in MSBASIC and in a program that polls, the
  count of SHUTDOWN, Delete at boot, and a kept hook with typing all work. RESTART and SHUTDOWN
  work while keys go down. 2,168 `gettime` calls while keys came in gave no wrong time.
- Speed: a loop of `ticks` calls runs 2.9% slower. A loop of `con_status` calls runs 13 times as
  fast.
- The stack has 148 bytes free at the least, in EDIT, 161 before.
- 36 repo tests give the same output with the old and the new ROM, but for UPTIME's time in CLOCKCMD.
  EDIT, EDIT2 and GUIPICK ran into the limit of 9 s with 6 emulators at once; with more time each ended
  8 times of 8 on both ROMs. ROM banks 2 to 4 are the same bytes.
- Not run on the Pi or on a real X16.

Before that (2026-12-25), `docs/TODO.md` item F3, the IRQ hook, built, tested, committed. It is
the first of the features that Veranda needs; the list is `docs/VERANDA.md` in the X16BareMetal repo:

- `api_setvect` in `src/asm/exec.s` keeps the program's hook in `PSP_HOOK`, `$0704-$0706`, with the
  RAM bank selected at the call. `hook_load` copies it to `hook`, which `irq` in `src/asm/boot.s`
  calls after it counts the tick. `irq` saves Y, `RAM_BANK` and the 4 gate bytes around the call.
- `exec` and `exec_quit` clear `hook+1` while the program's memory is copied. `keep` copies a hook at
  `$A000` or above to `hook_kept`. `monitor_brk` takes the program's hook away.
- Build 2.85 s. Free: bank 0 5597, KRAM 56.
- Scratch tests, 3.4 to 6.2 s: 64 ticks give 64 calls while the program calls `version` and `ticks` in
  a loop, with no register changed; the hook stops during `exec` and goes on after it, also after an
  `exec` that fails; a child's hook ends with the child; a kept hook runs through COPY, XCOPY, REN
  and DEL; a BRK in the hook comes once, and `Q` goes back to the shell.
- 29 repo tests give the same output with the old and the new ROM, but BANKTRAP: its call 38 is
  `getvect`, whose carry is now 0. Its golden has 1 at `$144B`. ENDCODE, CHKDSK, DISK, SHBOOT, HEAP,
  ROM3, RGRUN and SHRUN fail against their goldens with the old ROM too.

Before that (2026-12-25), `docs/TODO.md` item B21, built, tested, committed. The B items are done but
B17, which is XBASE and comes last. The user approved all asm through 2026-12-28:

- `FINDATA` in `MSBASIC/src/input.s` skips the spaces before a statement, 7 bytes. `LABEL_THEN` in
  `MSBASIC/src/labels.s` takes a name after THEN with `:` or the end of the line right behind it as a
  label, 33 bytes. Before, such a line gave ?SYNTAX ERROR, or did nothing with `:` behind the name.
- Build 1.5 s, the baseline with nothing to compile. `sim` assembles; it is not run, as no sim65 is
  installed.
- 17 scratch programs pass, and `IF 1 THEN name` in direct mode. MSBASIC's 31 tests print the same
  with the old and the new ROM.
- Open: the MSBASIC tests `linein` and `screen` fail against their goldens, with the old ROM too.
  `linein` expects lines of 80 characters, and the ROM takes 78.

Before that (2026-12-25), `docs/TODO.md` item B22, second half, built, tested, committed. B21 is
asm and waits for the user's word. B17 is XBASE and comes last:

- `sg_input` in `UXCBASIC/pyuxc/uxc_str.py` takes `name(i)` and `name(i).field`. The index is worked
  out before the field is read. No new template.
- `rd_index_address`, `sm_index_address` and `sm_store_pushed` are split out of the routines that
  held the code.
- Full `build.py` with every program compiled again 27.5 s, the baseline for a change of pyuxc. The
  ROM and the 56 programs are the same bytes as before.
- All 215 compiler tests give the same result line and bytes with the pyuxc of `02dc516`. A scratch
  program read into elements of each type, 1.9 s, and 9 wrong forms gave their messages.
- Open: the compiler test ARRAYW fails against its golden, with the old pyuxc too. It expects BAD
  SUBSCRIPT at `$09FE` and the program gives `$09F5`.

Before that (2026-12-25), `docs/TODO.md` item B22, first half, built, tested, committed:

- `ct_next` in `UXCBASIC/pyuxc/uxc_for.py` compares the value and the section of the name after
  `NEXT` with the counter's, and refuses a field. It took a field or a STRING whose value was the
  same as the counter's.
- Full `build.py` with every program compiled again 26.4 s. The ROM and the 56 programs are the same
  bytes as before.
- 12 scratch sources, right and wrong. The compiler tests FLOWFOR, ERRNEXT, ERRRECFOR, ERRFORRANGE,
  ERRLONGFOR, RECORD3, RECORD4, LOCALPOOL, LONG2, SUBCONST and JUMPOUT pass, 1.8 s at most.

Before that (2026-12-25), `docs/TODO.md` item B20, tested, committed:

- `build_only` in `tools/build.py` takes `force` and sets `uxb.FORCE` after `make_templates`.
- `build_selected` in `tools/gui/buildgui.py` adds `--force` when Force is ticked.
- `build.py --only VOL --force` 0.21 s. The compiled `VOL.SCOM` and `SUBST.COM` are the same bytes
  as before. An unknown name, a ROM program and `--force` with no name each give their message.
- The GUI's command was checked by a call of `build_selected`, not in its window.

Before that (2026-12-25), `docs/TODO.md` item B19, built, tested, committed:

- The `SHELL` topic of `src/dos/HELP.HLP` lists `EXIT` and not `END`. No ROM change.
- `build.py --only HELP` 0.02 s. It writes `HELP.HLP` and `HELP.IDX` to `card/sys`.
- A scratch test asked for all 80 topics, 8.3 s: 77 print their own text. `HELP TO`, `HELP APPEND`
  and `HELP FROM` give Syntax error, because the shell takes the word as a redirect.

Before that (2026-12-25), `docs/TODO.md` item B16, built, tested, committed. B17, the other XBASE
item, waits until the other bugs are done:

- `END_LOOP` in `src/bank6/DB_DO.UXI` compares `LOOP_DEPTH` with `CALLER_LOOPS` of the running file.
- Full `build.py` 5.41 s. Free ROM: bank 6 159, bank 7 5195, bank 8 434.
- A scratch test ran 5 command files with the old and the new ROM, 2.6 s: a stray `ENDDO` in a
  called file, after a loop of its own, in a PROC, with no loop, and three files deep. The old ROM
  stopped with Syntax error in two of them. The new one runs all of them.
- Open: the repo test `DBDO` fails against its golden at the first line after `RUN XBASE.COM`. It
  was not run with the old ROM, so the cause is not known.

Before that (2026-12-25), `docs/TODO.md` item B15, built, tested, committed:

- `STOP_ON_ERROR` in `src/dos/SUBST.UXB` ends with `ARGS.FAIL` on `ERR_BAD_DRIVE`, as CHKDSK does.
- `SUBST.COM` 2016 to 2041 bytes. No ROM change.
- `build.py --only SUBST` 0.27 s.
- A scratch test ran 29 command lines with the old and the new SUBST, 3.2 s: the messages are the
  same, and only the exit codes with Invalid drive changed.

Before that (2026-12-25), `docs/TODO.md` item B14, built, tested, committed:

- `src/scom/VOL.UXB` prints a bad parameter's message through `BAD_LINE`, which is silent under
  `SILENT`. It reads the level itself: `ARGS.NUMBER` prints under `SILENT` too.
- `VOL.SCOM` 2092 to 1968 bytes. No ROM change.
- `build.py --only VOL` 0.50 s.
- A scratch test ran 19 command lines with the old and the new VOL, 3.4 s: the exit codes are the
  same, and only the lines with `SILENT` print less.

Before that (2026-12-24), `docs/TODO.md` items B12, B13 and B18, built, tested, committed:

- B18: `IS_SAME_FILE`, a new FUNCT in `src/bas/CMDSHELL.UXI`, and `COPY_FILE` calls it first and
  deletes the target when the copy does not give all its bytes. Before, `COPY A A` cut a file of
  2300 bytes to 1024 and printed 2 File(s) copied; on a card with no free cluster `COPY` left
  the partial target. After, File cannot be copied onto itself, the file unchanged, and no
  partial target. ROM bank 3 0 to 15 free, bank 4 14370 to 13925. `CMDSHELL.COM` 17949 to 18238
  bytes. XCOPY unchanged: it already refuses the same folder and checks the space.
- B13: path buffers of 255 characters in `VIEW.UXB`, `TED.UXB`, `EDIT.UXB`, and `CMDSHELL.UXI`; 80
  and 90 in `HELPED.UXB`. Before, TED and EDIT on an 87-character path opened and saved the file
  `LONGF`, VIEW gave File not found, HELPED cut `DOCS\README.TXT` to 12 characters, `COPY` made
  `LONGROOT.TX` and a script in a 116-character folder gave File not found. After, each works on
  the whole path. No ROM bytes. `EDIT.COM` 34659 to 34834, `TED.COM` 12180 to 12178, `VIEW.COM`
  6180 to 6178.
- B12: `GUI.MEMO_SAVE` in `lib/GUI.UXI` reads the count that `WRITE` left at `$04`. `GUIDEMO.COM`
  36509 to 36562 and `HELPED.COM` 14173 to 14226 bytes. FONTEDIT, SPRITEEDIT, THEMED and HELPED
  were run on a card with no free cluster: the committed versions before the fixes showed Saved
  and left a 0-byte file; the fixed ones show Cannot write. On a roomy card they save 2048, 160,
  15 and 5 bytes.
- Builds: `build.py` with no change 3.18 s, the baseline; B18 4.87 s; B13 11.44 s; B12 16.86 s,
  every GUI program recompiled.
- Tests ok: SHFILES 2.8 s, ROMERR 2.4 s, SHSCRIPT 2.9 s, SHSTEP 2.7 s, SHCALL 3.0 s, HELPED 3.3
  s, GUIMEMO 2.4 s, FONTIO 3.9 s, EDITSET 4.8 s, XCOPY 4.0 s. TED, VIEW, TEDBIG, THEMED and
  SHBOOT fail on their goldens, which have the old banner or the theme's color codes; TED, VIEW
  and EDIT print the same screens with the old and the new `.COM`. EDITBIG and EDIT stop at the
  5 s limit, 4.9 to 5.2 s with the old and the new `EDIT.COM`.
- Open: `UXC-HELP.md` and `GUI.PLAN.md` say `MEMO_SAVE` returns 0 or `MEMO_MISSING` when the file
  does not open.

Before that (2026-12-22), `docs/TODO.md` item B12, part 4 of 4, HELPED, built, tested,
committed with B13 and B18:

- `SAVE_TEXT` in `src/utils/helped/HELPED.UXB` checks the rename to `.BAK`. A failed rename shows
  Cannot rename to and returns, with nothing written. A `.BAK` file gets no backup.
- `HELPED.COM` 14026 to 14173 bytes. No ROM change.
- `build.py --only HELPED` 1.00 s.

Before that (2026-12-22), `docs/TODO.md` item B12, part 3 of 4, THEMED, built, not tested,
committed as `401665c`:

- `SAVE_THEME` in `src/utils/themed/THEMED.UXB` writes with `DOS.WRITE_FILE`. A short write
  closes the file, shows Cannot write and returns: `SAVED_COLORS` and `MESSAGE` stay.
- `THEMED.COM` 13420 to 13529 bytes. No ROM change.
- `build.py --only THEMED` 1.00 s.

Before that (2026-12-22), `docs/TODO.md` item B12, part 2 of 4, SPRITEEDIT, built, not tested,
committed as `dc2d9bd`:

- `src/utils/spriteedit/SPRITEEDIT.UXB`: `MOVE_FRAMES` is a FUNCT that writes with
  `DOS.WRITE_FILE` and returns 0 when a write comes short, else 1. Reads are unchecked as before.
- `SAVE_SHEET` writes the header with `DOS.WRITE_FILE`. A short header or frame write closes the
  file, shows Cannot write and returns: `CHANGED` stays set.
- The palette save does the same, without Palette saved.
- `SPRITEEDIT.COM` 32154 to 32384 bytes. No ROM change.
- `build.py --only SPRITEEDIT` 1.69 s.

Before that (2026-12-22), `docs/TODO.md` item B12, part 1 of 4, FONTEDIT, built, not tested,
committed as `f35575b`:

- `SAVE_FONT` in `src/utils/fontedit/FONTEDIT.UXB` writes with `DOS.WRITE_FILE`. A short write
  closes the file, shows Cannot write and returns: `CHANGED` stays set, the message stays.
- `FONTEDIT.COM` 24146 to 24289 bytes. No ROM change.
- `build.py --only FONTEDIT` 1.47 s.

Before that (2026-12-22), `docs/TODO.md` item B11, built, tested, committed as `983bde5`:

- `src/utils/zip/UNZIP.UXB` deletes `TARGET_NAME` after a write that fails in `WRITE_BLOCK`, a
  stored entry that ends early, invalid compressed data and a bad CRC. UNZIP's header says so.
- `UNZIP.COM` 14082 to 14153 bytes. No ROM change.
- `build.py --only UNZIP` 0.57 s.
- UNZIPX makes `CORRUPT.TXT` with a bad CRC, UNZIPD `KIND.TXT` and `SHORT.TXT` with invalid data.
  Neither test looks for the files after.
- UNZIPX ok 2.6 s, UNZIPD ok 2.6 s.
- A scratch test, deleted after, ran `UNZIP BADD`, `UNZIP BAD` and `DIR *.TXT` in 4.5 s: only
  `GOOD.TXT` stays.

Before that (2026-12-22), `docs/TODO.md` item B10, built, tested, committed as `e1b4b9b`:

- `WITH_EXTENSION` in `src/bank6/XBASE.UXB` looks for the dot after the last `\`.
- `FOLDER_LENGTH` moved from `ZIP.UXB` to `src/utils/zip/ZIPFILE.UXI`. UNZIP adds `.ZIP` when the
  part after the folder has no dot. UNZIP's header says so.
- `SAVE_TEXT` in `src/utils/helped/HELPED.UXB` cuts the backup's name at the last dot after the
  last `\`.
- Free ROM: bank 6 21, bank 7 5623, bank 8 125, total 5769; it was 5782, so 13 bytes. Bank 0
  5766. RAM unchanged.
- `build.py` 7.40 s.
- Scratch tests, deleted after: in XBASE `USE .\CLUB` and `USE SUB\..\CLUB` open `CLUB.DB`, 4.6 s;
  `UNZIP -l .\NEW` and `UNZIP -l DOCS\..\NEW` open `NEW.ZIP`, 4.5 s; HELPED with Backup saves
  `DOCS\..\NOTE` and puts the old text in `NOTE.BAK`, 4.6 s.
- ZIPS ok 3.1 s, ZIPDEF ok 2.7 s, UNZIPL ok 1.5 s, UNZIPX ok 2.3 s, UNZIPD ok 2.5 s, HELPED ok
  1.8 s.

Before that (2026-12-22), `docs/TODO.md` items B8 and B9, built, tested, committed as `5e1922c`
and `54cbf65`:

- B8: `FINISH` in `src/utils/zip/ZIP.UXB` renames the old archive to `LIST_NAME`, renames
  `TEMP_NAME` to the archive's name, then deletes `LIST_NAME`. A rename that fails gives the old
  archive its name back, deletes `TEMP_NAME` and ends ZIP with exit code 3. ZIP's header says so.
- B9: `CLEAR_OLD` in `src/dos/EDIT.UXB` renames the file to its `.BAK` name first. It deletes the
  old `.BAK` and renames again only when the rename fails with an error other than
  `ERR_NOT_FOUND`. `fat32_rename` looks for the source before the target.
- No ROM change. `build.py --only ZIP` 0.69 s, `--only EDIT` 1.99 s.
- ZIPS ok 2.9 s, ZIPDEF ok 2.5 s; ZIPS replaces an entry of `OLD.ZIP` and lists `*.$$$`.
  EDITSET, a stopped test, ok 2.8 s.
- A scratch test with `BAK=1`, 4.5 s, deleted after: a new `A.TXT` saved with `A.BAK` on the card
  leaves `A.BAK` as it was; the next save of `A.TXT` puts the old text in `A.BAK`.
- ZIP's failed renames are not tested.

Before that (2026-12-22), `docs/TODO.md` item B7, built, committed as `b5c0ac4`:

- `DEF_REFILL` in `src/utils/zip/ZIP.UXB` ends ZIP through `ABORT` with the error's message and
  exit code 3 when `DOS.READ_FILE` sets `DOS.ERROR`. ZIP's header says so. No ROM change.
- `build.py --only ZIP` 0.67 s.
- `tests/ZIPS.PY`, `ZIPDEF.PY`, `UNZIPL.PY`, `UNZIPX.PY` and `UNZIPD.PY` take the card's `sys`
  from `card/sys`; they named `build/sys`, which is gone.
- ZIPS ok 2.8 s, ZIPDEF ok 2.5 s, UNZIPL ok 1.4 s, UNZIPX ok 2.1 s, UNZIPD ok 2.3 s.
- The read error path is not tested: no test makes a read fail.

Before that (2026-12-22), `docs/TODO.md` items B6 and F8, built, tested, committed as `03da8b2`:

- The monitor has the command `Q`: `quit` in `src/asm/monitor.s` ends the running program through
  `exec_quit`, by break with code 0. With no program running it gives `^ Error`, one column right
  of the `Q`.
- `mon_stack`, a new KERNELZP byte, is S at the monitor's prompt. `monitor_cold`, the entry from
  `boot.s`, sets it to `$FF`. `monitor_brk` sets it to S at the BRK when `exec_depth` is not 0,
  and to `$FF` otherwise. `run` saves it on the stack around `API_EXEC`.
- `exec.s` exports `exec_quit`.
- Bank 0 +32 bytes, 5766 free. KZP 29 free. Other banks and RAM unchanged.
- `build.py` 1.77 s.
- A scratch test at the monitor, 4.5 s: `RUN` of a program that ends in BRK, then `Q`, 6 times,
  S the same each time; two such programs nested, then `RUN \CHILD.COM R`, then `Q` twice; `Q`
  with none running gives the error. The scratch files are deleted.
- EXEC ok 1.6 s, BREAK ok 1.1 s, SHBREAK ok 1.3 s, MONITOR ok 1.1 s.
- Not tested: `Q` and Ctrl+C at the monitor after a BRK in a child of the shell.
- PLAN, README and the monitor's help text do not name `Q` yet.

Before that (2026-12-22), `docs/TODO.md` item B5, built, committed as `373859b`:

- `rtc_get` in `src/asm/clock.s` returns carry set when the RTC does not answer, and carry clear
  with the value.
- `rtc_triple` tests its first read. On carry set, `rtc_absent` drops `rtc_triple`'s return
  address and returns `ERR_NOT_READY` to the caller of `api_gettime` or `api_getdate`.
- `rtc_last` returns `ERR_NOT_READY` when the last write of `api_settime` or `api_setdate` gets
  no answer. The earlier writes are not tested.
- `tools/api.py` and `docs/API.md` give error 21 for the four calls.
- Bank 0 code +11 bytes, 5798 free. Other banks and RAM unchanged.
- `build.py` 1.60 s.
- CLOCK ok 1.2 s. x16emu always has an RTC, so the error path is not tested.

Before that (2026-12-22), `docs/TODO.md` item B4, built, committed as `3eda2ea`:

- `exec_break` in `src/asm/exec.s` clears `con_cursor` before it echoes `^C`. `console.s` exports
  `con_cursor`.
- Bank 0 code +3 bytes, 5809 free. Other banks and RAM unchanged.
- `build.py` 1.56 s.
- BREAK ok 1.2 s, SHBREAK ok 1.3 s. No test reads the screen's color cells, so the inverted cell
  is not tested.
- With `con_cursor` left odd, the next `con_in` left one inverted cell and `con_cursor` even.

Before that (2026-12-22), `docs/TODO.md` items B1 and B2, built, tested, committed as `bd0b3cb`:

- B1: `src/bank6/XBASE.UXB` tests `DOS.ERROR <> 0 AND FAILED = 0` after a cmdlet `EXEC`.
- B2: `ASK_FIELDS` in `src/bank6/DB_CHANGE.UXI` clears `TARGET`; `DO_APPEND` no longer does.
- Free ROM: bank 6 284, bank 7 31, bank 8 5467, total 5782. It was 3242, 58 and 2475, total
  5775. Other banks and RAM unchanged.
- `build.py` 4.93 s.
- A scratch test on DBDOT's card with `sys/xbase/XBASE.STR` and `sys/xbase/FOO.CMD` added, 4.6 s.
  `FOO` with no `ROMSHELL.COM` prints "File not found"; before the fix it printed nothing.
  `COUNT TO N`, `GO 2`, `EDIT` takes 26 for `AGE`; before the fix it printed "Syntax error".
- DBEDIT, DBAPPEND and CMDLETS fail with and without the fix. The cards of the tests that use
  `tests/DBDOT.PY` have no `C:\sys\xbase\XBASE.STR`, and `RUN XBASE.COM` prints nothing. Their
  goldens carry the Beta 2 banner. CMDLETS is a stopped test.

Before that (2026-12-22), `docs/TODO.md` item B3, built, tested, committed as `e5c07d1`:

- `FOUND_DIRECTORY` in `src/dos/XCOPY.UXB` and `src/dos/TREE.UXB` skips only the names `.` and
  `..`. A directory whose name starts with a dot is walked.
- `TREE.COM` 3197 bytes, +26. `XCOPY.COM` 6072 bytes, +26. ROM unchanged.
- `build.py --only TREE XCOPY` 0.56 s, outer 742 ms.
- Tests ok: XCOPY 3.3 s, XCOPYS 2.9 s. A scratch run with the directories `.HID`, `.HID\IN` and
  `..X` showed all three in `TREE`, and `XCOPY -s` and `-e` copied them. No test in `tests` has a
  dot-named directory.
- `docs/TODO.md` is the to-do list from the code review of 2026-12-22. It is committed as `a083007`.

Before that (2026-12-16), `VOL`, built, not run, committed as `09f4759`:

- The bell's volume is the byte `BELL_LEVEL` at `$030B`, in `mem.inc`, out of the gate page's
  free bytes. `con_init` sets it to 63. `bell` in `console.s` ORs `BELL_SIDES`, `$C0`, onto it
  for the PSG volume register. ROM CODE +8 bytes.
- `src/scom/VOL.UXB` builds `card/sys/VOL.SCOM`, 2092 bytes. `VOL level`, 0 to 63, sets
  `BELL_LEVEL` and the registry key `VOLUME`. `VOL` alone sets `BELL_LEVEL` from `VOLUME`, or 63
  when the key is missing. It prints `Volume` and the level; `SILENT` prints nothing. It sets
  `P1$` to the level. A bad level or a third parameter gives exit code 4, a registry error 1.
- Not done: `VOL SILENT` in `card/startup.cmd` to restore the level at boot; `VOL` in the README's
  `C:\sys` row, PLAN and `HELP.HLP`.
- Build 1.61 s, outer 1878 ms.

Before that (2026-11-10), the review in `docs/REVIEW.md`, change 1:

- The release zip `release/6502DOS-0.1.3-beta3-win.zip` is built (2026-11-15), not committed, from `tools/build.py --release`, version 0.1.3 Beta 3 from `api.py`. No test ran before it. Build 3.88 s, outer 4071 ms, the baseline with `--release`.
- Review change 1 is done: steps a and b committed (`6285c15`); step c, the call-scoped zero page overlay at $E9 to $FF, tested by the user and not committed. Review change 2 step a, the variable-on-the-right fast path, tested by the user and not committed: `UXCBASIC/tpl/T-FLOW.ASM` has 16 records after `T_SUBW_C`, the `_V` forms of ADD and SUB and the `_C` and `_V` forms of AND, OR and XOR at both widths; `ex_fast_add` in `UXCBASIC/pyuxc/uxc_expr.py` takes `+`, `-`, `AND`, `OR` and `XOR` with a constant, an address or a variable of the operator's width on the right, through `ex_fast_ok`; the eight BYTE records are in `_Z_FROM_A`. Step b, the `INC`/`DEC` store peephole, built, not tested on the card, not committed: `T_INCW_V` is a new record before `T_DECW_V`; `emit` in `uxc_code.py` keeps the record before the last as `g.em_pid`, `g.em_pstart`, `g.em_pend`, `g.em_ps`, `g.em_pv` and `g.em_pfx`, and the fixup count at each record's start as `g.em_fx`; `sm_step` in `uxc_stmt.py`, called from `sm_store`, turns a load, an add or subtract of the constant 1 and the store of the same variable into `T_INCB_V`, `T_DECB_V`, `T_INCW_V` or `T_DECW_V`, and takes the store that let `ex_held` drop the load in place of the load; the code and the fixups go back to the load's start. `UXC.TPL.IDS` has 315 records. Review change 3, branch relaxation under `#REGION_SLOT`, built, not tested on the card, not committed: `br_relax` in `UXCBASIC/pyuxc/uxc_branch.py` no longer skips a program with regions; `rg_moved` in `uxc_ramreg.py`, called after `br_moved`, moves each pin of `g.rg_pins` with the cut, from its SUB's value after the cut. `br_around` still skips a program with regions: `rg_split` needs the JMP around each SUB of a region. The region programs are EDIT, XT and those that include `lib/GUI.UXI`: GUIDEMO, SPRITEEDIT, FONTEDIT, HELPED and THEMED. Every program recompiled; the card programs are 25,447 bytes smaller than `6285c15` in all, change 3 8,358 of them: `EDIT.COM` 1,734, `XT.COM` 1,827, `GUIDEMO.COM` 1,344, `SPRITEEDIT.COM` 1,221. `EDIT` passes, 4.8 s; it is a stopped test and fails at `6285c15` at the 5 s limit, the run ends in the editor's exit; on 2026-10-30 it took 2.6 s. `EDIT2`, also stopped, stops in the Save As step both with and without change 3. The DB tests fail at `6285c15` too: `XBASE.COM` run from ROM prints nothing; `DBAPPEND` was checked. An accidental run of the first 29 tests of the suite on 2026-11-10 showed it; 8 passed. Build 28.59 s, outer 28923 ms, a full recompile; not a baseline. Change 3 is card-tested. Review change 4, step a, built, not committed: `git gc` ran on 2026-11-10, `.git` 85 MB to 11 MB; the environment variable `EMU` is the path of `x16emu.exe` and `PYTHON` the path of `python.exe`, with the old paths as defaults, in `tools/build.py` (the folder of `EMU` for the release DLLs), `tools/tests.py`, `UXCBASIC/tests.py`, `tools/gui/buildgui.py`, `BUILD.BAT`, `RUNUXCTESTS.BAT`, `MKGUI.BAT`, `RUNCARD.BAT` and `RUNHOST.BAT`; `MSBASIC/Makefile` already took `PYTHON`. README says so. Step b, built, not committed: `tools/romspace.py` prints the free bytes of each ROM bank and RAM area and the change since the last build, run by `build.py` after the banks; banks 0, 1 and 5 and the kernel RAM areas come from `build/6502DOS.MAP` with `rom.cfg`, bank 2 from the new `build/MSBASIC.MAP` with `6502dos.cfg`, and banks 3, 4, 6, 7 and 8 from the `$FF` fill before `T_FAR` in `build/bankF/BANKn.BIN`; `build/space.json` holds the last build's segment sizes. On 2026-11-10: bank 0 6273 free, bank 1 2795, bank 2 2554, bank 3 103, bank 4 13317, bank 5 5533, bank 6 412, bank 7 992, bank 8 1031; KZP 30, GATERAM 3, REGMEM 26, KRAM 68, FATRAM 255. README lists it. Build 1.38 s, outer 1567 ms, nothing recompiled, the baseline. Left of change 4: step c, tracking the goldens, which the rule in memory forbids, so the user decides. Review change 5 step a, built, not committed: new `lib/ARGS.UXI`, namespace `ARGS` with `ENUM EXIT_CODE` (DONE 0, FAILED 1, CANCELLED 2, BAD_PARAMETER 4), the message CONSTs `MISSING$`, `INVALID_SWITCH$`, `INVALID$` and `TOO_MANY$`, `FAIL(code, text$)`, `HELP_SWITCH` as in `HELPSW.UXI`, `PARAMETER()` for the next slot that is not empty, `SWITCH(argument$, letters$)` and `NUMBER(text$)`. `HEAD.UXB` is the first user: it includes `ARGS.UXI` in place of `HELPSW.UXI`, its parameter errors give exit code 4 and a file that does not open 1, and it keeps its switch test and count parse inline. Measured on HEAD: `SWITCH` as a function costs 93 bytes more than the inline one-letter test and `NUMBER` 36 more than the inline parse; `PARAMETER` saves 16; `AS CONST` string parameters save 57; PRINT and END in place of `FAIL` with a function result saves 22. HEAD.COM 2491 to 2450 bytes. `SWITCH` and `NUMBER` have no user yet, so they are untested. Build 1.63 s, outer 1829 ms. Test HEAD ok 2.1 s. The rest of step a is committed (`3865a72`): TAIL, GREP, XCOPY, DELTREE, SUBST, TREE, CHKDSK, PUSHD and POPD (`DIRSTACK.UXI`), ZIP, UNZIP, MORE, VIEW, TED, HELPBAS, HELPXBASE, HELPED, HDIR, THEMED and XT include `ARGS.UXI`, and `lib/HELPSW.UXI` is gone. A bad parameter gives exit code 4 in each; GREP keeps 2 for a file that does not open and 1 for no line. `ARGS.SWITCH` read the string block at the wrong offsets: a string's block is the size byte, the length byte, then the text. PUSHD and POPD use `ARGS.SWITCH(ARGUMENT, "cl")`, ZIP `"r"` and UNZIP `"lod"`; the PUSHD test passes, the ZIP tests do not run, as `ZIPS.PY`, `UNZIPX.PY`, `UNZIPL.PY`, `ZIPDEF.PY` and `UNZIPD.PY` look for the folder `build/sys`, which is gone. The goldens of HELPSW, HELPSW3 and CHKDSK have exit code 4 where they had 1. Step b, committed (`fa58e9f`): `slots_fill` in `src/asm/exec.s`, called after `heap_exec`, sets P1$ to P9$ to the first 9 words of the command tail through `api_str_alloc`; a space ends a word, a `"` turns quoting on and off and is dropped, `""` leaves its slot empty, and `word_walk` walks a word once to count it and once to store it. `fill_slot` and `fill_mode` are new in `KERNELRAM`. The shell puts an argument that holds a space, or is empty, in quotes in the tail; it still sets P1$ to P9$ itself for a script. XT passes its run line as the tail and a file path in quotes, and its `SET_ARGUMENTS` and `CLEAR_ARGUMENTS` are gone; XBASE and `DB_DO.UXI` no longer set P1$; APPFROM reads its two names from P1$ and P2$. Bank 0 code +135 bytes, 6138 free; bank 3 +87, 16 free; bank 6 -302; bank 7 -43; KRAM 66 free. Build 13.79 s, outer 13953 ms. Tests ok: HELPSW 1.7 s, HELPSW3 2.5 s, PUSHD 4.2 s, PUSHDHLP 1.1 s, HEAD 1.8 s, TAIL 2.2 s, GREP 3.3 s, XCOPY 3.0 s, MORE 1.4 s, EXEC 1.1 s, SHSCRIPT 1.8 s, SHCALL 1.6 s. SHELL and CMDLETS fail at `3865a72` too, and TED, VIEW and CHKDSK at `6285c15`: SHELL stops after NOPE, CMDLETS after HELP, whose topic list now has REG, and TED and VIEW in their first screen; TED opens "MY NOTES.TXT" as one name. HELPSW2 fails on VIEW's help text, which its golden has without the theme line, and then on VIEW. API.md's `exec` entry and PLAN's Slots say so. Review change 6 step a, tested by the user and committed (`fa58e9f`): `src/dos/TEXTBUF.UXI` holds the gap buffer's constants and DIMs and the routines from `SELECT_PLACE` to `SHOW_PAGE`, taken from EDIT, and TED and EDIT include it where those routines were. A tab goes to the next multiple of `TAB_SIZE`; `SHOW_ROW` puts the text at `TEXT_TOP` and `LEFT_EDGE`, and blanks a row's rest with spaces when `BOXED` is 1, with `CLEAR_EOL$` when it is 0. TED declares `TEXT_TOP` 0, `LEFT_EDGE` 0, `BOXED` 0 and `TAB_SIZE` 8 as constants; EDIT declares `BOXED` 1. `TED.COM` 12131 bytes, +91; `EDIT.COM` 34624 bytes, +19; pyuxc does not fold an `IF` on constants. Build 3.63 s, outer 3800 ms. Constant IF cut, in pyuxc, tested by the user and committed: `ct_known` in `uxc_flow.py` logs, through `uxc_dead.dd_branch_add`, the code of each IF branch that a constant condition never runs, and `dd_strip` cuts it in the link step with the dead SUBs; `cn_jump` sets `g.cn_lone` when no AND or OR jump leaves the condition. A call only in a cut branch no longer keeps its SUB. A jump into a cut branch stops the compile with JUMP INTO A BRANCH LEFT OUT, at line 0; with the short branch log full nothing is cut. `rg_moved` drops a region pin in a cut. The result line adds `REMOVED n BRANCHES m BYTES`. New tests `CONSTIF` ok 1.3 s and `CONSTIF2`, an error test; `FLOWIF` ok 1.3 s. Of the compiler tests only FLOWIF changes, 1133 to 1120 bytes; of the 6502DOS programs only TED, 12131 to 12090 bytes, -41. Build 22.81 s outer, every program recompiled after the compiler change. Zero fold, in pyuxc, tested by the user and committed: `ex_binary` in `uxc_expr.py` drops the right side of `+`, `-`, `OR` and `XOR` when it is the constant 0, no wider than the left side, not a LONG, and signed only when the left side is. Of the compiler tests and 6502DOS programs only TED, 12090 to 12087 bytes, and XT, 42586 to 42478 bytes, change. Build 22.77 s, outer 22943 ms, every program recompiled. Doc batch, committed: the `exec` entry in `tools/api.py` and `docs/API.md`, PLAN's Slots, README's EMU, PYTHON, romspace.py and ARGS.UXI, and UXC-HELP's IF, LONG constants and Output on the IF cut and the zero fold. PLAN's entries of VIEW, TED, TREE, MORE, HEAD and GREP give exit code 4 for a bad parameter, and 1 for a file that does not open or a read error, except TED and GREP, which keep 2; PLAN's `STARTUP.CMD` entry says its slots hold the words of the shell's command tail. Review change 6 step b, option B, tested by the user and committed, the kernel part: `api_con_edit` in `src/asm/console.s` takes X = the count of 128-byte records of lines kept at r1, oldest first, each a length byte then the text. Up and Down recall them through `con_recall`, `con_line_at` and `con_erase`; Enter keeps the line through `con_keep` unless it is empty, over 127 characters or the same as the newest. Carry set on entry clears the line the last call returned, `con_shown` characters back from the cursor, and shows the buffer in its place; `con_back` then goes on. `con_back_x` steps the cursor back over a row end. New KRAM bytes `con_lines`, `con_back` and `con_shown`. `DOS.CON_EDIT` in `lib/DOS.UXI` sets X and carry to 0; the new `DOS.CON_PROMPT(LINE, KEPT, COUNT, AGAIN)` passes them. Bank 0 6138 to 5852 bytes free, -286; bank 3 16 to 6 and bank 6 714 to 704, the two `CON_EDIT` statements. Build 21.88 s, outer 22071 ms, every program recompiled. The shell part: the prompt loop in `src/bas/CMDSHELL.UXI` calls `DOS.CON_PROMPT(LINE_TEXT, AddrOf(HISTORY_LINES), HISTORY_SIZE, LINE_SHOWN)`; `HISTORY_LINES(1024)` is the 8 records in the shell's RAM, which `exec` saves with the shell, so the history no longer outlives the shell. `CLEAR_LINE`, `HISTORY_SLOT`, `RECALL_LINE`, `KEEP_LINE`, `PROMPT_COLUMN`, `HISTORY_FIRST`, `HISTORY_NEXT`, `HISTORY_BACK`, `KEY_UP` and `KEY_DOWN` are gone. VARBANK system descriptors 14 to 21 are unused. Bank 3 6 to 9 bytes free, bank 4 13317 to 13956. Build 3.12 s, outer 3293 ms. The XBASE part: `READ_COMMAND` in `src/bank6/DB_LINE.UXI` calls `DOS.CON_PROMPT(COMMAND_LINE, HISTORY_START, HISTORY_SIZE, AGAIN)`; `HISTORY_LINE`, `KEEP_LINE`, `RECALL_LINE`, `CLEAR_LINE`, `PROMPT_COLUMN` and `HISTORY_BACK` are gone. Bank 6 code +14, 690 free; bank 8 code -457, 1488 free. Build 3.51 s, outer 3689 ms. Committed (`06eb757`). Doc batch, not committed: the `con_edit` entry in `tools/api.py` and `docs/API.md` takes r1, X and carry; PLAN's `con_edit` row, section 3's descriptors 14 to 31 unused, section 8's command history for the shell and XBASE, and the open question on descriptors 14 to 31. Build 2.83 s, outer 3124 ms. Review change 6 step c, built, not tested, not committed: `src/dos/HELP.UXB` takes `-F file` as P1$ and P2$, the topic then in P3$; file is 128 characters at most and ends in HLP, its index the same name with IDX in place of HLP, and with no -F the file is `C:\sys\HELP.HLP`. P1$ -H or -? is the topic HELP; the read of the command tail at $0780 is gone. The topic list breaks before a name that would pass column 79, through `LIST_NAME`, so the CMDLETS golden changes. `HELPBAS.UXB` and `HELPXBASE.UXB` are stubs: after `ARGS.HELP_SWITCH` each runs `HELP.COM` in its folder with `-F`, its .HLP path and P1$, and ends with HELP's exit code, or prints the error and gives FAILED when HELP does not run. XBASE still runs `HELPXBASE.COM`. `tests/DBMOD.PY` puts `HELP.COM` on its card. `HELP.COM` 3989 to 4069 bytes, `HELPBAS.COM` 4441 to 1402, `HELPXBASE.COM` 4447 to 1406; ROM unchanged. Build 1.93 s, outer 2104 ms, the baseline. Doc batch to come: HELP.HLP's HELP, HELPBAS and HELPXBASE topics. The user tests HELPIDX, HELPBIDX, HELPDBIDX, HELPSW and DBMOD. Review change 6 step d, the theme reader, built, not tested, not committed: `lib/DOS.UXI` has `THEME_SIZE` 15, `THEME_STATUS` 12, `THEME_CONSOLE` 14, `THEME_PATH(NAME$)`, which gives `C:\sys\themes\NAME.GTH`, and `READ_THEME(PATH, COLORS)`, which reads up to 15 bytes to COLORS and returns the count, 0 with ERROR set when the file does not open. TED and VIEW take the theme only when the file has all 15 bytes; CONCOLOR gives exit code 2 when it has no CONSOLE byte, as before. Their own theme CONSTs and the `SEEK` in CONCOLOR are gone. `XTSET.UXI` builds its path and its `*.GTH` pattern with `THEME_PATH`. `GUI.THEME_FILE` stays: GUI.UXI does not include DOS.UXI. ROM unchanged. Build 22.45 s, outer 22615 ms, every program recompiled. `API.UXI` is dropped by the user's choice: `lib/DOS.UXI`'s generated block and the checklist comments in `CONS.UXI`, `GUI.UXI` and `KEYS.UXI` stand. Change 6 is done; 6c and 6d are committed, and HELP passed the user's test. The doc batch, built, not committed: `HELP.HLP`'s HELP topic gives `-F file`; PLAN's VIEW and TED notes name `DOS.READ_THEME` and a file shorter than 15 bytes, and THEMED's notes give 15 bytes and 15 roles. `build.py --only HELP` 0.01 s, outer 182 ms. TED and VIEW pass the user's test. Review change 7 step a, the call-graph partition, built, not tested, not committed: in `UXCBASIC/pyuxc/uxc_rombank.py`, `g.rb_part[t]` is the bank of SUB t in place of `g.rb_k` and `g.rb_k2`; `rb_choose` makes the tail split through `rb_tail`, then `rb_improve` runs 60000 steps of simulated annealing, seed 1, that move one SUB to another bank and score each move by its bytes plus `CROSS`, 1, for each call site that comes to cross banks; the counts `g.rb_rc`, `g.rb_cc` and `g.rb_in0` give each move's cost. `rb_cut_from` keeps a run's JMP around in the first bank while any SUB of the run stays there. XBASE: veneers 210 to 127, runtime copies 2040 to 1657 bytes, call sites across banks 673 to 375; bank 6 690 to 115 bytes free, bank 7 1035 to 1047, bank 8 1488 to 3015, +964 in all. ROMSHELL: call sites across banks 23 to 65; bank 3 9 to 10 free, bank 4 13956 to 14369, +414. Build 25.26 s, outer 25437 ms, every program recompiled. XBASE passes the user's test. Step b, the runtime in RAM, built, not tested, not committed, no new asm: in `uxc_rombank.py`, a code record that more than `RAM_COST` + 1 banks name, `RAM_COST` 1, so all three, is in the runtime in RAM. `rb_copy`, first in the startup work, emits a `T_LITCOPY` from the label `%RTS` to the array space; `rb_ram_choose`, after `rb_choose`, sets `g.rb_ram`, puts the records after the data records at `g.rb_ram_at`, grows `g.bs_n`, and sets the `T_LITCOPY`'s length and place and `T_TOP`'s value through `rb_bss_set` and `rb_const_set`. `rb_ram_place` emits the records at `%RTS` after the first bank's other runtime records and turns their SELF fixups into `K_SEC_BSS`; `rb_ram_address` gives each its RAM address once `g.lk_bss` is known; `rb_others` leaves them out of the later banks. `rb_holders` gives the banks that hold a copy of a record, and `rb_runtime` and `rb_improve`'s move cost use it; a byte gained by the runtime in RAM costs `RAM_COST` in the move's score. `uxc_link.py` keeps `T_TOP`'s fixups as `g.lk_top_fx` to `g.lk_top_fx_end`. XBASE: the runtime in RAM 909 bytes; bank 6 115 to 814 bytes free, bank 7 1047 to 4932, bank 8 3015 to 127, +1696 in all. ROMSHELL, two banks, has no runtime in RAM and does not change. Build 24.15 s, outer 24293 ms, every program recompiled. The user tests XBASE in ROM. EXIT replaces END, built, not tested, not committed: the shell's `CASE "EXIT"` in `CMDSHELL.UXI` ends a script, and at the prompt ends the shell; `BUILTIN_NAMES$` has EXIT for END. XBASE has `COMMAND.EXIT_WORD`, the same command as QUIT, in `SHORT_LIST$` and in `DB_LINE.UXI`'s command completion. `src/dos/HELP.HLP` has `:EXIT` for `:END`, `card/sys/xbase/HELPXBASE.HLP` has `:EXIT`, and the scripts in `tests/sd/SCRIPTS` end with EXIT. The local `tests/*.IN` type EXIT and their goldens show `C>EXIT`. ROMSHELL: bank 3 10 to 0 bytes free, bank 4 14369 to 14370. XBASE: bank 6 814 to 3242, bank 7 4932 to 58, bank 8 127 to 2475, -98 in all. Build 6.95 s. The user tests EXIT in the shell, in a script and from XBASE's !. Review change 8, measured, no code: XBASE has 128 veneers of 7 bytes, 896 bytes, and 362 call sites that cross banks, 303 JSRs and 59 JMPs. An inline-operand far call adds 3 bytes a JSR site, 909 bytes, and a JMP site still needs a veneer, so it saves no ROM. XBASE has 5775 bytes free in banks 6 to 8. Review change 9, measured, no code: `con_cursor`, `setdate` and `settime` take an input in Y, so Y dispatch changes their registers as well as their numbers. `con_out` is the hot call; behind Y dispatch it costs `ldy #n`, 2 bytes and 2 cycles a site, about 33 cycles of dispatch a character, and the caller's Y. No plan needs a 65th call. Change 9 is deferred until a call needs a slot; then `str`, `reg` and `abs` go behind Y dispatch first, 5 slots for about 64 bytes. Review change 10 step a, built, not tested, not committed: `sd_request` in `src/asm/sdcard.s` gives each sector a try and two retries, counted in the new KRAM byte `sd_tries`. It saves `sd_ptr+1` on the stack before each try and restores it after a failed one. After the third failure it returns `ERR_READ_FAULT` or `ERR_WRITE_FAULT` by the command in `sd_cmd`. Bank 0 code +19 bytes, 5833 free; KRAM 62 free. About 13 cycles more a sector. Build 2.97 s, outer 3295 ms. Step 10a2 is built and not tested: `sd_request` runs `sd_init` when `sd_ready` is 0, and three failed tries clear `sd_ready`. In `fat32glue.s` a failed sector read or write calls `unmount`, and a failed read also sets `sector_lba+3` to `$FF`, so the buffer holds no sector. The absread and abswrite path in `fat32dos.s` does not unmount. The build changed CODE +13 and B1CODE +10; bank 0 has 5820 bytes free and bank 1 has 2785. Steps 10a and 10a2 pass the user's read and write test in the emulator. The card change is not tested, since no real hardware is at hand. The other three items of change 10 need no code. `PSP_TOP` from the child's size is dropped: each UXCBASIC program stores its end page in `PSP_TOP` at startup through `T_TOP`, and a program's variables and arrays lie past its file end. The stack-only gate is dropped: it takes the gate from 45 bytes to about 67 with 3 bytes free in GATERAM, costs about 45 cycles more a call, and `JSRFAR` needs the same change. When `setvect` is written, the hook caller must save `gate_a`, `gate_x` and `gate_vector` before the hook and restore them after; that is about 24 bytes. `keep` stays as it is until `setvect` runs the hook with the kept bank selected. Steps 10a and 10a2 are committed. `hostfs.inc` stays in the shipping ROM, by the user's decision. The FAT sector buffer, steps c1 to c3, is committed (`c178a5b`) and passes the user's test of copy, delete and mkdir. `fat_buffer` at `$B800-$B9FF` of RAM bank 0 (`FATCACHERAM`, segment `FATCACHE`) holds FAT sectors only; `fat_lba` is its sector, and byte 3 is `$FF` for none. `load_fat_buffer`, `sync_fat_buffer` and `save_fat_buffer` in `fat32.s` read and write it; `sdcard_read_fat` and `sdcard_write_fat` are in `fat32glue.s`. `save_sector_buffer` writes one sector and has no FAT test. `allocate_cluster` sets `fat_dirty` and `fsinfo_dirty` and writes nothing: `next_sector` writes the mark and the link in one save when both are in one FAT sector, and `allocate_first_cluster` calls `sync_fat_buffer`. `fat32_close` writes the FS info sector when `fsinfo_dirty` is set; `unlink_cluster_chain` writes it as before. A directory that `fat32_rename` grows leaves `fsinfo_dirty` set until the next close. `mount` marks `fat_buffer` empty and clears `fat_dirty`; `unmount` clears `fsinfo_dirty`; `api_abswrite` marks `fat_buffer` empty. ROM bank 1 has 2682 bytes free and FATRAM 245. The build takes 1.35 s. Review change 11 is dropped: `INI.UXI` stays, by the user's decision. The review is closed; its status is at the end of `docs/REVIEW.md`. Changes 12 and 13 are not started, and change 9 is deferred. Next: test a card change on real hardware when it is at hand.

Before that (2026-11-04), `XBASE.COM`, `BROWSE` and cmdlets:

- Cmdlet step 4, `APPFROM.COM`, built, not tested, not committed: `src/utils/appfrom/APPFROM.UXB`, to `card/sys/xbase` through `XBASE_PROGRAMS` in `tools/build.py`. `APPFROM target source`, read from `P1$`, adds each record of source that is not deleted to the end of target; each name gets `.DB` when it has no extension. Each field of target takes the field of source with its name, by `MODSTRU`'s `COPY_RULE`s; a field with no match, or of another type, stays blank. A value that fails stops the copy and prints its record and field; the records added before it stay. It prints `n records added`. Exit 0, 1 for a name missing or one table named twice, 2 for a file error. Both tables closed first, and target's indexes need `REINDEX` after, in the contract and not checked. Names are compared as typed, so two spellings of one table copy until the card is full. The word `APPEND FROM` does not reach it: `APPEND` is internal. No ROM change. `APPFROM.COM` is 4,355 bytes. Build 1.62 s, outer 1763 ms. Next: the user tests; then step 5, `COPY TO` to `COPY.COM` with `P2$` set to the table in use, about 990 bytes of ROM saved; `PACK` and `ZAP` stay in ROM.

- The `dd_strip` bug is fixed, built, committed: `UXCBASIC/pyuxc/uxc_dead.py` calls `uxc_branch.br_offsets()` before `br_moved()`. A scratchpad program with a label, a SUB nothing calls, then `IF X < 3 THEN GOTO` the label, now branches to the label's `LDA`; before, the offset was the one from before the cut. The build recompiled every program and no file on the card changed. Build 19.27 s, outer 19425 ms; not a baseline. Next: the user's word, then the XT relog leak, proposed first.
- XT relog leak, step 1a, built, not tested, committed: freed tree nodes join a list at `FREE_NODES`, linked through `FIRST_CHILD`, in `XTTREE.UXI`. `TAKE_NODE` takes from it before `NODE_COUNT`. `FREE_BELOW` frees a branch's nodes; `FORGET_FOLDER` (Alt-R, a failed prune) and `DROP_TREE_ROW` (delete folder, prune) call it. Find's full-tree check also needs `FREE_NODES` empty. Records still stay as dead space. `XT.COM` 45063 bytes, +207. Build 3.25 s, outer 3399 ms.
- XT relog leak, step 1b, built, tested by the user, committed: `R` on the tree (`RELOG_KEY`, also `MKDIR`) frees the old children gone from disk. It sets `FREE_GONE` around `LOG_FOLDER`. `KNOWN_CHILD` sets `FLAG_SEEN` (4) on a child it finds. `DROP_UNSEEN`, after the read, unlinks and frees each old child without `FLAG_SEEN`, with `FREE_BELOW`, and clears `FLAG_SEEN` on the rest. It frees only when the read ends with `ERR_NO_MORE` or `ERR_NOT_FOUND`, and not for `FILES_ONLY`. The relogs of Jump (`WALK_PATH`), the F2 picker (`PICK_FOLDER`) and `SYNC_DEST` keep gone children: their callers hold node numbers, such as `START_NODE`, `PATH_OWNER` and `WIDE_TOP`, that a free could leave stale. `XT.COM` 45425 bytes, +362. Build 3.36 s, outer 3514 ms.
- XT arena compaction, step 2a, the groundwork, built, not tested, committed: a bank's link to the next arena bank is its last byte, `ARENA_END - 1`, in `ADD_FILE` and `NEXT_RECORD` of `XTFILE.UXI`. `RECORD_FREE` (4) marks a record that belongs to no folder. `DROP_RUN(NODE)`, in main RAM, sets it on every record of a logged folder's run, gone ones too. `FREE_NODE` calls it for a logged node and clears the node's flags; `FORGET_FOLDER` calls it for a logged node; `LOG_FOLDER` calls it after a relog of a logged folder's files, before `END_FILE_LOG`. `ARENA_HEAD`, set in `XT.UXB`, holds the chain's first bank. Nothing reads `RECORD_FREE` or `ARENA_HEAD` yet. `XT.COM` 45856 bytes, +431: region 5 +158 (5170 free), main RAM +273. Build 3.20 s, outer 3362 ms.
- XT arena compaction, step 2b, built, not tested, committed: `COMPACT_ARENA` and `MOVE_RUN_START`, in main RAM in `XTTREE.UXI` after `FILL_WIDE`. The compaction walks the chain from `ARENA_HEAD`, skips `RECORD_FREE` records, copies each live record down through `RECORD_COPY` (44 bytes), and at each moved run's start points the owner's extras, or `LOG_BANK`/`LOG_PLACE`, at the new place. It frees the banks past the last record, sets `ARENA_BANK`/`ARENA_PLACE`, and fills the index again (`FILL_WIDE`, or `FILL_FILES` of row 0's owner) with `FILE_CURSOR` and `FILE_TOP` kept. `ARENA_HOLES`, set by `DROP_RUN`, skips a compaction with nothing freed. `LOG_FOLDER` runs it when `ADD_FILE` returns 0, then tries `ADD_FILE` once more. Two supports: `ADD_FILE` sets `LOG_BANK`/`LOG_PLACE` at the run's first record, never at a bank's end mark; `LOG_FOLDER` sets `FLAG_LOGGED` after the read (`WAS_LOGGED` gone), so a first log's stale extras never match. `XT.COM` 47118 bytes, +1262: region 5 +14 (5156 free), main RAM +1248, over the 500-600 estimate. Build 3.24 s, outer 3410 ms. Next: the user tests 2a and 2b; then a shrink pass on `COMPACT_ARENA` if wanted.
- `docs/XFMGR.PLAN.md` now matches XT's code, not committed. It now names the prompts on rows 28 and 29 instead of the GUI dialogs, `C:\sys\xt\NAME.HIS` and the one ring instead of `C:\XT.HIS`, and the key aliases Ctrl-G, Ctrl-E and Ctrl-X. It also has `COPY_BANK`, 14 banks, `XT.COM` at 44856 bytes, F1 on `XT.HLP`, no clock, Find in the file window instead of `GUI.LISTBOX`, the prune refusals, the Esc stops, Alt-F10's keys and the `P1$` trap. The step sizes stay estimates. No build. Next: the user checks, then commits.
- Docs batch for beta 3, built and committed: the README says beta 3, version 0.1.3, has `## New in beta 3` with `DELTREE` and `SUBST`, the zip name `6502DOS-0.1.3-beta3-win.zip`, and both programs in the `C:\sys` row. PLAN has `DELTREE` and `SUBST` entries after `XCOPY`. The BASIC help path: the asm was already done in e2e3386, so `basic\HELPBAS.HLP` in the program's folder is now in PLAN, `HELP.HLP`'s `HELPBAS` topic, `HELPBAS.HLP`'s `HELP` topic, `MSBASIC/docs/keywords.md` and `MSBASIC/CLAUDE.md`. PLAN's to-do item on MSBASIC's `HELP` failing is gone. `card/sys/themes/GUI.F08` stays: it was deleted in `cf7a638` by mistake and is back. The examples of `FONT.UXB` and `FONTEDIT.UXB` now name `CP437.F08`. The build remade `HELP.IDX` and `HELPBAS.IDX`; `FONT.COM` and `FONTEDIT.COM` recompiled unchanged. Build 2.66 s, outer 2823 ms, the new baseline.
- `SUBST` host message, built, run by the user and committed: with host files, `STOP_ON_ERROR` in `src/dos/SUBST.UXB` prints "Host files do not support SUBST" for `ERR_BAD_FUNCTION`, the only error the kernel gives there. `card/sys/SUBST.COM` is 2092 bytes, 53 more. No ROM change. Build 1.52 s, outer 1679 ms; the baseline for a one-program build.
- `SUBST` step 2, the program, run by the user on the card and committed: `src/dos/SUBST.UXB` builds `card/sys/SUBST.COM`, 2039 bytes. `SUBST` lists the substituted drives as `E: => C:\DOCS`; `SUBST E: path` sets one, replacing an old one; `SUBST E: -d` removes one. It prints C: as the source because the card driver has one unit. Error 16 prints "Cannot change the current drive" in place of its kernel text. Exit codes are `ENUM OUTCOME`: 0 done, 1 a kernel error, 4 a bad parameter. `DOS.UXI` has `SET_SUBST` and `GET_SUBST`. Topic `:SUBST` is in `HELP.HLP`, after `:DELTREE`. `build/SD.IMG` rewritten. Build 19.70 s, outer 19852 ms, all programs recompiled for the changed `DOS.UXI`; not a baseline. Next: the user tests; the README gets beta 3, `DELTREE` and `SUBST` in the docs batch.
- `SUBST` step 1, the kernel, run by the user on the card and committed: call 60 `subst` in `tools/api.py`, `api_subst` in `src/asm/fat32dos.s`. Carry clear sets drive A (0 for A:) to the directory of the path at r0, or with an empty path makes it no drive; carry set copies that directory's path to r0. Only A:, B: and letters past the card's take it; the current drive gives error 16; host files give error 1. `DRIVES` is 8, A: to H:, and `DPB_SIZE` 16: `DPB_TOP` holds the cluster \ names, `DPB_TOP_LEN` the length of its path. `fat32_top` in `src/asm/fat32.s` is where a path starting with `/` starts; `cwd_set` sets it from the drive, and `cwd_root` copies it. `api_getcwd` drops the top's path and the `\` after it; `cwd_give` with Y = $FF gives the top's path for the get. `dir_find` is now shared by `api_chdir` and `api_subst`. Limits, in the contract: `..` in the top goes above it, `ioctl` and `absread` not supported, `rename` across drives gives error 17. It took 218 bytes of bank 1 (2,810 free), 96 of KERNELRAM (70 free), 4 of FATBSS (511 free). Build 19.57 s, outer 19750 ms, all programs recompiled for the new `api.inc`; not a baseline. Next: `SUBST.COM`, then `DOS.UXI`, `HELP.HLP` and the README.
- Beta 3, built and committed with `DELTREE`: `tools/api.py` VERSION is (0, 1, 3) and VERSION_LABEL "Beta 3"; `CMDSHELL.UXI`'s `VERSION` prints "Beta 3"; `card/startup.cmd` says v0.1.3. `host_probe` in `src/asm/hostfs.inc` now closes x16emu's channels 14 down to 0 after the first status read, as its comment says, 13 bytes of bank 1. `tools/build.py --card` rewrote `build/SD.IMG`. Build 3.48 s, outer 3658 ms. The release zip waits for the user's word. The README still says beta 2.
- `DELTREE`, built and committed; the user ran it and reports it good: `src/dos/DELTREE.UXB` builds `card/sys/DELTREE.COM`, 3483 bytes. `DELTREE path [-y]` deletes a directory and all below it, or a file. It asks first unless `-y`. It refuses the root and a directory that holds the drive's current directory. The walk keeps only the path, and starts a new search each pass, as `PRUNE_BRANCH` in `XTOPS.UXI` does. Exit codes are `ENUM OUTCOME`: 0 done, 1 a delete error such as a read-only file, 2 N or Esc, 4 a bad parameter. Topic `:DELTREE` is in `HELP.HLP`, after `:XCOPY`. `build/SD.IMG` rewritten. Build 1.95 s, outer 2116 ms, the new baseline. Next: `SUBST`, talked through first. The README needs `DELTREE` with the beta 3 docs batch.

- State: `main` is local only. Every `XBASE.COM` entry below is committed, through cmdlet steps 1 and 2 and `BROWSE` step B3, `INSTR`, `SET VALID`, `INLIST`, `POPUP`, `_` and the 240 line limit.
- `PROC name`, `ENDPROC` and `GOSUB name` are built and committed. The user ran `T.PRG`, with one `GOSUB`, then said commit. No report covers `RETURN` in a loop, nesting, `Proc not found` or the prompt's error. The code: `DO_GOSUB`, `DO_PROC`, `DO_RETURN` and `SKIP_LINE` in `DB_DO.UXI`, and the command chain in `XBASE.UXB`. A `GOSUB` pushes a frame on the `DO WHILE` stack, with `LOOP_IS_GOSUB` set, so the two share 8 levels. It reads its own file from the first line to `PROC name`, through the command loop, in `SKIP_KIND.PROC_SEARCH`. A name not found prints `Proc not found: NAME` and ends every file. A `PROC` line that runs skips to its `ENDPROC`. `ENDPROC`, and `RETURN` in a `PROC`, go back after the `GOSUB` and end the `DO WHILE`s since it. `RETURN` with no `GOSUB` ends the file, and a stray `ENDPROC` does the same. A `PROC` is not inside an `IF`, a `DO WHILE` or a `PROC`, stated in the contract and not checked. It has no parameters or locals. `AT_PROMPT`, `PUSH_FRAME` and `GO_TO_LINE` are new shared SUBs. It took 622 bytes of ROM against an estimate of 250 to 350, 40 of `XBASE.STR` and about 53 of low RAM. The next step agreed is to review `ON KEY` again.
- Ctrl+C does not end `XBASE.COM`, built and committed; the user ran it and reports it good: `DOS.STOP_KEY(DOS.STOP.OFF)` at the start of `XBASE.UXB`. Ctrl+C is key code 3 everywhere in `XBASE.COM`. `DOS.CON_LINE` and `EDIT_GET` drop it, read from the code. `WAIT` takes it as a key and `LASTKEY()` gives 3. A cmdlet or other program that `XBASE.COM` runs starts with Ctrl+C ending it, and the mode comes back when it ends. A command file that loops on a key cannot be ended with Ctrl+C. It took 29 bytes of bank 6 and no `XBASE.STR`. Free up to `K_FAR` is now 138 bytes in bank 6, 644 in bank 7 and 1,027 in bank 8, total 1,809. Build 3.44 s, outer 3602 ms, the new baseline.
- `BROWSE ... NOEDIT` is built and committed, and the user reports `T2.PRG` good: `NO_EDIT` in `DB_BROWSE.UXI`, set in `READ_SHOWN`. Ctrl+Enter acts as Enter, Ctrl+U does nothing, and the full-screen keys row leaves out the edit. It took 90 bytes of ROM, all in bank 8, 12 of `XBASE.STR` and 1 of low RAM. Free up to `K_FAR` is now 159 bytes in bank 6, 16 in bank 7 and 1160 in bank 8, total 1335. Build 3.48 s, outer 3635 ms, the new baseline.
- The release zip `release/6502DOS-0.1.1-beta2-win.zip` is built and committed, from `tools/build.py --release`, version 0.1.1 Beta 2 from `api.py`. It holds `MODSTRU.COM`. Build 3.15 s, outer 3397 ms, the new baseline.
- `&name` macros are built and committed, not yet run by the user: `EXPAND_MACROS` in `XBASE.UXB`, after `COMMAND_NUMBER`, called in the command loop after `REST = TRIM$(COMMAND_LINE)` when `SKIP_DEPTH` is 0 and the line has a `&`. Each `&name` of a text memory variable becomes its text, and a `.` right after the name goes too. An `&name` of no text variable stays as typed, so `? "R&D"` prints `R&D`. It applies in quoted text too. The text put in is not read again. `COMMAND_LINE` takes the expanded line, so `name = value`, the cmdlet lookup and the `Line n:` of an error see it; the history keeps the line as typed. A line past 240 characters prints `Text too long`, keeps `COMMAND_LINE` as typed and runs nothing. A macro that gives `IF`, `ENDIF`, `DO WHILE` or `ENDDO` is not counted while lines are skipped, in the contract and not checked. The SUB first went in `DB_MEM.UXI` and stopped the build with `PROGRAM TOO BIG FOR THREE ROM BANKS`. It took 549 bytes of ROM against an estimate of 150 to 250: 46 of bank 6 and 503 of bank 8, 3 of `XBASE.STR`, now 2,366, and no low RAM beyond its locals. Free up to `K_FAR` is now 115 bytes in bank 6, 317 in bank 7 and 141 in bank 8, total 573. Build 4.26 s, outer 4442 ms, the new baseline. `HELPXBASE.HLP` has the topic `MACROS`, and `VARIABLES` points to it. `DB.PLAN.md` has no macro entry yet.
- `MODSTRU.COM`, step 1 of `MODIFY STRUCTURE`, is built and committed at the user's "commit all". The user ran it and does not like it: `src/utils/modstru/MODSTRU.UXB`, to `card/sys/xbase` through `XBASE_PROGRAMS` in `tools/build.py`. It takes no ROM, and is 9,719 bytes on the card. `MODSTRU path` shows a page of the fields. Enter edits a field on the prompt row as `name,type,length,decimals`, by `CREATE`'s rules. Ins adds above the bar, Del removes, and the row past the last field adds at the end. Ctrl+W lists what is removed, cut and blanked, asks when anything is lost, writes `name.TMP`, renames the table to `name.BAK` and `name.TMP` to the table. `ORIGIN` keeps each field's source, so a rename keeps data, against `DB.PLAN.md`'s match by name, which is not yet changed. A number too long for its field stops the save and names the record and field. A number at new decimals goes through `FP.FIXED`, which rounds. Deleted records keep their mark. A table named `.TMP` or `.BAK` is refused. The table must be closed first and indexes need `REINDEX` after, in the contract and not checked. Step 2 is the `MODIFY STRUCTURE` forward, estimated at 100 bytes of ROM, and step 3 the docs. Neither is started. Build 2.01 s, outer 2193 ms, with no ROM program compiled.
- `BROWSE` on no records is built and committed, and the user reports it good: `DO_BROWSE` no longer stops with `Record out of range`. With no record from the current one on that meets `FILTER` and `SET DELETED`, it starts at `TOP_OF_ORDER`. With none at all, the page has the names and no rows, `PAGE_COUNT` is 0, `FLIP_PICKED` draws no bar, only Esc, Ctrl+W and a key `BOUND_PROC` knows act, Enter under `NOEDIT` does nothing, and the place past the last is current at the end. This also ends the Ctrl+Home and Ctrl+End trap of B4. It took 77 bytes of bank 8. Free up to `K_FAR` is now 161 bytes in bank 6, 317 in bank 7 and 644 in bank 8, total 1,122. Build 3.40 s, outer 3571 ms, the new baseline.
- The docs batch is in `DB.PLAN.md` and `HELPXBASE.HLP`, committed: `PROC`, `ENDPROC`, `GOSUB`, `ON KEY`, `NOEDIT`, `FREEZE`, `FIND`, field lists, Ctrl+C, the tab rule, comments and the free bytes. `### SBROWSE, planned` is gone. Every `HELPDB` in `HELPXBASE.HLP` now reads `HELPXBASE`.
- `BROWSE` is done, at the user's word, with the clauses `NOEDIT`, `FREEZE n` and `FIND`. There is no word `SBROWSE`, no `SB` and no `APPEND` clause, and the rest of this entry says how it got here. One `DO_BROWSE`, no fourth ROM bank: the user rules that out. The room comes first from refactoring banks 6 to 8, in asm only where UXCBASIC does not save enough. Step 2 is built and committed, and the user reports `T2.PRG` good: during an `ON KEY` `PROC`, `DO_BROWSE` skips `COPY_FRAME(30, 0)` and `{CLS}`, so the page stays on the screen, and the return draws it again. It took 26 bytes of bank 8. A `BROWSE` that a `PROC` runs overwrites the saved screen and clears `BROWSE_BACK`, so the first box's lines can stay at its end; this is a limit in the contract, read from the code, not run. Step 3 is built and committed, and the user reports `T2.PRG` good: the word `SBROWSE`, `SB`, with no key reading it yet, and `FREEZE n` on both words, in `READ_SHOWN`, `LAY_OUT_SHOWN`, `PICK_FIELD` and the new `DRAW_CELLS`, which replaces the loops of `DRAW_RECORD` and `DRAW_PAGE`. `CELL_LIMIT` is now set in `LAY_OUT_SHOWN`, to the columns left after the frozen fields; a wider field is cut and not edited, frozen or not. The frozen fields must fit with a column left, in the contract and not checked. `SHORT_WORDS$` and `LONG_WORDS$` are now `SHORT_LIST$` and `LONG_LIST$`, as the line reached the compiler's limit; `LONG_LIST$`'s line is at 254 characters, so the next long word needs a split. It took 114 bytes of ROM against an estimate of 330 to 560: 18 of bank 6 and 96 of bank 8, 16 of `XBASE.STR` and 2 of low RAM. Free up to `K_FAR` is now 172 bytes in bank 6, 644 in bank 7 and 1,635 in bank 8, total 2,451. Build 3.84 s, outer 4006 ms, the new baseline. Step 4 is built and committed, and the user reports it good: Ctrl+F with the `FIND` clause only, on `BROWSE` and `SBROWSE`, `CAN_FIND` set in `READ_SHOWN`, `FIND_IN_FIELD` in `DB_BROWSE.UXI`. Without the clause, Ctrl+F does nothing and the keys row leaves it out. No code reads `SB` until step 5. The clause took 39 bytes of bank 8, 6 of `XBASE.STR`, now 2,371, and 1 of low RAM. It asks on the names' row through `EDIT_GET`, from a GET it builds by hand in `GET_POOL`, blank at the start, at the user's word, so Enter cannot repeat a search. `FIND_TEXT` is now a local of `FIND_IN_FIELD`, which saved 21 bytes of ROM: 5 of bank 6 and 16 of bank 8. An empty text walks to the last record and beeps, as `INSTR` gives 0 for an empty text; read from the code, not run. Enter searches forward from the record after the picked one, in the picked field, in either case, with `REACH_FILTERED`, so `FILTER` and `SET DELETED` count. It does not wrap. No match beeps and the pick stays. Any other key that leaves the row cancels. A match on the page moves the pick, and one off it is drawn at the top. `RECNO()` does nothing. Esc cannot stop a search. The keys row gets `Ctrl+F find`. It took 613 bytes of ROM against an estimate of 300 to 500: 5 of bank 6 and 608 of bank 8, 22 of `XBASE.STR` and 75 of low RAM for `FIND_TEXT`, locals not measured. `GET_POOL(n)` in place of `ContentsAt(AT + n)` saved 156 of the first 769. Free up to `K_FAR`, with the Ctrl+C change, is now 143 bytes in bank 6, 644 in bank 7 and 1,004 in bank 8, total 1,791. Build 3.53 s, outer 3679 ms, the new baseline. The word `SBROWSE` and `SB` are gone at the user's word, built and committed, and the user reports `T2.PRG` good. An `APPEND` clause was built and removed at the user's word, with `BROWSE_DOWN` back as committed. With `NOEDIT`, Enter and Ctrl+Enter now end the `BROWSE` as Ctrl+W does, with the picked record current, built and committed, and the user reports `T2.PRG` good; the keys row does not list Enter. A field list, in `SET FIELDS TO` and `BROWSE FIELDS`, now takes `name:width` and a quoted column name, built and committed, and the user reports `card/source/xBASE/bugs/T2.PRG`, which holds the cases, good: `set fields to desc:20 "Description", status:1 "Status"`. The width cuts the values and the column name, and a field wider than it is not edited. The quoted text changes the column's name only. There is no word `AS`. The lists are in `SET_FIELD`, `SET_WIDTH` and `SET_ALIAS`, a `BROWSE`'s own at 64 in place of `BROWSE_FIELD`, and the names in `ALIAS_POOL`, 85 bytes a list. It took 583 bytes of ROM against an estimate of about 60 made for a width on `FIELDS` alone, and 452 of low RAM, locals not measured. Against the last commit this is 18 bytes off bank 6, 27 more in bank 8, 8 off `XBASE.STR`, and 1 of low RAM, before the field list change. `XBASE.STR` is now 2,363. `LONG_LIST$` is now 246 characters. Free up to `K_FAR` is now 161 bytes in bank 6, 317 in bank 7 and 721 in bank 8, total 1,199. Build 3.53 s, outer 3685 ms, the new baseline.
- The command words of `XBASE.UXB` are a table, built and committed: `COMMAND_NUMBER` looks `TOKEN` up in `SHORT_WORDS$` and `LONG_WORDS$` and gives an `ENUM COMMAND`, and an `ON CASE` jumps on it. It is the first `ON CASE` in a ROM program. It saved 1,256 bytes of ROM and took 75 of `XBASE.STR`, now 2,327. Free up to `K_FAR` is now 190 bytes in bank 6, 644 in bank 7 and 1,757 in bank 8, total 2,591, over the 1,785 that the top of the `SBROWSE` estimates needs. Build 3.48 s, outer 3636 ms, the new baseline.
- `ON KEY Fn GOSUB name` and `ON KEY Fn`, F1 to F10 only, are built and committed. The user reports it works. It took 724 bytes of ROM against an estimate of 250 to 400, 5 of `XBASE.STR` and about 114 of low RAM. The code: `DO_ON`, `BOUND_PROC`, `GOSUB_KEY`, `CALL_PROC` and `END_DO` in `DB_DO.UXI`, `DO_BROWSE` in `DB_BROWSE.UXI`, and the command chain in `XBASE.UXB`. A bound key ends the `BROWSE`, and the `PROC`'s `ENDPROC` runs the `BROWSE` line again through a frame with `LOOP_IS_GOSUB` set. `BROWSE_BACK` holds `DO_LINE + 1` of that line, so the next `BROWSE` on it keeps `PICKED_FIELD`, `FIRST_SHOWN`, the row by `BACK_UP` and the copy under the box. `KEY_PROCS` is 10 records of 11 bytes, a length and the text, since UXCBASIC has no string arrays.
- A tab in a command file reads as a space, built and committed: `READ_DO_LINE` in `DB_DO.UXI`. It applies in quoted text too. It took 9 bytes of bank 7.
- `rb_bank_size` in `UXCBASIC/pyuxc/uxc_rombank.py` is fixed and committed: with `#STRINGFILE` the first bank counts the path's length byte and text, not the strings. Before the fix, `XBASE.COM` left about 2,300 bytes of bank 6 unused and stopped with `PROGRAM TOO BIG FOR THREE ROM BANKS`. Only `XBASE.UXB` uses `#STRINGFILE`, and no other program's file on the card changed.
- `INSTR(text, part)` replaces the `$` operator, and works, as the user reports: `DB_FUNC.UXI`, `DB_EXPR.UXI`. It is the place from 1, 0 when absent or for an empty part. Two arguments exactly, both text. `"A" $ "B"` is now a `Syntax error`. Owed: `tests/DBLOGIC.IN` lines 5, 9, 14 and 21 with its golden.
- BEL sounds, built and committed: `bell` in `src/asm/console.s` plays 880 Hz on PSG voice 15 at volume 63 for about 98 ms, then sets the voice's volume to 0. An x16emu `-wav` recording of shell `BEEP` has one 98.1 ms tone, peak 4088 of 32767. Volume 32 for 49 ms peaked at 680, and the user heard nothing. The user confirmed the new beep sounds good. The wait is a counted loop, so it does not hang with interrupts off. Each BEL blocks for that time, and `TYPE` of a file with character 7 beeps. It took 56 bytes of bank 0, about 4972 free below `$FFA0`. Real hardware is not tried.
- A record that breaks `SET VALID` beeps, built and committed: `STORE_GETS` prints `CHR$(7)` and sets `FAILED` to `FAILURE.RULE_BROKEN`, a new `ENUM` in `XBASE.UXB`, with no message. `EDIT_CELL` shows nothing and waits for no key on it. `DO_READ` prints `Invalid value`. A broken rule or a file error still prints, and `BROWSE` waits for a key. It took 24 bytes of bank 8; `XBASE.STR` does not change.
- `SET VALID TO condition` is built and committed, and rejects as designed, as the user reports: `DO_SET` in `DB_INDEX.UXI`, `STORE_GETS` in `DB_SCREEN.UXI`, `MEETS_RULE` in `XBASE.UXB`, shared with `IN_FILTER`. One condition per area, at most 240 characters, in `VALID_RULE`, not stored in the `.DB`. `STORE_GETS` checks it after the GETs are stored and before `DB.WRITE_RECORD`, and the record is read again on a false condition. `BROWSE` and `READ` only; `REPLACE` and `APPEND` are not checked. `SET VALID TO` alone, `USE` and `CREATE` clear it. It took 195 bytes of ROM, 22 of `XBASE.STR` and 256 of low RAM for the two rules.
- `INLIST(list, text)` is built and committed: `APPLY_FUNCTION` in `DB_FUNC.UXI`, sharing `INSTR`'s branch. It is `.T.` when text, without trailing spaces, is an item of list, apart by `;`. A list that ends in `;` has a blank item. Two arguments exactly, both text. It took 171 bytes of ROM against an estimate of 30 to 60, and 8 of `XBASE.STR`. It ignores case, with `UCASE$` on both sides, for 16 bytes of bank 7. The record keeps the case that was typed, and `=` still matches case. A helper for the `;` joins cost 17 bytes more and was taken out.
- `POPUP(list, text)` is built and committed: `INLIST`'s match in `APPLY_FUNCTION`, with `POPUP_LIST` and `PICK_ITEM` in `DB_SCREEN.UXI`. `PICK_ITEM` also serves `MENU()`, whose box does not move. While `READ`'s `STORE_GETS` checks `VALID_RULE`, a miss on a field of the current area shows the list under that field's GET. The item picked goes in the field, cut to its length, and `POPUP` is `.T.`. Esc makes it `.F.`, and the record is rejected as usual. Elsewhere `POPUP` is plain `INLIST`. `RULE_FIELD` is the field read last since a function opened, so the list must not be the last field read, and the field must be text. It fires only on an edited cell. `BROWSE` keeps the box inside the page and draws the page again after it, and a list needs that room. `READ` leaves the box on the screen. It took 743 bytes of ROM against an estimate of about 300, 8 of `XBASE.STR` and 4 of low RAM for its variables, plus any change in locals, not measured.
- `POPUP` opens when a `BROWSE` cell is opened, built and committed: `EDIT_CELL` evaluates `VALID_RULE` with `LIST_FIELD` set to the cell's field before any edit, and only a `POPUP` on that field shows its list, hit or miss. The rule's result is ignored. An item picked goes through `READ_GET` and `STORE_GETS`, so the rule is checked again. `EDIT_CELL` calls `STORE_GETS(0, 0)`, which leaves `LIST_BOTTOM` 0, so that check shows no box: a miss on any field beeps, keeps the old value and draws the page again. A row with a bad value in another field rejects every edit until that field is fixed. A row with two bad fields cannot be fixed in `BROWSE` until `SET VALID TO` alone clears the rule. This took 16 bytes off bank 8. `POPUP_LIST` sets `LIST_SHOWN` to 2 for an item picked and 1 for Esc. Esc leaves the old value and draws the page again. A field with a `POPUP` cannot be typed into in `BROWSE`. A field without one edits as before, and each Ctrl+Enter evaluates the rule once, speed not measured. `READ` still shows the list on a miss only. The bar starts on the first item, not the current value. It took 205 bytes of ROM against an estimate of 90 to 130: 87 of bank 7, 118 of bank 8, and 1 of low RAM.
- A command file line that ends in a space and `_` joins the next, built and committed: `READ_DO_LINE` in `DB_DO.UXI`. The `_` goes, the space stays, and the next line loses its leading spaces. Joined lines count together toward the 240 characters of a line, and toward the 256 bytes of a `DO WHILE` line. An error names the last line joined. A comment that ends in a space and `_` joins the next line. The prompt has no joining. It took 173 bytes of ROM and 1 of low RAM.
- A line holds 240 characters, built and committed: `COMMAND_LINE`, `REST`, `FILTER`, `OTHER_FILTER`, `VALID_RULE`, `OTHER_VALID`, `LOCATE_LINE`, `KEPT_REST` and `KEPT_NAME` are `STRING * 240`, and `READ_DO_LINE` cuts at 240. The prompt takes 239, as `CON_EDIT` keeps a place for the CR, and Tab cuts at 239. `KEEP_LINE` does not keep a line over 127, as a history record holds 127, so Up does not recall it and `cmds.bin` does not change. A rule's text literals still share `TEXT_BUFFER`'s 254 characters, and `PUSH_TEXT` reports past that. Limit 255 is not usable: `CURSOR` is a `UBYTE`, and `READ_FIELD` adds 1 unchecked. It took 8 bytes of ROM in bank 8, and up to 1008 of low RAM, 224 of them the two locals, not measured.
- A date field's GET takes digits only, built and committed, not run: `READ_GET` gives a field of kind `D` the mask `DATE_MASK$`, `99999999`, when it has no `PICTURE`. It serves `@ ... GET` and `BROWSE`, not `EDIT` or `APPEND`. Delete still puts a space, so a date can be left blank. The value is not checked: month 99 passes. The check by cmdlet is planned, not built, in `DB.PLAN.md`, section Cmdlets. It took 16 bytes of ROM in bank 8 and 10 of `XBASE.STR`.
- Space: free up to `K_FAR` is 115 bytes in bank 6, 317 in bank 7 and 141 in bank 8, total 573. Low RAM ends at about `$47CA`, estimated from the size of `XBASE.STR` and the new variables. Build 18.73 s, outer 18879 ms, with every program rebuilt; 3.44 s, outer 3593 ms, the baseline with `XBASE.COM` compiled; 2.37 s, outer 2574 ms, with asm alone changed.
- `BROWSE`. Built and working: B1 draw and move, B2 `FIELDS`, `SET FIELDS TO`, `RECNO()` in a list, the window with `@`, `DOUBLE`, `TITLE` and `FOOTER`, `CENTER()`, `LASTKEY()`. Steps left, agreed, in order:
  - B3 is built and committed: Ctrl+Enter in `DO_BROWSE` starts an edit, seen as Enter with `MOD_CTRL` in `KEYMODS()`. `EDIT_CELL` in `DB_BROWSE.UXI` edits the picked cell as GET 0 with `READ_GET` and `EDIT_GET`. Esc ends the edit with the old value back and stays in `BROWSE`. Any other key that leaves the cell writes it with `STORE_GETS`, acts, and ends the edit. `GET_EDITED`, set by `EDIT_GET`, skips the write of an unchanged cell. `RECNO()` and a field wider than `CELL_LIMIT` are not edited. A wrong value shows its error on the names' row until a key, and the page is drawn again with the record unchanged. An edited record stays on its row until the page is drawn again. It took 382 bytes of ROM, all in bank 8. Outside an edit, Left and Right also move between fields, for 28 bytes of bank 8. In an edit they stay in the cell, and Ctrl+Left and Ctrl+Right leave it. `EDIT_GET` sets the row after it draws, as a text that ends in the last column leaves the cursor on the next row, for 17 bytes of bank 8. The footer drops `Up Down PgUp PgDn`, and `XBASE.STR` is 17 bytes shorter.
  - B4 is built, committed and works: Ctrl+U in `DO_BROWSE` deletes the picked record, or recalls it when it is deleted, writes it and draws its row again. In an edit, `EDIT_GET` returns key 21, and `EDIT_CELL` writes an edited cell first. A write error shows on the names' row until a key, and the page is drawn again. A marked record stays on its row until the page is drawn again, under `SET DELETED ON` too. In `READ`, Ctrl+U puts the cursor at the start of the same GET. The footer does not list Ctrl+U. It took 187 bytes of ROM, all in bank 8; `XBASE.STR` does not change.
  - B5, the docs, is done: `DB.PLAN.md`, `HELPXBASE.HLP`, `PLAN.md` and `UXC-HELP.md` have `BROWSE`, `SET FIELDS TO`, `SET DELETED`, `SET VALID`, `CLOSE`, `CENTER`, `LASTKEY`, `INSTR`, `INLIST`, `POPUP`, `_`, the date mask, the BEL and `STR.PADC`.
- Known limits of the window, in the contract and not checked: a box of `@ 0,0 TO 29,79` scrolls the screen, and a label too wide for its box gives a wild column.
- Cmdlets: `DB.PLAN.md`, section Cmdlets, holds the lookup, the kinds, the limits and steps 1 to 5. Step 1 is built and working, run by the user: the `.COM` and `.CMD` lookup, in the last `ELSE` of the command loop in `XBASE.UXB`, with `CMDLET_FOLDER$`. A `.CMD` runs through `C:\sys\ROMSHELL.COM -C`. It took 249 bytes of ROM and 40 of low RAM, against an estimate of 110 to 140 and about 30; the excess is not analyzed. Step 2 is built and working, as the user reports: the `.PRG` lookup and `ARGS`, in the `ERR_NOT_FOUND` branch, with `RUN_COMMAND_FILE` split out of `DO_DO` in `DB_DO.UXI`. It took 140 bytes of ROM and 6 of low RAM. Whether `MODIFY STRUCTURE` and `APPEND FROM` forward to a cmdlet is not decided; the proposal is no forward.
- One file opened twice, read from the code and not run. Real SD: `fat32_open` in `src/asm/fat32.s` has no check for the same file and no lock. Each context keeps its own position and a size copied at open, so a write through one is not seen by the other. HostFS: `host_open` has no check either, but with x16emu holding `BUGS.DB`, a Windows open with shared read and write was refused. A second open from inside the emulator is not tested. A failed read open there gives `File not found`. A child's inherited handle is one open file, and is safe.
- Traps for cmdlets: `USE`, `CREATE` and `COPY TO` refuse a table that is open, with "Table in use"; a cmdlet has no such check. A `.COM` cmdlet that rewrites an open table leaves XBASE's copy stale. The contract is `CLOSE` first, and nothing checks it.
- The ROM review of `XBASE.COM`. Rows 1 to 6 are done. The user has not picked from the rest: 7, the stack push as a `JSR`, 1377 bytes at 12 more cycles a push; 8, hot variables in zero page `$50` to `$7F`, `DIM AT ZP` not built; 9, one runtime copy in low RAM, up to 2136 bytes of ROM for about 1200 of RAM; 10, a command table in place of the `IS()` chain, estimate 400 to 600; 11, asm helpers `IS`, `IS_LETTER`, `COPY_BYTES`, `NAME_AT` and `NEXT_WORD`, estimate 300 to 400; 12, ROM bank 9, about 14 KB, where the compiler's limit is 3 banks. The 206 veneers take 1442 bytes.
- Left alone, each needs the user's word: `host_probe` sends no close at boot despite its comment, `src/asm/hostfs.inc`, about 10 bytes of asm; `tests/sd` has no `sys/xbase`; `pyuxc/README.md` has no row for `uxc_branch.py`; `HELPXBASE.HLP`'s `:HELP` says `C:\sys\HELPXBASE.COM` while the code uses the program's folder, not checked; the window took 1167 bytes against an estimate of 540, not analyzed.

Earlier entries, `XBASE.COM`. Their space figures are out of date:

- `SAVE SCREEN` and `RESTORE SCREEN` now take the console's 30 rows, in `DB_SCREEN.UXI`, with `DB.PLAN.md` and `HELPXBASE.HLP` changed to match. They work, as the user reports. A file is 4800 bytes. A 9600-byte file from before restores its first 30 rows.
- `BROWSE` step B1 is built, and the user finds it fine: `src/bank6/DB_BROWSE.UXI`, read-only, with draw, move, pan and the row shift. `FLIP_CELLS` is new in `DB_SCREEN.UXI`, and `BOTTOM_OF_ORDER` in `XBASE.UXB`. Build 2.97 s, outer 3207 ms, the new baseline.
- `BROWSE` step B2 works, as the user reports: `BROWSE FIELDS a, b`, with `READ_SHOWN` in `DB_BROWSE.UXI`. `FIELDS` shortens to 4 letters, an unknown or missing name gives "Field not found", and anything else gives "Syntax error". At most 32 names, stated in the contract and not checked. Build 2.98 s, outer 3129 ms, the new baseline.
- The short-branch pass works, as the user reports: `UXCBASIC/pyuxc/uxc_branch.py`, called from `lk_link` after `ds_strip`. A `T_Bxx` branch over a `JMP` becomes one branch when the target is in reach and in the same part of the code. It makes 792 jumps short in `XBASE.COM`, saving 2376 bytes. It changes every program the compiler builds, so the build rebuilt them all, and `card/` has new binaries. A program with `#REGION_SLOT` keeps its long jumps. A scratchpad check of the code before and after the pass finds every jump, branch, fixup and label on the same code in 249 sources. It compiles them and does not run them. `K_DD_MAX` is now 8192. Not yet in `pyuxc/README.md`'s module table. Build 18.21 s, outer 18374 ms, with every program rebuilt; 2.86 s stays the baseline for a build of `XBASE.COM` alone.
- The `CMP #0` drop works, as the user reports: `ex_z_set` in `uxc_expr.py`. `T_TSTB`, and `T_CMPB_C` with 0 for `=` and `<>`, are not emitted when the last record ended at `g.cb_n`, is in `_Z_FROM_A`, and no jump lands there. `g.em_end` in `emit` holds where the last record ended; `jp_here`, `jp_land` and `br_rewind` set it to -1. It drops 223 in `XBASE.COM`, 446 bytes of code. The drop is made at emit, so a program with `#REGION_SLOT` gets it too, and `XT.COM` and `EDIT.COM` change. A scratchpad check over the 42 `.UXB` files in `src` finds 2266 drops, each followed by `T_BNE`, `T_BEQ`, `T_ZTRUE` or `T_ZFALSE`. It compiles them and does not run them. Build 16.64 s, outer 16771 ms, with every program rebuilt.
- The tail call works, as the user reports: `em_rts` in `uxc_code.py`, called for each return in `uxc_sub.py`. A `T_JSR` that ended at `g.cb_n`, with no jump landing there, becomes a `JMP`, and no `RTS` follows. It drops 181 returns in `XBASE.COM`. `rb_label` and `rg_label` now take a `JMP` to a SUB across a bank or region to its veneer, so an `ASM` `JMP` to a SUB there no longer stops the link. `sm_label`, `DO`, `REPEAT`, `FOR`, each `CASE` and an `ASM` label now set `g.em_end` to -1. A scratchpad check over the 42 `.UXB` files in `src` finds 1226 dropped returns, none on a placed label or an open block's top. A small program's code keeps `JSR` and `RTS` after `END IF`, before a label and before a `DO` or `REPEAT`. It compiles them and does not run them. Build 16.85 s, outer 16985 ms, with every program rebuilt.
- The load drop works, as the user reports: `ex_held` in `uxc_expr.py`, called from `ex_load`. A `T_LDB_V` straight after a `T_STB_V` to the same variable, or a `T_LDW_V` after a `T_STW_V`, is not emitted when no jump lands between them. It drops 60 byte loads and 118 word loads in `XBASE.COM`. A `DIM ... AT` address keeps its load, as it can be a port. `ex_test`'s own `T_LDB_V` also stays. A scratchpad check over the 42 `.UXB` files in `src` finds 1403 drops, none followed by a record that starts with a branch on Z or N. A small program's code keeps the load for a port, before a label, for another variable and for `IF A`. `IF A = 0` drops the load and keeps its `CMP #0`. It compiles them and does not run them. Build 17.23 s, outer 17394 ms, with every program rebuilt.
- The `JMP` cut works, as the user reports: `br_around` in `uxc_branch.py`, called from `lk_link` after `br_relax`. A SUB straight after a SUB loses its `JMP` around, as a SUB never runs off its end. Each jump or label on that `JMP` goes where it went, so one `JMP` serves a run of SUBs. A `JMP` a logged short branch lands on stays. `rb_ranges` tells a SUB with no `JMP` by its value at the end of the SUB before it, and `g.rb_body` holds each value. A program with `#REGION_SLOT` or a full log keeps its `JMP`s. `br_relax` now calls `br_moved`, so `g.br_byte` holds true places for `br_around`. `XBASE.COM` keeps 1 of its 230 `JMP`s before the split, and the room lets bank 6 hold 118 SUBs, so it holds more than before. A scratchpad check over the 42 `.UXB` files in `src` finds each SUB before a cut ends in `RTS` or `JMP`, and no fixup or label left on a cut `JMP`. It compiles them and does not run them. Build 17.75 s, outer 17926 ms, with every program rebuilt.
- The `dd_strip` bug is fixed, committed: `dd_strip` now calls `br_offsets` before `br_moved`, so a backward `GOTO` compiled short across a SUB nothing calls gets its new offset. `rb_split` moving a SUB under a logged short branch looks the same from the code, untested, also with no hits.
- `#STRINGFILE "C:\sys\xbase\XBASE.STR"` works, as the user reports: `XBASE.UXB` names it, and `dd_stringfile_scan` in `uxc_dead.py` reads it into `g.lk_strfile`. `lk_strs_file` in `uxc_link.py` writes the 2059 bytes of literals to that name in `build/uxc`, and `tools/uxb.py` copies it to `card/sys/xbase/XBASE.STR`. The bank keeps the path, 23 bytes, at `%STRS`. `T_LITFILE`, 50 bytes, the size of `T_LITCOPY`, copies the path to `$0801`, opens the file, reads over the path and closes the file. The read is not checked, as the card is always there. Dumped from the built bank, the record has path `$F743`, `$0801` and count 2059. A run from `build/SD.IMG` needs `tools/build.py --card` first, to put the file on the image. `tests/sd` has no `sys/xbase`, so a test that runs XBASE has no strings.
- The load drop's bug is fixed, as the user reports: in `a9cac4c` a store to a parameter, which is at an offset in the called SUB's frame, let `ex_held` drop the load of a caller's local at the same offset. `SHOW_SPLASH` passed `@READ_AHEAD` as the count, and 13 KB of memory went to the screen. `sb_call_pass` in `uxc_sub.py` now sets `g.em_end` to -1 after the store. A headless run of each commit finds `f000e68`, `fd80071` and `d0d4b3b` good, and `a9cac4c` and `ca36e91` bad. 22 `.COM` and `.SCOM` files change. Build 17.68 s, outer 17821 ms, with every program rebuilt.
- The 75-byte run at `$FFAF` in each bank is a fixed gap, not room for code. The 6-byte stack push is inline 473 times. Bank 9 and up are not in the image.
- `SET FIELDS TO a, b` works, as the user reports: it adds to the area's list, and `SET FIELDS TO` alone clears it, as do `USE` and `CREATE`. A bad name adds none. A `BROWSE` alone shows the list, or every field when it is empty; `BROWSE FIELDS` overrides it for that browse. `SET_FIELD(64)` and `SET_FIELD_COUNT(2)` in `XBASE.UXB`, indexed by `AREA`, so `SWAP_AREA` has no copy. `READ_FIELD_LIST` in `DB_INDEX.UXI` is shared with `READ_SHOWN`. At most 32 names an area, stated in the contract and not checked, and a repeated name counts again. Not yet in `DB.PLAN.md` or `HELPXBASE.HLP`. Build 2.86 s, outer 3011 ms, the new baseline.
- `BROWSE` window and `RECNO()` are built, not run: `BROWSE [FIELDS ...] [@ r,c TO r,c] [DOUBLE] [TITLE expr] [FOOTER expr]`, clauses in any order, in `DB_BROWSE.UXI`. `READ_SHOWN` reads the clauses and sets the place, `COPY_FRAME` keeps the box's whole rows in the map's rows 30 to 59, and `SHOW_LABEL` prints a title or footer from its place in `REST`, so neither takes a string of RAM. A box is at least 5 rows by 19 columns, and does not end at row 29, column 79, stated in the contract and not checked. `RECNO()` is field number 0 in a list, from `READ_FIELD_LIST` in `DB_INDEX.UXI`, so `SET FIELDS TO` takes it too. A list shows the record's number only at `RECNO()`; `*` for a deleted record is one column at the left. A `BROWSE` with no list keeps the fixed number columns. `READ_FIELD_LIST` now stops after the last name, and `DO_SET` checks the line's end. Not yet in `DB.PLAN.md` or `HELPXBASE.HLP`. It took 1167 bytes of ROM, where 540 was estimated, and 39 of low RAM. Free up to `K_FAR` is now 2075 bytes in bank 6, 31 in bank 7 and 3757 in bank 8, total 5863. Low RAM ends at `$41F1`. Build 3.23 s, outer 3383 ms.
- Tab after `HELP` is built, not run: in `COMPLETE_WORD`, the word after `HELP` takes the command names, so `help bro` Tab gives `help BROWSE`. Words past it take files. The names are the 51 commands, not the help topics, so `RECNO` or `EXPRESSIONS` do not complete. `HELPXBASE.HLP` has no `BROWSE` topic yet (B5). It took 53 bytes of ROM and no low RAM. Free up to `K_FAR` is now 2075 bytes in bank 6, 31 in bank 7 and 3704 in bank 8, total 5810. Build 3.19 s, outer 3317 ms.
- `CLOSE` is built, not run: in the command chain of `XBASE.UXB`, `NEW_TABLE("")`, as `USE` alone does, so it closes the table and its indexes, clears the filter and the field list, and ends the LOCATE. It shortens to `CLOS`, words after it are ignored, and Tab completes it. It has a topic in `HELPXBASE.HLP` and is in the `TABLES` topic's list, not in `DB.PLAN.md`. It took 40 bytes of ROM and 13 of low RAM. Free up to `K_FAR` is now 2080 bytes in bank 6, 616 in bank 7 and 3074 in bank 8, total 5770. Low RAM ends at `$41FE`. Build 3.28 s, outer 3408 ms.
- `.NDX` is built, not run: `DO_INDEX` and `OPEN_INDEXES` in `DB_INDEX.UXI` add `.NDX` to an index name with no extension, as `HELPXBASE.HLP` and `DB.PLAN.md` say. `.IDX` stays the extension of the help indexes. `tools/db.py`, the `DB` tests, `UXC-HELP.md` and the D1 step in `DB.PLAN.md` still name `.IDX`; the code takes any name given with its extension. ROM and low RAM do not change. Build 3.45 s, outer 3598 ms, the new baseline.
- `CENTER(text, width)` works in a headless run at the dot prompt: it is `STR.PADC` in `lib/STR.UXI`, called from `APPLY_FUNCTION` in `DB_FUNC.UXI`, with the odd space after the text. A text of width characters or more comes back whole, a width over 82 gives "Number out of range", and one or three arguments give "Syntax error". `BROWSE`'s `TITLE` and `FOOTER` are centered, not yet run: `SHOW_LABEL` sets the column and does not call `STR.PADC`, as the spaces would wipe the box's line. `VALUE_TEXT` in `DB_EXPR.UXI` gives the length of a number or logical label, and `SHOW_VALUE` now prints it. The table's name and the keys, shown when `TITLE` or `FOOTER` is left out, stay at the left. The user reports it works. `HELPXBASE.HLP` has `BROWSE` and `CENTER` topics and `SET FIELDS TO`; `DB.PLAN.md` and `UXC-HELP.md` do not have them yet. It took 347 bytes of ROM and 23 of low RAM. Free up to `K_FAR` is now 2900 bytes in bank 6, 180 in bank 7 and 2343 in bank 8, total 5423. Low RAM ends at `$4215`. Build 3.45 s, outer 3576 ms.
- `LASTKEY()` works, as the user reports: `WAIT_FOR_KEY` in `DB_DO.UXI` keeps each key in `KEY_PRESSED`, and `BROWSE`, `READ`, `MENU()` and `WAIT` call it. `READ_FUNCTION` pushes the value, as `WAITKEY()` gives it, so Esc is 27 and Ctrl+W is 23. It is 0 before the first key. `ACCEPT`, `INPUT` and the prompt's line editor do not set it. `HELPXBASE.HLP` and `DB.PLAN.md` do not have it yet. It took 33 bytes of ROM and 10 of low RAM. Free up to `K_FAR` is now 2868 bytes in bank 6, 170 in bank 7 and 2352 in bank 8, total 5390. Low RAM ends at `$421F`. Build 3.32 s, outer 3460 ms, the new baseline.
- The dot prompt's line editor, agreed steps: L1 history, L2 Tab, L3 `*` and `//` comment lines. L1, L2 and L3 work, as the user reports: `src/bank6/DB_LINE.UXI`, with `C:\sys\xbase\cmds.bin` read at start and written at `QUIT`, and the lines at `$BB00` of the variables' bank, so `POOL_LIMIT` is `$BB00`. L2: first word the 51 xbase commands, later words files and folders, Shift+Tab back, no PATH programs, no quotes on names. Between Tabs, `REST` holds the word and `TEXT_BUFFER` the line. L3: a line that starts with `*` or `//` runs as an empty line, in the main loop of `XBASE.UXB`. Build 2.93 s, outer 3081 ms, the new baseline.
- `SET DELETED ON` and `OFF` work, as the user reports, and are in `HELPXBASE.HLP`, not in `DB.PLAN.md`: `SKIP_DELETED` in `XBASE.UXB`, checked in `IN_FILTER`, one flag for both areas, 0 at start. `SWAP_AREA` now swaps `DB.DELETED` with `OTHER_DELETED`, so `DELETED()` and `BROWSE`'s first `IN_FILTER` read the right area after `SELECT`. Build 3.06 s, outer 3237 ms, the new baseline.
- ROM space: bank 8's longest run of $FF is 546 bytes, bank 7 has 75 and bank 6 has 218. L1 took 1033 bytes, L2 1445, L3 73, `SET DELETED` 151, the `SWAP_AREA` fix 23, B2 219 and `SET FIELDS` 338, where 100 was estimated; the reason is not found. Low RAM: XBASE's data ends at `$4171`, below `K_TOP` `$9F00`, before the run-time library's variables.
- The commit "xbase: BROWSE, line editor, SET DELETED" holds the work above and is local only.

`XT.COM`, the file manager, plan `docs/XFMGR.PLAN.md`:

- X1 to X3 are in commit `18a0f66`, which is local only. X4 to X6 are not committed.
- A commit of X4 to X6 holds `src/utils/xt/*`, `card/source/xcbasic/XT/*` and `card/sys/XT.COM`.
  `README.md`, `docs/HANDOFF.md`, `docs/PLAN.md` and `tools/build.py` are also changed, and are
  not part of it.
- X4, sort and filespec: the user ran it, and it works.
- X5, tags: built. The user has not reported on it.
- X6, scopes: built. The user ran `Alt-F3`, and it works. The rest of the test list below has no
  report yet.
- Bottom-line prompts: built, not committed. The user has not reported on it. `ASK_TEXT`, `ASK_YES`
  and `TELL` in `XT.UXB` replace every `GUI.INPUTBOX`, `GUI.YESNO` and `GUI.MSGBOX` of XT. Row 28
  holds the label and the field, and row 29 the note and the answer keys. The field is
  `GUI.INPUT2`, so X9 can take Up and F2 from its ending key.
- X7, delete, rename and mkdir: written in `src/utils/xt/XTOPS.UXI`, region 7, with prompts on rows
  28 and 29 in place of the GUI dialogs the plan names. Built, not committed. The user reports `D`
  and `R` work, and `D`, `R` and `M` fail "in root". The user asked for XFMGR's messages at the
  root, so the tree's `D` and `R` on `C:\` now say `can't delete the drive root` and `can't rename
  the drive root`. The tree's `D` on an unlogged folder now says `folder not logged - log it first`
  before it asks. XFMGR has no such message. Both built, not run. `M` at the root works, as the user
  reports. The same build as X7 took the clock from the title,
  and made the filespec's default and empty answer `*.*`. The user reports both work.
- X8, copy and move: written in `src/utils/xt/XTOPS.UXI`, region 7, with an 8 KB read and write
  through a new bank, `COPY_BANK`. Built, not run, not committed. `C` and `M` act on the highlighted
  file in the file window. `Ctrl-C`, `Ctrl-O`, and `Ctrl-D` or `Ctrl-X` act on the tagged rows of the
  index, from either pane. `Ctrl-X` is beside the plan's `Ctrl-D`, as XFMGR2's comments say x16emu
  takes `Ctrl-D`. `ASK_KEY` and `NOTICE` are new in `XT.UXB`, `ASK_YES` calls `ASK_KEY`, and
  `ANSWER_COLUMN` went from 60 to 58 so `Yes [No] All Skip all` fits. `TRIM_GO_PATH` came out of
  `JUMP_KEY`. A tagged file that the filespec hides stays, though the title counts it. A copy gets
  today's date, as `DOS.UXI` has no wrapper for `API_FILETIME`. The path answer is from `C:\` only.
- X9, history and the folder picker: written in the new `src/utils/xt/XTHIST.UXI` and in `XTOPS.UXI`,
  region 8. Built, not run, not committed. `X8` has no report either. In a prompt for text, `Up` lists
  the prompt's last 8 answers in a box above the menu, newest at its foot. Each prompt has a file in
  `C:\sys\xt`: `COPYMOVE`, `JUMP`, `MKDIR`, `RENAME`, `TAG` and `FILESPEC`, each `.HIS`. The first save
  makes the folder. An answer over 64 characters is not kept. `F2` in the copy and move prompt points at
  a folder in the tree's pane, and `Enter` puts its path in the field. `ASK_TEXT` returns an `ASK_END`.
  `SHOW_TREE_CURSOR` came out of `MOVE_TREE_CURSOR`, and `TREE_SPOT_FOR` out of `TREE_KEY`. The plan
  now names the history files and the one ring.
- `GUI.LISTBOX` costs about 9 KB, as it brings back the form code that the compile now removes: the
  first X9 build was 42926 bytes. X11's plan names `GUI.LISTBOX`, and `PICK_HISTORY` is the cheap shape.
- X10, prune: written in `XTOPS.UXI`, region 8. Built, not run, not committed. `Alt-P` in the tree asks
  for the word `prune`, exact and in lower case, in a prompt with no history, as XFMGR's has none. The
  walk reads the disk, so a folder that is not logged prunes too. `GO_PATH` is its only state: each pass
  takes the folder's first name, then goes in, deletes a file, or removes the folder and goes up. The
  root is refused. A branch that holds C:'s current directory is refused before anything goes, which the
  plan does not name. An error stops the walk and the tree forgets the folder until it is logged again.
  A read-only file that the DOS refuses is such an error. `C:\sys` can be pruned. `DROP_TREE_ROW` came
  out of `DELETE_FOLDER`, and `FORGET_FOLDER` out of `RELEASE_KEY`.
- X11, find: written in the new `src/utils/xt/XTFIND.UXI`, region 8. Built, not run, not committed.
  `Ctrl-F` or `Ctrl-G` asks for a filespec of up to 12 characters, with its history in `FIND.HIS`.
  `Ctrl-G` is beside the plan's `Ctrl-F`, as XFMGR2's notes say x16emu takes `Ctrl-F`. The list is the
  whole-screen file window in place of the plan's `GUI.LISTBOX`, so the file keys work on the hits and
  the title shows each hit's folder. The list takes the filespec, and every logged file that matches
  shows, including one logged before and gone from the disk since. `Enter` there goes to the file in
  the two panes and keeps that filespec. Leaving another way brings the old filespec back. The walk
  keeps only `GO_PATH`. It logs and expands the folders above a hit too, so they are logged whole. It
  does not read a logged folder again, so a subfolder made outside XT since its parent was logged is
  missed until a relog. `Esc` stops the walk, which the plan does not name. A full tree stops it with
  a message. `HIGHLIGHT_NODE` now expands the folders above its node, which took that loop out of
  `PICK_FOLDER`. `SET_FILESPEC` came out of `ASK_FILESPEC`.
- X12, search tagged: `SEARCH_KEY` in `XTFIND.UXI`, region 8, and `SCAN_FILE` in low RAM, as it reads
  `COPY_BANK` at `$A000`. Built, not run, not committed. `Ctrl-S` or `Ctrl-E` asks for a text of up to
  32 characters, with its history in `SEARCH.HIS`. `Ctrl-E` is XFMGR's key for x16emu, which takes
  `Ctrl-S`. The scan reads 1 KB at a time and keeps the last bytes for the next block. Only A to Z fold.
  The highlight walks the tagged files, stays on the last one reached, and the title's count falls.
  `Esc` stops, which the plan does not name, and the files not reached stay tagged. A file that cannot
  be read stays tagged. The end shows `Found in n file(s)`, with the last error when one failed, as the
  other batches do. XFMGR has no such message.
- X13, the children: `XTRUN.UXI`, region 9, and `HEAP.UXI` now included. Built, not run, not committed.
  `V` runs `VIEW.COM` and `E` runs `EDIT.COM` from `DOS.PROGRAM_FOLDER()` on the highlighted file. Both
  read their file from `P1$`, which only the shell sets, so XT sets `P1$` to `P9$` as well as the tail.
  `F1` now sets `P1$` to `XT` for the same reason. `Alt-X` takes `.COM` only, asks for parameters with
  their history in `RUN.HIS`, splits them as the shell does, changes to the file's folder, runs it, and
  waits for a key, which the plan does not name. `XT` keeps `C:`'s folder and the current drive at start,
  and brings them back after each child, so `Q` needs no change of folder. `Alt-Q` asks first, as `Q`
  does, and leaves in the folder the title names. Each child clears the screen first and repaints after.
  An exec error or a non-zero exit code shows a message. The file window keeps its records until
  `Alt-F3`, so an edited file's size stays old. `Alt-X` shows on the Alt menu's second row.
- X14, view tagged: `VIEW_TAGS_KEY` in region 9. Built, not run, not committed. `Ctrl-V` runs `VIEW.COM` on
  each tagged file in turn, from either pane. `Q` or `Esc` in VIEW goes to the next file, and nothing else
  ends the walk early. An exec error or a non-zero exit code stops it and shows a message, which the plan
  does not name. VIEW gives 1 with no file and 2 when it cannot open one. The highlight stays on the last
  file viewed, so a stop shows which file. It has no `Ctrl-L` alias: the user's emulator passes `Ctrl-V`.
- X15, settings and help: new `XTSET.UXI`, and `INI.UXI`, both in region 9. Built, not run, not committed.
  `Alt-F10` uses rows 28 and 29, not the plan's dialog: `T` picks the next `.GTH` of `C:\sys\themes`, which
  shows at once; `S` picks the next sort, which runs at the end; `Enter` saves `THEME` and `SORT` in `[XT]`
  of `C:\6502DOS.INI`; `Esc` brings the old ones back. With no `THEME` in `[XT]`, the registry key names it.
  `A` works in both panes and shows the DOS version, as XT has none of its own, the free banks and the free
  KB, under a `Reading the disk` message. `RUN_HELP` moved to region 9. It clears the screen and waits for a
  key, as HELP does not page and XT repainted over the topic. `HELP.HLP` gains `XT`, 20 lines. PLAN and
  `README.md` gain XT.
- `F1`, after X15: the user asked for it to run `VIEW`, as XFMGR's `F1` opened its help in its viewer. It runs
  `VIEW.COM` on the new `XT.HLP` from `DOS.PROGRAM_FOLDER()`, and no longer waits for a key. `src/dos/XT.HLP`
  copies to `card/sys`, 168 lines, 8.6 KB, from `xfmgr.hlp` without BMX, WAV, ZSM, syntax colors, hex, the
  emulator table and the installer. `HELP XT` and `-H` still give the short topic. Built, not run, not
  committed. XFMGR's clear history setting is not in `Alt-F10`.
- `XT.COM` is 45828 bytes. `F1`'s change added 77: 69 in region 9 and 8 in low RAM. X15 added 3021 bytes
  against a planned 600: 2451 in the regions and 570 in low RAM. X14 added 294 bytes against a planned 200: 246 in region 9 and 48 in low RAM.
  X13 added 2316 bytes against a planned 1000: 1279 in region 9 and 1037 in low
  RAM, which holds `HEAP.UXI`'s calls. X12 added 1346 bytes against a planned 600: 754 in low RAM and 602
  in region 8. X11 added 1306 bytes against a planned 1000, and took the file past `$9EFF` for the first time, so
  its start now reads the rest with `exec_rest`. X10 added 1528 bytes against a planned 700. X9 added
  3566 bytes against a planned 1500. X8 added 5145 bytes against a planned 2500. Region 5 has 5790
  bytes free, 6 has 5072, 7 has 1568, 8 has 4056, and 9 has 3853. Last build, which changed only `XT.HLP`: ROM
  1.45 s, outer 1634 ms. Last that compiled XT: XT 2.0 s, ROM 3.53 s, outer 3713 ms.
- Build baseline: XT alone 2.70 s, outer 2834 ms.
- XT declares 2127 names. pyuxc's limit is now 4080: `K_SYM_BANKS` 16 and `K_SY_MAX` 4080 in
  `UXCBASIC/pyuxc/uxc_defs.py`, with the help and docs under `UXCBASIC` changed to match. The commit
  "xbase: BROWSE, line editor, SET DELETED" holds those files, as `XBASE.UXB` needs the limit too.
- X9's history files go in `C:\sys\xt`. XT makes the folder at the first save.
- A file rename to a longer name reads the folder's files again, which clears their tags, as in
  XFMGR2. A shorter or equal name keeps them. A deleted file's record stays in the run with the
  `RECORD_GONE` flag.
- X6 added 2384 bytes against a planned 1200. The split between low RAM and the regions is not
  measured.
- Shell `COLOR foreground[,background]`: with no background, the current background stays. Built
  in `CMDSHELL.UXI`. The user has not reported on it.
- Shell `IF condition [THEN] [statement]`: `THEN` is optional. Built in `CMDSHELL.UXI`. The user
  has not reported on it.
- `HELP.HLP` and PLAN §8 cover both changes. The commit "shell: optional COLOR background and
  optional IF THEN" holds them and `card/startup.cmd`, and is local only.
- `TED.COM` reads REG `THEME`: the text takes the `CONSOLE` color, the status row `STATUS`. With
  no theme file, the text keeps the console's color and the status row is black on light grey.
  The console's color comes back at the end. Commit `7a5dc57` holds it, and is local only.
- `VIEW.COM` reads REG `THEME` the same way: the text takes `CONSOLE`, the footer and its `Find:`
  prompt `STATUS`. `VIEW.COM` is 6902 bytes, 381 more. `HELP.HLP` and PLAN §8 cover TED and VIEW. The
  commit "view: colors from the THEME registry key" holds them, and is local only. The user has not
  reported on it.
- The last build that recompiled every program, as pyuxc had changed, took 15.33 s by `build.py` and
  15477 ms by the outer timer. That is the baseline for a full build. The last build that compiled
  `TED.COM` alone took 1.66 s and 1862 ms, the last that compiled `XT.COM` alone 2.51 s and 2677 ms,
  the last that compiled `CMDSHELL.COM` alone 2.46 s and 2579 ms, and the last that compiled
  `VIEW.COM` alone 1.60 s and 1815 ms.
- The X6 test list:
  - Start XT from a subfolder, and press `Enter` on an unlogged folder. `LOG_FOLDER` was
    rewritten, so both need a retest.
  - `S`, `G`: all logged files, in the full width with a time column. The title path follows the
    row.
  - `B`: the branch from the tree cursor. A branch with no match gives the message and keeps the
    two panes.
  - `Esc`, `Tab`, `Enter`, `Left` each return to the two panes.
  - In the wide list: `T`, `U`, `Ctrl-T`, `Ctrl-U`, `Ctrl-N`, `Ctrl-W`, `Alt-S`, `F`. `F` with no
    match returns to the two panes.
  - `Alt-R`: a logged folder shows "(Enter to log)". An unlogged folder gives a message.
  - `Alt-J`: `sys\themes`, `C:\sys`, `\sys\`. `sys\nope` stops at `sys` with "No such folder".
- Known limits of X6:
  - `Alt-R` frees nothing. Dead records and nodes stay, and the tree cap of 254 counts dead nodes.
  - `Alt-F3` keeps deleted folders in the tree. Repeated relogs leak records until "No free RAM
    bank".
  - `Alt-J` takes a path on `C:` only, in a 64-character field.
- Open:
  - The file-pane menu lists `V`, `E`, `C`, `M`, `R`, `D`, which do nothing until later steps.
  - The sort time at 2048 rows is not measured.
  - The user saw pauses of a second or two while holding an arrow key, in XT, TED and Notepad, so
    XT is not the cause. The cause is not known.

Resume here (2026-10-30), the card and themes:

- `card/` is the whole card and the only copy of `C:`. Git tracks it, less its empty folders and
  `card/sys/temp`. `RUNHOST.BAT` runs on it with `-fsroot card`. `build.py --card` writes
  `build/SD.IMG` from it, and `RUNCARD.BAT` boots that image. Entries below that name
  `pull_card`, `SD.SUM`, `build/sys` or `build/source` describe the old flow.
- The new `tools/build.py` has not run in a real build. Only `make_card` ran, on a copy of `card`.
  A build writes its programs into the tracked `card/`.
- `build/sys.unused` and `build/source.unused` are the old output folders, kept unused.
- `startup.cmd` reads REG `THEME` and sets the console color through the commandlet `CONCOLOR`.
  `card/sys/themes` holds `DARK.GTH`, `GRAY.GTH` and `LIGHT.GTH`, 15 bytes each.
- Open, each on the user's word:
  - The SHADOW role in `DRAW_SHADOW`.
  - The GUI SUB reads REG `THEME`.
  - Goldens for `THEMED`, `GUITHEME` and `GUISHADOW`.
  - `GUIDEMO.UXB` line 613 loads `sys\themes\CUSTOM-LIGHT.GTH`, which does not exist.
  - `card/Utils` still holds `CUSTOM-DARK.GTH`, `CUSTOM-GRAY.GTH` and `CUSTOM-LIGHT.GTH`.
  - `card/6502DOS.INI` still has `THEME=GRAY`.

Resume here (2026-10-28): DB, item 11, A2c3 done: the compares, `$`, `.AND.`, `.OR.`,
`.NOT.` and the logical type in `DB.COM`, test `DBLOGIC` (item 11, A2c3, below). ENUM step done:
`DB.FIELD_TYPE` returns `ENUM DB.FIELD_KIND`; `DB.COM`'s codes are ENUMs (below). A2c4a
done: `RECNO()`, `EOF()`, `BOF()`, `DELETED()`, test `DBFUNC` (below). A2c4b done: calls
with arguments, `LEN()`, `UPPER()` (below). A2c4c done: `TRIM()`, `VAL()`, `INT()`
(below). A2c4d done: `STR()`, `SUBSTR()` (below). A2c4e done: `DATE()`, `FILE()` (below).
A2d done: `STORE`, `=`, `RELEASE`, `DISPLAY MEMORY`, test `DBMEM` (below). The user tested
`DB.COM` by hand, 2026-10-29: fine. Size review 1 done: `DB.COM` 16147 to 15368 bytes, 779
saved. The compares by their opposites (48), `SKIP` in UWORD, not LONG (168), `APPLY_FUNCTION`
cuts the text argument once and pushes the result (481, a 255-byte local), `$` through `TEXT_OF`
(82). Tried, worse: the slot loops by address, the blank field by `STR.PADR`. Tests `DBDOT`,
`DBFUNC`, `DBLOGIC`, `DBEXPR`, `DBMEM` ok. The tool: a scratchpad script that hooks
`sb_sub`/`sb_endsub` for each SUB's code bytes. Largest now: `APPLY_OPERATOR`, `EVALUATE`,
`APPLY_FUNCTION`, `ASSIGN`, `READ_NAME`. Decided 2026-10-29 (the user): the program takes ROM
banks 6 to 8, 48 KB; the ROM has 32 banks. `card/TEST` holds DBDOT's
`CLUB.DB` and `EMPTY.DB`, so `build/SD.IMG` has them in `C:\TEST` beside `DB.COM`. Build 2311
ms. The ROM move (2026-10-29, done; asm OK from the user): `src/bas/DB.UXB` moved to `src/bank6/DB.UXB` with `#ORG $C000`, `#DATA $0801`, `#ROMBANKS 6, 7`; `build.py` calls `build_rom_program(6)` after bank 5, and `build/bas/DB.COM` is the 9-byte stub. The ROM is 131072 bytes. Bank 6 15371 bytes (about 900 free); bank 7 holds only `T_FAR`; bank 8 kept for growth, not in the image. No RAM build of DB is left. Build 2488 ms, the new baseline. Tests: `DBDOT` ok 1.2 s, `DBEXPR` 1.2, `DBFUNC` 1.3, `DBLOGIC` 1.2, `DBMEM` 1.5, `DBTEXT` 1.2, `ROM3` 1.3, `SHBOOT` 1.7. Doc batch done (2026-10-29): UXC-HELP topic "The float library" after the DB library, `STR.PADL`/`PADR` under the string functions, `FLOAT.UXI` in the `-I` and include lists (`MKHELP.PY` 0.14 s, 47 topics); PLAN's lib rows for `DB.UXI`, `FLOAT.UXI`, `STR.UXI`'s pads, and the memory map's ROM banks 5, 6 and 7, 8 up; DB.PLAN's bank 5 sizes (db 4318, fp 2258, about 9,700 free), the workspace table from `db.s`'s layout, the `db_create` row's out, the program section (UXCBASIC, banks 6 to 8, the float in bank 5), the program's size, D1 to D7, A1, A2 done. `stub.s`, `bank.s`, `bank.cfg` already name banks 6 and 7: no change. No build, no test. Not committed. A3 is 3 steps: A3a scopes and `FOR` on `LIST` and `DISPLAY`, A3b `COUNT` and `SUM`, A3c `LOCATE` and `CONTINUE`. A3a done (2026-10-29): `READ_SCOPE(EVERY)` reads at most one of `ALL`, `NEXT n`, `RECORD n`, and `FOR condition`, in any order, into `SCOPE_NEXT`, `SCOPE_LAST`, `SCOPE_AFTER`, `CONDITION` (the cursor of the condition in `REST`, evaluated again for each record); `ENUM SCOPE_KIND` `CURRENT_RECORD`, `ALL_RECORDS`, `RANGE`. With no scope, `FOR` means all. `NEXT_IN_SCOPE()` makes the next record that meets the condition current; at the end `SCOPE_AFTER`, or with 0 the last record looked at. `ALL` ends past the last record, `NEXT n` at the last record looked at. `DO_LIST(EVERY)` serves `LIST` and `DISPLAY scope`; `DISPLAY` reads its first word with `NAME_AT`. `DO_GO`, `DO_SKIP` moved below `REPORT_ERROR`; new `RECORD_ERROR` shared by `GO` and `RECORD n`. Savings found on the way, applied: the first `READ_SCOPE` was 681 bytes, now 462 with `NEXT_IN_SCOPE`'s end check (157 in all); `VALUE_STACK(0)` for `ContentsAt(VALUE_AT(0))` in `NEXT_IN_SCOPE` and `SHOW_VALUE` (27). Bank 6 15965 bytes, 300 free (+594); the rest spills to bank 7 by itself. Tool: scratchpad `linecost.py FILE SUB`, the bytes of each line of one routine. Build 2443 ms, the new baseline. New test `DBSCOPE` (golden read by hand) ok 1.1 s; `DBDOT` 1.1, `DBFUNC` 1.2, `DBMEM` 1.3, `DBLOGIC` 1.1, `DBEXPR` 1.1, `DBTEXT` 1.1. Not committed. Docs owed: DB.PLAN step A3 split, UXC none. Decided 2026-10-29 (the user): no full suite until DB in ROM is done. Steps since the full suite: 4. A3b done (2026-10-29): `COUNT scope TO name` and `SUM list scope TO names` in one `DO_TOTAL(SUMMING)`. `SUM` reads each number expression once for its syntax and kind, keeps its start in `SUM_START`, at most `SUM_LIMIT` 8, and adds it up per record in `SUM_VALUES` through `SUM_AT(n)`; it prints `n records summed`, then each sum on a line. `COUNT` prints `n records`. Their scope is every record. `READ_SCOPE` reads from `CURSOR` now (`DO_LIST` sets it 1), and `TO` ends a scope with `TARGET` the character after it; `LIST ... TO` is a syntax error. `ASSIGN(NAME, ENDING)`: the character after the name must be `ENDING`, 0 the line's end or 44 a comma. A wrong `TO` list is found after the sums print. Savings applied: `SUM_AT` (71), exponent 0 for `FP.FROM_LONG(..., 0)` and a split `IF` (45); `DO_TOTAL` 695 bytes. Bank 6 298 free, bank 7 14828 free. Build 2634 ms, the new baseline. New test `DBTOTAL` (golden read by hand) ok 1.2 s; `DBSCOPE` 1.2, `DBMEM` 1.5, `DBDOT` 1.2, `DBFUNC` 1.3, `DBLOGIC` 1.2, `DBEXPR` 1.2, `DBTEXT` 1.2. Not committed. Docs owed: DB.PLAN step A3 split. Split (2026-10-29, the user): `src/bank6/DB_MEM.UXI` holds the memory variables: their globals, `SLOT_AT`, `FIND_VARIABLE`, `CLEAR_VARIABLES`, `DROP_VALUE`, `PUSH_VARIABLE`, `ASSIGN`, `DO_RELEASE`, `SHOW_MEMORY`. `DB.UXB` includes it after `COPY_BYTES` and `SHOW_VALUE` (moved up), before `READ_NAME`. `DO_STORE` stays in `DB.UXB`: it needs `EVALUATE`. An include is `.UXI`: `build.py` wants one `.UXB` in `src/bank6`, and an included file cannot include another. Bank 6 603 free, bank 7 14477 (the longest $FF runs; 46 bytes more in use than before, from the new bank split). Build 4405 ms with the DB compile, 1902 ms with none. `DBMEM` ok 1.6 s, `DBTOTAL` 1.3, `DBEXPR` 1.2. Not committed. Split 2 (2026-10-29, the user): `DB.UXB` 477 lines, then in its order `DB_EXPR.UXI` (the stack globals and `OPERATION`, `VALUE_KIND`; `CHAR_AT` to `PUSH_WHOLE`, `APPLY_TO_BRACKET` to `SHOW_VALUE`), `DB_FUNC.UXI` (`BUILT_IN`; `TWO_DIGITS` to `APPLY_FUNCTION`), `DB_MEM.UXI`, then `READ_NAME`, `EVALUATE`, `DO_PRINT`, `DO_STORE`, then `DB_SCOPE.UXI` (the scope and sum globals, `SCOPE_KIND`; `READ_SCOPE` to `DO_TOTAL`), then `DO_DISPLAY` and the main loop. Bank 6 603 free, bank 7 14477: no change. Build 2640 ms, the new baseline. `DBEXPR` ok 1.2 s, `DBFUNC` 1.4, `DBMEM` 1.4, `DBSCOPE` 1.3, `DBTOTAL` 1.3. Not committed. A3c done (2026-10-29), in `DB_SCOPE.UXI`: `LOCATE scope` makes the scope's first record that meets its `FOR` condition current and prints `Record n`, else `End of LOCATE`; its scope is every record. It keeps `REST`, `CONDITION`, `SCOPE_LAST` and `SCOPE_AFTER` in `LOCATE_LINE` (128 bytes of RAM), `LOCATE_CONDITION`, `LOCATE_LAST`, `LOCATE_AFTER`, and sets `LOCATE_ACTIVE`. `CONTINUE` puts them back and looks on from the record after the current one; with no `LOCATE` since the start or the last `USE` it prints `No LOCATE active`. `USE` in the main loop clears `LOCATE_ACTIVE`. `LOCATE ... TO` is a syntax error. New `READ_PLAIN_SCOPE(EVERY)`, shared by `DO_LIST` and `DO_LOCATE`: the table check, `READ_SCOPE` from character 1, and no `TO`. New `FIND_NEXT` prints the find. Sizes: `DO_CONTINUE` 96, `DO_LOCATE` 63, `READ_PLAIN_SCOPE` 57, `FIND_NEXT` 36. Bank 6 226 free (377 more in use), bank 7 14477. Build 2649 ms, the new baseline. New test `DBLOCATE` (golden read by hand) ok 1.3 s; `DBSCOPE` 1.4, `DBTOTAL` 1.2. Not committed. Docs owed: DB.PLAN step A3 split, `LOCATE` and `CONTINUE`. `sd/Utils/TDCODEMO.TXT` tracked (2026-10-29, the user): staged with `git add`, for the next commit. A4 is 5 steps (the user): A4a `DELETE`, `RECALL`, `PACK`; A4b `REPLACE field WITH value scope`; A4c `APPEND BLANK`, `APPEND` (a prompt for each field); A4d `CREATE` (prompts for the fields); A4e `EDIT` (a prompt for each field of the current record). A4a done (2026-10-29), in new `src/bank6/DB_CHANGE.UXI`, included after `DB_SCOPE.UXI`: `DO_MARK(MARKING)` serves `DELETE scope` and `RECALL scope`, whose scope is the current record; it marks or clears each record of the scope that meets its `FOR` condition, writes it, and prints `n records deleted` or `n records recalled`. `DO_PACK` prints `n records left` and makes record 1 current; a failed `PACK` prints the error, closes the table through `DO_USE` and clears `LOCATE_ACTIVE`. `lib/DB.UXI` `DELETE` and `RECALL` now set `DB.DELETED`. New `FILE_ERROR()` after `REPORT_ERROR` prints `DOS.ERRMSG(DOS.ERROR)` as `REPORT_ERROR` does; it replaces the start-up's `PRINT` too (21 bytes saved). Sizes: `DO_MARK` 173, `DO_PACK` 103, `FILE_ERROR` 39; lib `DELETE` 18, `RECALL` 18, `PACK` 30, `WRITE_RECORD` 8. Bank 6 58 free, bank 7 13953 (692 more in use). Build 2589 ms, the new baseline. New test `DBCHANGE` (golden read by hand) ok 1.4 s; `DBLIB` 1.4, `DBLOCATE` 1.2, `DBSCOPE` 1.3, `DBDOT` 1.2. Not committed. Docs owed: DB.PLAN step A3 split, `LOCATE` and `CONTINUE`, step A4 split, `DELETE`, `RECALL`, `PACK`; UXC-HELP's DB library `DELETE`, `RECALL` set `DELETED`. A4b done (2026-10-29), in `DB_CHANGE.UXI`: `DO_REPLACE` serves `REPLACE scope field WITH expression, ... scope`; the scope goes before the fields, after them, or both, and is the current record. It reads each pair once for its syntax and kind (at most `SUM_LIMIT`, starts in `SUM_START`, fields in `REPLACE_FIELD(8)`), then per record evaluates and `DB.PUT`s each left to right and writes the record; it prints `n records replaced`. An N field takes a number by `FP.FIXED` at the field's decimals, longer than the field is `Number out of range`; an L field a logical, `T` or `F`; a C or D field text, cut to its length. A record that fails part way is read again by `MOVE_TO(CURRENT)`. A name that is no field: `Field not found`. `READ_SCOPE` split: it sets the scope's start and calls new `MORE_SCOPE`, which reads on with the kind in `SCOPE_EVERY`; a word that is no scope word now ends the scope with `CURSOR` at it, in place of a syntax error. New `SCOPE_AT_END` (no `TO`, at the end of `REST`, else syntax error) serves `READ_PLAIN_SCOPE`, `DO_REPLACE` and, with no `TO`, `DO_TOTAL`. New `READ_LISTED(NUMBER, KIND)` reads one list expression for `SUM` and `REPLACE`. Savings applied: `READ_LISTED` (3), one `DB.PUT` for L and N fields (29). Sizes: `DO_REPLACE` 752, `MORE_SCOPE` 499, `READ_LISTED` 104, `SCOPE_AT_END` 40, `READ_SCOPE` 53; lib `PUT` 35, `FP.FIXED` 56, `FIELD_DECIMALS` 35. Subs total 15298 (923 more). Bank 6 94 free, bank 7 12645. Build 2614 ms, the new baseline. Trap: `tests.py --update` runs a fixed time, about 4.6 s; time a test without it. New test `DBREPLACE` (golden read by hand) ok 1.3 s; `DBTOTAL` 1.2, `DBSCOPE` 1.3, `DBLOCATE` 1.2, `DBCHANGE` 1.3, `DBDOT` 1.2. Not committed. Docs owed as after A4a, plus `REPLACE`. A4c done (2026-10-29), in `DB_CHANGE.UXI`: `DO_APPEND` serves `APPEND BLANK` (adds a blank record) and `APPEND`: for each new record it prints `Record n`, then asks for each field by its name, padded to 10, and `: `; it adds the record and goes on until the first field's answer is empty, and that record is not added. An empty answer to another field leaves it blank. A C or D field takes the answer as text, cut to its length; an N field a number expression (`READ_LISTED`, then `SCOPE_AT_END` with `TARGET` 0); an L field `T`, `Y`, `F` or `N` in either case, else `Type mismatch`. A wrong answer prints its error and asks the field again. The last record added is current; with none, the record current before. `APPEND word` is a syntax error. New `PUT_VALUE(FIELD)` puts value 0 of the value stack in a field, out of `DO_REPLACE`; `DO_APPEND` pushes text and logicals with `PUSH_TEXT` and `PUSH_LOGICAL` to share it. Savings applied: `SHOW_RECORD` for the record line, the value stack and `PUT_VALUE` for text and logicals, `READ_LISTED` for numbers (121; `DO_APPEND` 701 to 580). Sizes: `DO_APPEND` 580, `PUT_VALUE` 249, `DO_REPLACE` 513. Subs total 15923 (625 more). Bank 6 23 free, bank 7 11793. Tool: scratchpad `linecost2.py MAIN INCLUDE SUB`, `linecost.py` for a routine in an include. Build 2688 ms, the new baseline. New test `DBAPPEND` (golden read by hand) ok 1.3 s; `DBREPLACE` 1.3, `DBCHANGE` 1.4, `DBDOT` 1.2. Not committed. Docs owed as after A4b, plus `APPEND`. Steps since the full suite: 11 (no suite until A3 to A7 are done). Doc batch done (2026-10-29): DB.PLAN's commands section gets the scope rules and what `COUNT`, `SUM`, `LOCATE`, `CONTINUE`, `DELETE`, `RECALL`, `PACK`, `REPLACE`, `APPEND` do; the sizes through A4c; the A3 and A4 splits; A1 to A3, A4a to A4c done. UXC-HELP: GO, the moves, `DELETE` and `RECALL` set `DB.DELETED` (`MKHELP.PY` 0.16 s, 47 topics). No docs owed. A4d done (2026-10-29), in `DB_CHANGE.UXI`: `DO_CREATE` serves `CREATE path` (no path: syntax error). It prints `Name,type,length,decimals`, then asks `Field  n: ` for each field, one a line, as `NAME,C,20`, `BAL,N,8,2`, `MEMBER,L`, `JOINED,D`, spaces allowed, either case. A name is 1 to 10 letters, digits and `_`, from a letter; the type C, N, L or D; C a length of 1 to 255; N 1 to 10, then decimals, 0 when left out, at most the length less 2; L length 1, D 8. A wrong line gives `Syntax error`, `Number out of range` or `Duplicate field` and is asked again. An empty line ends the fields, at most 32; with none, no table is made and the table in use stays. Else the table in use closes and the new one, with `.DB` added when the path has no extension, is in use with no records; a file of that path is emptied. A failed create (a record past 1000 bytes gives `Invalid data`) leaves no table in use. `LOCATE_ACTIVE` is cleared. New: `NEW_TABLE` (closes the table in use, sets `TABLE_NAME`), shared by `DO_USE` and `DO_CREATE`; `DO_USE` moved after `FILE_ERROR` and uses it; `AFTER_COMMA`; `READ_FIELD(ENTRY)` writes the 16-byte entry of `FIELD_TABLE(512)` (512 bytes of RAM) itself, in `DB.DEFINE`'s layout, then checks the name against the earlier entries. Savings applied: the entry written in place of `DB.DEFINE` (317 plus the 81-byte call), `ENTRY` passed in place of the field number, `DB.FIELD_KIND` with `AND $DF` in place of `UCASE$`, `INSTR` and `MID$` (244 in all). Sizes: `READ_FIELD` 814, `DO_CREATE` 304, `NEW_TABLE` 70, `DO_USE` 57, `AFTER_COMMA` 31. Subs total 17124 (1201 more). Bank 6 54 free, bank 7 10313. Build 2699 ms, the new baseline. Trap: `tests.py` finds a test only by its `.OUT`; make an empty one before the first `--update`. New test `DBCREATE` (golden read by hand) ok 1.1 s; `DBAPPEND` 1.1, `DBCHANGE` 1.2, `DBDOT` 1.0. Not committed. Docs owed: DB.PLAN's `CREATE`, the sizes, A4d done. Steps since the full suite: 12. Next: A4e. A4e done (2026-10-29), in `DB_CHANGE.UXI`: `DO_EDIT` serves `EDIT` on the current record (`EDIT word`: syntax error; past the last record or no records: `Record out of range`). It prints `Record n`, then for each field its name, padded to 10, `: `, the field's text as `DB.GET` gives it, and ` ? `; an empty answer keeps the value, else the answer is read as `APPEND` reads it. Then it writes the record. APPEND's field loop moved out to new `ASK_FIELDS(EDITING)`, shared by both; EDITING 0 shows no value and an empty first answer gives 0. Sizes: `ASK_FIELDS` 454, `DO_APPEND` 189, `DO_EDIT` 83. Subs total 17270 (146 more). Bank 6 1 free, bank 7 10159. Build 2705 ms, the new baseline. New test `DBEDIT` (golden read by hand) ok 0.8 s; `DBAPPEND` 0.8, `DBDOT` 0.8. Not committed. Decided (the user): `MODIFY COMMAND name` goes in A6; it runs the editor of `EDITOR$`, else `EDIT.COM`, on name with `.PRG` added, and returns to the dot prompt with the table still in use. Not yet checked: whether DB.COM can run a program and go on after it. DB.PLAN's A6 line already names it. Docs owed: DB.PLAN's `CREATE`, `EDIT`, the sizes, A4 done. Steps since the full suite: 13. Next: A5. A5 is 4 steps (the user, 2026-10-29): A5a `INDEX ON`, `SET INDEX TO`, `USE path INDEX names`; A5b the moves follow the order (`GO TOP`, `GO BOTTOM`, `SKIP`, the scopes' walk); A5c `FIND`, `REINDEX` (in UXCBASIC: the path at `$B100` and the key fields in the slot's copy of page 0 at `$AA20`, no asm); A5d `SELECT PRIMARY`, `SELECT SECONDARY`, two work areas, and `P.name`, `S.name` for a field of the other area. A5a done (2026-10-29), in new `src/bank6/DB_INDEX.UXI`, included after `DB_CHANGE.UXI`: `INDEX ON key TO name [UNIQUE]` (key: 1 to 4 field names joined by `+`, spaces allowed) closes the open indexes, builds name with `.IDX` added, prints `n records indexed`; the new index is the only one open and the order. `SET INDEX TO a, b, c` closes the open indexes and opens the names, the first the order; `SET INDEX TO` alone leaves the record order. `USE path INDEX a, b` the same after the open; `USE path word` is a syntax error and leaves no table in use. Each makes the first record of the order current (`TOP_OF_ORDER`). A bad key field or a key not unique: `Invalid data`; the indexes stay closed. New: `WITH_EXTENSION(PATH, EXTENSION)`; `NEW_TABLE(PATH)` takes the path; `DO_USE` moved to `DB_INDEX.UXI`; `CLOSE_INDEXES` closes slots 0 to 2 and ignores error 6; `OPEN_INDEXES` relies on the slots filling from 0. `TOKEN` is 43 characters, a key of 4 fields. Savings applied: the index name passed straight to `DB.INDEX_OPEN` (10 bytes, 80 of RAM). Sizes: `DO_INDEX` 427, `OPEN_INDEXES` 222, `DO_USE` 205, `WITH_EXTENSION` 112, `DO_SET` 79, `NEW_TABLE` 69, `TOP_OF_ORDER` 49, `CLOSE_INDEXES` 26; lib `INDEX_CREATE` 350, `INDEX_OPEN` 46. Subs total 18820 (1550 more). Bank 6 44 free, bank 7 8225. Build 2809 ms, the new baseline. Trap: a test name that is taken overwrites its `.IN` and `.OUT`; check `ls tests/NAME.*` first. The DB.COM index test is `DBIXDOT`; `DBINDEX` is the lib's asm test (its `.IN` was overwritten and rebuilt from an old transcript, its golden written again and matched to that transcript's dumps). New test `DBIXDOT` (golden read by hand) ok 1.0 s; `DBINDEX` 1.2, `DBDOT` 0.8, `DBCREATE` 0.8. Not committed. Docs owed: DB.PLAN's `CREATE`, `EDIT`, the sizes, A4 done, the A5 split, `INDEX ON`, `SET INDEX TO`, `USE ... INDEX`. Steps since the full suite: 14. Next: A5b. A5b done (2026-10-29; asm OK from the user): the moves follow the order. New lib call 20 `ix_place` (`db.s`, 22 bytes and 2 in the table; `api.py` row): puts the place in the order's index at the current record, nothing in the record order. Lib `DB.GO` calls it after a good goto, so `NEXT_RECORD` and `PREVIOUS_RECORD` move from a record reached by number. New in `DB.UXB`: `PAST_LAST()`, `REACHED(RECORD)` (the record a move gave, 0 for past the last), `TOP_OF_ORDER` (moved from `DB_INDEX.UXI`). `GO TOP` and `GO BOTTOM` are the order's first and last; `GO n` stays by number. `SKIP n` steps `NEXT_RECORD` or `PREVIOUS_RECORD` n times in either order (one read a record; was one read in all), `LAST_RECORD` first when past the last; before the first it makes the first current and sets `BEFORE_FIRST`. The scope walk: `SCOPE_START` (0 the first of the order), `SCOPE_LEFT`, `SCOPE_BEGUN` replace `SCOPE_NEXT`, `SCOPE_LAST`, `SCOPE_AFTER`; `LOCATE_LEFT` replaces `LOCATE_LAST` and `LOCATE_AFTER`, kept by `FIND_NEXT`. Changed: `NEXT n` that runs off the end leaves the place past the last (`DBSCOPE`'s golden: `RECNO()` 5, was 4). `PACK` makes the first of the order current. Savings applied: `PAST_LAST` for 8 tests (111). Sizes: `MORE_SCOPE` 435, `DO_SKIP` 269, `NEXT_IN_SCOPE` 213, `DO_GO` 172, `REACHED` 52, `PAST_LAST` 28. Subs total 18695 (125 less). Bank 6 1032 free, bank 7 7248. Build 3182 ms with the asm, 2833 ms without, the new baseline. `DBIXDOT` gets the moves in name order, `LIST NEXT`, `LOCATE` and `CONTINUE`, `COUNT NEXT`, `PACK` (golden read by hand). `DB`'s golden holds the echoed `DB_COUNT` byte (21). Tests: `DBIXDOT` ok 1.4 s, `DBDOT` 1.1, `DBSCOPE` 1.1, `DBLOCATE` 1.1, `DBTOTAL` 1.2, `DBCHANGE` 1.4, `DBREPLACE` 1.2, `DBPACK` 1.4, `DBAPPEND` 1.1, `DBEDIT` 1.1, `DBFUNC` 1.2, `DBEXPR` 1.1, `DBCREATE` 1.1, `DBINDEX` 1.5, `DBIXEDIT` 4.2 (as before), `DB` 1.1. Not committed. Docs owed: as after A5a, plus the moves in the order, `ix_place` in DB.PLAN's table. Steps since the full suite: 15. Next: A5c. A5c done (2026-10-29), in `DB_INDEX.UXI`, no asm: `FIND key` makes current the first record of the order whose key starts with key (the rest of the line, matching `"` or `'` quotes taken off), silent; else `No find` and the place past the last. In the record order, or a key longer than the index's: `Invalid data`. `FIND` alone: syntax error. `REINDEX` closes each open slot in turn and calls `ix_create` with r0 = the slot's path in `IX_NAMES` ($B100), r1 = its key fields in `IX_SLOTS` ($AA20 + 11), X = its flags (read from the workspace bank); prints `n records indexed` for each; then slot 0 is the order and its first record current. A failed build prints its error and closes the indexes. Trap: `CONST IX_SLOTS`, `IX_NAMES` in `DB_INDEX.UXI` must match `db.s`. Savings applied: the quote test by `ContentsAt`, the slot's address once (126). Sizes: `DO_FIND` 229, `DO_REINDEX` 291. Subs total 19245 (550 more). Bank 6 891 free, bank 7 6712. Build 2808 ms, the new baseline. `DBIXDOT` gets `FIND` and `REINDEX` (golden read by hand) ok 1.3 s; no other test run. Not committed. Docs owed: as after A5b, plus `FIND`, `REINDEX`; DB.PLAN's To do: `COLOR`, a second kind of `CONST` like a `.MEM` file. Steps since the full suite: 16. Next: A5d. A5d done (2026-10-29), no asm: two work areas. `SELECT PRIMARY` and `SELECT SECONDARY` (4-letter cuts; another word or more after it: syntax error) make that area the one in use; each keeps its table, indexes, current record and `BEFORE_FIRST`; a `LOCATE` ends. New `AREA` (0 PRIMARY, 1 SECONDARY) and the other area's `OTHER_NAME`, `OTHER_TABLE`, `OTHER_CURRENT`, `OTHER_BEFORE` (a name past 16 characters, `OTHER_BEFORE_FIRST`, is `NAME TOO LONG`). `SWAP_AREA` swaps them with `TABLE_NAME`, `TABLE`, `CURRENT`, `BEFORE_FIRST` and sets `DB.WORKSPACE` to `TABLE`; checklist comment on it. `READ_NAME`: `P.name` or `S.name` is a field of that area's table, read through `SWAP_AREA` and back; when that area has no table or no such field, `P` or `S` is a name as before and `.` an operator, so `P.AND..T.` works with a variable `P`. `QUIT` closes both tables. Savings applied: the path swapped by string assigns through a local `KEPT_NAME` (80 bytes of RAM) in place of a byte-swap routine, the small ones swapped inline (116). Sizes: `SWAP_AREA` 146, `DO_SELECT` 119. Subs total 19757 (512 more). Bank 6 399 free, bank 7 6585. Build 2875 ms, the new baseline. New test `DBAREA` (golden read by hand) ok 0.9 s; no other test run. Not committed. Docs owed: as after A5c, plus `SELECT`, `P.name`, `S.name`, A5 done. Steps since the full suite: 17. Next: A6, or the overdue doc batch. Committed by the user (2026-10-29, `a302b63`). DB.PLAN To do since: the registry through `DOS.REG_GET` and `DOS.REG_SET`; more open files (the SFT, 8 entries of 32 bytes in RAM bank 0 with entry 0 `CON`, can be 16 of 16 bytes in the same page; the FAT32 library's 8 contexts need its context indexing changed); the "Still to decide" line on the SFT dropped. Not committed. Checked, by reading only: DB.COM can run a child and go on after it. The gate puts the caller's ROM bank back, `exec` saves and restores `$0801-$9EFF` and zero page, and ROMSHELL in bank 3 runs children through `DOS.EXEC`. The limit: a table or an index takes an SFT entry and a FAT32 context; a child needs one for its program file and one for each file it opens. A6 is 5 steps (the user, 2026-10-29): A6a `DO name` runs `name.PRG` line by line through the command loop, `RETURN`, `CANCEL`, nested `DO`; A6b `IF`, `ELSE`, `ENDIF`; A6c `DO WHILE`, `ENDDO`; A6d `ACCEPT`, `INPUT`, `WAIT`; A6e `MODIFY COMMAND`, and the open-file limit raised (the user: chat on how first). Decided for A6a (the user, 2026-10-29): `DO` nests 8 deep, as dBASE II; each `.PRG` stays open while it runs. Open files raised first (2026-10-29; asm OK from the user): the SFT is 16 entries of 16 bytes (`mem.inc` `SFT_COUNT`, `SFT_SIZE`; `sft_find` and `api_open` shift by 4, 2 bytes less). The FAT32 library has 16 contexts (`fat32_regs.inc`); the array left `FATBSS` for `FAT32_CONTEXT_RAM`, `$AD00-$AEFF` in RAM bank 0 (`mem.inc`). New `context_ptr` in `fat32.s` points `krn_ptr1` at a context; `fat32_set_context` copies through it, counting down (same bytes, about 180 cycles less a switch); `fat32_init` clears the 2 pages (10 bytes). `FATBSS` 1460 bytes (240 less), bank 1 code 10 more. A program has CON and 15 files at most. Build 1870 ms, the new baseline. New test `OPENMANY` (golden read by hand: 15 open, the 16th error 4, a position each) ok 1.2 s; `HANDLES` 1.1, `EXEC` 1.5, `DBIXDOT` 1.5. Not committed. Docs owed: PLAN's bank 0 map (`$AD00-$AEFF` the contexts), the SFT size; DB.PLAN's "More open files" To do item done; DB.PLAN `DO` nesting 8, not 16. Steps since the full suite: 18. Next: A6a. A6a done (2026-10-29), no asm, in new `src/bank6/DB_DO.UXI`, included after `DB_INDEX.UXI`: `DO name` runs name with `.PRG` added when it has no extension, a line at a time through the main loop, as if typed; no echo. `DO` alone: syntax error; a missing file: its DOS error. Files nest `DO_LIMIT` 8 deep; a 9th: `Too many DO levels`. Each file stays open while it runs. `RETURN` ends the innermost file (at the prompt nothing), the end of a file does the same, `CANCEL` ends all; `QUIT` ends all too. A line ends in LF, a CR is dropped, a last line with no LF runs, a line is cut at 128. An error in a file (`FAILED` set) prints `Line n: text` and ends every file; `Unknown command` now goes through `REPORT_ERROR` so it sets `FAILED`. A read error is reported and ends every file. Design: the innermost file's handle and line in `DO_FILE` (UBYTE) and `DO_LINE`, the callers' in `CALLER_FILE(8)`, `CALLER_LINE(8)`; one read-ahead `READ_AHEAD(255)` (RAM) for the innermost file, and a nested `DO` seeks its caller back by the bytes not yet run (seek from the position, offset negative), so each level needs no buffer. The open, read, seek and close go through `SYS DOS.API_...` inline: DB used none of `DOS.OPEN_FILE`, `READ_FILE`, `SEEK`, `CLOSE_FILE`, and pulling them in cost 212 bytes more. Savings applied: the scalars for the innermost file and UBYTE handles (about 80), the inline calls (212). Sizes: `DO_DO` 369, `READ_DO_LINE` 215, `END_DO` 86, `CANCEL_DO` 13, the main loop about 260; 1039 bytes in all. Bank 6 75 free, bank 7 5872 (the longest `$FF` runs). Measure tool: scratchpad `var.py` compiles `src/bank6` with a routine's body emptied and compares the free `$FF` runs of both banks. Build 2757 ms with the DB compile, the new baseline. `DBDOT.PY`'s `card(image, files)` writes more files on the card. New test `DBDO` (golden read by hand: a fill past 255 bytes, the seek back after a nested `DO`, CR LF lines, a last line with no LF, the error line, 8 deep, `CANCEL`) ok 1.2 s; `DBDOT` 1.2, `DBIXDOT` 1.6. Not committed. Docs owed: as after the open-files step, plus DB.PLAN's `DO`, `RETURN`, `CANCEL`, the A6 split, A6a done. Steps since the full suite: 19. Next: A6b. A6b done (2026-10-29), no asm, in `DB_DO.UXI`: `IF condition`, `ELSE`, `ENDIF`. No IF stack: a false `IF` sets `SKIP_DEPTH` 1, and while it is not 0 the main loop passes each line's first word to new `SKIP_LINE` (`IF` adds 1, `ENDIF` takes 1, `ELSE` at 1 makes it 0) in place of running it. An `ELSE` run sets it 1; an `ENDIF` run does nothing. An IF has at most one ELSE (the contract). The condition must be logical (`Type mismatch`); more after it: `Syntax error`. `END_DO` clears `SKIP_DEPTH`, so a file that ends while it skips leaves the caller running. They work at the prompt too: a false `IF` typed there skips the typed lines up to its `ELSE` or `ENDIF` (no bytes spent; refusing it there costs about 20). Sizes: 195 bytes in all. Bank 6 869 free, bank 7 4883 (the split moved). Build 3346 ms, the new baseline. `DBDO` gets `IF.PRG` (nested IFs in taken and skipped branches, lower case, `ENDI`, `RETURN` skipped), `IFBAD.PRG`, `IFSYN.PRG`, `IFEND.PRG` (golden read by hand) ok 1.5 s; `DBDOT` 1.4. Not committed. Docs owed: as after A6a, plus `IF`, `ELSE`, `ENDIF`. Steps since the full suite: 20. Next: A6c. A6c done (2026-10-29), no asm, in `DB_DO.UXI`: `DO WHILE condition` and `ENDDO`. A true `DO WHILE` in a file pushes its line's start and number on a loop stack (`LOOP_SPOT(8)`, `LOOP_LINE(8)`, `LOOP_DEPTH`, `DO_LIMIT` deep in all files; past it `Too many DO levels`); `ENDDO` pops it, seeks the file there, empties the read-ahead and sets `DO_LINE` back, so the `DO WHILE` runs again. The start: `API_SEEK` from the position with offset 0 gives the position past the read-ahead, less the bytes not yet run, less `LINE_BYTES` (new: the raw bytes of the line `READ_DO_LINE` read). A false `DO WHILE` sets `SKIP_DEPTH` 1 and new `SKIP_LOOP` 1; `SKIP_LINE` then counts only `DO WHILE` and `ENDDO`, and clears `SKIP_LOOP` at 0. `DO_DO` reads the next word: `WHILE` (4-letter cut) goes to `DO_WHILE`, else the name is taken again from `COMMAND_LINE`. `CALLER_LOOPS(8)` keeps each caller's `LOOP_DEPTH`; `END_DO` restores it and clears `SKIP_LOOP`, so `RETURN` inside a loop works. `ENDDO` with no loop running does nothing. At the prompt a true `DO WHILE` pushes nothing (the lines run once), a false one skips the typed lines to its `ENDDO`. Contract: a command file is under 64 KB, a `DO WHILE` line under 256 bytes. New `TEST_CONDITION()` (1 true or after an error, 0 false) shared by `DO_IF` and `DO_WHILE` (`CONDITION` is taken by `DB_SCOPE.UXI`). Sizes, measured by emptying: `DO_WHILE`'s seek and push 226, `END_LOOP` 119, `SKIP_LINE`'s loop branch about 135, `DO_DO`'s `WHILE` check about 53; 741 bytes in all (bank 6 15537 used, bank 7 12151). Bank 6 803 free, bank 7 4189. Build 2807 ms, the new baseline. `DBDO` gets `LOOP.PRG` (nested loops, a false loop holding a loop inside an IF in a loop, `RETURN` from loops in two files), `WRET.PRG`, `WBAD.PRG`, and at the prompt `DO WHILE` alone, a false loop, a stray `ENDDO` (golden read by hand) ok 1.4 s; `DBDOT` 1.2. Not committed. Docs owed: as after A6b, plus `DO WHILE`, `ENDDO`. Steps since the full suite: 21. Next: A6d. Prompt IF done (2026-10-29, the user): `IF` at the prompt is refused with `Only in a command file` (`DO_IF` checks `DO_DEPTH`); `ELSE` at the prompt does nothing. `ENDIF`, `RETURN`, `ENDDO` at the prompt already did nothing; `DO WHILE` there still runs its lines once. 67 bytes (bank 6 771 free, bank 7 4154). Build 2849 ms, the new baseline. `DBDO` gets a prompt `IF .F.`, `ELSE`, `ENDIF` (golden read by hand) ok 1.7 s; `DBDOT` 1.4. Not committed. Decided (the user): byte savings wait for a final review when DB is done. Docs owed: as after A6c, plus the prompt `IF`. Steps since the full suite: 22. Next: A6d. A6d done (2026-10-29), no asm, in `DB_DO.UXI`: `ACCEPT [prompt] TO name` stores the line typed as text; `INPUT [prompt] TO name` evaluates the line typed and stores its value; `WAIT [TO name]` prints `WAITING `, waits with `WAITKEY()`, and `TO` stores the key as a 1-character text, `""` for an extended key. The prompt is any text expression; a non-text prompt is `Type mismatch`. The line is read into `REST` with `DOS.CON_LINE`, so `COMMAND_LINE` still shows in a command file's error line. An `INPUT` that does not evaluate is an error (no asking again). New `PROMPT_TO()` and `STORE_TEXT()`. Bank 6 533 free, bank 7 3470 (the longest `$FF` runs; about 920 bytes). Build 2748 ms, the new baseline. `DBDO` gets the three at the prompt, their errors, and `ASK.PRG` reading the keyboard (golden read by hand) ok 1.3 s; `DBDOT` 1.1. Not committed. Docs owed: as after the prompt `IF`, plus `ACCEPT`, `INPUT`, `WAIT`. Steps since the full suite: 23. Next: A6e (`MODIFY COMMAND`). A6e done (2026-10-30), no asm: `MODIFY COMMAND name` (`DO_MODIFY` in `DB_DO.UXI`) runs `C:\DOS\EDIT.COM` on name, `.PRG` added when it has no extension. EDIT reads its file from `P1$` and `P2$`, not the tail, so DB sets them with `HEAP.SYS_STRINGS_SET` (DB now includes `HEAP.UXI`). The tables, indexes and command files stay open. The API gate keeps the caller's ROM bank, so `exec` from bank 6 returns there. Bank 6 107 free, bank 7 3246 (longest `$FF` runs). Build 2902 ms, the new baseline. New test `DBMOD` (its card is DBDOT's plus `DOS/EDIT.COM`; DBDOT's `card` now makes subfolders): edits `HI.PRG`, runs it, and 3 syntax errors; ok 1.4 s, golden read by hand. In DBDO, EDIT's screen ran past 4.5 s, hence the own test. `DBDO` golden rewritten unchanged, ok 1.4 s; `DBDOT` 1.2. Not committed. Docs owed: as before, plus `MODIFY COMMAND`. Open: `EDITOR$` (slot 11) could name the editor. Bank 6 is nearly full. Steps since the full suite: 24. A7 is 3 steps (the user, 2026-10-30): A7a `CLEAR`, `CLS`, `@ r,c SAY`; A7b `@ r,c GET`, `READ`; A7c the help topic. Decided (the user): `CLEAR` as dBASE III (blanks the screen, and from A7b drops the pending GETs), `CLS` blanks the screen only; `READ` edits full-screen, its field editor and `PICTURE` after `GUI.INPUT2` and its mask (GUI.UXI runs from RAM region 1, so DB cannot include it). A7a done (2026-10-30), no asm, in new `src/bank6/DB_SCREEN.UXI`, included after `DB_DO.UXI`: `@ row, column [SAY expression]` puts the cursor there (from 0, each 0 to 255 by `SMALL_WHOLE`) and prints the value with no line end; with no `SAY` it blanks the row from the column (`{CLEAR EOL}`). The line is checked whole before the cursor moves. `@` needs no space after it, as `?`. `CLEAR` and `CLS` print `{CLS}`; a word after them: syntax error. Bank 6 53 free, bank 7 2831. Build 2999 ms, the new baseline. New test `DBSAY` (DBDOT's card; golden read by hand; the transcript holds no cursor moves, so the places are not checked) ok 1.2 s; `DBDOT` 1.2. Not committed. Docs owed: as before, plus `@ SAY`, `CLEAR`, `CLS`, the A7 split. Steps since the full suite: 25. Next: A7b. A7b done (2026-10-30; asm OK from the user for T_FAR), in `DB_SCREEN.UXI`: `@ r,c [SAY expr] GET name [PICTURE text]` adds a pending GET, shown at once, after the SAY value and a space or at r,c. name is a field of the current record (past the last: `Record out of range`), else a memory variable that exists (`Variable not found`). Width: the picture's length, else the field's, a text variable's, 10 or more for a number, 1 for a logical. Default mask: all `#` for a number, `L` for a logical, else all `X`. Mask codes: `9` digit, `#` digit, space, sign or point, `A` letter, `L` T F Y N made upper case, `X` any, `!` any made upper case; other characters are fixed and the cursor skips them. At most `GET_LIMIT` 16 GETs in `GET_POOL` (1024 bytes RAM; a mask and a text block a GET; past either: `Too many GETs`). `EDIT_GET` follows `GUI.INPUT2`'s masked field: types over, Delete and Backspace put a space, Left Right Home End move. `READ`: Enter, Tab, Down next GET; Up the one before; Enter, Tab or Down at the last, PgDn, Ctrl+W store all (`STORE_GETS`: a number read by `READ_LISTED`, blank 0; a field through `PUT_VALUE`, then the record is written; a variable through `ASSIGN`); Esc stores none. Then the GETs are dropped and the cursor goes to column 0 of the row after the last GET. `CLEAR GETS` drops them only; `CLEAR` drops them and blanks the screen; `CLS` keeps them. `DB.UXB` includes `KEYS.UXI` (constants only). Three ROM banks: pyuxc `#ROMBANKS first, second [, third] [, name]` (`uxc_dead.dd_rombanks_scan`, new `dd_rombanks_name`). `uxc_rombank.py` rewritten for 2 or 3 banks: `g.rb_k` the first SUB moved, `g.rb_k2` the first in the third bank (greedy: bank 1 keeps the most, then bank 2); `rb_callers`, `rb_users` (lists) replace the first/last tables; `rb_bank_size(bank)`; a veneer a SUB and calling bank; `rb_others` writes `NAME.PR2` and `NAME.PR3`; the result line adds `,THIRD name size`. `T_FAR` (`UXC.TPL.ASM`) is 43 bytes at `K_FAR` $FF75 (was 23 at $FF89), with an entry a bank at +0, +7, +14 (`K_FAR_ENTRY` 7) that loads Y with the bank; it reads the caller's bank from `$01`, pushes it, and selects it again after the call; `R_FARVEC` 3 bytes (the third keeps A). Every bank holds the same T_FAR. `tools/uxb.py` `compile(..., second, third)`; `tools/build.py` `build_rom_program(first, count)`, DB `build_rom_program(6, 3)`: the ROM is 9 banks, 147456 bytes. ROMSHELL keeps 2 banks (bank 3 277 free, 20 less for T_FAR). DB: bank 6 298 free, bank 7 179, bank 8 13833 (longest `$FF` runs). Build 14445 ms with every program recompiled (templates changed; baseline 13658), the new full-recompile baseline. Tools: scratchpad `over.py` prints the size at pyuxc's too-big stop. Tests: `DBDOT` ok 1.2 s, `ROM3` 1.3, `DBSAY` 1.2, new `DBGET` (golden read by hand: typing over, `!`, refused keys, a fixed `(999)999`, Up, PgDn, Esc, the record written, the errors, `CLEAR GETS`) 1.2, `DBDO` 1.4, `DBMOD` 1.4. Not committed. Docs owed: as before, plus `@ ... GET`, `READ`, `PICTURE`, `CLEAR GETS`; UXC-HELP `#ROMBANKS` (three banks, $FF75, the report line, 43 bytes), `pyuxc/README.md` (`THIRD`, three banks), UXCBASIC PLAN and PLAN's `#ROMBANKS` lines, PLAN's memory map (bank 8 DB, 9 banks), DB.PLAN (banks 6 to 8). Steps since the full suite: 29. Next: B2, then the full suite. DB name done (2026-10-30): at startup DB copies the command tail at $0780 (`CONST COMMAND_TAIL`) into `REST`, trims it, and when it is not empty runs `DO_DO()` with `COMMAND_LINE` = "DO " + the name, so `DB NAME` runs NAME.PRG and then gives the dot prompt; a QUIT in the file ends DB. Trap: `HEAP.SYS_STRINGS_GET(0)` (P1$) reads empty inside DB although the shell set it and the tail holds the name; not looked into. Tests: `DBDO.PY` gains BYE.PRG; `DBDO.IN` ends with `RUN DB.COM NEST`, `RUN DB.COM NOFILE` (File not found, then the prompt), `RUN DB.COM BYE`. Build 3173 ms, the new baseline. `DBDO` ok 1.6 s. Not committed. Steps since the full suite: 30. B2 done (2026-10-30): `HELP [topic]` at the dot prompt sets P1$ to the topic (HELPDB reads P1$, not the tail) and runs `C:\DOS\HELPDB.COM` through `DOS.EXEC`, as MODIFY COMMAND runs EDIT.COM; exec swaps DB's `$0801-$9EFF` and zero page out, so DB comes back intact. Bank 6 16071 to 16207 bytes (+136, 81 free); bank 7 16077, bank 8 2412. Shorter later: one SUB shared with `DO_MODIFY` for P1$ and EXEC. `DBMOD.PY` puts `DOS/HELPDB.COM` and `DOS/HELPXBASE.HLP` on the card (no index); local `DBMOD.IN` adds `HELP`, `help quit`, `HELP NOSUCH`. Build 3138 ms, the new baseline. Tests: `DBMOD` ok 3.1 s, `DBDO` 1.4. Steps since the full suite: 31. Docs batch owes a HELP topic in HELPXBASE.HLP (changes the HELPDB goldens' list). Docs batch owes: the DB topic of HELPXBASE.HLP and DB.PLAN for DB name. DO WHILE at the prompt (2026-10-30, the user): `DO_WHILE` gives Only in a command file when `DO_DEPTH` is 0, as IF does; HELPXBASE.HLP's DO topic says so. Build 3063 ms (bank 6), the new baseline. `DBDO` golden updated (lines 83 to 87), ok 1.5 s; `HELPDBIDX` ok 2.6 s. Decided (the user, 2026-10-30): a C field is 1 to 255 characters; DB.PLAN's 254 is wrong (docs batch). To do (the user, 2026-10-30): check DB's date handling and add date math functions; the help does not yet say what form to type a D field in. `X <> ""` needs no change: pyuxc's `sg_empty_test` compiles it as `LEN(X) <> 0`, one load of the length byte and a branch. B1 done (2026-10-30): the user wants DB help as its own program, like HELPBAS. `src/dos/HELPDB.UXB` is HELPBAS.UXB with the names changed; `src/dos/HELPXBASE.HLP` has 71 topics, LF line ends: one per command word, one per function, the groups TABLES, MOVING, SHOWING, CHANGING, INDEXES, VARIABLES, SCREENS, PROGRAMS, FUNCTIONS, OPERATORS, SCOPE, PICTURE, KEYS, EXPRESSIONS, and DB. `build.py` writes `HELPXBASE.IDX`. HELP.HLP loses `:DB` and gains `:HELPDB` after `:HELPBAS`; still 76 topics. Build 2103 ms, the new baseline. New test `HELPDBIDX` (local `.IN`/`.OUT`), ok 2.7 s. B2: `. HELP [topic]` at DB's dot prompt runs HELPDB; measure the ROM cost and ask first. Full suite done after A2d (the step count, below). Decided 2026-10-28: `DB.COM` is UXCBASIC, not asm, built in low RAM GET limit raised (2026-10-30): `GET_LIMIT` 32, `GET_POOL_SIZE` 2048 (tables 224 bytes, pool 2048). Build 3083 ms (DB only). `DBGET` ok 1.3 s. A7c done (2026-10-30): the `:DB` topic at the end of `src/dos/HELP.HLP`: the commands by group, the scope, the functions, the operators, READ's keys and the PICTURE characters. HELP.HLP has 76 topics. Build 1890 ms, the new baseline. `HELPIDX` golden updated (75 to 76 topics), ok 2.2 s. No test types `HELP DB`. DB has no `HELP_SWITCH`: it costs ROM in bank 6 or 7. Full suite after B2 (2026-10-30): 99 tests, 0 failed, 140.8 s; slowest `GUIPICK` 4.1 s, `PUSHD` 3.9, `DBIXEDIT` 3.8. Steps since the full suite: 0. New DB commands, decided 2026-10-30 (the user), one step each, UXCBASIC only, bank 8 has about 13.9K free: C1 `DIR [skel]` and `LIST FILES [LIKE skel]`, default `*.DBF`, name and size a line, then `N File(s)`; no record count or update date; FINDFIRST/FINDNEXT; about 180 bytes. C2 the function `REG("key")`, "" for a missing key, through `DOS.REG_GET`, and `REG key TO expr`, "" removes the key, through `DOS.REG_SET`; about 120 bytes. C3 `SET PATH TO dir;dir`, DB's own path, not `PATH$`; a name with no `:` or `\` not found in the current directory is tried in each directory; one helper `FIND_FILE` for USE, DO, SET INDEX TO, RESTORE FROM; `SET PATH TO` alone clears it; about 200 bytes. C4 `!`, `SHELL`, `RUN` alone run `C:\ROMSHELL.COM -N`, an interactive shell, back to DB on exit; about 40 bytes; check that exec nests DB, shell, program. C5 the shell switch `-C cmd` (one command, then end), about 80 bytes in banks 3 and 4, and `! cmd`, about 20 bytes. C6 `ZAP`, C7 `COPY TO`, C8 `SET FILTER TO cond`. Each step adds its test (`DBFILES`, `DBREG`, ...) and reports its bytes. C1 dropped (2026-10-30): the shell lists files, through `! DIR` after C5. C2 done (2026-10-30): the function `REG(text)` (`BUILT_IN.REGISTRY_VALUE`, after `FILE_EXISTS`) and the statement `REG key TO expr` (`DO_REG` in `DB.UXB`, an exact `TOKEN = "REG"`); a value that is not text is a type mismatch. Banks 6, 7, 8 used 16207, 16077, 2412 to 16231, 16045, 2962: +542 bytes in all. The function alone gives +275 and the statement alone +402; bank 8 grows 550 in each, so most of it is code moved from bank 7 to bank 8 at the spill, not REG. Free: bank 6 14, bank 7 200, bank 8 13283 (bytes before the 43-byte trampoline). Build 3151 ms, the new baseline. New test `DBREG` (DBDOT's card; golden read by hand) ok 4.6 s, near the 5 s limit: each `REG ... TO` rewrites C:\6502DOS.REG. C3 done (2026-10-30): `SET PATH TO dirs` keeps `SEARCH_PATH` (80 characters, apart by ;); `FIND_FILE` in `DB.UXB` serves USE, the index names of USE and SET INDEX TO, and DO (DB name too); a name with : or \ is not searched; `SET PATH TO` alone clears. Banks 6, 7, 8 used 16231, 16045, 2962 to 15976, 15393, 4540: +671 bytes in all, against about 200 planned; the spill moved again. Free: bank 6 269, bank 7 852, bank 8 11705. Build 3310 ms, the new baseline. New test `DBPATH` (DBDOT's card with LIB and LIB2 folders; golden read by hand) ok 4.6 s. Steps since the full suite: 2. C4 done (2026-10-30): `!`, `RUN` and `SHELL` (4 letters or more) alone exec `C:\ROMSHELL.COM -N`; the shell's `END` comes back to DB with the table and record kept; with a tail, Syntax error until C5. The dispatch is in `DB.UXB` before HELP. Bank 6 used 15976 to 16179 (+203, against about 40 planned); banks 7, 8 unchanged. Free: bank 6 66, bank 7 852, bank 8 11705. Build 3192 ms, the new baseline. New test `DBSHELL` (DBDOT's card plus `ROMSHELL.COM` in the root; DB, then the shell, then DB again, nests; golden read by hand) ok 4.5 s. Steps since the full suite: 3. Bank 6 is nearly full: the spill moves on the next growth. C5 done (2026-10-30): the shell's tail `-C line` (`CMDSHELL.UXI` start) copies the tail into `LINE_TEXT`, skips STARTUP.CMD and the prompt, runs the line, and ends when no script is active or called (`RUNNING = SCRIPT_ACTIVE OR CALLED`); `SWITCH_CHAR = 67` is the flag; the tail test is now length >= 3. DB's `!`, `RUN`, `SHELL` with a tail exec `ROMSHELL.COM -C tail`, alone `-N`. Bytes: bank 3 free 277 to 126 (+151, against about 80 planned), bank 4 unchanged 10343; bank 6 free 66 to 21 (+45, against about 20). Build 4336 ms, the new baseline. `DBSHELL` grows `! VER`, `SHELL NOSUCH`, `RUN DB.COM` (nested DB through `-C`); golden read by hand; ok 1.4 s. `SHELL` ok 1.4 s, `SHBOOT` ok 1.7 s. Steps since the full suite: 4. C6 done (2026-10-30): `ZAP` (an exact `TOKEN = "ZAP"`) is `DO_PACK(1)` in `DB_CHANGE.UXI`: it marks each record deleted, writes it, then packs; no prompt; prints `0 records left`; the open indexes are rebuilt by the pack. `PACK` is `DO_PACK(0)`. The compiler's split moved SUBs from bank 6 to 7 by itself. Free: bank 6 21 to 171, bank 7 852 to 575, bank 8 unchanged 11705; +127 in all, ZAP and the spill's veneers. Build 3144 ms, the new baseline. New test `DBZAP` (DBDOT's card; no table, ZAP with an index open, LIST, FIND, the empty table; golden read by hand) ok 1.2 s; `DBCHANGE` ok 1.2 s, `DBIXDOT` ok 1.5 s. Steps since the full suite: 5. C7 done (2026-10-30): `COPY TO path` is `DO_COPY` in `DB_CHANGE.UXI`: `.DB` added when path has no extension; the fields come from `DB.FIELD_NAME`/`FIELD_TYPE`/`FIELD_LENGTH`/`FIELD_DECIMALS` through `DB.DEFINE` into `FIELD_TABLE`, then `DB.CREATE`; the records that are not deleted are copied in the order, field by field with `DB.GET`/`DB.PUT`, switching `DB.WORKSPACE` between `TABLE` and the new table; prints `n records copied`; past the last record is then current. A path equal to `TABLE_NAME` or `OTHER_NAME` prints `Table in use`. Trap: another path to the table in use empties it. Bytes: bank 6 free 171 to 179, bank 7 575 to 138, bank 8 11705 to 10981; +1153 in all. `DB.DEFINE` was dead code before and now links in: 321 bytes (pyuxc's removed SUBs 2596 to 2275). A copy of the field entry from `db_info` (same layout) instead of DEFINE would save most of that; for the final review. Build 3108 ms, the new baseline. New test `DBCOPY` (DBDOT's card; no table, syntax, `Table in use`, a deleted and a recalled record, an index order, the empty table; golden read by hand) ok 1.2 s. Steps since the full suite: 6. BOX done (2026-10-30): `BOX row, column, width, height [DOUBLE]` and `@ row, column TO row, column [DOUBLE]` are `DO_BOX` and `DO_AT` in `DB_SCREEN.UXI`; both go through `DRAW_FROM`, which draws with `BOX`. GUI.UXI can't be included (its `#REGION_SLOT 1` stops a `#ROMBANKS` compile), so `ENUM LINES`, `PICK_LINES`, `SPAN` and `BOX` are copied from it, with a checklist comment. New `SMALL_AT` and `COMMA_SMALL` read the numbers; `DO_AT` uses them too. Width and height of at least 2 are not checked. Bytes: bank 6 free 179 to 130, bank 7 unchanged 138, bank 8 10981 to 10387; +643 in all. RAM: 9 bytes of globals. Build 3207 ms, the new baseline. New test `DBBOX` (DBDOT's card; both forms, DOUBLE, the syntax errors; golden checked in hex) ok 1.2 s; `DBSAY` ok 1.2 s, `DBGET` ok 1.2 s. Steps since the full suite: 7. C8 done (2026-10-30): `SET FILTER TO condition` is in `DO_SET` (`DB_INDEX.UXI`); the condition is evaluated once for its type and syntax, then kept in `FILTER` (per area: `OTHER_FILTER`, swapped by `SWAP_AREA`). `IN_FILTER` evaluates it with REST and CURSOR kept; `REACH_FILTERED` moves on along the order to a record that meets it. `TOP_OF_ORDER`, SKIP both ways, GO BOTTOM, `NEXT_IN_SCOPE` and COPY TO use them; GO n and a scope's first record (RECORD n, NEXT n) are not checked. `NEW_TABLE` clears it (USE, CREATE). Trap: `IN_FILTER` and `REACH_FILTERED` sit after the DB_MEM include, as UXCBASIC needs `VALUE_STACK` declared first; a SUB name of 17 letters is NAME TOO LONG. Bytes: bank 6 free 130 to 56, bank 7 138 to 284, bank 8 10387 to 9942; +373 in all. RAM: 256 bytes of globals, 128 of IN_FILTER's KEPT_REST, 48 more in SWAP_AREA's KEPT_NAME. Build 3693 ms, the new baseline. New test `DBFILT` (DBDOT's card; no table, type and syntax errors, GO TOP, SKIP over records both ways, GO BOTTOM, LIST, COUNT per area, COPY TO, clear, a filter no record meets) ok 1.2 s; `DBCOPY` 1.2, `DBDOT` 1.1, `DBAREA` 1.2, `DBLOCATE` 1.1, `DBIXDOT` 1.5, `DBFUNC` 1.3 s, all ok. The full suite waits until the user says (step 8). Menu spec, the user's choices (2026-10-30): both forms. (A) `@ row, column PROMPT "text"` lines, then `MENU TO name`: a reverse bar over the prompts, the arrows move it, Enter picks, a first letter picks, Esc stores 0; estimate 700 bytes of ROM, 130 of RAM for 16 prompts. (B) `MENU(row, column, "Add;Edit;Quit")`, a function: a `BOX` with the items, gives the number picked, 0 for Esc; estimate 500 bytes. A and B share the bar and key code. `SET REVERSE ON` / `SET REVERSE OFF` print ESC[7m / ESC[0m, which console.s handles (`@sgr`); estimate 40 bytes. PUSH/POP of a work area: later. `SET REVERSE ON/OFF` done (2026-10-30): `DO_SET` prints `{REVERSE}` (Esc[7m) or `{NORMAL}` (Esc[0m); the short form is `SET REVE`. Bytes: bank 6 free 56 to 30, bank 7 284 to 187, bank 8 9942; net +123 (the guess was 40). No RAM. Build 3220 ms, the new baseline. Test `DBREV` (new; `.PY` tracked, `.IN`/`.OUT` local) ok 1.2 s, `DBFILT` ok 1.3 s. Steps since the full suite: 9; the user defers it. Spec added (2026-10-30), from the user: `SAVE SCREEN TO filename` writes the screen's characters and colors to a file; `RESTORE SCREEN FROM filename` puts them back. Open: the file format (raw VERA cells 80x60x2 = 9600 bytes, or with a header of size and cursor), and the file I/O route (DB has no file write of its own yet; `DB_DO.UXI` opens with `SYS DOS.API_OPEN`). The user's answers (2026-10-30): SAVE SCREEN writes the raw cells, no header; `SET REV` works too. Done (2026-10-30), the shared bar and menu A in one step (the bar alone has no command to test it), in `DB_SCREEN.UXI`: `BAR_ROW`, `BAR_COLUMN`, `BAR_WIDTH` (16 each, `BAR_LIMIT`), `BAR_COUNT`; `AIM_VERA(ROW, SPOT)` points VERA port 0, no step, at a byte of a screen row's cells (the map row follows the vertical scroll); `FLIP_BAR(NUMBER)` swaps the color nibbles of a bar's cells in VERA, so no prompt text is kept; `PICK_BAR()` (CURSOR OFF, Up/Left and Down/Right wrap, Enter, Esc 0, a key picks the first bar whose first character it is, read from VERA, either case); `@ r, c PROMPT text` (`ADD_PROMPT`, text only, else Type mismatch); `MENU TO name` (`DO_MENU`, stores the number from 1 or 0, with no prompt 0 and no wait, then drops the prompts). `CLEAR` and `CLS` drop the prompts. `SET REV` = `SET REVERSE`. Bytes, total $FF counts before and after: bank 6 112 to 108, bank 7 312 to 234, bank 8 10006 to 8877; net +1211 (the guess was 700). Routines: PICK_BAR 465, ADD_PROMPT 190, FLIP_BAR 171, DO_MENU 151, AIM_VERA 102. RAM 49. For the final review: PICK_BAR and AIM_VERA's expression. Build 3172 ms, the new baseline. Test `DBMENU` new (`.PY` tracked; `.IN`/`.OUT` local; golden read: Enter 1, Down Down 3, Up Up 2, q 3, Esc 0, none 0, the errors, SET REV) ok 1.2 s (4.5 s on its first run, the card made); DBREV 1.2, DBGET 1.5, DBBOX 1.3. Steps since the full suite: 10. Done (2026-10-30), menu B: `MENU(row, column, items)`, the function, `BUILT_IN.MENU_PICK`, named MENU in `FUNCTION_NUMBER`; `APPLY_FUNCTION` sends it, with 3 arguments, else Syntax error, to `MENU_FUNCTION(SLOT)` in `DB_SCREEN.UXI` (a forward call). It draws a single-line box as wide as the widest item, the items one a row inside, fills `BAR_*`, gives `PICK_BAR()`'s number, and drops the prompts. items is text of at most 254 characters, apart by ;, at most 16. Row or column not a number, or items not text: Type mismatch. The value prints right after the box's last item. Bytes, total $FF counts: bank 6 108 to 151, bank 7 234 to 239, bank 8 8877 to 8280; net +549 (the guess was 500). RAM 262, `ITEMS` 256 of it. For the final review: `ITEMS` could share a 255-byte buffer. Build 3195 ms, the new baseline. Test `DBMENUF` new (`.PY` tracked; `.IN`/`.OUT` local; golden read: Enter 1, Down 2, q 3, Esc 0, one item 1, a prompt dropped so MENU TO gives 0, the errors) ok 1.4 s (4.5 s on its first run, the card made); DBMENU 1.3, DBFUNC 1.4. Steps since the full suite: 11. Done (2026-10-30): `SAVE SCREEN TO path` and `RESTORE SCREEN FROM path`, `DO_SCREEN_FILE(RESTORING)` in `DB_SCREEN.UXI`, sent from DB.UXB's chain by `IS("SAVE")` and `IS("RESTORE")`. The file is the 80x60 screen's cells, character then color, 160 bytes a row, 9600 bytes, no header; .SCR when no extension. Each row goes through `SCREEN_ROW(160)` with `AIM_VERA` then `VERA_HIGH = $11` (a step of 1), one `DOS.WRITE_FILE`/`DOS.READ_FILE` a row. A short file restores the rows it holds. Missing file: File not found; a missing SCREEN or TO/FROM or path: Syntax error. Bytes, total $FF counts: bank 6 151 to 851, bank 7 239 to 160, bank 8 8280 to 6581; net +1078 (the guess was 350). subsize: `DO_SCREEN_FILE` 525, the DOS file calls new to DB 256 (CREATE_FILE 58, OPEN_FILE 58, READ_FILE 62, WRITE_FILE 62, CLOSE_FILE 16). RAM about 170. For the final review: shrink `DO_SCREEN_FILE`; `SCREEN_ROW` could share `ITEMS`. Build 3246 ms, the new baseline. Test `DBSCRN` new (`.PY` tracked; `.IN`/`.OUT` local; golden read: the restore shown by MENU TO's letter search finding Box, FILE() .T., the errors) ok 1.3 s (4.6 s on its first run); DBMENUF 1.4, DBMENU 1.3. Steps since the full suite: 12. Done (2026-10-30), `PUSH` and `POP`, the user's defaults: `DO_PUSH(POPPING)` in `DB.UXB` after `DO_SELECT`, sent by `TOKEN = "PUSH"` and `TOKEN = "POP"`. PUSH saves `AREA`, `CURRENT` and `BEFORE_FIRST` in `PUSHED_AREA`, `PUSHED_RECORD`, `PUSHED_BEFORE`, `PUSH_LIMIT` 4 levels, `PUSH_DEPTH`. POP selects the saved area with `SWAP_AREA`, `MOVE_TO` the record when a table is in use, sets `BEFORE_FIRST`, ends a LOCATE. The table, filter and indexes are not saved. Errors: Stack empty, Stack full, Syntax error for words after. Bytes, total $FF counts: bank 6 851 to 755, bank 7 160 to 158, bank 8 6581 to 6303; net +376 (the guess was 220). RAM 17. Build 3395 ms, the new baseline. Test `DBPUSH` new (`.PY` tracked; `.IN`/`.OUT` local; golden read: Stack empty, Syntax error, push 2 and the empty SECONDARY, POP gives 0 then 2, DISPLAY record 2, the 5th PUSH Stack full) ok 1.1 s (4.5 s on its first run, the card made); DBAREA 1.2. Steps since the full suite: 13. Docs batch done (2026-10-30): HELPXBASE.HLP 71 to 85 topics (new `!`, BOX, COPY, HELP, MENU, POP, PROMPT, PUSH, REG, RESTORE, RUN, SAVE, SHELL, ZAP; `@`, SET, DB and the groups updated); HELP.HLP's SHELL topic gives ROMSHELL's `-N`, `-S`, `-C line`; DB.PLAN through PUSH/POP (commands by group, steps, sizes, limits, To do: SET TALK/SET DELETED, D-field checks, date math); PLAN (bank 0 contexts, the SFT 16 of 16 bytes, ROM 9 banks, the shell's switches, HELPDB); UXC-HELP topic "Two or three ROM banks" (MKHELP 47 topics, 0.14 s); pyuxc README and UXCBASIC.PLAN `THIRD`; README's C:\DOS row. Build 1985 ms, the new baseline. `HELPDBIDX` golden remade (85 topics, read) ok 2.7 s; `HELPIDX` ok 2.0 s. Known, per the no-clamps rule: `@ ... PROMPT` and MENU() past 16 (`BAR_LIMIT`) write past the bar arrays; DB.PLAN says not checked. Steps since the full suite: 14. Done, not committed (2026-10-30), the card layout: `DOS` and `UTILS` become `sys`, with `sys/temp`, `sys/basic`, `sys/xbase`, `sys/edit`; `source/basic`, `source/xcbasic`, `source/xbase`; `apps`; `games` (`CARD_FOLDERS` in `tools/build.py`). `ROMSHELL.COM`, `CMDSHELL.COM` and `MSBASIC.COM` are in `sys`; `boot.s` runs `C:\sys\ROMSHELL.COM`, +4 bytes. `TEST` stays at the root. `DB.COM` is now `XBASE.COM`, from `src/bank6/XBASE.UXB`, and still goes in `TEST`, not `sys`; the release card has none. `card/Utils` and `sd/Utils/xBASE` are left for the user to clear. Build 3725 ms, the new baseline. Open: (1) MSBASIC's `HELP` fails, as `6502dos_extra.s` opens `C:\DOS\HELPBAS.HLP`; it waits for the help refactor in PLAN's To do. (2) `src/bank3/stub.s:2`, a comment, says `DB.COM`. (3) Tests on the shared card run about twice HANDOFF's older times: `GREP` 3.9 s against 1.9, `HEAD` 2.3 against 1.0, `HDIRRED` 1.7 against 0.8, `PUSHD` 4.7 against 3.9. `GREP` with the folder named `SYS` is 3.7 s, so the name's case is not the cause. No timing of the old layout from the same day exists, so the cause is not known. (4) `EDIT2`'s golden is the old one and fails: its remake passes the 4.5 s window. (5) Goldens remade, not re-run against: `SHTAB`, `WHERE`, `CHKDSK`, `REGLIB`, `CLOCKCMD`, `CMDLETS`, `TED`, `DBMOD`, `FONTFILE`, `FONTIO`, `THEMED`. The last three were read only in part. Trap: `tools/tests.py` runs `main()` when imported, so importing it runs the whole suite. Passed after the move: `DBDOT` 1.2 s, `DBSHELL` 1.3 s, `HELPSW`, `HELPSW2`, `HELPSW3`, `ZIPS`, `ZIPDEF`, `UNZIPD`, `UNZIPL`, `UNZIPX`. Also done, not committed: `sys/themes` holds `GUI.F08`, `CP437.F08`, the three `CUSTOM-*.GTH`, `THEMED.COM` and `FONTEDIT.COM` (`THEME_PROGRAMS` in `tools/build.py`). `PATH$` in `sd/startup.cmd` and `card/startup.cmd` adds `C:\sys\themes`. Build 5596 ms, the new baseline. Passed: `FONTED` 1.6 s, `HELPSW3` 2.5 s, `THEMED` 2.3 s. `FONTFILE`, `FONTIO` and `FONTOPS` have the new path in their `.IN` and golden and were not run. `CHKDSK` fails: 8 directories against the golden's 7, 13 KB against 12; its golden is not remade. Steps since the full suite: 16. Next: HostFS, in progress, not committed. The user's order (2026-10-30): the ROM runs from `-fsroot`, as X16 users do; `-sdcard` stays. Asm approved for it. `src/asm/hostfs.inc`, included at the end of `fat32dos.s`, serves the 17 disk entry points when `host_on` is set; `HOST_GO` at each entry of `fat32dos.s` goes there. `host_probe`, from `lib_init`, sets `host_on` when x16emu traps `LISTEN`: a JSR to `$FFB1` with carry set; bank 1 has an RTS there, so real hardware, `-sdcard` and `-nohostfs` use FAT32. Also added: `MIST` at `$FFF6` in bank 1, `jmp host_readst` at `$FFB7` in bank 0, `HOST_CWD`, `HOST_LINE`, `HOST_PATHS` in RAM bank 0 from `$AF00`, and RAM bank `HOST_BANK` 12, taken by `bank_init` only on the host. The traps are in the header of `hostfs.inc`; x16emu's source is `src/ieee.c` and `src/main.c` of `github.com/X16Community/x16-emulator`. Status: it builds and runs. Build 2085 ms, the new baseline. Cost: `B1CODE` +2983 bytes ($27FE to $33A5), `CODE` +18, `REGRAM` +123, `KERNELRAM` +3, `FATBSS` +73, and RAM bank 12 on the host only. `host_abs` takes out `.` and `..` itself. `host_find_search` opens a single name first, so a missing one needs no listing. `tools/tests.py --host` runs a test from a folder, `build/tests/HOST`, with no image; it skips a test with a card hook, and it shows all of a run that departs from the golden. On `--host`: `SEEK` ok 1.1 s, `HANDLES` ok 1.1 s, `CWD` ok 1.3 s, `XCOPY` ok 4.0 s, `GREP` ok 2.6 s (3.7 s on the image). `WRITE`, `DIRS` and `CMDLETS` differ only where x16emu has no equivalent: hidden and read-only attributes, and disk sizes. On the image: `GREP` ok 3.7 s, `SEEK` ok 1.2 s. To do: (1) the user's word on a full `--host` run; (2) the tests that must stay on the image (attributes, free space, `CHKDSK`, the card hooks), then the earlier test card plan for those; (3) `tools/release/RUN.BAT` still runs from `SD.IMG`. The folder `card` is tracked and is the source of `build/SD.IMG`, `build/card` and the release card; the folder `sd` is gone. Files the X16 saves on `build/SD.IMG` show in `git status` after a build. `card/startup.cmd`, `6502DOS.INI`, `BIG.TXT` and `Utils` go on the release card as they stand. The xBASE help is `card/sys/xbase/HELPXBASE.HLP`; `HELPDB.COM` stays in `C:\sys`, and the build writes `HELPXBASE.HLP` and `HELPXBASE.IDX` to `build/sys/xbase`, which the test card reads. Tests `HELPDBIDX` and `DBMOD` pass. Not committed. The root `RUN.BAT` is now `RUNCARD.BAT` (`build/SD.IMG`), with `RUNHOST.BAT` beside it (`-fsroot build/card`). A build deletes `build/card`, so files the X16 saves there are lost, and `pull_card` reads only `build/SD.IMG`. The power-on screen prints `SD Card: HostFS` under the host file system, and a space over the last digit of the count. Not run: a case-sensitive host; `.PY` card hooks on the host. `CHKDSK` fails on the shared card, and its golden is not remade. The docs batch is owed too, and the spill cost is a question for the final review.
first (the user), then compiled with `#ROMBANKS` into ROM banks 6 to 8 as
`src/bank3/ROMSHELL.UXB` is; it calls the library through `DB.UXI`. Deferred: D6b's savings
(proposed, below). Ask before any asm.

UXCBASIC built-ins `TRIM$`, `LTRIM$`, `RTRIM$` (2026-10-28), done, committed in b380b7b. Only the
space, `$20`, is trimmed; of a literal the compiler folds a literal.

- `tpl/R-STRING.ASM` `R_TRIM`, 74 bytes, linked only by a program that uses one: entries
  `R_TRIM` (both ends), `.rtrim`, `.ltrim`. Each entry sets C (scan the end) and pushes a C
  (scan the start). ZP_PTR points one past the block during the scans, so y = n is
  character n, up to 255; it goes back before the jump into `R_MID.take`, which copies.
  Trap: with the block pointer, character 255 is y = 256.
- `tpl/T-STRING.ASM` `T_TRIM`, `T_LTRIM`, `T_RTRIM`, 11 bytes a call. Record ids from 224
  on shift by 3, and from 242 on by 4; pyuxc reads them by name.
- `pyuxc/uxc_str.py`: `sg_scan_known`, `sg_function`, `sg_one`, new `sg_trim`.
  `pyuxc/uxc_name.py` `nm_word`: the three are reserved words.
- BIND lines in `lib/STR.UXI` and `UXCBASIC/tests/STRINGS.UXI` (its TRIM TODO lines gone).
  UXC-HELP `## Strings` has a bullet and the fold line.
- Build 13527 ms, every program recompiled (templates changed), the new baseline. Tests:
  new `TRIM` ok 1.7 s (golden read by hand), `STRNS` ok 1.7 s.

UXCBASIC "Shorter string calls" (UXCBASIC plan section 5, 2026-10-28), 3 steps, asm approved
for steps 1, 2 and 3. All 3 steps done and tested, committed in b380b7b. The plan doc's entry is
marked done:

- Step 1, straight to the variable. `sg_target` and `sg_push_target` in `pyuxc/uxc_str.py`:
  when one string function call is the whole right side of `sg_let` (the token after its `)`
  is the end of the line, nothing under it on the stack, the statement's depth), it writes the
  destination block and `T_SCOPY` is left out. Only a block destination, not a STRING
  parameter (`T_SCOPY_P`). `g.sg_need` is the least max the routine writes safely: 0 for
  `LEFT$`, `RIGHT$`, `MID$`, `UCASE$`, `LCASE$`, `TRIM$`, `LTRIM$`, `RTRIM$`; 1 for `CHR$`; 6
  for `STR$`, 11 for a LONG `STR$` (`R_STR` does not cut). `sg_direct_on` has a 0 default in
  `uxc_state.dim()`.
- `tpl/R-STRING.ASM`: `R_MID.take` cuts at the block's max and copies up, so the block may be
  the source (+12 bytes, about +12 cycles a call and +3 a character). `R_CASE` cuts at the
  block's max (+6 bytes, about +10 cycles a call). `T-STRING.ASM` comments say "block".
- Measured with pyuxc: `REST$ = TRIM$(REST$)` 31 to 15 bytes, no temp;
  `TOKEN$ = UCASE$(LEFT$(REST$, SPACE - 1))` 61 to 45 bytes, one temp.
- Step 2, a temp changed in place. `sg_source` notes the source when it is a temp (not
  `K_TEMP_PRINTED`); `sg_target` then writes that temp when step 1 does not apply. It covers
  `UCASE$`, `LCASE$`, `TRIM$`, `LTRIM$`, `RTRIM$`, `LEFT$`, `RIGHT$` and `MID$` (the user).
  Every `sg_target` caller sets `g.sg_source` just before it; `sg_mid` and `sg_left_right`
  keep it across their arguments, which may hold a `STR$` or another call.
- `R_CASE` has its old entry at `R_CASE.main`; `R_CASE` itself first stores A/Y in `ZP_PTR`
  (+4 bytes). New `T_UCASE_SELF`, `T_LCASE_SELF`: `sec`/`clc`, `jsr R_CASE`, 4 bytes.
- Measured with pyuxc, against the same source with the reuse off: `PRINT UCASE$(LEFT$(..))`
  and `TOKEN$ = UCASE$(LEFT$(..)) + "X"` 8 bytes less a statement, one temp less;
  `MID$(TRIM$(..), ..) + "X"` and `LEFT$(STR$(..) + REST$, ..)` the same code, one temp less.
  A program with one temp fewer is 3 bytes shorter.
- Step 3, the block in the word after the `JSR`. New `R_ARG`, 44 bytes: `ZP_PTR` = A/Y
  (`R_ARG.tmp`: `ZP_TMP` = A/Y), then A/Y = the word after its caller's caller's `JSR`, which
  returns past it. It reads the stack at `$104,x` after `phx`/`tsx`, so a routine calls it
  before any push; it keeps X, not C. Entries that read the word: `R_SCAT` (copy),
  `R_SCAT.append`, `R_MID`, `R_LEFT`, `R_RIGHT`, `R_CASE.upper`, `R_CASE.lower`, `R_TRIM`,
  `.rtrim`, `.ltrim`. `R_SCAT.block` is the old entry, for `T_SCOPY_P`. `R_CASE` itself is the
  in-place entry, C given.
- `T_SCOPY`, `T_SCAT`, `T_UCASE`, `T_LCASE` 12 to 5 bytes; `T_MID`, `T_LEFT`, `T_RIGHT`,
  `T_TRIM`, `T_LTRIM`, `T_RTRIM` 11 to 5. Routines: `R_SCAT` +10, `R_CASE` +12, `R_TRIM` +9,
  `R_MID`, `R_LEFT`, `R_RIGHT` +3 each. About +74 cycles a call. pyuxc unchanged: the slot is
  the same S0.
- Measured with pyuxc: `REST$ = TRIM$(REST$)` 15 to 9 bytes. Over src/bas, src/scom, src/dos
  and src/utils (37 programs) the templates save 12249 bytes, against at most 84 bytes of
  routines a program; `SHOW` (1 call) is 47 bytes longer, `CMDSHELL` about 920 shorter,
  `GUIDEMO` about 2100.
- Build 13658 ms, every program recompiled, the new baseline. Tests: `TRIM` ok 1.7 s,
  `STRNS` ok 1.7 s, new `STRCALL` ok 1.7 s (golden read by hand: a cut at max 3, each call
  on its own variable, the in-place cases, a string call in the arguments of a call on a
  temp), `STRLR` ok 1.6 s, `STRSUB` ok 1.6 s.

The DB decisions of 2026-10-28 are in `docs/DB.PLAN.md`: MSBASIC's float in DB.COM, trimmed of
`LOG`, `SQR`, `FPWRT`, `EXP` and the polynomials, `N` fields of 1 to 10 characters, and the `N`
rewrite in the key. The DB work through A2c4b is committed in f16cde7.

The sprite, VRAM and graphics plan is under Next, at "sprite commands in namespace VERA". The
user's answers (2026-11-06):

1. The ROM call `vera`, in bank 1, with a function number: yes. Call 53 is `absread` now; `vera`
   is call 61, entry `$03F7`.
2. Graphics in a call of its own, `gfx`, call 62, entry `$03FA`.
3. Modes: SCREEN 1 (640x240, 4 colors), SCREEN 2 (40x30 text, 320x240, 16 colors) and SCREEN 3
   (40x25 text, 320x200, 256 colors). The text map stays at $10000.
4. VERA FX (the line helper, cache writes) with a plain fallback: yes.
5. The UXCBASIC SUBs in namespace VERA: yes.
6. The MSBASIC statements `SPRITE n` and its clauses, MASK kept, `SPRITE CLEAR HIT`,
   `SPRITEHIT(g)`, VMEMSET, MEMCPYMV, MEMCPYVM and VLOAD: yes.
7. MSBASIC's VPOKE and VPEEK take a 17-bit address, and `tests/vera.bas` changes with them: yes.
8. The ROM does not turn sprites off when a program exits.

Bank 1 has 2810 bytes free: B1CODE ends at $F4A5, FARIRQ1 starts at $FFA0. The IRQ does not
touch the VERA address registers. Call 61 takes its function in Y, as `db` and `fp` do (the
user, 2026-11-06).

Steps, one at a time:

- V1 done: call 61 `vera` in `src/asm/vera.s`, functions 0 `vpeek` and 1 `vpoke`; `api.py`
  has VERA_FUNCTIONS, `genapi.py` its table. 55 bytes; B1CODE ends at $F4DC, 2755 bytes free.
  `build.py`: exit 0, 19.49 s, every program compiled again since `api.inc` changed; no card
  file changed. `DOS.UXI` has `API_VERA`. No test yet. Not committed.
- V2 done: functions 2 `vfill` (`A` into `r1` bytes), 3 `vwrite` (`r2` bytes, RAM at `r1` to
  VRAM) and 4 `vread` (`r2` bytes, VRAM to RAM at `r1`), increment 1, a count of 0 for none,
  `r1` kept. `vera.o` is 183 bytes, 128 more; B1CODE ends at $F55C, 2627 bytes free.
  `build.py`: exit 0, 1.36 s, the ROM only. No test yet. Not committed.
- V3 done (the user chose the I/O-page stream): call 3 `read` on a file with a buffer in
  `IO_PAGE`, $9F00-$9FFF (new in `mem.inc`), puts every byte at that one address: `lib_read`
  passes carry set to `fat32_read`'s stream copy, `host_read` passes it to MACPTR, and
  `host_advance` keeps `fat32_ptr` in place. Function 5 `vload`: `X` a file's handle, `r0` the
  VRAM address with bit 16 in `A`, `r1` the count; it reads into `VERA_DATA0` and keeps `r0`;
  out `r1` the bytes read. A device handle is out of contract. Call 61's errors are now 1, 5,
  6, 21, 30. 52 bytes of bank 1: B1CODE ends at $F590, 2575 bytes free. The SD stream copy is
  18 cycles a byte. `build.py`: exit 0, 1.34 s, outer 1510 ms, the ROM only. No test yet; MACPTR
  stream mode on x16emu's host is untried. Not committed.
- V4 done (the user chose field numbers and a latch in the IRQ): functions 6 `sprset` (`X`
  sprite, `A` field, `r0` value; fields 0 depth, 1 flip, 2 collision mask, 3 palette offset,
  4 width, 5 height, 6 mode, from the tables `vera_field_byte`, `_shift`, `_mask`), 7 `sprmove`
  (`r0` x, `r1` y), 8 `sprshape` (`r0` VRAM address / 32, the mode kept), 9 `sprhits` (`A`
  bits 0 to 3), 10 `sprclear` and 11 `palette` (`X` entry, `r0` $0RGB). `SPRITES` = $1FC00 in
  `mem.inc`. The VSYNC IRQ ORs `VERA_ISR` bits 7 to 4 into `sprite_hits` (KERNELRAM, 1 byte,
  zeroed at reset): 11 bytes of bank 0, 12 cycles a frame. 198 bytes of bank 1: B1CODE ends at
  $F656, 2377 bytes free. `build.py`: exit 0, 1.34 s, outer 1496 ms, the ROM only. No test yet.
  Not committed.
- V5 done: `lib/VERA.UXI` wraps each function in an ASM block that runs `jsr $03F7` (an ASM
  `jsr NAME` takes NAME as a label, so not a CONST): `VPEEK`, `VPOKE`, `VMEMSET`, `MEMCPYMV`
  (RAM source first), `MEMCPYVM`, `VLOAD` (returns the bytes read, sets `VERA.ERROR`),
  `SPRITE_SET` with `ENUM SPRITE_FIELD` (DEPTH, FLIP, MASK, PALETTE, WIDTH, HEIGHT, MODE),
  `SPRITE_MOVE`, `SPRITE_SHAPE` (address / 32), `SPRITE_HITS`, `CLEAR_HITS` (a name is 16
  characters at most), `PALETTE`. A VRAM address is a ULONG. All 12 together: 333 bytes of
  region 3; a SUB adds bytes only when called. A scratch program calling each compiled; not
  run. MSBASIC's `K_VPEEK` and `K_VPOKE` call `API_VERA` through `DOS_VREG` (r0 = LINNUM, X =
  bank bit 0): 31 bytes, 2 fewer, plus the gate's cycles a call; `stz VERA_CTRL` dropped.
  MSBASIC `make CC65=tools/cc65/bin build/6502dos.bin`: exit 0, 287 ms. `build.py`: exit 0,
  9.34 s, 6 programs recompiled for the newer `VERA.UXI`. No test yet. Not committed.
- V6 done: MSBASIC's `VPEEK(addr)` and `VPOKE addr,n` take one address, 0 to $1FFFF, else
  ?ILLEGAL QUANTITY. `GETVADR` in `poke.s` (`CONFIG_VERA`): LINNUM = bits 0 to 15, A = bit 16;
  it shares GETADR's tail through the new label `GETADR_QINT`. `K_VPEEK` and `K_VPOKE` take
  A = bit 16; `DOS_VREG` lost its `and #$01`. Bytes: VPEEK 34 (9 fewer), VPOKE 14 (1 fewer),
  GETVADR 16, DOS_VREG 2 fewer: 4 more in all. `tests/vera.bas` and both goldens
  (`vera.out`, `vera.rom.out`) rewritten for the new syntax, plus `VPEEK($1FFFF)`. Doc lines
  still on the old `VPEEK(bank,addr)`: MSBASIC `CLAUDE.md`, `README.md`, `docs/keywords.md`,
  `docs/changes.md` (a new entry). MSBASIC make: exit 0, 281 ms. `build.py`: exit 0, 1.46 s,
  outer 1623 ms. No test yet. Not committed.
- V7a done: MSBASIC statements `VMEMSET addr,n,len`, `MEMCPYMV ram,addr,len`, `MEMCPYVM
  addr,ram,len` (`vera.s`), a len of 0 for none. `VGETV` puts a video address in `VADR` and
  `VBANK`, `VGETR` a RAM address in `VARG`, `VGETLEN` ",len" in LINNUM; `VADR`, `VARG`, `VBANK`
  are 5 bytes of IORAM (28 free). Target primitives `K_VMEMSET`, `K_VWRITE`, `K_VREAD` (stubs in
  the sim); in 6502dos they call 61's vfill, vwrite, vread through `DOS_VBLK` (r0 = VADR, r1 =
  VARG, r2 = LINNUM, X = VBANK). Bytes of bank 2: vera.s 85, keywords 29, 6502dos_extra.s 52;
  166 in all, 3249 free before $FFA0. Token numbers past SCREEN move up 3 (`TOKEN_GO` $EA).
  Proposed, not done: vfill's count in r2, as vwrite's, saves 8 bytes of `K_VMEMSET` (ROM
  `vera.s`, `VERA.UXI` `VMEMSET`, `docs/API.md` change with it). `tests/vera.bas` has 6 new
  lines; both goldens extended by hand. MSBASIC make of 6502dos and sim: exit 0, 440 ms.
  `build.py`: exit 0, 1.37 s, outer 1550 ms. No test yet. Not committed.
- V7b done: MSBASIC statement `VLOAD "name",addr` (`vera.s`) copies the whole file, raw, to
  video memory; a missing file is ?FILE NOT FOUND. `K_VLOAD` (a stub in the sim) opens the
  file with `K_OPEN`, calls 61's vload $8000 bytes a call through `DOS_VBLK` (VARG = the
  count), adds $8000 to VADR and VBANK after a full read, stops on a short read or a read
  error, then closes. Bytes of bank 2: vera.s 12, keyword 7, 6502dos_extra.s 57; 76 in all,
  3173 free before $FFA0. Tokens past VLOAD move up 1 (`TOKEN_GO` $EB, 20 left).
  `tests/vera.bas` has 5 new lines: write "AB" to `vera.tmp`, VLOAD it to $1F000 (ROM 65 66,
  sim 0 0), a missing file (ROM the error, sim prints SIM), $20000, no address; both goldens
  extended by hand. A file over $8000 bytes is untested. MSBASIC make of 6502dos and sim:
  exit 0, 416 ms. `build.py`: exit 0, 1.32 s, outer 1474 ms. No test yet. Not committed.
- V7c done (the user chose tokens gated to SPRITE, XYSIZE in pixels): MSBASIC statement
  `SPRITE n clause ...` (`vera.s`), clauses ON, OFF, AT x,y, SHAPE s, COLOR c, LOWCOL,
  HICOL, XYSIZE w,h (8, 16, 32, 64 pixels; `SPR_SIZE` makes the code), XYFLIP x,y, ZDEPTH z,
  MASK m, in any order; `SPRITE CLEAR HIT`; the function `SPRITEHIT(g)`, -1 or 0 for mask
  bit g. VBANK holds n. The 10 clause words (OFF to HIT) are keywords after `<`, before
  TOKEN_SGN; `program.s` L24A8 crunches them only while DATAFLG bit 7 is set, which the
  SPRITE token sets and ':' clears. Trap: plain-text clause words fail after a variable
  (`Y SHAPE` reads as the variable YS). Dispatch: `SPR_TABLE` by token, the clause's RTS
  back to `SPR_CLAUSE`. Target primitives `K_SPRSET`, `K_SPRMOVE`, `K_SPRSHAPE`,
  `K_SPRCLEAR`, `K_SPRHITS` (stubs in the sim, sprhits 0) call 61 through `DOS_VBLK`. Bytes of
  bank 2: vera.s 229, keywords 65, `program.s` gate 18, 6502dos_extra.s 22; 336 in all, 2837
  free before $FFA0. Tokens: SPRITE $AF, OFF to HIT $C9 to $D2, `TOKEN_GO` $F7, 8 left. No new
  RAM. `tests/vera.bas` has 10 new lines: every clause read back with VPEEK at $1FC08, a
  variable before a clause, AT and OFF as variables outside SPRITE, SPRITEHIT after CLEAR,
  ?SYNTAX for `AT 5`, LIST of a SPRITE line; both goldens extended by hand. The ROM's
  SPRITEHIT 0 assumes no other sprite with a mask bit overlaps. MSBASIC make of 6502dos and
  sim: exit 0, 448 ms. `build.py`: exit 0, 1.37 s, outer 1532 ms. No test yet. Not committed.
- Fix done (the user's ask): `PRINT GO` reached UNARY with a token past MID$ and jumped
  through bytes past UNFNC. UNARY (`eval.s`) now gives ?SYNTAX for a token past
  `TOKEN_MIDSTR` (new name on MID$ in `token.s`); the check sits in UNARY, as 4 bytes at L2D74
  push `bcs FRM_VARIABLE` out of range. 4 bytes, 4 cycles a function call, both targets.
  `tests/errors.bas` has `print go`, the golden ?SYNTAX ERROR, extended by hand. MSBASIC make
  of 6502dos and sim: exit 0, 531 ms. `build.py`: exit 0, 1.36 s, outer 1517 ms. No test yet.
  Not committed.
- Call 62 `gfx`, steps (2026-11-06): G1 the call, `mode` 0 and 1, `clear`; G2 the console's
  ROWS and COLUMNS as variables, then screens 2 and 3; G3 `pset`, `point`; G4 `line`, VERA FX
  with a plain fallback; G5 `frame`, `rect`, `circle`; G6 `char`; G7 MSBASIC's statements and
  the SUBs in `VERA.UXI`. The user (2026-11-06): `exit` puts screen 0 back.
- G1 done: call 62 `gfx`, entry `$03FA`, in `api.py` (`GFX_FUNCTIONS`) and `genapi.py`;
  functions 0 `mode` (`A` 0 the text alone, 1 the text over a 640 by 240 bitmap at 2 bpp at
  `BITMAP` = $00000, 38400 bytes; tables `gfx_config`, `gfx_tilebase`) and 1 `clear` (`A`
  color 0 to 3, every byte of the bitmap, 9 cycles a byte, about 43 ms). New
  `src/asm/gfx.s`; `api_gfx` in `vera.s` adds VERA_COUNT to Y and runs `vera_table`, which
  holds gfx's routines after vera's. `mem.inc`: `VERA_L0_CONFIG`, `_TILEBASE`, `_HSCROLL_H`,
  `BITMAP`, `BITMAP_SIZE`. `exec_quit` (`exec.s`) turns layer 0 off. Bytes: bank 1 81 (gfx.s
  68, dispatch and table 13), B1CODE ends at $F6A7, 2297 free; bank 0 6. No RAM. Trap for G7:
  `VERA.UXI`'s SAVE_RECT stack starts at VRAM $00000, inside the bitmap. `build.py`: exit 0,
  19.89 s, outer 20086 ms, every program compiled again for `DOS.UXI`'s `API_GFX`. No test yet:
  no program calls 62 until G7. Not committed.
- G2a done: the console's size is in kernel ZP, `con_last_row` and `con_last_col` (`console.s`,
  rows and columns less 1, adjacent for ansi's locate), set in `con_init` from `ROWS` and
  `COLUMNS`, now boot values only. All 23 uses read them; `ansi_last` is gone. Nothing sets
  them yet; G2b does. Bytes: bank 0 about +10 by count (con_init 8, the `inx`/`iny` of 4 uses,
  less 4 for `ansi_last` and its zp,x), 2 ZP; kernel ZP is now full, $80 of $80. A compare or
  load of the size takes 1 cycle more; `put` 1 more a character. `build.py`: exit 0, 1.35 s,
  outer 1497 ms. No test yet. Not committed.
- G2b done: `gfx_mode` takes screens 0 to 3 from 7 tables by screen (L0_CONFIG, L0_TILEBASE,
  DC_HSCALE, `con_last_col`, `con_last_row`, DC_VSTART, DC_VSTOP), then clears the text and
  puts the cursor home by `FARCALL clear, jsrfar1`. Screen 2: HSCALE $40, 4 bpp, 40x30.
  Screen 3: HSCALE $40, 8 bpp, 40x25, DCSEL 1 VSTART 20 and VSTOP 220 (lines 40 to 440 of
  480). `gfx_clear` takes the depth from L0_CONFIG: 2 bpp by `gfx_nibble` then 4 bpp, the
  nibble in both halves; 8 bpp the color itself; 150 pages, or 250 on screen 3 (about 72 ms).
  Screen 0 is out of its contract. `exec_quit` runs `gfx_mode` 0 when DC_HSCALE bit 7 is
  clear (screens 2 and 3), so a text program's exit keeps its screen. `mem.inc`:
  `VERA_DC_VSTART`, `_VSTOP`, `BITMAP3_SIZE`. `console.s` exports `clear` and, zp,
  `con_last_row`, `con_last_col`. `api.py`'s notes for 62 changed; `api.inc` did not. Bytes:
  bank 1 93 (gfx.o 161), B1CODE ends at $F704, 2204 free; bank 0 15 (`exec_quit` 13, and
  `exec_fail`'s `bra exec_unwind` and the `bra exit_normal` before `@start` became `jmp`, out
  of range). No RAM. `exec_quit` 7 cycles more on 80 columns. Untried: that layer lines start
  at DC_VSTART. `monitor.s` `LINE_MAX` 79 is untouched; the monitor runs after `exit`, in 80
  columns. Proposed: DC_VSTOP as 240 less DC_VSTART (`eor #$FF`, `sec`, `adc #240`) saves 2
  bytes. `build.py`: exit 0, 1.35 s, outer 1504 ms. No test yet: no program calls 62 until
  G7. Not committed.
- G3 done: gfx functions 2 `pset` (`A` color, `r0` x, `r1` y) and 3 `point` (`r0` x, `r1` y;
  returns `A` the color), in `gfx.s`, `vera_table` and `api.py` (call 62 now lists `r0`, `r1`
  in and `A` out). `gfx_at` points port 0 at the pixel's byte: y times 5 times 32 (160 bytes
  a row) or 64 (320), worked in VERA_ADDR_M:A, plus x / 4, x / 2 or x by L0_CONFIG; it returns
  Y = the pixel's place, x AND `gfx_place_and` OR `gfx_place_or`, into `gfx_mask` (the bits)
  and `gfx_shift` (down to bit 0). `gfx_spread` (from `gfx_clear`) puts the color in every
  pixel of a byte, so `pset` needs no shift: old EOR color AND mask EOR old. Bytes: bank 1 163
  (gfx.o 161 to 320, 4 in `vera_table`), B1CODE ends at $F7A7, 2041 free; bank 0 0. No RAM.
  Cycles, by count: `gfx_at` about 190 on screen 1; `pset` about 270 on screen 1, 230 on
  screen 3; `point` about 235 on screen 1. Proposed: a table of the 240 row addresses (480
  bytes) saves about 90 cycles a pixel. `api.inc` gained `GFX_PSET`, `GFX_POINT`; `DOS.UXI`
  did not change. `build.py`: exit 0, 1.50 s, outer 1662 ms. No test yet: no program calls 62
  until G7. Not committed.
- G3 row table done: `gfx_at` reads row y's address from `gfx_row_high` (240 bytes, by y) and
  `gfx_row_low` (8 bytes, by y AND 7: the low byte of y times 160 repeats every 8 rows), and
  doubles it on screen 3; it no longer multiplies. Bytes: bank 1 +237 (gfx.o 320 to 557: code
  -11, tables +248), B1CODE ends at $F894, 1804 free; bank 0 0. No RAM. Cycles, by count: the
  row part 108 to 34 on screens 1 and 2, 120 to 41 on screen 3, so `pset` about 196 on screen
  1, `point` about 161; `gfx_row_high` crosses a page, +1 for y from 14. `build.py`: exit 0,
  1.40 s, outer 1560 ms. No test yet. Not committed.
- G4a done (the plain line, every screen; G4b adds VERA FX on screens 2 and 3): gfx function
  4 `line` (`A` color, `r0` `r1` to `r2` `r3`, both ends included), Bresenham through
  `gfx_plot`, the new entry of `pset` after `gfx_spread`, so the color is spread once a line.
  `r4` = |dx|, `r5` = minus |dy|, `r6` the error, `r7` bit 7 x rises, bit 6 y rises, high
  byte the color; the error times 2 sits in X:Y while it steps. Returns `r0` `r1` = `r2` `r3`;
  changes `r4` to `r7`. `api.py`: call 62 in `A r0-r3`, out `A r0 r1 r4-r7`. Bytes: bank 1
  +179 (gfx.o 557 to 734, `vera_table` 2), B1CODE ends at $F947, 1625 free; bank 0 0. No RAM.
  Cycles, by count: about 250 a pixel on screen 1, about 100 of them the stepping, so a line
  640 across about 20 ms. `build.py`: exit 0, 1.34 s, outer 1501 ms. No test yet. Not
  committed.
- G4b done (VERA FX line on screens 2 and 3): `gfx_line` calls `gfx_line_fx` after its setup;
  carry set means FX drew the line, else the plain loop runs. `gfx_line_fx` runs on 4 or 8 bpp
  with DC_VER0 = 'V' and a version of 0.3.1 or later, read at DCSEL 63 each line. It points
  ADDR1 at the first pixel through `gfx_at` with ADDRSEL 1, sets ADDR1_H to the major axis's
  step and the nibble address, and ADDR0_H to the minor axis's step: 4 bpp x by the nibble
  increment ($04), y by 160 ($D0); 8 bpp x by 1 ($10), y by 320 ($E0); DECR ($08) when the
  axis falls. The slope is minor * 1024 / major by 10 shift-subtract steps, then (q + 1) / 2
  into FX_X_INCR, written after FX_CTRL = line draw ($01, $05 with 4-bit mode on 4 bpp) so the
  position starts at half a pixel. It writes the color to DATA1 major + 1 times, then clears
  FX_CTRL and VERA_CTRL and sets `r0` `r1` = `r2` `r3`. The rounded slope keeps each pixel
  within 0.31 of the true line for majors to 319, so both ends are exact; a pixel between them
  can differ by one from the plain steps. IRQ touches only VERA_ISR, so FX needs no SEI.
  mem.inc: VERA_DC_VER0 to 3, VERA_FX_CTRL, VERA_FX_X_INCR_L and _H. Not checked: the nibble
  address 0 is the left pixel, as VERA's 4 bpp layout. Bytes: bank 1 +238 (gfx.o 734 to 972),
  B1CODE ends at $FA35, 1386 free; bank 0 0. No RAM. Cycles, by count: about 650 setup (400 of
  them the divide) and 11 a pixel, so a line 320 across about 0.5 ms against about 10 ms
  plain. `build.py`: exit 0, 1.37 s, outer 1520 ms. No test yet. Not committed.
- G5a done (`frame` and `rect`; G5b `circle`): gfx functions 5 `frame` and 6 `rect` (`A`
  color, `r0` `r1` to `r2` `r3`, `r0` <= `r2`, `r1` <= `r3`), in `gfx.s`, `vera_table` and
  `api.py`; they keep `r0` to `r3` and change `r4` to `r7`. One row loop serves both: `r7`
  bit 7 set for `frame` (`sec`, then `.byte $24`, a BIT zp that skips `rect`'s `clc`), `r7+1`
  the spread color, `r6` the top row. `rect` fills every row; `frame` fills the top and bottom
  rows and plots `r0` and `r2` on the rows between. `gfx_span` fills row `r1` from `r0` to
  `r2`: `gfx_at` on `r2` (through `gfx_swap`, which swaps `r0` and `r2`) gives the last byte's
  address into `r4` and its mask (`gfx_right`) into `r5`; `gfx_at` on `r0` gives the first; the
  first byte takes the `gfx_left` mask, then increment 1, a read of DATA0 to step, the whole
  bytes between, and the last byte masked with no increment. The first byte alone takes both
  masks. Bytes: bank 1 +209 (gfx.o 972 to 1177, `vera_table` 4), B1CODE ends at $FB06, 1177
  free; bank 0 0. No RAM. Cycles, by count: about 440 a row and 9 a byte, so a `rect` of
  screen 1 about 56 ms and of screen 3 about 83 ms; a `frame` of screen 1 about 12 ms.
  `build.py`: exit 0, 1.42 s, outer 1586 ms. No test yet. Not committed.
- G5a FX fill done: with VERA FX (`gfx_fx_ok`, the version check out of `gfx_line_fx`, carry
  set for 0.3.1 or later), `rect` and `frame` load the spread color into the 4 bytes of the
  FX cache (DCSEL 6) and set `r7` bit 7; `frame`'s flag moves to bit 6. `gfx_span`'s whole
  bytes then go: bytes one by one up to a 4-byte boundary, groups of 4 by cache write
  (FX_CTRL $40, increment 4, nibble mask 0), and the rest one by one. Fewer than 4 after the
  boundary: all one by one. It works on every depth, 2 bpp too. Trap: FX stays on through the
  groups; an IRQ that wrote VRAM or VERA_CTRL would break the row. Bytes: bank 1 +123 (gfx.o
  1177 to 1300), B1CODE ends at $FB81, 1054 free; bank 0 0. No RAM. Cycles, by count: about
  2.3 a byte in the groups plus about 90 a row, so a `rect` of screen 1 about 26 ms (56) and of
  screen 3 about 32 ms (83). `build.py`: exit 0, 1.38 s, outer 1542 ms. No test yet. Not
  committed.
- G5b done (`circle`): gfx function 7 `circle` (`A` color, `r0` `r1` the center, `r2` the
  radius, the whole circle on the bitmap, so below 120), in `gfx.s`, `vera_table` and
  `api.py`; it keeps `r0` to `r3` and changes `r4` to `r7`. Midpoint steps from x = the radius,
  y = 0, while x >= y, signed so radius 0 plots one pixel: `r4` the center's x, `r5` its y,
  `r5+1` x, `r7` y, `r6` the 16-bit error, `r7+1` the spread color. `@eight` plots the 8
  points as `@four` (x +- `r5+1`, y +- `r7`), a swap of `r5+1` and `r7`, `@four` again and the
  swap back; `@two` plots both x for one y through `gfx_plot`. Bytes: bank 1 +169 (gfx.o 1300
  to 1467, `vera_table` 2), B1CODE ends at $FC2A, 885 free; bank 0 0. No RAM. Cycles, by
  count: about 1330 a step of 8 pixels, about 0.71 times the radius steps, so radius 100 about
  12 ms. `build.py`: exit 0, 1.38 s, outer 1559 ms. No test yet. Not committed.
- G6 done (`char`): gfx function 8 `char` (`A` color, `r0` `r1` the top left, `r2` the
  character, 0 to 255, the whole 8 by 8 glyph on the bitmap), in `gfx.s`, `vera_table` and
  `api.py`. The glyph comes from the live font at `CHARSET` ($1F000) through data port 1,
  increment 1; port 0 stays on the pixels, and `VERA_CTRL` is 0 again before the rows. Set
  bits plot through `gfx_plot`; clear bits keep the bitmap. A row ends at its last set bit.
  Returns `r0` = x + 8 and `r1` as it came; changes `r4` to `r6` (`r4` the left x, `r5` the
  rows left, `r5+1` the row's bits, `r6+1` the spread color). Trap: an IRQ that moved port 1
  would break the glyph. Bytes: bank 1 +112 (gfx.o 1467 to 1577, `vera_table` 2), B1CODE ends
  at $FC9A, 774 free; bank 0 0. No RAM. Cycles, by count: about 126 a set bit, 21 a bit up to
  a row's last set bit, 30 a row; `A` about 3900 (0.5 ms), a solid block about 10700 (1.3 ms).
  `build.py`: exit 0, 1.38 s, outer 1541 ms. No test yet. Not committed.
- G7a done (`SCREEN`): MSBASIC's `K_SCREEN` (`6502dos_extra.s`) runs call 62's `mode` with
  `A` = the screen; `SCREEN`'s contract (`vera.s`) is now 0 to 3. The sim's stub is unchanged.
  Open: `WIDTH` (80) and `WIDTH2` (70) in `defines_6502dos.s` are fixed, so screens 2 and 3
  (40 columns) keep BASIC's line width and comma stops of 80. Bytes: bank 2 +5, EXTRA ends at
  $F493, 2828 free. No RAM. `build.py`: exit 0, 1.38 s, outer 1539 ms. No test yet. Not
  committed.
- G7b done (`PSET X, Y, C`): a new statement keyword after `SCREEN` (`token.s`). `PSET`
  (`vera.s`) reads x into `VADR`, y into `VARG` and C into A; `K_PSET` (`6502dos_extra.s`) runs
  call 62's `pset` through `DOS_VBLK`. The sim's `K_PSET` does nothing. New `VGETXY` (`vera.s`)
  reads "X, Y" for `PSET` and `SPRITE ... AT`, which saved 3 bytes. Bytes: bank 2 +29, EXTRA
  ends at $F4B0, 2799 free. No RAM. `build.py`: exit 0, 1.37 s, outer 1529 ms. No test yet. Not
  committed. `keywords.md` is not yet updated (doc batch).
- G7c done (`POINT(X, Y)`): a new function keyword after `VPEEK` (`token.s`), caught in
  `FRM_ELEMENT` (`eval.s`). `VPOINT` (`vera.s`; the label `POINT` is taken) reads x through
  `MKINT` onto the stack and y through `COMBYTE`, so `LINNUM`, `VADR` and `VARG` are kept and
  `PSET X, Y, POINT(X2, Y2)` works. `K_POINT` (`6502dos_extra.s`) sets r0 and r1's low byte and
  runs call 62's `point`. The sim's `K_POINT` gives 0. Bytes: bank 2 +57, EXTRA ends at $F4E9,
  2742 free. No RAM. `build.py`: exit 0, 1.51 s, outer 1689 ms. The user's emulator test
  passes: `SCREEN 1: PSET 10,10,2: PRINT POINT(10,10)` prints 2. Not committed.
- G7d done (`LINE`, `FRAME`, `RECT X1, Y1, X2, Y2, C`): three statement keywords after `PSET`
  (`token.s`). One body in `vera.s`: each entry loads call 62's number (4, 5, 6) and skips the
  next `lda` with `$2C`. x1, y1 go to `VXY` (4 bytes of IORAM, just before `VADR`), x2, y2 to
  `VADR` and `VARG`. `K_SHAPE` (`6502dos_extra.s`) copies the 8 bytes to r0 to r3 and runs
  call 62; an `.assert` holds `GFX_LINE` = 4, `GFX_FRAME` = 5, `GFX_RECT` = 6. The sim's
  `K_SHAPE` does nothing. Bytes: bank 2 +72, EXTRA ends at $F531, 2670 free. RAM: 4 bytes of
  IORAM, off BASIC's free RAM. `build.py`: exit 0, 1.36 s, outer 1515 ms. No test yet. Not
  committed.
- G7e done (`CIRCLE X, Y, R, C`): a new statement keyword after `RECT` (`token.s`). `CIRCLE`
  (`vera.s`) reads x into `VADR`, y into `VARG`, R into `LINNUM` through `VGETLEN`, and C into
  A. `K_CIRCLE` (`6502dos_extra.s`) loads `GFX_CIRCLE` and skips `K_PSET`'s `ldy` with `$2C`,
  so `DOS_VBLK` sets r0 to r2. R is 0 to 255: `gfx_circle` reads r2's low byte only. The sim's
  `K_CIRCLE` does nothing. Bytes: bank 2 +24, EXTRA ends at $F549, 2646 free. No RAM.
  `build.py`: exit 0, 1.39 s, outer 1553 ms. No test yet. Not committed.
- G7f done (screen clear): `gfx_mode` (`gfx.s`) calls `gfx_clear` with color 0 on screens 1
  to 3, so `SCREEN 1` no longer shows the old VRAM. About 43 ms on screens 1 and 2, 72 ms on
  screen 3. `tools/api.py` row of `GFX_MODE` says so. Bytes: bank 1 +5. No RAM. `build.py`:
  exit 0, 1.46 s, outer 1817 ms. The user's emulator test passes: `SCREEN 1` is black, and
  `RECT` and `PSET` draw. Not committed.
- G7g done (`CHAR X, Y, A$, C` or `CHAR X, Y, CODE, C`): a new statement keyword after
  `CIRCLE` (`token.s`). `CHAR` (`vera.s`) reads x into `VADR`, y into `VARG`, the text as
  `TEXTAT` does (through `FRMSTRCHR`), and C into `VBANK`, then frees the text with
  `FRETMP` after C, so C's own strings cannot overwrite it. `K_CHAR` (`6502dos_extra.s`) counts
  the characters in `VXY`, walks `INDEX`, and runs call 62's `char` for each; `gfx_char`
  returns r0 = x + 8, so the next glyph sits 8 pixels right. A text of length 0 draws none.
  The sim's `K_CHAR` does nothing. Bytes: bank 2 +76, EXTRA ends at $F595, 2570 free. No RAM.
  `build.py`: exit 0, 1.38 s, outer 1556 ms. No test yet. Not committed.
- G7h done: `FRMSTRCHR` (`textat.s`) evaluates a string or a character code and returns the
  string's descriptor, or CHR$(code)'s, in FAC. It replaces `CHRSTUB` and the `FRMEVL`,
  `bit VALTYP`, `bmi` lines in `TEXTAT`, `RPT$` (`rpt.s`) and `CHAR` (`vera.s`). Its `bmi`
  reaches `TA_PUTS`'s `rts`. `rpt.s` keeps a copy for a build without `CONFIG_TEXTAT`. Bytes:
  bank 2 −14, EXTRA ends at $F587, 2584 free. No RAM. `build.py`: exit 0, 1.43 s, outer
  1590 ms. `make sim`: exit 0. No test yet. Not committed.
- G7i done: `MSBASIC/Makefile` takes `CC65 ?= ../tools/cc65/bin`, the repo's ca65 and ld65.
  `make sim 6502dos`: exit 0, outer 501 ms. The repo has no `sim65`, and none is installed, so
  `make test` and `make run` fail; `tests/run.py` looks for `sim65` in
  `C:\8bitProgramming\cc65\bin`, which is gone. Not committed.
- G7j done: `VERA.UXI` has call 62's SUBs, thin wrappers through `$03FA`: `SCREEN(MODE)`,
  `CLEAR(COLOR)`, `PSET(X, Y, COLOR)`, `POINT(X, Y)`, `LINE`, `FRAME` and `RECT(X1, Y1, X2, Y2,
  COLOR)`, `CIRCLE(X, Y, RADIUS, COLOR)`, `CHAR(X, Y, CHARACTER, COLOR)`; X is a UWORD, Y and
  the rest UBYTEs. New `R3` at `$08`. A scratchpad `GFXDEMO.UXB` that calls all nine compiles:
  exit 0, 286 ms, region 3 262 bytes. No ROM change. `build.py`: exit 0, 9.24 s, outer 9435 ms,
  GUIDEMO, HELPED, THEMED and XT compiled again; GUIDEMO and XT are byte for byte the same.
  Not a baseline. The SAVE_RECT trap stays: its stack starts at VRAM $00000, in the bitmap. No
  test yet. Not committed.
- G7k done: two graphics samples draw one picture on screen 2: the 16 color swatches (RECT), a
  dotted rule (PSET), a FRAME, a title (CHAR), a fan of LINEs, ten CIRCLE rings in colors 1 to
  10; after a key, screen 0 and the POINT of the largest ring, 10. `card/source/basic/GFXDEMO.bas`
  for MSBASIC; `UXCBASIC/samples/GFXDEMO.UXB` for UXCBASIC, with a DRAW_TEXT SUB over
  `VERA.CHAR`. The UXB compiles: exit 0, 274 ms, 1779 bytes, region 3 251 bytes. No ROM change,
  no build. Not committed.
- G7k fix: the first `GFXDEMO.bas` had LF line ends. `LOAD` ends a line on CR only, so the file
  read as one 806-character line, and each character past `LINE_MAX` (80) sounded a BEL. The
  file now has CR LF ends, longest line 78. The user's emulator test passes: `LOAD` and `RUN`
  draw the picture.
- G7l done (LF line ends): `INLIN_READ` (`MSBASIC/src/inline.s`, `CONFIG_HOSTED`) ends a line
  on LF when it holds text; an LF on an empty line, as the LF of CR LF, is dropped. So LF-only
  files load, and CR LF files and `INPUT#` read as before. The test sits on the
  control-character path: no cycles more for a printable character. The sim is unchanged: its
  `K_READ` turns LF into CR. Bytes: bank 2 +7, EXTRA ends at $F58E, 2577 free. No RAM.
  `build.py`: exit 0, 1.35 s, outer 1496 ms. No test yet. Not committed. `changes.md` entry in
  the doc batch.
- G7m done (the SAVE_RECT trap): `VERA.UXI`'s box stack starts past the bitmap. New
  `STACK_BASE` (UBYTE), the high byte of the stack's first VRAM address. `SCREEN` sets it, $00
  on screen 0, $96 on screens 1 and 2, $FA on screen 3, and empties the stack (`STACK_TOP` =
  `STACK_BASE` times 256). `RESTORE_RECT` is empty when `STACK_TOP` is the base. `SAVE_RECT` is
  unchanged; it stops at $0FFFF as before. Room: screen 0 65536 bytes (13 full screens, so
  VERABOX keeps its golden), screens 1 and 2 27136, screen 3 1536. Bytes: `RESTORE_RECT` +5,
  `SCREEN` +22, RAM +1; GUIDEMO, HELPED and XT +6 each; GFXDEMO.UXB 1804 bytes, region 3 276.
  `build.py`: exit 0, 8.95 s, outer 9107 ms, the 6 VERA.UXI programs compiled again. No test
  yet. Not committed.
- G7n done (a test of G7m): new `tests/VERAGFX.UXB`. Screen 2 sets the bitmap's first and last
  pixels, fills the stack with full screens, reads the pixels back, then restores every box and
  one more and reads cell 0, 0. Screen 3 counts full screens and 40 by 10 boxes and reads its
  pixels. Screen 0 counts full screens again. `tests/VERAGFX.OUT` is written by hand, the
  predicted output: `5 5 6 8001`, `0 1 200 201`, `13`; not yet run. Compiles: 1769 bytes,
  region 3 629, 286 ms. Not committed.
- Doc batch of V1 to G7n, in 3 parts, one commit: part 1 MSBASIC (`keywords.md`, `changes.md`,
  `CLAUDE.md`, `README.md`); part 2 UXC-HELP's `VERA.UXI` topic; part 3 `docs/API.md`, PLAN.
  Part 1 was paused: the `PRINT GO` fix in `eval.s` UNARY broke `make verify` (`cbmbasic1`
  differed, `cbmbasic2` did not build).
- cbm dropped (the user's ask, "asm ok, drop cbmbasic stuff"): MSBASIC builds `sim` and
  `6502dos` only. `Makefile`: no `verify`, `pet`, `pet-check`, VICE or ROM-dump lines;
  `TARGETS := sim 6502dos`. `src/defines.s`: no `cbmbasic1`/`cbmbasic2` branches. Deleted
  `src/cbmbasic1.cfg`, `cbmbasic2.cfg`, `defines_cbm1.s`, `defines_cbm2.s`, `cbm1_patches.s`.
  The UNARY check stays unconditional. `ref/msbasic` (upstream copy, with the ROM dumps) is
  kept. The shared sources still hold the dead `CONFIG_CBM_ALL` / `CONFIG_CBM1_PATCHES`
  branches. `make all`: exit 0, 428 ms, the new baseline; sim 12722, 6502dos 13731 bytes, as
  before. `make test` not run. Not committed. Docs to change in part 1: MSBASIC `CLAUDE.md`
  (lines 14, 23-26, 35, 41, 71, 117-118), `README.md` (66, 70, 80-82), `docs/handoff.md` (15,
  170-173), `docs/sub-function.md` 227, `docs/inline-asm.md` 252, `docs/keywords.md` 26;
  `changes.md` gets an entry. Also found: the sim does not build without
  `CONFIG_SCREEN` (`vera.s:262`, SPRITE's `TOKEN_COLOR`), so `CONFIG_VERA` needs
  `CONFIG_SCREEN`; for `keywords.md`, not fixed.
  Measured on the working tree (scratchpad `kwmeasure.py`, `kwm2.py`): sim 12722 bytes, $C000 to
  $F1B1, 3406 free of $3F00; VECTORS 205, KEYWORDS 480, ERROR 249, CODE 7941, CHRGET 29, INIT
  271, EXTRA 2904, IORAM 643; 122 tokens, $80 to $F9 (`GO`). Flags: BLOCK 307, LABELS 126,
  TEXTAT 181 (VERA and SCREEN off), INSTR 167, MOD 160, RADIX_LIT 147, FAST_FIN 120, BITFN 128,
  RPT 90, HEXBIN 108, CASE 70, DEEK 80, PAUSE 44, VERA 733, SCREEN 79 (VERA off),
  PEEK_SAVE_LINNUM 12, PI 21, VAR_CACHE 358, GOTO_CACHE 347, KW16 22, SAFE_NAMENOTFOUND 8,
  NAME_NOCRUNCH 64, POS_LINE 10, NO_LET -5, NO_SPC -13. 6502dos: bank 2 13731 bytes (EXTRA
  ends at $F58E), IORAM 744; `CONFIG_VERA` 960 bytes of bank 2, 9 of IORAM. At 8a795f5 (the
  last `changes.md` entry): sim 12079, 6502dos 12847, IORAM 735. At HEAD: 6502dos 12891, so
  e2e3386 (HELP's path through `progpath`) added 44 bytes and has no `changes.md` entry yet.
- Doc batch of V1 to G7n done (2026-11-08, the user's "update docs, lets commit"). MSBASIC:
  `CLAUDE.md` (no cbm rule, VICE or `make verify`/`pet`; Tools line on `../tools/cc65/bin` and
  no sim65; the video, sprite and graphics keywords; LOAD's LF ends; `BASIC.COM`),
  `README.md` (no cbm targets; the new keywords; the `6502dos` target), `docs/keywords.md`
  (rewritten: 122 tokens, the sizes and flag costs above, a CONFIG_VERA keyword and clause
  table, HELP 348 bytes measured, the cbmbasic2 row gone), `docs/changes.md` (9 entries:
  e2e3386 +44, VPEEK/VPOKE +2, VMEMSET/MEMCPYMV/MEMCPYVM +166, VLOAD +76, SPRITE +336,
  `PRINT GO` +4, SCREEN and graphics +249, LF ends +7, the cbm drop +0; bank 2 13731, 2653
  free), `docs/handoff.md`, `sub-function.md`, `inline-asm.md` (cbm lines),
  `docs/6502dos-zeropage.md` (`BASIC.COM`). UXC-HELP: new topic "The VERA library" (text
  screen, VRAM and sprites, screens and drawing, an example, a link to GFXDEMO.UXB);
  `help/MKHELP.PY`: exit 0, 178 ms, 48 topics, 4 examples. `docs/API.md` is `genapi.py`'s
  output, already current. PLAN: the `VERA.UXI` row, ROM bank 1 holds calls 61 and 62, bank 2
  `BASIC.COM`, VRAM rows for the bitmap, the box stack and the sprite attributes.
- V1 to G7n, the cbm drop and the doc batch are committed in c24b2bc (local; the user pushes).
  `tests/VERAGFX.OUT` is not committed. Still untested: VERAGFX, VERABOX, GFXDEMO.UXB, the G7l
  LF load, `make test` (no sim65).

The sprite editor plan (the user, 2026-11-08). `SPRITEEDIT`, a UXCBASIC program in
`src/utils/spriteedit`, builds `card/sys/SPRITEEDIT.COM`, on the pattern of `FONTEDIT.UXB`. `SPRDEMO`
moves a sprite with the keys: `src/utils/sprdemo/SPRDEMO.UXB` to `card/sys/SPRDEMO.COM`, and
`card/source/basic/SPRDEMO.bas`. The user's answers:

1. A sheet file is `.SPR`: a 32-byte header, then the frames. Bytes 0-2 `SPR`, 3 version 1, 4
   the width code and 5 the height code (0 to 3: 8, 16, 32, 64 pixels), 6 the mode (0 4 bpp,
   1 8 bpp), 7 the palette offset, 8-9 the frame count, 10-31 zero. One size a sheet. A file
   `VLOAD`ed at a 32-aligned VRAM address A has frame k's shape at A / 32 + 1 + k * (the frame's
   bytes) / 32: `VLOAD "SHIP.SPR",$14000`, then `SPRITE 0 SHAPE $A01`.
2. Palette editing comes after the files step: a 16-color slice saved as a raw 32-byte `.PAL`,
   `VLOAD`ed at $1FA00 + 32 * the slice.
3. Game keys come from a held-key ROM call, call 63 `con_keys`.
4. The mouse comes after E3. Sprite 0 stays free for its pointer.

Steps: K1 the call (asm), K2 `KEYS.UXI` and an MSBASIC function, D1 `SPRDEMO.UXB`, D2
`SPRDEMO.bas`, E1 to E3 the editor's grid, frames and files, E3a the palette, E4 the tools, E5
the export, M the mouse, then one doc batch. Not in the plan: opening headerless `.SPR` files
of other tools. To do after the sprite editor (the user, 2026-11-09): `FONTEDIT` upgraded like
`SPRITEEDIT`; the user picks the parts then. SPRITEEDIT's parts FONTEDIT lacks: the status
frame (FONTEDIT has one status line: the name, the live option, Changed and the message), the
keys in columns with hot keys in color, the fill.

- K1 done: call 63 `con_keys` in `src/asm/console.s`, the last entry of the gate page; a next
  call needs another page or a function number. `api_con_keys` reads keycodes from the SMC
  until it gives 0, and runs `kbd_key` on each. When no key waited, the first one's character
  goes through `con_char`, so it waits for `con_in` and Ctrl+C obeys `PSP_BREAK`; after that
  `con_scan` is kept and the characters are lost. It returns A = `kbd_held` with bit 7 from
  `kbd_mods`' `MOD_CTRL`: $01 Right, $02 Left, $04 Down, $08 Up, $10 Space, $20 Enter, $40 Esc,
  $80 Ctrl; X = `kbd_mods`. `kbd_get` is split: it reads the SMC, and `kbd_key` does the rest,
  first setting or clearing `kbd_held`'s bit from `kbd_held_keys` and `kbd_held_bits`. The
  tail of `con_status` is now `con_char`. `con_init` clears `kbd_held`. A key pressed and
  released between two calls does not show. Bytes: bank 0 CODE +83, RODATA +14, about 4777
  free below `$FFA0`; KERNELRAM +1, 68 free. Each keycode costs about 90 cycles more in
  `kbd_key`. `build.py`: exit 0, 20.73 s, every program compiled again for `api.inc`; not a
  baseline. `docs/API.md` and `lib/DOS.UXI` are `genapi.py`'s output. No test yet. Not
  committed. Next: the user checks the keys still type in the shell, arrows and Ctrl+C
  included; then K2.
- K2, the UXCBASIC half: `lib/KEYS.UXI` gains `ENUM HELD_KEY` (RIGHT $01 to CTRL $80) and
  `FUNCTION HELD_KEYS() AS UBYTE`, an ASM block: `phx`, `jsr $03FD`, `sta`, `plx`. The header
  shows its use. It adds bytes only when called: a scratch program that calls it is 15 bytes
  longer than one that reads `PEEK(2)`. `build.py`: exit 0, 13.52 s, the new baseline; the
  programs that include `KEYS.UXI` compile to the same bytes. Not committed.
- K2, the MSBASIC half: the user named it `KEYHELD(n)` and approved its asm. n 0 gives the held
  keys, any other n the modifiers. `KEYHELD` in `MSBASIC/src/6502dos_extra.s` calls
  `API_CON_KEYS`, tests `FAC`'s exponent byte for n, and returns through `GIVAYF`. Its keyword
  follows `SPRITEHIT` in `token.s`, under `CONFIG_KEYHELD` in `defines_6502dos.s`; the tokens
  `LEFT$` to `GO` move up by 1. Bank 2 +23 (14 code, 9 keyword), 13754 held, 2630 free.
  Logged in `MSBASIC/docs/changes.md`. `build.py`: exit 0, 1.60 s, no program stale. Not
  committed; no test yet. For the doc batch: `MSBASIC/docs/keywords.md`'s token table and a
  `HELPBAS.HLP` topic.
- K1 fix, asm approved: the user's test `10 PRINT KEYHELD(0): GOTO 10`, an arrow, then Ctrl+C
  did not break, as `api_con_keys`' `@drop` path lost the Ctrl+C. On that path a Ctrl+C now
  obeys `PSP_BREAK` through `con_brk`, a new label at `con_char`'s `dex`; under `BREAK_OFF` it
  is lost as the other characters are. Bank 0 +14; bank 0 ends at `$ED02`, GATE included, 4765
  free below `$FFA0`. About 10 cycles more on each dropped key. `build.py`: exit 0, 1.37 s,
  outer 1534 ms, the ROM only, the new baseline. The user's rerun of the test passes: Ctrl+C
  breaks.
- Read from the code, not tested, not fixed: MSBASIC `GET` waits in `con_in`, which returns on a caught Ctrl+C only for
  `api_con_screen`; so a Ctrl+C during `GET` breaks at the next key.
- K1, K2 and the K1 fix are committed in bc67dfa (local; the user pushes). Next: D1.
- S0, before D1, asm approved: no code set `DC_VIDEO` bit 6, so no sprite showed. `vera_sprset`
  in `src/asm/vera.s` now sets it. `spr_zero` in `src/asm/console.s` zeroes the 1 KB of sprite
  attributes at `SPRITES`; `con_init` calls it at boot, and `exec_quit` in `src/asm/exec.s`
  calls it and clears bit 6 with bit 4. So a program starts with no sprite shown, and a
  program's exit hides its sprites, a child's exit included. Bank 0 +33 (27 the routine, 3 each
  call); bank 0 ends at `$ED23`, GATE included, 4732 free below `$FFA0`. Bank 1 +5; B1CODE ends
  at `$FCA4`, 763 free. About 9200 cycles a clear, 1.2 ms at 8 MHz; 6 cycles more a sprset.
  `build.py`: exit 0, 1.59 s, outer 1746 ms, the ROM only. Not committed. The user's test in
  BASIC passed: `VMEMSET $14000,$11,128` then `SPRITE 1 SHAPE $A00 XYSIZE 16,16 AT 100,100 ON`
  showed a white 16 by 16 square, gone after `QUIT`. Zeroing byte 6 alone was dropped: it would
  leave the last program's mode, palette and size to the next. For the doc batch: the sprset
  contract in `docs/API.md` and `VERA.UXI`, the `SPRITE` entry of `MSBASIC/docs/keywords.md`.
- D1: `src/utils/sprdemo/SPRDEMO.UXB` builds `card/sys/SPRDEMO.COM`, 2544 bytes. Sprite 1, a 16
  by 8 ball of 4 bits a pixel at VRAM `$14000` (shape `$A00`), drawn from 8 strings of hex
  pixels. A pass a frame waits for `DOS.TICKS` to change, then reads `KEYS.HELD_KEYS`: the
  arrows move it 1 pixel, 4 with Ctrl, and it stops at the edges of 640 by 240; Space steps the
  palette offset; Enter swaps depth 3 and 2 (in front of the text, behind it); Esc ends, and the
  keys left waiting are read off. `build.py`: exit 0, 2.42 s, outer 2588 ms, SPRDEMO and the
  ROM. Not committed.
- D1 fix: the user's run showed Space and Enter doing nothing. UXCBASIC's `NOT` is logical and
  gives 0 or 1, so `HELD AND (NOT LAST_HELD)` kept bit 0 alone. `PRESSED = (HELD XOR LAST_HELD)
  AND HELD` replaces it. `SPRDEMO.COM` is 2552 bytes. `build.py`: exit 0, 1.77 s, outer
  1936 ms, the new baseline. For the doc batch: `UXC-HELP.md` lists `NOT` with the operators
  and does not say it is logical. The user's second run passes.
- D2: `card/source/basic/SPRDEMO.bas`, the same demo in MSBASIC, 45 lines, CR LF, longest 79.
  `READ` takes the 8 rows from `DATA`; `VPOKE` writes the shape; one `SPRITE` line sets shape,
  `LOWCOL`, size, `COLOR 0` and `ZDEPTH 3`, so a second `RUN` starts clean. A pass a frame is
  `PAUSE 0`, then `KEYHELD(0)`. MSBASIC's `NOT` is bitwise, so `P=K AND (NOT L)` gives the keys
  pressed. `L=KEYHELD(0)` before the loop keeps the Enter of `RUN` from counting. Enter swaps
  depth 3 and 2 by `D=5-D`. Esc does `SPRITE 1 OFF` and reads off the keys left waiting; a
  Ctrl+C break leaves the ball on. Clause words follow numbers only, never a variable. No ROM
  change, no build. Not committed. The user's run passes.
- E1, the grid, the user's pick of the sprite grid (2026-11-08): `src/utils/spriteedit/SPRITEEDIT.UXB`
  builds `card/sys/SPRITEEDIT.COM`, 8810 bytes. The pixels are `PIXELS(4096)`, a byte each, row R
  column C at R * 64 + C for every size. The grid is sprites 8 to 15, 4 across and 2 down of 64
  by 64 at 8 bits, VRAM `$14000-$1BFFF`, depth 3, at sprite pixel 16, 16: the sprite zoomed
  256 / its longer side across and half that down, so a pixel is square on screen. Color 0
  shows a checker of entries 11 and 12. Sprite 1 is the sprite at its size, shape `$1C000`;
  sprite 2 the cursor, a dashed ring of entries 1 and 16, shape `$1D000`, 64 by 32; sprites 3
  to 6 the slice's 16 colors, `$1D800`. Keys: arrows, Space paints, `[ ]` the pen, `- +` the
  slice (at 4 bits the palette offset), `W H` the size, `M` 4 or 8 bits, Esc. A size change
  clears the pixels past it. Names are 16 characters at most (`NAME TOO LONG`). `build.py`:
  exit 0, 2.14 s, outer 2304 ms, SPRITEEDIT and the ROM. Not committed; no test. The user's run
  passes; painting is slow, one Space press a pixel. Dialogs (E3) must hide the depth-3
  sprites, which cover text.
- E1 paint while moving (2026-11-08, the user's "go"): `PAINT_CURSOR` paints the cursor's
  pixel, for Space and for `MOVE_CURSOR`, which paints the new pixel while
  `KEYS.HELD_KEYS() AND KEYS.HELD_KEY.SPACE`. HELD_KEYS drops the key characters that wait, so
  a burst of arrow repeats stops short. `SPRITEEDIT.COM` 8855 bytes (+45). `build.py`: exit 0,
  2.23 s, outer 2383 ms, the new baseline. Not committed; no test. Next: the user runs `SPRITEEDIT`,
  holds Space and moves.
- E1 hot keys (2026-11-08, the user's ask): `DRAW_KEY` prints a key in the HOT_KEY role's
  foreground on the TEXT role's background, then its action in the TEXT color; seven calls
  draw the two keys lines. `SPRITEEDIT.COM` 9220 bytes (+365). `build.py`: exit 0, 2.42 s, outer
  2608 ms, the new baseline. Not committed; no test. Next: the user runs `SPRITEEDIT` and checks
  the keys lines, and paint while moving.
- E1 keys saving (2026-11-08): `DRAW_KEYS(ROW, TEXT$)` replaces `DRAW_KEY`. It writes one
  string a keys line from column 2 cell by cell with `VERA.PUT_CELL`; each `~` takes no cell
  and switches between the TEXT color and the hot-key color. Two calls draw the two lines.
  `SPRITEEDIT.COM` 9068 bytes (-152). `build.py`: exit 0, 2.42 s, outer 2593 ms, the new baseline.
  Not committed; no test. Next: the user runs `SPRITEEDIT` and checks the keys lines, and paint
  while moving.
- E2a, the frames (2026-11-08, the user's picks: RAM banks; PgUp PgDn A D): the sheet is 4 RAM
  banks from `BANK.ALLOC(4)`, 32 KB, the frames packed in `.SPR` order, frame K at K *
  `FRAME_BYTES`; no frame crosses a bank. The sprite's shape holds the frame in the grid;
  `KEEP_FRAME` copies VRAM to the sheet with `VERA.MEMCPYVM`, `FETCH_FRAME` back with
  `MEMCPYMV`, and `TAKE_SHAPE` unpacks the shape into `PIXELS`. PgUp PgDn turn, wrapping; `A`
  puts a copy after the frame, not when full; `D` deletes, not the only frame. A frame moves
  between two places through VRAM `$1E000-$1EFFF`. The status line shows `Frame n of m`, and a
  third keys line the frame keys. W, H and M work only while the sheet has one frame; E2b
  makes them change every frame. No 4 free banks: the error's text, exit code 1. `SPRITEEDIT.COM`
  11504 bytes (+2436): the frame keys 1936 (PgUp PgDn 219, A 370, D 212, the shared sheet
  code about 1135), the keys line 100, the status 93, the error 69. A `FOR ... STEP -1` form
  (+46), one copy SUB with a direction (+39) and ULONG VRAM arguments (+14) came out bigger.
  RAM +10 bytes, 32 KB of banks. `build.py`: exit 0, 2.30 s, outer 2461 ms, the new baseline.
  Not committed; no test. Next: the user runs `SPRITEEDIT`: A, PgUp PgDn, paint, D.
- E2b, the format of every frame (2026-11-08): W, H and M call `CHANGE_FORMAT(width code,
  height code, eight bits)`, which replaces `RESIZE` and `SWITCH_MODE`; `SET_FORMAT` sets the
  codes, the size and `FRAME_BYTES`. It keeps the frame, refuses when `FRAME_COUNT` passes
  32768 / the new `FRAME_BYTES`, then lays the frames out again in place: the last first when
  they grow, the first first when they shrink. Each frame goes sheet, shape, `TAKE_SHAPE` at
  the old format, the mode change within the old size, `SEND_SHAPE` at the new, back to the
  sheet. The pixels past the old size stay 0 all the way through; one pass clears the pixels
  past the new size at the end. The start runs `SEND_SHAPE`, then `CHANGE_FORMAT(1, 1, 0)` on
  the one frame. `SPRITEEDIT.COM` 12039 bytes (+535): no GROWS flag -18 and one flat clear loop
  -30 (about 40 ms more a W, H or M) came off the first 12087. RAM about +17 bytes of locals.
  `build.py`: exit 0, 2.27 s, outer 2424 ms, the new baseline. Not committed; no test. Next:
  the user runs `SPRITEEDIT`: frames, then W, H, M, PgUp PgDn; a full sheet refuses a larger size.
- E3 is three parts, FONTEDIT's keys: save (F2, F4), open (F3 and `SPRITEEDIT file`), then the
  changed mark and the ask before Esc and F3.
- E3 save (2026-11-08, the user's "go"): F2 saves under `FILE_NAME`, or as F4 while
  `UNTITLED.SPR`; F4 asks a name in `GUI.PICKFILE`, adds `.SPR` when it has no extension, and
  asks `GUI.YESNO` before it writes over a file. `SAVE_SHEET` keeps the frame, writes the
  header from `HEADER(32)` (bytes 10 to 31 stay 0; byte 7 the slice at 4 bits, 0 at 8), then
  each sheet bank straight from `$A000` with the bank selected: `lib_io` reads a buffer at
  `$A000-$BFFF` in the caller's bank. A file that does not open shows `Cannot write`. A full
  drive writes short with no message, as in FONTEDIT. The file keys clear `DC_VIDEO` bit 6 while
  they run, so the sprites blink off on F2 too. A File frame, 44 by 4 cells at row 12, column
  36, shows the last 40 characters of the name and `MESSAGE` (`New file`, `Saved`); a fourth
  keys line shows F2 and F4. `SPRITEEDIT.COM` 27688 bytes (+15649): `PICKFILE` 6273, `MSGBOX` and
  `YESNO` 7905, the save code 1471. Regions 1 to 3 (RAM banks) 6501, 1391 and 6313 bytes, 1691,
  6801 and 1879 free. `DOS.CREATE_FILE` and `WRITE_FILE` came out 35 bytes bigger than `OPEN`
  and `WRITE`; `RIGHT$` costs 19. RAM about +215 bytes: the two names, the message, the header.
  `build.py`: exit 0, 2.65 s, outer 2807 ms, the new baseline. Not committed; no test. Next:
  the user runs `SPRITEEDIT`: F4 to `TEST.SPR`, F2, F4 on it again (Replace?), then in BASIC
  `VLOAD "TEST.SPR",$14000` and `SPRITE 1 SHAPE $A01`; then E3 open.
- E2a fix (2026-11-08, the user's run: the sprites show, the screen is never drawn):
  `VERA.MEMCPYMV` and `MEMCPYVM` run from region 3, and the call's gate selects region 3's bank
  in place of the sheet's, so `KEEP_FRAME` wrote VRAM over region 3's own code. `FETCH_FRAME`
  and `KEEP_FRAME` now call the kernel's vera functions 3 and 4 by `SYS DOS.API_VERA` in low
  RAM, the sheet's bank selected; `FRAME_ADDRESS`'s contract names the trap. `SPRITEEDIT.COM` 27468
  bytes (-220). `build.py`: exit 0, 2.76 s, outer 2917 ms, the new baseline. Not committed; no
  test. Next: the user runs `SPRITEEDIT`, then the E2a, E2b and E3 save checks.
- E3 open (2026-11-09; the user: SPRITEEDIT runs). F3 opens a `.SPR` file from the file dialog;
  `SPRITEEDIT file` loads it at the start, or names the new sheet when it is not there (FONTEDIT's
  rules, `.SPR` added). `FRAMES_IN` reads header bytes 0 to 9 only and checks SPR, version 1,
  codes 0 to 3, mode 0 or 1, offset 0 to 15, 1 to the fitting count of frames, and the size by
  `DOS.SEEK` to the end. `LOAD_SHEET` reads the frames with `MOVE_FRAMES`, the bank loop now
  shared with `SAVE_SHEET`; a failure leaves the sheet, its reason in `TEXT` (a dialog for F3,
  printed with exit 1 at the start). `SHOW_FORMAT` is `CHANGE_FORMAT`'s old tail; the start
  calls it in place of `CHANGE_FORMAT(1, 1, 0)`, and `SET_SPRITES` no longer calls `SET_MODE`.
  F3 joins the F2/F4 case. `SPRITEEDIT.COM` 29092 bytes (+1624: command line 301, of it `UCASE$`
  78; `DOS.SEEK` 154; `READ` 124; the rest 1045). `build.py`: exit 0, 2.75 s, outer 2901 ms,
  the new baseline. Not committed; no test.
- The name (2026-11-09, the user's ask): `SPRED` is `SPRITEEDIT`.
  `src/utils/spriteedit/SPRITEEDIT.UXB` builds `card/sys/SPRITEEDIT.COM`, 29092 bytes, and
  the build copies it to `card/source/xcbasic/SPRITEEDIT`. A command name holds no space: the
  shell reads the command word up to the first space and takes no quotes there (`READ_WORD`
  in `CMDSHELL.UXI`). `build.py`: exit 0, 2.88 s, outer 3034 ms, the new baseline. Not
  committed; no test.
- The status frame (2026-11-09, the user's ask: the status line to the upper right). The
  status line at row 29 is a Status frame of 33 by 10 cells at row 1, column 47, beside the
  Sprite frame: from row 2, column 49, the size and bits a pixel, `Frame n of m`, `Pen $nn`,
  and `X n Y n $nn`. `STATUS_AT(LINE)` clears a line and prints `TEXT` there; `DRAW_STATUS`
  calls it four times. The keys stay at rows 24 to 27. `SPRITEEDIT.COM` 29300 bytes (+208;
  one `FILL` of four rows and four `PRINTAT`s were +223). `build.py`: exit 0, 2.68 s, outer
  2840 ms, the new baseline. Not committed; no test. Next: the user checks the screen, then
  the E2a, E2b, E3 save and E3 open checks; then E3 ask.
- The cursor after a dialog (2026-11-09, the user's run: the text cursor shows after a save;
  PgUp PgDn do nothing). A field of a GUI dialog leaves the cursor on, so the file keys end
  with `CURSOR OFF`. The user's `TEST.SPR` holds 1 frame of 32 by 32 at 4 bits, painted, so
  `KEEP_FRAME` works; with 1 frame PgUp and PgDn turn to the same frame. `SPRITEEDIT.COM`
  29305 bytes (+5). `build.py`: exit 0, 2.92 s, outer 3093 ms, the new baseline. Not
  committed; no test. Next: the user checks the cursor after F2, F3 and F4, and PgUp PgDn
  after A and a paint.
- The fill and the footer (2026-11-09, the user: frames work; asks for a fill, and a footer of
  messages). F fills the area of the cursor's pixel in the pen's value: 4-way, inside the
  sprite's size, nothing when the pixel holds the pen's value. `FILL_AREA` keeps a stack of
  pixel indexes, a UWORD each, from $A000 in a fifth RAM bank, `SHEET_BANK + SHEET_BANKS`; a
  pixel takes the pen's value as it goes on, so the stack holds at most 4096, the bank's 8 KB.
  Then `SEND_SHAPE` and `DRAW_GRID`. The start takes 5 banks, exit code 1 without them. The
  footer is row 29, 80 columns in the `STATUS` color, `MESSAGE` (40 characters) from column 1;
  `SAY` sets and draws it. A: Frame added, The sheet is full. D: Frame deleted, The only frame
  cannot be deleted. W H M: Format changed, The frames would not fit the sheet. F: Filled. The
  file keys: New file, Loaded, Saved. The message stays until the next. The file frame is 44 by
  3, the name only. Keys row 27 adds F. `SPRITEEDIT.COM` 30274 bytes (+969). `build.py`: exit 0,
  2.79 s, outer 2948 ms, the new baseline. Not committed; no test. Next: the user runs F on
  open and closed areas, at 4 and 8 bits, and A, D, W, H, M and F2 for the footer.
- The keys in columns (2026-11-09, the user: line the keys up). The keys are 5 rows from row 24,
  3 columns from column 2, 5 cells apart: the drawing keys and the colors' keys; W H, M and
  the frames' keys; the file keys and Esc. Each column's key field is its longest key plus 2.
  `SPRITEEDIT.COM` 30367 bytes (+93). `build.py`: exit 0, 2.74 s, outer 2892 ms, the new
  baseline. Not committed; no test. Next: the user looks at the keys, then the fill and footer
  checks above.
- The sprite's frame one column wider (2026-11-09, the user: the frame 1 column larger, the size
  line off by 1). The sprite's frame is 11 by 10 cells; the sprite sits at x 300, centered in it.
  The status frame is 32 by 10 cells at column 48, its lines from column 50. The size line drops
  STR$'s leading space with MID$. `SPRITEEDIT.COM` 30396 bytes (+29). `build.py`: exit 0,
  2.83 s, outer 2980 ms, the new baseline. Not committed; no test. Next: the user looks at the
  frames, then the keys, fill and footer checks above.
- E3 ask (2026-11-09, the user: SPRITEEDIT good, the checks above pass). `CHANGED` is set by a
  paint, a fill that paints, W H M that change, A and D that work, and - + at 4 bits a pixel
  (the slice is header byte 7); `SAVE_SHEET` and `LOAD_SHEET` clear it. Status line 5 shows
  `Changed`. `ASK_SAVE`, FONTEDIT's: "The sheet is not saved. Save it now?" with Yes, No and
  Esc; Yes runs `SAVE_FILE` (F2's save, now its own SUB) and goes on only when it worked. F3
  asks before the file dialog; Esc joins the file keys' case, so the sprites hide for the ask,
  and ends the program after the ask, or at once when nothing changed. `SPRITEEDIT.COM` 30703
  bytes (+307); RAM +1. `build.py`: exit 0, 2.77 s, outer 2928 ms, the new baseline. Not
  committed; no test. The user's checks pass. Next: E3a, the palette.
- E3a, the user's picks (2026-11-09): P opens a color frame; F5 saves and F6 opens a `.PAL`
  file of the slice; the palette is put back at the end. The ROM sets the palette only at boot,
  in `con_init`. E3a1 is P and the restore, E3a2 F5 and F6.
- E3a1 (2026-11-09). P edits the pen's palette entry, the slice times 16 plus the pen, in a
  color frame of 44 by 6 cells at row 16, column 36, clear of the sprites, so the grid and the
  colors change as it goes: the red, green and blue lines (the name, a hex digit, a bar of 15
  cells in $DB and $B0), then a line of the frame's keys. Up and Down pick a line, Left and
  Right step it from 0 to 15, Esc closes and clears the frame. `EDIT_COLOR` writes the entry
  through the data port after each key; `DRAW_LEVEL` draws a line. The start reads the 512
  bytes of palette at $1FA00 to `START_PALETTE` with the kernel's vera function 4; the end
  writes them back with function 3. The keys are 6 rows from row 23; P is column 1's sixth.
  Editing slice 0 changes the editor's own colors: the text, the checker (11, 12) and the
  cursor (1, 16). `SPRITEEDIT.COM` 32037 bytes (+1334): the color frame 1196, the keys line
  44, the palette's copies 94. A `FOR` loop a copy was 87 bytes; the kernel's call is 47. One
  read of `LEVELS(PICK)` a key and the entry's address kept saved 55. `FILL` bars came out 3
  bytes bigger than the `PUT_CELL` loop. RAM +515 (the palette, the levels). Regions 1 to 3
  1691, 6801 and 1961 bytes free, as before. `build.py`: exit 0, 3.68 s, outer 3947 ms, the new
  baseline; the step's first build took 5.81 s. Not committed. The user's run: P showed levels
  that did not match the entry's color.
- E3a1 fix, the palette at boot (2026-11-09). VERA's palette is write-only: a read of $1FA00
  gives the VRAM under it, random at power-up. `con_init` now writes all 512 bytes from
  `default_palette`, VERA's power-up palette as 256 `.word`s of $0RGB (the stock `rom.bin`
  holds it in bank 8 at $E100), so a read gives the palette. Before, it wrote entry 0 only.
  ROM bank 0 +526: the table 512, the two loops 20 in place of two `stz`, 6. `CODE` ends at
  $E318, `RODATA` at $EF04, 4251 bytes free below $FFA0. Boot +6.7k cycles, about 0.8 ms.
  RAM 0. `build.py` (the ROM only): exit 0, 1.58 s, outer 1768 ms, the new baseline. Not
  committed; no test. The user's run: works.
- E3a2, the .PAL files (2026-11-09). F5 asks a name in PICKFILE's dialog (`*.PAL`, `.PAL` added
  when there is no extension, Yes before it replaces a file) and writes the slice's 32 bytes of
  palette, read with the kernel's vera function 4. F6 asks a name, reads up to 33 bytes into
  `SLICE_COLORS(33)`, takes the file only at exactly 32, and writes them to the slice with
  function 3. The footer says Palette saved or Palette loaded; a file that fails shows why in
  a dialog. `VRAM_MOVE` holds the kernel call, and the palette's copy at the start and the end
  use it too; `ENUM VERA_CALL` names functions 3 and 4. `ADD_EXTENSION` takes the extension.
  The keys: column 3 is F2 to F6, then Esc. `SPRITEEDIT.COM` 33042 bytes (+1005). RAM +33.
  Regions 1 to 3 1691, 6801 and 1961 bytes free, as before. `build.py`: exit 0, 3.13 s, outer
  3300 ms, the new baseline. Not committed. The user's run: works.
- G1, the menu bar (2026-11-09, the user's go on the plan of menus and hot keys). Row 0 is
  GUI.UXI's menu bar, menu handle 1 with no form: File (Open F3, Save F2, Save as F4, Exit Esc),
  Draw (Fill F), Frame (Next PgDn, Previous PgUp, Add a copy A, Delete D), Sprite (Next width W,
  Next height H, Mode M), Palette (Edit pen color P, Slice before -, Slice after +, Open .PAL
  F6, Save .PAL F5). An item's id is its key: a character code, or `BY_SCAN` 128 plus a scan
  code; `MENU_KEY` turns the id back into the key, and the main `SELECT CASE` does it. F10 and
  Alt with a letter go to `MENU_KEY`, which hides the sprites while the menu is open. The keys
  legend, rows 23 to 28, is gone; the footer shows F10 menu at column 71. The sprites stay at
  depth 3: at depth 2 the DARK theme's colors with a 0 (TEXT 0,15, FIELD 15,0, BUTTON 12,0,
  MENU_SELECTED 12,0, SHADOW 0,0) let the sprites show through dialogs and the selected item.
  Not in G1: File > New, Frame > Go to, Help (Keys, About). `SPRITEEDIT.COM` 35229 bytes
  (+2187): region 2 +1830, the menus. Regions 1 to 3 1697, 4971 and 1961 bytes free.
  `build.py`: exit 0, 3.18 s, outer 3351 ms, the new baseline. Not committed. Next: the user
  runs F10, Alt+F/D/R/S/P, each item, Left and Right, Esc. Then G2, the drop-downs.
- G1a, the sprites behind the text (2026-11-09). The user's run of G1: the grid, the sprite
  and the colors vanish while a menu is open. The sprites now sit at depth 2, `BEHIND_TEXT`,
  and the text's color-0 cells show them; no text overlaps them on the main screen. `MENU_KEY`
  no longer hides them. The theme is DARK with MENU_SELECTED $C1, white on gray, set at start
  through `GUI.THEME(DARK)` and a write to `GUI.COLORS$`, as DARK's black text, color 0, would
  show the sprites through the selected item's letters. The file keys still hide the sprites,
  as a dialog holds color-0 cells. A menu's shadow, SHADOW 0,0, shows the sprites under it.
  `SPRITEEDIT.COM` 35289 bytes (+60, `GUI.THEME` now kept). Regions 1 to 3 1615, 4971 and
  1961 bytes free. `build.py`: exit 0, 3.19 s, outer 3372 ms, the new baseline. Not
  committed. Next: the user runs the menus over the grid and the sprite.
- G1b, the footer's names line (2026-11-09). The footer is now rows 28 and 29, `FOOTER_ROW`
  28 and `NAMES_ROW` 29, both drawn by `DRAW_FOOTER`. Row 28 is the message and F10 menu as
  before. Row 29 has the last 38 characters (`NAME_CELLS`) of `FILE_NAME` from column 1, and
  of the new `PALETTE_NAME` ending at column 78. `SAVE_PALETTE` and `OPEN_PALETTE` set
  `PALETTE_NAME` to the file on success; it is empty before. `SPRITEEDIT.COM` 35424 bytes
  (+135). Regions 1 to 3 1615, 4971 and 1961 bytes free, unchanged. `build.py`: exit 0,
  3.23 s, outer 3406 ms, the new baseline. Not committed. Next: the user runs the footer
  with F3, F4, F5 and F6.

9. Older, still open: UXC-HELP topics for `PICKFILE.UXI` and `CONS.UXI`; the
   GUI.UXI contract fixes; PLAN section 11 steps 8 to 10, after beta 1.
10. GUI glyphs (2026-10-27): `github.com/viler-int10h/vga-text-mode-fonts`, files
    `FONTS/BIGPILE/NORTON0.F16` and `NORTON1.F16`, hold Norton Utilities' GUI glyphs: checkbox,
    radio button, mouse pointer, scroll bar parts, shadowed corners, button caps. They replace
    slots in CP437 $B0-$DF and $00-$1F. They are 8x16; the console font is 8x8, so the glyphs
    need redrawing at 8x8. They are Symantec's: redraw in the style, do not copy.
    - GUI font, drawn (2026-10-27), second pass after the user's review: `tools/mkfont.py
      [preview.png]` writes `sd/Utils/GUI.F08`, 2048 bytes raw, 8x8, the layout of
      `src/asm/font.s`. It is font.s with 22 new glyphs, new drawings in the style of Norton
      Disk Doctor's "Format Diskette" dialog. Boxes are CP437's square single-line set. The
      preview is that dialog and a progress box, in the style of MS-DOS ScanDisk: a blue box,
      a white single-line frame on its edge cells, a yellow title, a rule under the title ($C3 $C4
      $B4), a black shadow 2 columns right and 1 row down, and a bar of $DB white then gray.
      - $B5-$D8 hold the GUI parts, in place of CP437's mixed single and double junctions: $B5
        $B6 $B7 $B8 button shadow (right, bottom left, bottom, bottom right); $BD scroll track;
        $BE scroll thumb; $C6 $C7 $CF $D0 scroll buttons (up, down, left, right), $C7 also the
        drop-down button; $D1 $D2 check box (clear, checked, the check out past the box top);
        $D3 $D4 radio button (clear, set); $D7 check mark; $D8 ellipsis. $D5 and $D6 stay
        CP437.
      - A button is its label on a gray face, then $B5 after it, and on the row below $B6, $B7
        to the face's width, and $B8. The shadow glyphs are drawn black on the dialog's color.
      - $01-$06 hold the icons, in place of the smileys and card suits: $01 floppy drive, $02
        hard drive, $03 text cursor, $04 close box (a black square with a white bar), $05 resize
        grip, $06 folder. $07 and $08 stay CP437.
      - The user does not want a mouse pointer, an hourglass or a document icon.
      - TDCO++ (a Spanish Clipper library, 1993-95, shareware) redefines its control glyphs
        "al estilo de las Norton, PcTools". Its copy is on
        `\\HPNAS01\bkup\old snapshots - zipped\e_from_dev_box\Clipper\clip53`: `lib/tdco.lib`,
        help `tdco.ng` (Spanish) and `tdco_usa.ng`. Module `CUAFONT` in `tdco.lib` holds the
        glyphs in `_DATA`, each a char code then its rows, in an 8-row and a 16-row set.
        Functions: `RedefAllChars()`, `ResetFont()`, `RedefChar(chr(n)+rows)`. Its widgets
        are 2 or 3 cells wide: check box $D8 $C7/$CE $E3, radio button $CC $CA/$CB $E4, close
        box $C6 $E5, scroll arrows as left and right halves, window edges as 1-pixel lines at
        the cell edge ($C1 $C2 $D0 $D3 $D4). The user is a registered TDCO++ owner and its
        author declared it abandonware, so its glyphs are free to use. Its source and visual
        designer are lost.
      - `tools/mkfont.py` now writes `GUI.F08` with `TDCO_GLYPHS`: TDCO++'s 8-row set at its
        own codes ($C1-$C7 $CA-$D8 $DB $DD $DE $E3-$E9 $FB), plus the `GLYPHS` slots it does not
        use ($01-$06 $B5-$B8 $BD $BE). `-n` writes the Norton-style `GLYPHS` set as before.
        The TDCO set loses CP437's $DB full block, $DD $DE half blocks, $E3-$E9 Greek letters
        and the $C1-$D8 junctions. Its radio button, 3 cells, touches the one on the next row.
      - The build puts it on the card with the rest of the folder sd.
      - `src/dos/FONT.UXB`, from branch `font-8x16`, loads a 2048-byte font file into VRAM
        $1F000: `FONT \UTILS\GUI.F08`. `FONT.COM` 1413 bytes. No test.
      - `tools/mkfont.py` also writes `sd/Utils/CP437.F08`, the font of `font.s` unchanged.
        `FONT \UTILS\CP437.F08` puts the ROM's font back without a reset.
      - `sd/Utils/TDCODEMO.TXT`, from the scratchpad's `demo.py`, is a trial screen in ANSI
        escapes and TDCO codes for `TYPE`: the glyph row, a Format Diskette dialog and a
        Files list box. It is not tracked yet.
      - `BUILD.BAT` calls Python313, which is not on this machine; `tools/build.py` runs with
        Python312. Build 1863 ms, the new baseline.
      - REG (the user, 2026-10-27), set aside, see the next item: `lib/REG.UXI`, NAMESPACE REG, the store `C:\6502DOS.REG`.
        The file is `6502REG1`, then entries `NAME=VALUE` each ended by $00, then a $00: the
        layout of an MS-DOS environment block, so the planned environment (PLAN section 7) can
        share it. Names up to 32 characters, kept in capitals; values up to 255.
        `REG.READ_KEY$(KEY$, FALLBACK$)`; `REG.WRITE_KEY(KEY$, VALUE$)`, where "" removes the
        key as `SET NAME=` does and a changed key moves to the end. A write copies the file to
        `C:\6502DOS.$$$` and renames it, as INI does; it writes nothing when the value is
        already there. Reads stream through a 256-byte buffer. The file only for now (option
        B); a RAM bank that holds the block (option A) waits on the bank and environment work.
        Cost: 1397 bytes of code in a program that already uses INI's file calls (2166
        alone), about 600 bytes of RAM. Test `REGLIB` (new, `tests/REGLIB.UXB`, no .IN): ok
        1.8 s, golden read. The emulator PID 18580 (the TDCO demo) was stopped by PID for the
        build. Build 1820 ms, the new baseline.
      - REG set aside (the user, 2026-10-27). `FONT.COM` with `REG.WRITE_KEY` is 3246 bytes,
        +1833; with `READ_KEY$` only, 2288. REG on `DOS.*` calls in place of `OPEN`, `READ` and
        `WRITE` saves 28 bytes. MS-DOS has no settings call: the environment is a block that
        programs scan, and a code page comes back each boot from lines in CONFIG.SYS and
        AUTOEXEC.BAT. A settings call is Windows 3 (`GetProfileString` in KERNEL). REG returns
        with the environment work of PLAN section 7, as ROM calls over a RAM bank; asm, so ask
        first. `lib/REG.UXI` and `tests/REGLIB.UXB` stay untracked until then.
      - REG in the API (the user, 2026-10-27; file only, option B; asm OK). `src/asm/reg.s`, ROM
        bank 0: call 55 `reg_get` (entry `$03E5`; r0 key, r1 a 256-byte buffer) and call 56
        `reg_set` (`$03E8`; r0 key, r1 value, "" removes). Same file, rules and errors as
        `lib/REG.UXI`: key 1-32 characters with no =, else error 13; a missing key or store
        gives 2; a value with a $00 gives 13; a short write gives 29. Both stream through
        128-byte buffers and open the files on the running program's handles (`reg_set` needs
        two). An error at any depth goes to `reg_fail`, which resets the stack from `reg_sp`;
        `reg_leave` closes the files, deletes `C:\6502DOS.$$$` when it is still open, and puts
        r0 and r1 back. The paths are copied to RAM: `lib_open` in bank 1 cannot read a path in
        bank 0's ROM.
        - Cost: bank 0 CODE +644 and RODATA +38, bank 0 ends `$EB8F`, 5136 bytes free. RAM
          `$0400-$056A`, segment `REGRAM` (`rom.cfg` memory `REGMEM` `$0400-$05FF`). Zero page:
          `reg_value`, 2 bytes.
        - `lib/DOS.UXI`: `DOS.REG_GET(KEY, FALLBACK)` and `DOS.REG_SET(KEY, VALUE)`, which set
          `DOS.ERROR`. `lib/REG.UXI` is deleted (the user, 2026-10-27).
        - Test `REGLIB` uses the `DOS.` calls: sections 1 to 7 give the old golden unchanged,
          and section 8 is new (error 2, error 13 for "", `A=B` and 33 characters, a 32-character
          key in any case). Golden updated locally. REGLIB ok 1.9 s, DOSAPI ok 1.5 s.
        - Build 12317 ms with the new `DOS.UXI` (every program recompiles); the ROM alone 1862
          ms, the new baseline.
        - To do (the user, 2026-10-27): MSBASIC needs `LOADFONT` and keywords for `reg_get`
          and `reg_set`; `MSBASIC/TODO.md` section 7.
      - HELP.TXT is renamed `HELP.HLP` (the user, 6345e60). Cleanup: the stale
        `build/DOS/HELP.TXT` is deleted; `HELP.UXB`, `HELPBAS.UXB`, the HELP comment of
        `6502dos_extra.s`, PLAN and UXCBASIC.PLAN name `HELP.HLP`. History entries below keep
        `HELP.TXT`.
        - Build 2095 ms. The `TREE` test failed only on that file name, then was dropped (the
          user, 2026-10-27): it lists the whole card, so any card change breaks it.
          `tests/TREE.IN` and `TREE.OUT` were local only; no test runs `TREE.COM` now.
      - The font comes back at each boot from the line `FONT C:\UTILS\GUI.F08` in
        `sd/startup.cmd`, after `diskinfo c:`. `FONT.COM` is unchanged, with no REG. A headless
        boot of `build\SD.IMG` reaches `Ready...` in 1.17 s with no FONT error. Build 1735 ms,
        the new baseline. Full suite skipped until FONT is done (the user, 2026-10-27).
      - Boot refactor, a POST screen in the style of a PC BIOS (the user's OK for the asm,
        2026-10-27).
        - Step 1, done, committed in 717c165: `post` in `src/asm/boot.s`, on the shell path only.
          It shows a 6502 chip in CP437 box lines, the banner, "Copyright (c) 2026 Steven De
          George SR" (from LICENSE), "Memory Test: 512K OK" counted 64K a frame, "VERA
          V47.0.2" (DCSEL 63; no line when `$9F29` is not `V`) and "SD card: OK" or "none"
          from `sd_ready`. Then the keys line and "Starting 6502DOS... 2", 60 ticks a second.
          Enter or Space starts at once. F5 passes the tail `" -N"` and F8 `" -S"` to `API_EXEC`,
          each with its leading space as the shell's `RUN` tails have;
          F2 or Delete goes to the monitor. The rerun of the shell has the empty tail.
          `TEST.ROM` prints the old 2-line banner. New exports: `put_decimal`, `mon_number`
          (monitor.s), `sd_ready` (sdcard.s). `bank_init` returns Y = the bank count.
        - Cost: bank 0 CODE 470 bytes; bank 0 ends at `$E832`, 5997 bytes free below `$FFA0`.
          A headless boot reaches `Ready...` in 1.73 s, up from 1.17 s.
        - Version 0.1.1 Beta 2 (the user, 2026-10-27): `tools/api.py`, the label in
          `CMDSHELL.UXI` line 1679, `card/startup.cmd`. The goldens' banner lines and
          `DOSAPI.OUT` were changed to match, locally.
        - Goldens updated for the POST lines, diff checked to be only those lines: `SHBOOT`,
          `BASBOOT`, `BASRUN`, `HELPBAS`, `BASHELP`, `BASLOAD`, `BASEDIT`. Tests after it, one
          at a time: `SHBOOT` ok 1.7 s, `DOSAPI` 1.9, `ABSIO` 1.3, `BASBOOT` 1.8, `BASRUN`
          1.8, `HELPBAS` 3.2, `BASHELP` 2.0, `BASLOAD` 2.3, `BASEDIT` 1.8.
        - Build 1869 ms for asm alone, 3168 ms with the shell and bank 3 compiles: the new
          baselines.
        - Step 2, done, committed in 717c165: `CMDSHELL.UXI` reads the tail at `$0780`. `" -N"` or
          `" -n"` skips `STARTUP.CMD`; `" -S"` sets `STEPPING`, which asks `LINE [Y,N]?` before
          each script line until the prompt (blank lines and skipped lines are not asked).
          `ASK_YES(QUESTION$)` holds the Y/N loop; `ASK_TERMINATE` is gone, inlined at its
          one call. `RUN CMDSHELL -S` at the prompt steps too. A pasted key cannot reach
          POST (the paste waits for CHRIN), so F5 and F8 at boot are untested.
        - Cost: `CMDSHELL.COM` 21612 to 21850 bytes (+238), the same code in ROM banks 3 and
          4; RAM +2 (`STEPPING`, `SWITCH_CHAR`); bank 0 +2 (the tails' spaces).
        - New test `SHSTEP` (TEST.ROM; `.IN` and golden local): `CMDSHELL -S` with Y, a
          wrong key, N, Y over `SCRIPTS\HELLO.CMD` as `STARTUP.CMD`, then `-n`, then no
          tail. `SHSTEP` ok 1.7 s, `SHBREAK` 1.4, `SHSCRIPT` 2.3, `SHBOOT` 1.8.
        - Build 3100 ms with the shell and bank 3 compiles, the new baseline.
        - Step 3, done, committed in 717c165: the logo sits at the top right, rows 1 to 3 from
          column 73, by `Esc[r;cH`, with a cyan box (`Esc[36m`) and red "6502" (`Esc[31m`),
          then `Esc[m` and `Esc[H` before the banner. It left `texts` (the 256-byte `print`
          reach) and prints by its own loop: X counts from `logo - logo_end` up to 0.
        - Cost: bank 0 CODE +50 bytes (data +39, code +11); CODE ends at `$DEAC`.
        - The 7 POST goldens had the old logo bytes swapped for the new by a script, locally:
          `SHBOOT` ok 1.4 s, `BASBOOT` 1.4, `BASEDIT` 1.4, `BASHELP` 1.7, `BASLOAD` 1.9,
          `BASRUN` 1.4, `HELPBAS` 2.7. Build 1767 ms for asm alone, the new baseline.
        - The user edited `sd/startup.cmd`.
        - Step 4, done, committed (the user, 2026-10-27): `CPU: 65C02` or `CPU: 65C816`
          after the copyright, from `REP #$02` (`.byte $C2, $02`): a 65C816 clears Z, a 65C02
          skips it as a 2-byte NOP. The SD line reads `SD card: 253 MB FAT32`: `diskfree` of
          C:, the clusters times the sectors per cluster, over 2048. It is the data area of
          the volume, not the whole card. No FAT32 volume keeps `SD card: OK`. New entry
          `print_number` prints the 32 bits of `mon_number`.
        - Cost: bank 0 CODE +95 bytes; CODE ends at `$DF0B`. Build 1771 ms, the new baseline.
        - A one-off boot with `x16emu -c816` shows `CPU: 65C816` and reaches `C>`.
        - The 7 POST goldens gained the two lines by a script, locally (SHBOOT by
          `--update`, diff read): `SHBOOT` ok 1.7 s, `BASBOOT` 1.8, `BASRUN` 1.8, `HELPBAS`
          3.0, `BASHELP` 2.0, `BASLOAD` 2.3, `BASEDIT` 1.8.
        - Step 4b, done, committed (the user, 2026-10-27; real cards are 4 to 16 GB):
          the size rounds to the nearest unit, MB below 2^21 sectors and GB from there:
          the 4 MB `build/SD.IMG` shows `3 MB`, the test card `253 MB`, a 1.5 GB image
          (`mksd.py` 64 sectors per cluster, 50000 clusters, deleted) `2 GB`. A 16 GB card
          shows `15 GB` (binary GB). Text `fat32` is now `B FAT32`; the code prints the
          space and the `M` or `G`.
        - Cost: bank 0 CODE +32 bytes; CODE ends at `$DF2B`. Build 1739 ms, the new
          baseline. `SHBOOT` ok 1.7 s.
        - Not picked: the SMC version, the RTC line.
        - Steps 4 and 4b committed in 9ea6093.
        - Next (the user, 2026-10-27): the font editor, utility 3 below; its plan is there.
    - 8x16 console: tried and set aside (the user, 2026-10-27), kept on branch
      `font-8x16`, whose HANDOFF has the details. `main` stays 8x8 at 640x240. Build after the
      revert 6988 ms (4 programs recompiled for `VERA.UXI`, and the ROM), the new baseline.
      `VERABOX` ok 1.0 s, `GUISHADOW` ok 0.9 s.
11. DB (2026-10-28): `docs/DB.PLAN.md`, committed in f16cde7 with the work through A2c4b. The user takes it; the next session
    starts its step D1, `tools/db.py`, the Python reference (no asm). A table
    and index library in ROM bank 5 behind one call, `db` 57 at `$03EB`, and `DB.COM`, a dot
    prompt in ROM banks 6 and 7, after dBASE II's design. The files are 6502DOS's own; no
    dBASE file is read. Steps D1 to D7, then A1 to A7. No asm is written. PLAN's memory map
    row for ROM banks 5 and up and section 13's ROM bank item owe a pointer to it, in the
    next doc batch.
    - D1 (2026-10-28): `tools/db.py` dumps and checks `.DB` and `.IDX` files, builds an
      index, and `make(folder)` writes the test tables: `PEOPLE.DB` with `PNAME`, `PCITY`,
      `PBAL` and `PID.IDX` (unique), `BIG.DB` and `BIG.IDX` (100-byte key, 5 levels), and
      `EMPTY.DB` and `EMPTY.IDX`. The tables go on a test's own card through its `NAME.PY`,
      not into `tests/sd`, whose listings are in other goldens. Checked by a scratch script:
      every index good, `N` keys sort as numbers over 5000 values and -9999 to 99999, a bad
      key and a bad field are found. No X16 test ran; no build.
    - The D1 work changed the plan. A blank `N` field sorted between 0.99 and 1.00, so a space
      and the `.` now both count as 0 in the key: 12.50 in a field of 8 is `00012050`, and
      -12.50 is `-9987949`. 65535 keys of 100 bytes, added in order, reach 10 levels (9 in
      random order), so the path in the workspace is 10 levels of a page and an entry, 3 x 558
      bytes, and the workspace is 4747. The split rule and the empty index, one empty leaf at
      page 1, are written in the plan.
    - D2 (2026-10-28): ROM bank 5 is in the image. `src/asm/db.s` links with the kernel in
      `rom.cfg` (memory `BANK5`, segments `B5CODE`, `FARIRQ5`, `B5VECTORS`), so `api_table`
      takes its `.bank`; `tools/build.py` cuts it from the link and appends it after bank 4.
      The image is 98304 bytes. Call 57 `db` (`api_db`, `$03EB`): Y the function, A the
      workspace bank, selected for the function, the caller's bank selected again after.
      Dispatch by RTS from `db_table`. `db_info` is written: X 0 gives r0 = `$A020`, the
      header, X 1 to fields the field's entry at `$A020 + 16 X`, a field past the last error
      13. `db_need`: a workspace whose header lacks `DB` and version 1 holds no table, error 6.
      Every other function gives error 1. `tools/api.py` has `DB_FUNCTIONS`; `genapi.py`
      writes `DB_NAME` and `DB_COUNT` to `api.inc` and a db functions table to `API.md`.
      No `jsrfar` in bank 5: it reaches the kernel through the RAM call entries.
      - Cost: bank 5 156 bytes (code 136, IRQ entry 14, vectors 6), 16228 free. Bank 0 +3
        (`api_table`), RAM +3 (call entry). Estimate was 200 for the entry, table and IRQ.
      - Build 14050 ms, every program recompiled (`DOS.UXI` gained `API_DB`), the new
        baseline. Tests: new `DB` (`tests/DB.S`) ok 1.3 s, `FAR` ok 1.2 s.
    - D3 (2026-10-28): `db_open`, `db_close`, `db_goto`, `db_get` written in `db.s`.
      Workspace state: `DB_HANDLE` $A000, `DB_CURRENT` $A001 (0 none), `DB_WANT` $A003;
      header $A020; the current record `DB_RECORD` = $A231. `db_ptr`, 2 bytes of KERNELZP
      (now $80-$E4). `open` opens read and write (access 2), reads 16 bytes, checks the
      magic, fields 1 to 32 and a record of at most 1000, then reads 16 x fields + 1; a fault
      clears the magic and closes the file; not a table or a short read gives error 11. A
      table open in the workspace stays open (a stale bank may hold a magic, so open never
      closes it). `goto`: r0 1 to records else 13; offset = header length + (r0 - 1) x
      record length, 32-bit shift-add, then `seek` and `read` into `DB_RECORD`; X = the delete
      flag; a failed read leaves no record current. `get`: field 1 to fields, a record
      current, else 13. Functions change r0 and r1 (`DB_FUNCTIONS_NOTE` says so). The `db`
      call's errors list grew to the file calls' errors and 11.
      - Trap met: paths are length-prefixed; a test with a 0-ended path gets error 2.
      - Cost: bank 5 code 516 bytes (+380), bank 5 free 15848. KZP +2. Plan's estimate for
        open to write was 650.
      - Build 1877 ms, ROM only (`DOS.UXI` unchanged), the new baseline. Tests: new `DBREAD`
        (`DBREAD.S`, `.IN`, `.PY`: `db.make` tables, `WIDE.DB` of 1000-byte records so record
        100 starts past 64 KB, `NOTDB.DB`) ok 1.2 s; `DB` ok 1.2 s. Golden checked by hand
        against `tools/db.py dump`.
    - D4 (2026-10-28): `db_create`, `db_put`, `db_append`, `db_write`, `db_flag` written in
      `db.s`. `db_pack` moved to its own step, D4b (the user, 2026-10-28): it needs the path
      in the workspace (256 bytes), a temporary file, delete and rename, and 2 handles; no
      call truncates a file, and `db.py check` wants the exact size, so no pack in place.
      - `create`: X 1 to 32, each field's length 1 or more, a record of at most 1000, else 13.
        It copies the caller's entries, works out the offsets (the caller's +14 is ignored)
        and the record's length, makes the file (`create`, no attributes), stamps the date
        (`getdate`) and writes the header and field table in one write. The table stays open
        with 0 records, as dBASE's CREATE. A failed create leaves no table.
      - `put`: blanks the field, then copies the text: right-aligned in an `N` field, else
        left-aligned. Longer than the field, field 0, or no record current: 13.
      - `append`: current = records + 1, r0 = it; the record is spaces, `?` in each `L` field
        (`db.py` rejects a blank `L`). 65535 records: 13. It writes nothing.
      - `write`: seeks to the current record and writes it; a record past the last raises
        the count. Then it stamps the date and rewrites the 16-byte header at offset 0, every
        write. A short write gives 29.
      - `flag`: X 0 a space, 1 `*`, in the workspace record only; else 13. `write` writes it.
      - Shared: `db_seek` (from `goto`), `db_record`, `db_field` (needs a record and field X,
        db_ptr = the text less 1, Y = length, A = type), `db_current`, `db_save` beside
        `db_load` (`db_count` compares the bytes), `db_stamp`, `db_shut` (open's and create's
        failure close), `db_long` (A = 13, carry set on a record past 1000).
      - Trap met: `db_bad_data` is out of branch range from most of the bank; the routines
        are ordered around it (`db_append`, `db_put`, `db_current`, it, `db_flag`,
        `db_field`, `db_entry`, `db_goto`, with `db_goto` 122 bytes back). `db_create`
        reaches it with a `jmp`.
      - Cost: bank 5 code 998 bytes (+482), bank 5 free 15366. KZP and the workspace
        unchanged. Estimated 330.
      - Build 1917 ms, ROM only, the new baseline. Tests: new `DBWRITE` (`DBWRITE.S`, `.IN`,
        `.PY`) ok 1.5 s, 37 calls, golden checked by hand; `DBREAD` ok 1.3 s; `DB` ok 1.2 s
        after its call 3 became `db_pack` (create is written), golden updated (the echo of
        the typed `ldy` only).
      - `tools/tests.py`: `NAME.PY` may define `check(image)`, run after the emulator; its
        faults fail the test. `DBWRITE.PY`'s check pulls `NEW.DB` off the card with
        `mksd.read`, runs `db.read_table`, and compares the file with `db.py`'s bytes for the
        same table, the date left out; no other `.DB` file may exist.
    - D4b (2026-10-28, "go asm"): `db_pack` written in `db.s`.
      - `create` and `open` copy the path to `DB_PATH` ($BE00, 256 bytes) with `db_keep`.
        `pack` builds `DB_TEMP` ($BF00): the path with its last character `$`, or `&` for a
        `$` (`PACK.DB` gives `PACK.D$`). The kernel reads a path in the caller's RAM bank, so
        both work from the workspace.
      - `pack`: creates the new file (handle in `DB_SPARE`, $A005), writes the header and field
        table, reads each record from 1 and writes those not `*`, counting the kept ones in
        `DB_CURRENT` while it counts the header's records down. Then the count, the date and
        the 16-byte header (`db_header`, split from `db_write`'s tail), close both, delete the
        table's file, rename the new one, and `db_open` the path: r0 = records, X = fields, no
        record current. `db_swap` swaps `DB_HANDLE` and `DB_SPARE` around each write to the
        new file, keeping A and carry.
      - A failure before the delete closes and deletes the new file and leaves no table
        (`db_shut`); the table's file is unchanged. A failed delete or rename leaves no table
        and the records in the new file. Call 57's text says a failed pack leaves no table;
        its errors gained 17 (rename).
      - Trap in the contract: the path is the one open or create was given; a relative path
        names another file once the program changes its directory.
      - Cost: bank 5 code 1296 bytes (+298), bank 5 free 15068. Workspace +513 (the paths,
        `DB_SPARE`). Estimated 250.
      - Build 1971 ms, ROM only, the new baseline. Tests: new `DBPACK` (`DBPACK.S`, `.IN`,
        `.PY`; 28 calls: pack with no table 6, create, 4 records, 2 deleted, pack r0 = 2, get
        `C` from record 2, open, pack again r0 = 2) ok 1.5 s, golden checked by hand, the
        `.PY` check compares `PACK.DB` with `db.py`'s bytes and finds no `PACK.D$`. `DB` ok
        1.3 s after its call 3 became `ix_create` (golden: the typed `ldy` only). `DBWRITE`
        ok 1.4 s, `DBREAD` ok 1.3 s.
      - Saving to propose: r0 = `DB_HEADER` is set inline 4 times (create, open, `db_header`,
        pack), and r0 r1 = the header and its length twice (create, pack).
    - D5 (2026-10-28, "go d5 asm"): reading an index, done in `db.s`.
      - Workspace: `DB_ORDER` $A006 (a slot's offset, 0, 32 or 64, or $FF for the record
        order), `DB_SPOT` $A007 ($80 past the last, $40 before the first), `IX_TOP` $A008 (the
        path's length, 3 bytes a level), `IX_LOADED` $A009 (the page in the buffer, 0 for
        none), `IX_FILL`/`IX_LEFT` $A00B/$A00C (ix_open's scratch). `IX_SLOTS` $AA20, 3 x 32:
        page 0's 16 bytes, the handle at +16, the width (key + 4) at +17. `IX_PATH` $AA80, 10
        levels of a page and a key. `IX_PAGE` $AC00, one 512-byte buffer for the order's
        index. $A619-$AA1F stays free for D6's record as read.
      - Design: the path stack holds (page, key) per level; at a node level the key is the
        page below it that was taken. `ix_point` gives db_ptr = page + 2 + key x width: the 2
        bytes before a key are the page below it. The first/last/next/prev functions also
        work in the record order. `ix_find` lands on the first key at or above the search key;
        it returns carry clear when the key starts with the search key, else error 2; when
        no key is at or above, r0 = 0. A key longer than the index's, or the record order,
        gives error 13. `ix_open` checks the magic, the version, the key fields against the
        table, and the key's length; it gives error 11 when they fail and error 4 when
        3 indexes are open. `ix_order` loses the place.
        `db_close` and `db_pack` close the indexes (`ix_shut`); `db_keep` frees the slots;
        `db_goto` clears `DB_SPOT`. A new `db_load_x` reads from handle X, and `db_want` no
        longer loads X.
      - Trap: the place in an index is the index's own; `db_goto` does not move it.
      - Trap: `ix_load` changes r0 and r1 (the seek and the read), so `ix_find` keeps its key
        in the zero-page `ix_key`, the key less 1, for `ix_compare`.
      - Cost: bank 5 code 2339 bytes (+1043), 14025 free; zero page +2 (`ix_key`). Build
        1968 ms, the new baseline.
      - Test `DBINDEX` (new; `.S`, `.PY` card = `db.make`, `.IN` local): 49 calls, results at
        $2000 through a 2-byte pointer, walks at $2200. The golden was checked against
        `db.py` by a scratchpad script (`checkix.py`): PNAME's 40 forward and back, PBAL's
        first and last, find D (record 3, then 38), find "" (the first), BIG's first 12 and
        the 12 before its last, find 5 (record 33, a prefix match), EMPTY's zeros and error 2.
        `DBINDEX` ok 1.3 s, `DB` ok 0.8 s, `DBREAD` ok 0.9 s, `DBWRITE` ok 1.0 s, `DBPACK` ok
        1.2 s.
      - `api.py`: functions 12 to 19 written, with their outs; call 57's text has the index
        errors. `API.md` regenerated.
      - Saving to propose: `ix_prev`'s pop loop and `ix_up` are alike.
    - D6 is split in two (the user, 2026-10-28, "go"): D6a, `ix_create` and the insert with its
      split; D6b, the delete, `db_write`'s update of the open indexes, and `db_pack`'s rebuild.
    - D6a (2026-10-28): done in `db.s`.
      - Workspace: state bytes $A00D-$A01A (`IX_EXACT`, `IX_SAME`, `IX_GREW`, `IX_AT`,
        `IX_MOVES`, the `ix_make` scratch, `IX_TAKE`, `IX_NAME`). Slot +18 `IX_CAP`, the keys a
        page. `IX_SIZE` $AA9F, the key's length, then `IX_ITEM` $AAA0, one entry (key, record,
        page above). `IX_PAGE` may hold one entry past 512 bytes in a split. `IX_NEW` $AF00,
        the second page.
      - Design: `ix_descend` (from `ix_find`) goes root to leaf. `ix_compare` with `IX_EXACT`
        set compares the record after an equal key, high byte first, and sets `IX_SAME`; a
        unique index with `IX_SAME` set refuses the insert. `ix_insert`: `ix_gap` opens room
        and puts `IX_ITEM` in; a page past `IX_CAP` splits as `db.py` does (`ix_split`): the
        middle entry goes to `IX_ITEM`, its page above becomes the new page's page below, the
        new page's number becomes the item's page above; then the level above. A root split
        makes a new root in `IX_NEW`. `ix_alloc` takes the first free page (its first 2 bytes
        are the next) or the page past the last. The header (`ix_brand`) is written when a
        page was taken. `ix_make` builds the key with the `N` rewrite. `ix_create` checks the
        fields (`ix_fields`, shared with `ix_open`), writes pages 0 and 1, inserts each record,
        writes the header, makes the index the order; a failure closes and deletes the file.
        New: `ix_free`, `ix_drop`, `ix_width` (width and `IX_CAP`), `ix_area`, `ix_seek`,
        `ix_span`, `ix_store`, `ix_flush`, `ix_copy`, `ix_back`, `ix_blank`, `db_save_x`.
      - Cost: bank 5 code 3379 bytes (+1040), 12985 free; zero page +0 (`ix_key` doubles as the
        copy's destination). Build 1950 ms, the new baseline.
      - Test `DBIXMAKE` (new; `.S`, `.PY`, `.IN` local): 24 calls. The card holds PEOPLE.DB and
        TALL.DB (40 records of a 100-byte key, records 7 and 23 equal). `check` compares each
        built `.IDX` byte for byte with `db.build_index`, and wants no file from the failed
        builds. Walks of PNAME, PBAL and TALL checked against `db.py` by a scratchpad script
        (`checkmake.py`). TALL.IDX is 14 pages, root 9. `DBIXMAKE` ok 3.7 s, `DBINDEX` ok
        1.7 s, `DBWRITE` ok 1.4 s.
      - `api.py`: function 11 written, with its out; call 57's text has `ix_create`'s errors.
        `API.md` regenerated.
      - Speed: each insert reads the pages of the path and writes one; DBIXMAKE's 200
        inserts take most of its 3.7 s. BIG (600 records, 5 levels) was left out of the test.
    - D6a savings (2026-10-28):
      - `ix_split` zeroes the left page with `sta abs,y` per half: about 24 to 10 cycles a
        byte, +4 bytes. Kept.
      - A root page cache (`IX_ROOT`, 512 bytes) was tried and reverted: `DBIXMAKE` was no
        faster, since a one-level index keeps its page loaded and only TALL's inserts skipped
        a read. The insert time is likely the sector writes, one page an insert.
      - Bank 5 code 3383 bytes, 12981 free. Build 1957 ms, the new baseline.
      - Tests: `DBIXMAKE` ok 3.7 s, `DBINDEX` ok 1.7 s (golden back to the pre-cache one),
        `DBWRITE` ok 1.5 s.
      - `db_close` is right: the goldens hold carry clear after a close; A = 1 is the A that
        `lib_close` leaves, which the call does not define.
    - D6b (2026-10-28, "go D6b asm"): done in `db.s`.
      - Workspace: state bytes 25 to 31 (`IX_KEEP`, `IX_FROM`, `IX_DIFF`, `IX_HAD`, `IX_HOLE`,
        `IX_SIDE`, `IX_ABOVE`); `IX_NAME` is gone. `DB_OLD` $A619, 1000 bytes, the record as
        the file holds it; `IX_GONE`, `IX_HOLD` after it, to $AA04. Slot +19 `IX_WORK`.
        `IX_NAMES` $B100, 3 x 256, each open index's path, copied by `ix_open` and `ix_create`
        (`ix_keep`, `ix_name`).
      - `db_write` calls `ix_update` first. With an index open it reads the record from the
        file to `DB_OLD` (not for an appended one). Pass 1, each open slot: makes the old key
        (`IX_FROM` $80, `ix_make` adds `DB_OLD - DB_RECORD` to the field's pointer), then the
        new one; `ix_byte` counts the bytes that differ at `IX_DIFF`. A changed key of a unique
        index is looked up (`ix_aim`); `IX_SAME` gives error 13 before any index changes. Pass
        2: `ix_delete` the old entry, `ix_insert` the new. Then the order again, and in an
        index the place at the current record (`ix_aim`, `ix_settle`), so `ix_next` goes on
        from the record's new place.
      - `ix_delete`: an entry in a node takes the last entry of the leaf below it. `ix_cut`
        removes a key. `ix_mend`: a page left with no keys takes the key between it and the
        page beside it (after it, else before it) from the page above, goes into the page
        beside, and goes on the free list (`ix_give`, which shares `ix_link` with `ix_alloc`).
        The page beside splits when it overflows (`ix_spill`, split from `ix_insert` with
        `ix_level`), and the key that goes up returns to the page above. Else the page above,
        one key short, is mended the same way. A root node left with no keys gives way to its
        page below. Pages are emptied only to no keys, never at half: `db.py`'s check needs a
        node with a key and the leaves at one depth, both kept.
      - `db_pack` marks the open slots at `IX_WORK` and keeps the order, and after its
        `db_open` calls `ix_remake`: `ix_build` (`ix_create` past `ix_free`) in each slot from
        its path in `IX_NAMES`; `create` empties the old file. Then the order, no record current.
      - New: `ix_settle` (from `ix_find`), `ix_aim` (from `ix_insert`), `ix_rightmost` (from
        `ix_right`), `ix_pop`.
      - Cost: bank 5 code 4315 bytes (+932), 12049 free. Estimated 500 for the delete. Build
        2143 ms with API.md, the new baseline.
      - Test `DBIXEDIT` (new; `.S`, `.PY`, `.IN` local): 41 calls. PEOPLE.DB with PNAME and
        PID open: a name to ZZZ (next gives 0, prev the record), an ID taken from another
        record (error 13, nothing written), an append, a pack (r0 = 37, the indexes rebuilt in
        their slots, the order kept). TALL.DB: 40 keys changed, then a walk from the place, 39
        to 1. TINY.DB, keys A to E, 4 a page: 6 key changes that merge with the page after,
        lose an entry from a node, merge with the page before, and lower the root twice; the
        tree ends as traced by hand (root 3 [C], 2 [A B], 1 [D E]). `check` compares the records
        with the run's and runs `db.check_index` on each index; TALL.IDX ends with 22 pages,
        free 2. `DBIXEDIT` ok 4.2 s, near the limit: the 40 TALL writes take most of it.
      - Other tests: `DBIXMAKE` ok 3.6 s (golden: r0 after a failed `ix_create` points at the
        path's copy), `DBINDEX` ok 1.7 s, `DBWRITE` ok 1.4 s, `DBPACK` ok 1.5 s, `DB` ok 1.2 s
        (golden and comment: call 3, `ix_create` with no table, gives error 6 since D6a).
      - `api.py`: call 57's errors for `write` and `pack`; write's and pack's outs. `API.md`
        regenerated.
      - Savings to propose: `IX_ITEM - 2` set in `ix_key` 4 times and in `db_ptr` 3 times (8
        bytes each); the old-key make twice in `ix_update`; the slot loop's step 3 times.
    - D7 (2026-10-28), done: `lib/DB.UXI`, namespace `DB`, include `DOS.UXI` first.
      - A table's workspace is its RAM bank: `OPEN_TABLE(PATH)` and `CREATE(PATH, TABLE,
        COUNT)` take a bank with `bank_alloc` and return it, 0 on an error (the bank freed,
        `WORKSPACE` kept); `CLOSE_TABLE()` frees it and sets `WORKSPACE` to 0. Every other
        routine works on `DB.WORKSPACE`; a program sets it to switch tables. `DELETED` is set
        by each move.
      - Routines: `DEFINE(TABLE, NUMBER, NAME, KIND, LENGTH, DECIMALS)` fills a caller's field
        table; `RECORD_COUNT`, `FIELD_COUNT`, `FIELD_NAME`, `FIELD_TYPE`, `FIELD_LENGTH`,
        `FIELD_DECIMALS` (through `db_info`, read in the bank), `FIELD_NUMBER(NAME)`; `GO`,
        `GET`, `PUT`, `APPEND`, `WRITE_RECORD`, `DELETE`, `RECALL`, `PACK`; `INDEX_CREATE(PATH,
        KEYS, UNIQUE)` with KEYS as field names joined by `+` ("CITY+NAME"), `INDEX_OPEN`,
        `INDEX_CLOSE`, `ORDER` (`RECORD_ORDER` = $FF), `FIND`, `FIRST_RECORD`, `LAST_RECORD`,
        `NEXT_RECORD`, `PREVIOUS_RECORD`. Reserved words forced the names: `GOTO`, `OPEN`,
        `CLOSE`, `WRITE`, `NEXT`, `SELECT`, `TYPE` are taken.
      - Test `DBLIB` (new; `tests/DBLIB.UXB`, `DBLIB.PY`: card = `db.make` plus `DBLIB.COM` in
        `extra`, since the card replaces the test card; check = NEW.DB's 2 records, NEWIX.IDX
        good, no BAD.IDX). `DBLIB.COM` 5729 bytes. Golden made and checked by hand: the walk
        after `INDEX_CREATE` is `3 BOB | 1 ZOE | 2 AMY`.
      - Fixed (asm, the user's OK): `IX_FROM` ($A01A) was never set before the first
        `ix_update`, and x16emu fills RAM with random bytes. A random bit 7 made `ix_build`'s
        `ix_make` read the key from `DB_OLD`, so `ix_create` built a wrong index. `db_keep`
        now clears it: +3 bytes, bank 5. Found with x16emu `-wuninit`, which warns on each
        read of RAM never written.
      - Fixed (asm, the user's OK): a UXCBASIC program's first `SYS` loaded P from `SYS_P`
        ($030F, `R_SYS`, `plp`), never written, so a call could run with D or I set. `exec`
        now clears `SYS_P` before it starts a program: +3 bytes, bank 0.
      - The flaky check (NEW.DB with no magic, 1 run in 5 before the fixes) did not come back
        in 8 runs after them.
      - Build 2191 ms, the new baseline. Tests: `DBLIB` ok 1.5 s (8 runs; `--update` 4.5 s),
        `DBIXMAKE` ok 3.7 s, `DBIXEDIT` ok 4.3 s, `DBINDEX` ok 1.7 s, `DBWRITE` ok 1.8 s,
        `DBPACK` ok 1.5 s, `DBREAD` ok 1.3 s, `DB` ok 1.2 s.
      - Help: UXC-HELP topic "The DB library" (Tables, Fields, Records, Indexes, Example),
        after "The GUI library"; `DB.UXI` in the `-I` lib list and the include list. Its
        example compiles (2868 bytes); not run. `MKHELP.PY` 0.15 s, 46 topics.
      - Harmless `-wuninit` reads: `ix_byte` compares with `IX_ITEM` before it is written;
        `IX_DIFF` is counted in `ix_build`; bank 0 code at `$C870` reads RAM bank 0 `$A809`.
      - A stray folder `C:\c\Users\...\scratchpad\dbm` was made by a wrong path; the removal
        was blocked; the user deletes it.
    - A1 (2026-10-28), done in RAM: `src/bas/DB.UXB` builds to `build/bas/DB.COM`, 4876 bytes,
      a normal program at $0801. The user: build the dot prompt in low RAM first, then move it
      to ROM banks 6 and 7.
      - Prompt `. `, a line read with `DOS.CON_LINE` (it echoes the line end). A command word
        may be cut to 4 letters (`DISP STRU`); `IS(FULL)` matches it. Commands: `USE path`
        (adds `.DB` with no `.`; `USE` alone closes), `LIST` (number, `*` when deleted, the
        fields with padding; leaves the table past the last), `GO n`, `GOTO n`, `GO TOP`,
        `GO BOTTOM`, `SKIP [n]` (stops at 1 or at count + 1), `DISPLAY STRUCTURE`, `QUIT`.
        Messages: `No table in use`, `Record out of range`, `Unknown command`, else
        `DOS.ERRMSG`. GO and SKIP print `Record n`.
      - The current record is `CURRENT`, 1 to count + 1, moved by arithmetic in record order;
        A5 changes LIST and SKIP to the moves (`FIRST_RECORD`, `NEXT_RECORD`) for index order.
      - `WORD` is a reserved name: the word read is `TOKEN`. `PRINT n` puts a space on each
        side of a number: `MID$(STR$(n), 2)` drops them.
      - For the move to ROM, done ahead (asm, the user's OK): `src/bank3/stub.s` takes
        `-D BANK` (`lda #BANK`, 7 bytes, same bytes for bank 3, checked); `bank.s` and
        `bank.cfg` comments name banks 6 and 7. `tools/build.py`'s `build_bank3` became
        `build_rom_program(first)`: `src/bankF/NAME.UXB` to `build/bankF`, banks F and F + 1,
        stub with `-D BANK=F`; `BANK_TOOLS` is `src/bank3`. Only `build_rom_program(3)` is
        called. The move: put `DB.UXB` with `#ORG $C000`, `#DATA $0801`, `#ROMBANKS 6, 7` in
        `src/bank6` (move the code to a `.UXI`, as CMDSHELL does, or a name clash gives two
        `DB.COM`), and call `build_rom_program(6)` after bank 5 is appended.
      - Test `DBDOT` (new; `DBDOT.PY` card: CLUB.DB, 4 records of every type, record 3
        deleted, EMPTY.DB, `DB.COM` in `extra`; `DBDOT.IN` types the commands). Golden read
        by hand.
      - Build 2265 ms, the new baseline. Tests: `DBDOT` ok 0.9 s (`--update` 4.6 s),
        `SHBOOT` ok 1.3 s.
    - A2a (2026-10-28), done: call 58, `fp`, MSBASIC's float in ROM bank 5 (asm, the user's
      OK). The user chose MSBASIC's float over scaled LONGs or calling bank 2; UXCBASIC cannot
      link a ca65 file (only inline `ASM` blocks of 32 labels), so the copy sits in bank 5
      behind a call, not in `DB.COM` (the user's choice).
      - `src/asm/fp.s` (new, `B5CODE`, after `db.s`): `api_fp` dispatches Y through
        `fp_table`, keeps the stack pointer in `fp_sp`; `fp_bad_data` ends from any depth with
        error 13 (overflow, division by 0, bad input). Functions: 0 `fin`, 1 `fout`, 2-5
        `add sub mul div` (r0 = r0 op r1), 6 `cmp` (A $FF/0/1), 7 `int` (rounds down), 8
        `from_long`, 9 `to_long` (r1 r2, error 13 at 2^31), 10 `fix` (X decimals 0-9, no
        exponent, error 13 when the size times 10^X rounds to 2^31). A Y past 10 gives error 1.
      - The copy of `MSBASIC/src/float.s` (CONFIG_2C, 5 bytes, FAST_FIN, no ROR workaround)
        keeps MSBASIC's labels; LOG, SQR, FPWRT, EXP, the polynomials, TEMP1-3, CHARAC and
        the line-number printers are gone. `CHRGET` is a reader over r0's text with a count
        in `FP_LEFT` (a space ends a number; `fin` skips the spaces before it). `FOUT` writes
        through `(TXTPTR),y` into the caller's buffer; `fout` points TXTPTR one byte low for a
        value of 0 or more so the space lands on the length byte.
      - Zero page: 23 bytes of KERNELZP (`fp_sp`, TMPEXP to ARGSIGN in MSBASIC's order,
        RESULT 4), now $80-$FD, 2 bytes free. INDEX, DEST, TXTPTR, SGNCPR, FACEXTENSION,
        ARGEXTENSION, STRNG2, VARPNT and `FP_LEFT` are r4-r9; `fp` changes r4-r9 (in the
        note in API.md).
      - Trap: QINT cannot take an exponent of $A0 or more (at $A0 it shifts 256 times);
        `fp_qint` gives error 13 there, for `to_long` and `fix`.
      - Bank 5 code $C000-$D9AF: `fp` is 2258 bytes; about 9,700 free.
      - `tools/api.py`: call 58 and `FP_FUNCTIONS`, `FP_FUNCTIONS_NOTE`. `tools/genapi.py`:
        `function_tables()` runs the DB and FP tables for api.inc (`FP_NAME`, `FP_COUNT`), the
        numbering check and API.md's "The fp functions". DOS.UXI gains `API_FP`.
      - Test `FP` (new): `tests/com/FP.S` runs from the card (`FP.IN`: `RUN FP.COM`), 47
        calls from a table, and prints A, X, the flags and r1 r2 in hex for each, then the 16
        texts. A COM's writes do not survive `exit` (exec copies the parent's memory back), so
        a COM test prints its results. Golden read by hand.
      - Build: 14189 ms once (the new `API_FP` in DOS.UXI recompiles every program), then
        2067 ms, the new baseline. Tests: `FP` failed once at 5.2 s on its first normal run,
        then ok 0.9 s three times, not reproduced, no stray emulator; `DB` ok 0.8 s. After a
        Windows crash: files intact, build 1936 ms, the new baseline; `FP` ok 0.8 s.
      - The user: A2a was too long a step; split steps smaller.
    - A2b (2026-10-28), done: `lib/FLOAT.UXI`, namespace `FP`, include `DOS.UXI` first. A
      value is 5 bytes at an address (a UBYTE array of `FP.SIZE`, passed by `AddrOf`).
      `FROM_TEXT(target, text)` returns the characters read (0 on error 13), `TO_TEXT(source)`,
      `FIXED(source, decimals)` ("" on error), `ADD`, `SUBTRACT`, `MULTIPLY`, `DIVIDE`
      (target = target op source; `SUB` is a keyword), `COMPARE` (BYTE -1/0/1), `FLOOR`,
      `FROM_LONG`, `TO_LONG` (rounds down: -2.5 gives -3). Text results come back in
      `DOS.CALL_TEXT`. `PAIR`, a LONG at $04, is r1 r2. Unused routines are dropped; all 11
      used cost about 970 bytes with their calls. No ROM change, no build.
      - Test `FPLIB` (new): `tests/FPLIB.UXB`, every routine and its errors. Golden read by
        hand. ok 0.8 s.
    - A2c is split: A2c1 numbers and `?`; A2c2 text, fields and `?` lists; A2c3 the compares,
      `$`, `.AND.`, `.OR.`, `.NOT.`; A2c4 the functions.
    - A2c1 (2026-10-28), done: `DB.UXB` includes `FLOAT.UXI`. `EVAL_NUMBER` is CMDSHELL's,
      two stacks of 16, values of `FP.SIZE` bytes in `VALUE_STACK` (85 bytes, `VALUE_AT(slot)`):
      numbers through `FP.FROM_TEXT`, `+ - * /`, unary minus (flips the sign bit unless the
      exponent is 0), brackets. `? expr` prints `FP.TO_TEXT` (0.5 prints `.5`); `?` alone an
      empty line. `?` needs no space after it. Errors: `Syntax error`, `Division by zero`
      (divisor's exponent 0), `Number out of range` (an fp error); `FAILED` is cleared per
      line.
      - Trap: FIN skips spaces inside a number, so `? 1 2` prints 12.
      - `DB.COM` 6887 bytes, 2011 more. Build 2170 ms, the new baseline.
      - Test `DBEXPR` (new; `DBEXPR.PY` runs DBDOT's card). Golden read by hand. ok 0.8 s
        (`--update` 4.5 s). `DBDOT` ok 0.8 s.
    - A2c2 (2026-10-28), done: `EVAL_NUMBER` is now `EVALUATE`. `VALUE_TYPE(17)` holds
      `KIND_NUMBER` or `KIND_TEXT` per value. A text value is its start and length in
      `TEXT_BUFFER` (255 bytes, cleared per expression); the texts sit in stack order, so `+`
      on two texts only adds the lengths, no copy. Past 254 characters: `Text too long`.
      Text in `"` or `'`, no escape. A name (letter, then letters, digits, `_`) is a field
      of the current record through `DB.FIELD_NUMBER`: N a number, C, L and D text for now;
      no table or no field: `Variable not found`. Past the last record a field is blank. A
      blank N field (it ends in a space, as N is right-aligned) is 0. Text takes `+` only;
      mixed types, unary minus or `- * /` on text: `Type mismatch`. `? a, b` prints the
      values with a space between; an error after part of a line goes on a new line
      (`PART_LINE`).
      - Trap: `DB.GET` and `FP.TO_TEXT` return the one `DOS.CALL_TEXT`; copy before the next
        call.
      - `DB.COM` 8593 bytes, 1706 more; RAM 17 + 255 + 1 bytes more. Build 2198 ms, the new
        baseline.
      - Test `DBTEXT` (new; `DBTEXT.PY` runs DBDOT's card). Golden read by hand; the first
        run found `? 1,` printing `1 ` and a blank N field giving `Number out of range`,
        both fixed. ok 1.2 s (`--update` 4.5 s). `DBEXPR` ok 1.2 s, `DBDOT` ok 1.2 s.
    - A2c3 (2026-10-28), done: `KIND_LOGICAL`, 0 or 1 in a value's first byte; `.T.` `.F.`
      `.Y.` `.N.` in any case; an L field is true for T or Y in either case, blank or past the
      last record false. `?` prints `.T.` or `.F.`. Operators, first to last: unary minus,
      `* /`, `+ -`, `= # < > <= >= $`, `.NOT.`, `.AND.`, `.OR.` (`PRIORITY` 7 to 1); `.NOT.`
      is a prefix operator like the minus. Codes below 7 stand for minus, `.NOT.`, `.AND.`,
      `.OR.`, `<=`, `>=`; a typed character below 7 is no operator. A text compare runs over
      the right text's length (`COMPARE_TEXT`), so `"ABC" = "AB"` is true and `"AB" = "ABC"`
      false; `"" $ x` is false (INSTR). A compare of texts cuts them from `TEXT_BUFFER`.
      Logicals take `.AND.`, `.OR.`, `.NOT.` only; numbers and texts not those;
      `$` text only: else `Type mismatch`. `.word.` is read by `DOT_WORD`; an unknown one is
      a `Syntax error`. `CHAR_AT(position)` is new; `CURRENT_CHAR` calls it.
      - `WORD` is a reserved name in UXCBASIC (the local is `DOTTED`).
      - `DB.COM` 10673 bytes, 2080 more, not yet looked into. Build 2261 ms, the new baseline.
      - Test `DBLOGIC` (new; `DBLOGIC.PY` runs DBDOT's card). Golden read by hand. ok 1.4 s
        (`--update` 4.5 s). `DBTEXT`, `DBEXPR`, `DBDOT` ok 1.2 s each.
    - ENUM step (2026-10-28), done: `DB.FIELD_TYPE` returns `ENUM DB.FIELD_KIND`
      (`NONE = 0, CHARACTER = 67, DATE = 68, LOGICAL = 76, NUMBER = 78`, each the letter in
      ASCII) in place of a 1-character STRING; NONE for field 0 and, with error 13, past the
      last (INFO gives 0 on an error). `DISPLAY STRUCTURE` prints `CHR$()` of it. In
      `DB.COM`, `ENUM OPERATION` (`NEGATE = 1` to `GREATER_EQUAL = 6`) and `ENUM VALUE_KIND`
      (`NUMBER`, `TEXT`, `LOGICAL`) replace the CONSTs. UXC-HELP's DB topic updated.
      - `DB.COM` 10534 bytes, 139 less; the second ENUM costs 0. Build 2357 ms, the new
        baseline.
      - `DBLIB.UXB` prints `CHR$(DB.FIELD_TYPE(N))`, and `FIELD_TYPE(0)`, `FIELD_TYPE(8)`
        and the error: golden line 13 is `1 [] 13  0  0  13`, read by hand. `DBLIB` ok
        1.5 s (`--update` 4.6 s). `DBLOGIC` ok 1.3 s; `DBEXPR`, `DBTEXT`, `DBDOT` ok 1.2 s.
      - Trap: the runner stops at the first line that departs from the golden, so a failing
        test with a card check also reports its file as missing (`NEW.DB is missing`).
    - A2c4 is split: A2c4a the functions with no argument; A2c4b on, the rest a few at a
      time (`STR()`, `VAL()`, `SUBSTR()`, `TRIM()`, `LEN()`, `INT()`, `UPPER()`, `DATE()`,
      `FILE()`).
    - A2c4a (2026-10-28), done: `READ_FIELD` is now `READ_NAME`; a name with `(` right after
      it goes to `READ_FUNCTION`, which takes `( )` with spaces inside and compares the name
      in capitals: `RECNO()`, `EOF()`, `BOF()`, `DELETED()`. An other name: `Unknown
      function`; anything in the brackets: `Syntax error`. No table: `RECNO()` 0, the rest
      `.F.`. Past the last record `RECNO()` is the count + 1 and `DELETED()` `.F.`. `BOF()`
      is true after `SKIP` back stopped at record 1 (`BEFORE_FIRST`, cleared by `MOVE_TO`), or
      with no records. `LIST` ends through `MOVE_TO`. `PUSH_WHOLE(n)` pushes a UWORD through
      `FP.FROM_LONG`.
      - `DB.COM` 11208 bytes, 674 more, not yet looked into; A2c4b's function codes are to be
        an ENUM. Build 2446 ms, the new baseline.
      - Test `DBFUNC` (new; `DBFUNC.PY` runs DBDOT's card). The runner needs a `.OUT` to
        exist before `--update`: an empty one does. Golden read by hand. ok 1.3 s
        (`--update` 4.6 s). `DBDOT` 1.2 s, `DBLOGIC` 1.3 s, `DBTEXT` 1.3 s, all ok.
    - A2c4b (2026-10-28), done: `ENUM BUILT_IN` (`NONE = 0`, `RECORD_NUMBER = 7` to
      `UPPER_CASE`; codes 7 to 31, apart from `OPERATION`'s). `FUNCTION_NUMBER` finds a name
      by `INSTR` in a list of 8-character names in the ENUM's order. `READ_NAME` is a FUNCT:
      a function with arguments (`TEXT_LENGTH` up) goes on the operator stack with
      `CALL_BASE(16)` holding the value count under it, and the result 1 makes `EVALUATE`
      read the first argument. `APPLY_TO_BRACKET` applies down to a `(` or a call; it serves
      `)`, the comma and the end. `)` on a call runs `APPLY_FUNCTION` with the argument
      count; a wrong count is `Syntax error`. A comma under a call ends an argument, else the
      expression. `EVALUATE` checks the value stack (17) before each value. `LEN(text)` and
      `UPPER(text)` work in place on the top text, the end of `TEXT_BUFFER`; a non-text is
      `Type mismatch`. Trap: `CALL` is a reserved name.
      - `DB.COM` 11934 bytes, 726 more, not yet looked into. Build 2413 ms, the new baseline.
      - `DBFUNC.IN` adds `GO 2` and 11 lines: nesting, `+` around a call, `LEN(1)`, two
        arguments, `LEN()`, an open call, `(1, 2)`, 18 arguments. Golden read by hand.
        `DBFUNC` ok 1.3 s (`--update` 4.5 s); `DBEXPR` 1.2 s, `DBLOGIC` 1.3 s, `DBTEXT`
        1.2 s, all ok.
    - `CUT_SPACES` (2026-10-28) is `REST = TRIM$(REST)`, UXCBASIC's new built-in. `DB.COM`
      11847 bytes, 87 fewer. Build 2317 ms, the new baseline. `DBFUNC` 1.3 s, `DBTEXT`
      1.2 s, `DBDOT` 1.3 s, all ok.
    - The user put `REST = TRIM$(REST)` in place of the 3 calls of `CUT_SPACES`, and the
      main loop reads `REST = TRIM$(COMMAND_LINE)`. `DB.COM` 11880 bytes, 33 more: one
      `REST = TRIM$(REST)` is 31 bytes. The SUB stays out; the fix is in the UXCBASIC
      templates, **Shorter string calls** in `UXCBASIC/docs/UXCBASIC.PLAN.md`. Build 2297 ms.
    - With **Shorter string calls** (commit b380b7b), `DB.COM` is 11342 bytes, 538 fewer.
      `REST = TRIM$(REST)` is 9 bytes, from 31. `TOKEN = UCASE$(LEFT$(REST, SPACE - 1))` is
      32 bytes, from 61. Build 1777 ms, the new baseline. `DBTEXT` ok 1.3 s.
    - Committed in f16cde7 (2026-10-28), the DB work through A2c4b.
    - A2c4c (2026-10-29), done: `TRIM(text)` drops the trailing spaces; `VAL(text)` is the
      number the text starts with, after any spaces, else 0 (an overflow too); `INT(number)`
      cuts toward 0. `ENUM BUILT_IN` gains `TRIM_END`, `TEXT_VALUE`, `WHOLE_PART`.
      `APPLY_FUNCTION` checks the argument's kind once (`INT` a number, the rest text). New
      `FLIP_SIGN(value)`, shared with the unary minus. `INT` of a negative flips the sign,
      runs `FP.FLOOR`, and flips it back. `TRIM` cuts only the top text, so `"a " + TRIM("  ")`
      keeps the space of `"a "`. `VAL` passes the `MID$` to `FP.FROM_TEXT` (FIN stops at the
      length byte).
      - `DB.COM` 11862 bytes, 520 more. The first form was 11991: `INT` 283, `TRIM` 158,
        `VAL` 155; one kind check, `FLIP_SIGN` and `RTRIM$` saved 129. Build 2162 ms, the new
        baseline.
      - `DBFUNC.IN` adds 7 lines: `TRIM`, `VAL`, `INT`, an all-space `TRIM` after a text, and a
        wrong kind for each. Golden read by hand. `DBFUNC` ok 1.3 s (`--update` 4.5 s),
        `DBEXPR` ok 1.3 s.
      - `REPORT_DOS` had one caller; its `PRINT` moved into `DO_USE`. `DB.COM` 11855 bytes,
        7 fewer. Build 2274 ms, the new baseline. `DBDOT` ok 1.3 s.
      - `UXCBASIC.PLAN.md` gains **Cheaper `SUB` calls**: tail-call `JMP`, inline a one-caller
        `SUB`, `INLINE SUB`. Not built.
      - `lib/STR.UXI` gains `STR.PADL(TEXT$, WIDTH)` and `STR.PADR(TEXT$, WIDTH)`, in BASIC
        through a shared `PAD_SPACES` (at most 80 spaces; a longer text comes back whole). The
        user will replace them with `ASM` later; a library `FUNCTION` keeps the templates and
        the full suite out of it. `DB.UXB` includes `STR.UXI`: `RIGHT_ALIGN` is
        `STR.PADL(MID$(STR$(NUMBER), 2), WIDTH)`, and the structure list pads the field name
        with `STR.PADR`. `DB.COM` 12101 bytes, 246 more. Build 2247 ms, the new baseline.
        `DBDOT` ok 1.3 s, `DBTEXT` ok 1.2 s.
      - The 246 bytes, from compiles of DB variants: the bodies of `PAD_SPACES`, `PADL` and
        `PADR` are 262 bytes, and the call sites are 16 bytes shorter. `PADL` alone costs 191
        bytes, and `PADR` adds 55. Each wrapper is about 57 bytes, and `PAD_SPACES` about 148.
        The `ASM` rewrite targets the bodies.
      - `PAD_SPACES` is an `ASM` block now: BASIC reads `LEN(TEXT$)`, and the block works out
        the count, at most 80, and fills `SPACES$`. `DB.COM` 12019 bytes, 82 fewer;
        `PAD_SPACES` is about 66 bytes. Build 2283 ms, the new baseline. `DBDOT` ok 1.3 s,
        `DBTEXT` ok 1.2 s, `STRLIB` ok 1.2 s. No test covers a text past `WIDTH` or a pad past
        80.
      - `PAD_SPACES` is gone. `PADL` and `PADR` each copy `TEXT$` into a local `RESULT$ * 255`
        and pad it in place with an `ASM` block: `PADR` appends spaces up to `WIDTH`, and `PADL`
        moves the characters up from the last one down, then fills the front. The 80-space cap
        is gone. `DB.COM` 11956 bytes, 63 fewer, 101 over the code before `PADL`. A scratch
        test, deleted after, checked width 0, an empty text, a text of `WIDTH` or more, and
        widths 200 and 255: all right, 1.2 s. `DBDOT`, `DBTEXT`, `STRLIB` ok 1.2 s.
      - `RESULT$` is `* 82`: `WIDTH` and the length of `TEXT$` are at most 82, stated in the
        contract with no clamp (the user: no clamps in 8-bit code). RAM: two 84-byte locals.
        `DB.COM` 11956 bytes, the same. Build 2265 ms, the new baseline. `DBDOT` ok 1.3 s,
        `DBTEXT` ok 1.3 s.
    - A2c4d (2026-10-29), done: `STR(number[, length[, decimals]])`, 10 and 0 when left out,
      is `STR.PADL(FP.FIXED(...))`; a longer result comes back whole, not as dBase's stars.
      `SUBSTR(text, start[, count])` works in place on the top text, as `TRIM`; a start past
      the end gives "". `ENUM BUILT_IN` gains `NUMBER_TEXT`, `PART_TEXT`; from `NUMBER_TEXT`
      on a call takes up to 3 arguments, `SUBSTR` at least 2. New `SMALL_WHOLE(slot)` reads a
      number argument 0 to 255 by the float's exponent and sign bytes, then `FP.TO_LONG`. A
      length past 82 (`PADL`'s limit), decimals past 9, a start of 0, a value past a LONG
      for `FIXED`: `Number out of range`, from new `OUT_OF_RANGE()`, which all 6 such
      reports now call.
      - `DB.COM` 12788 bytes, 832 more. The first form was 13006: the `STR` branch 392
        (`FIXED` 109), `SUBSTR` 248. `OUT_OF_RANGE` and the byte range check saved 199, one
        first-slot sum 19. Build 2194 ms, the new baseline.
      - `DBFUNC.IN` adds 10 lines: the defaults, 2 decimals, a too-narrow length, rounding,
        `SUBSTR` with and without a count, past the end, nested, count 0, and 6 errors. Golden
        read by hand. `DBFUNC` ok 1.3 s (`--update` 4.5 s), `DBEXPR` ok 1.3 s.
    - A2c4e (2026-10-29), done: `DATE()` is the RTC's date as text, `MM/DD/YY`; there is no
      date type yet. It is a no-argument function, as `RECNO()`, through `DOS.GETDATE` and new
      `TWO_DIGITS(n)`, `RIGHT$(STR$(n + 100), 2)`. `FILE(text)` is `.T.` when a file or folder
      matches the path, wildcards too, through `DOS.EXISTS`. Trap: `EXISTS` gives 255 for true,
      so the branch stores `EXISTS(...) AND 1`; a logical value is 0 or 1. `FILE("")` matches,
      as `FINDFIRST("")` does. `ENUM BUILT_IN` gains `TODAY` after `IS_DELETED` and
      `FILE_EXISTS` after `WHOLE_PART`; every later code moves up.
      - `DB.COM` 13409 bytes, 621 more: `DATE()` 202, `FILE()` 300 (the first use of
        `EXISTS` and `FINDFIRST`), the rest the names and branches. `TWO_DIGITS` by `CHR$` is
        161 more. Build 2206 ms, the new baseline.
      - `DBFUNC.IN` adds 4 lines: `DATE()`'s length and slashes, not the date, which changes;
        `FILE` found, missing, wildcard; 2 errors. Golden read by hand. `DBFUNC` ok 1.2 s.
    - A2d (2026-10-29), done: the memory variables, one step (the user). `STORE expr TO name`,
      `name = expr`, `RELEASE name, ...`, `RELEASE ALL`, `DISPLAY MEMORY`, and a variable by
      name in an expression. A field hides a variable of its name. Names are cut to 10
      characters, as dBase III does: `ABCDEFGHIJKL` is `ABCDEFGHIJ`. No `SET TALK` echo yet.
      - Where (the user): one RAM bank from `DB.TAKE_BANK`, selected at `$00` for the whole run;
        the DB library and the DOS calls keep `$00`. Its first 64 × 16 bytes at `$A000` are the
        slots: the kind, the name as a string block whose size byte is the kind (so
        `StringAt(slot)` is the name), and at + 12 the value's address. The pool, `$A400` to
        `$BFFF`, 7168 bytes, holds every value: a number or a logical in `FP.SIZE` bytes, a text
        as a string block, length + 2. A reassign or a release drops the value; the values after
        it move down and the slots that point past it follow. A text that does not fit releases
        the variable and prints `Out of memory`. The 65th name prints `Too many variables`.
        Without a free bank DB prints the DOS error and quits. On QUIT `$00` gets its old bank.
      - `DISPLAY MEMORY` prints `NAME       C "text"` (name padded to 11, then C, N or L), then
        `n variables, m bytes free`. `DO_DISPLAY` moved after `SHOW_VALUE`, now split out of
        `DO_PRINT`. New: `NAME_AT`, `VARIABLE_NAME`, `COPY_BYTES`, `SLOT_AT`, `FIND_VARIABLE`
        (`""` gives the first free slot), `CLEAR_VARIABLES`, `DROP_VALUE`, `PUSH_VARIABLE`,
        `ASSIGN`, `DO_STORE`, `DO_RELEASE`, `SHOW_MEMORY`. `READ_NAME` reads through `NAME_AT`.
      - `DB.COM` 16147 bytes, 2738 more against an estimate of 1.0 to 1.3 KB: the shared core
        (`ASSIGN`, `DROP_VALUE`, `COPY_BYTES`, `FIND_VARIABLE`) about 1200, `DISPLAY MEMORY`
        422, `RELEASE` 228, the read in `READ_NAME` 212, `STORE` 105, `=` 23, the bank's start
        67, the dispatch, the `=` parse and `READ_NAME`'s change about 490. Tried: a temp in
        `DROP_VALUE`'s loop, 11 less, kept; `<< 4` for `* 16`, 11 more; `PRINT n` pads with
        spaces. Build 2328 ms, the new baseline.
      - New test `DBMEM` (`.IN`, `.PY` as `DBFUNC.PY`): the kinds, reassign and compaction,
        `DISPLAY MEMORY` byte counts, `RELEASE` lists, the 10-letter cut, a field hiding a
        variable, `RELEASE ALL`, 10 errors, 64 variables then the 65th. `Out of memory` is not
        tested: a line holds 128 characters. Golden read by hand. `DBMEM` ok 1.4 s, `DBFUNC`
        1.2 s, `DBDOT` 1.2 s, `DBEXPR` 1.1 s, `DBLOGIC` 1.2 s, `DBTEXT` 1.1 s.

## State

- The golden outputs `tests/*.OUT`, `UXCBASIC/tests/*.OUT` and `MSBASIC/tests/*.out` are
  gitignored and stay local (1d306c9). The test sources in those folders are tracked. Goldens
  change on disk only.
- MSBASIC moved in (2026-10-19). `C:\dev\BASIC-M6502` was copied at its commit 52ae025, not
  changed; the user retires it.
  - `MSBASIC/` holds the tracked files and its own `CLAUDE.md`. The old repo's memory notes
    are folded into that `CLAUDE.md`. Its `.gitignore` is gone; the root one ignores
    `MSBASIC/ref/`, `MSBASIC/docs/x16/` and `MSBASIC/docs/x16-basic-compare.md`. Those are
    copied in and stay local.
  - `make all` in `MSBASIC/`: 1099 ms, the baseline. `make verify` matches. `make test` not run.
  - Committed by the user (295e2df).
- UXCBASIC moved in (2026-10-17). `C:\dev\UXCBASIC` was copied, not changed; the user
  retires it, then puts this folder in git.
  - `UXCBASIC/` holds pyuxc (`pyuxc/`), the templates (`tpl/`), the help (`help/`), the
    tests (`tests/`, `tests.py`), `samples/` (the old `samples/` and `examples/`), `docs/`
    and its own `CLAUDE.md`. `RUNUXCTESTS.BAT` runs its tests; they write `build/uxctests/`.
  - `attic/gpc/` holds the GPC UXC (`src/`), `tools/gpc`, `tools/prof`, the GPC build and run
    scripts, `pyuxc/golden.py`, `compare.py`, `golden/`, `cases/`, `disk/` and the old
    `CLAUDE.md` as `NOTES.md`. Its `README.md` lists them. Nothing uses the attic.
  - `tools/64tass` holds 64tass 1.60 and its licences. `tpl/MKTPL.PY` uses it and no longer
    has `--test`, which ran a stock-ROM program. Its tables are byte-identical to the old ones,
    1.36 s. The tables `UXC.TPL.BIN`, `UXC.TPL.IDS` and `UXDOS/UXC.TPL.BIN` are kept in the
    repo; `.gitignore` drops the listings and `UXC.TPL.BL`.
  - `tools/build.py` runs MKTPL when a template is newer than `tpl/UXDOS/UXC.TPL.BIN`.
    `tools/uxb.py` and `UXCBASIC/tests.py` find pyuxc, the table and the ROM from the repo.
  - `.claude/agents/doc-style.md` is the doc-style agent. Root `.gitignore` and
    `.gitattributes` are new.
  - Build 1.95 s with all ten programs recompiled by the new pyuxc, the new baseline. The
    ROM, `TEST.ROM` and every COM and CBI are byte-identical to the build before the move.
    UXCBASIC suite, run on the user's word: 175 tests, 0 failed, 45.7 s, the longest
    `ONCASE` 0.8 s.
  - `dump.bin` is gone from the root. `tools/64tass/SOURCE.md` names where the source of the
    GPL-2 exe (V1.60.3243) is.
  - Every script finds its paths from its own location, so renaming the base folder breaks no
    build or test. The `.LST` files hold absolute paths; they are ignored and rebuilt.
- pyuxc leaves out unused global variables (UXCBASIC HANDOFF, S3).
- `EXIST.UXB` (2026-10-16): the user's header tweak, and comments on how the shell calls it, where
  the arguments and the result go, and that the shell does not read the `END` exit code.
  `EXIST.CBI` 1578 bytes. Build 711 ms (`EXIST` 0.1 s, the ROM 0.57 s), the new baseline.
  Tests: `CMDLETS` 0.7 s, `DIRS` 0.8, `DISK` 0.4, all ok with no golden change.
- System strings (2026-10-16): `HEAP.UXI`'s `SYSTEM_STRINGS` is now `SYS_STRINGS_BASE`, which
  ends the clash with the asm count `SYSTEM_STRINGS = 32`. New in `HEAP.UXI`:
  `SYS_STRINGS_GET(SLOT)` and `SYS_STRINGS_SET(SLOT, TEXT)`, slot 0 to 31, which set `PSP_HEAP`
  to VARBANK for the call and restore it. `STR_GET` and `STR_SET` use the bank in `PSP_HEAP`, so
  they miss the system strings after a `STR_HEAP` to another bank. pyuxc names: 16 characters a
  part at most.
  - `EXIST` uses the new subs: 1578 to 1735 bytes. The get costs 86, the set 117, both 157; the
    `PSP_HEAP` switch is 34 of it. The shell: 17723, no change. `SLOTKID` keeps the descriptors.
  - Build 943 ms (the shell 0.3 s, `EXIST` 0.1, the ROM 0.82), the new baseline. Tests:
    `CMDLETS` 0.7 s, `SHRUN` 0.7, ok.
  - `EXIST` keeps the new subs, with `CONST SLOT_P1 AS UBYTE = 0` and `SLOT_P2 = 1`: 1735 bytes.
    `STRING * 128` costs no bytes on the card. Build 727 ms, the new baseline. `CMDLETS` 0.7 s ok.
  - Long names: PLAN §5 sets 32 characters a name; §13 leaves when open. No step in §11.
  - `EXIST`'s `FILENAME_2_CHK` is `STRING * 255`, the longest path: 1733 bytes. Build 803 ms,
    the new baseline. `CMDLETS` 0.7 s ok.
- Shell comments (2026-10-16): a line that starts with `REM`, `'` or `//` does nothing, in a
  skipped block too. `RUN_LINE` checks before `READ_NAME`, so a `|` or `TO` in a comment is
  never read. A comment may follow an `IF` condition: `IF A = 1 ' NOTE`. Other statements take
  no comment after them. `REMARK` is a command name, not a comment.
  - The shell: 17723 to 17799 bytes (+76). RAM: none.
  - Build 1103 ms (the shell 0.3 s, the ROM 0.97), the new baseline. `SHIF` 0.4 s ok; its golden
    and `tests/sd/SCRIPTS/IF.CMD` gained comment lines.
- Docs step after the comments (2026-10-16); no docs are owed. PLAN §3 String heaps:
  `SYS_STRINGS_GET`/`SET` and the `STR_GET` trap. §8: comments, `CD`, the `.CBI` trap, the
  Commandlets list, `\DOS`, `EXIST`. §11: 7i split into 7i1 to 7i5. No build, no test.
  - Byte saving seen, not applied: `FIND_IN` in the shell asks for `".CBIN"`; `".CBI"` finds the
    same file and saves 1 byte.
- 7i2 `DISKFREE` (2026-10-16): `src/cbin/DISKFREE.UXB`, `DISKFREE [d:]`. It prints
  `885 KB free`, free clusters times sectors per cluster over 2, in a `ULONG`. The colon is
  optional and a small letter is the same as a capital. A first character that is not a letter,
  a second that is not `:`, a longer name, or a drive the kernel refuses prints `Invalid drive`
  and gives exit code 1.
  - `DISKFREE.CBI` 1861 bytes on the card. ROM, shell and RAM: none.
  - Build 632 ms (`DISKFREE` 0.1 s, the ROM 0.50), the new baseline. `CMDLETS` 0.7 s ok; its
    `.IN` and golden gained six `DISKFREE` lines.
  - Full suite after it: 28 tests, 14.5 s. `DISK` and `FILES` failed on stale goldens, both
    rewritten and then ok at 0.4 s. `DISK`: the find buffer's folder cluster at offset 13 went
    from $3E to $40, since `DISKFREE.CBI` takes 2 clusters. `FILES`: `CMDSHELL.COM` 17799 (the
    comments step) and `SLOTKID.COM` 1155 (the system strings step).
  - Trap: a failed run of `tests.py` prints the output cut short, so a cut does not mean a crash.
    Rerun with `--update` and diff the golden to see all of it.
- 7i2b `CBIN.UXI` and `DISKFREE SILENT` (2026-10-16): `src/cbin/CBIN.UXI` holds `SLOT_P1` to
  `SLOT_P9` (0 to 8) and `DIM SILENT AS UBYTE`. Include it after `DOS.UXI` and `HEAP.UXI`.
  `EXIST` and `DISKFREE` use it. `DISKFREE [d:] [SILENT]` sets P1$ to the free KB, `884`, and
  to an empty string on an invalid drive. `SILENT` is P1$ with no drive, else P2$. A SUB
  `INVALID_DRIVE` clears P1$, prints unless `SILENT`, and ends with code 1.
  - `tools/uxb.py` `includes()` now looks in the source's folder, then `src/bas`, as `#INCLUDE`
    does, so a change to `CBIN.UXI` recompiles the commandlets.
  - `DISKFREE.CBI` 1861 to 2353 bytes (+492). `EXIST.CBI` 1733, unchanged. RAM +11
    (`FREE_TEXT`). ROM and shell: none.
  - Build 783 ms (2 compiles), the new baseline. `DISKFREE.CBI` now takes 3 clusters, so the card
    has 884 KB free. Goldens rewritten and diffed: `CMDLETS` (885 to 884, 15 new lines) ok 0.9 s,
    `DISK` ($130D $40 to $41) ok 0.5 s, `DIRS` (each free count -1) ok 0.7 s.
  - User: running a commandlet needs `PATH$ = "C:\DOS"`; the shell's default stays empty for now.
- 7i3 `DISKINFO` (2026-10-16): `src/cbin/DISKINFO.UXB`, `DISKINFO [d:] [SILENT]`, CHKDSK style
  (the user's choice). Five lines: KB total, KB free, bytes a cluster, clusters, clusters free,
  each number right-aligned in 9 columns. P1$ to P5$ get the five numbers; P1$ is empty on an
  invalid drive. Drive parsing and `SILENT` as in `DISKFREE`. KB is figured from sectors, so
  a card past 4 GB does not overflow the `ULONG`.
  - A FUNCTION gives its value with `RETURN value`; assigning to the FUNCTION's name is an
    error (`NOT A VARIABLE`).
  - `DISKINFO.CBI` 3262 bytes, 4 clusters. ROM and shell: none. RAM: the three `ULONG`s (12),
    the SUB's `STRING * 10` (11).
  - Build 761 ms, the new baseline. The card has 880 KB free. Goldens rewritten and diffed:
    `CMDLETS` (884 to 880, 13 new lines) ok 1.0 s, `DISK` ($130D $41 to $45) ok 0.4 s, `DIRS`
    (each free count -4) ok 0.8 s.
- 7i5 `HELP` (2026-10-16): `src/dos/HELP.UXB`, a DOS utility `HELP.COM` in the card's `\DOS`,
  not a commandlet (the user), `HELP [topic]`, and its text `src/dos/HELP.TXT`.
  - `src/dos` holds the DOS utilities (the user). `build.py` compiles each `src/dos/NAME.UXB` to
    `build/DOS/NAME.COM` and copies each `src/dos/NAME.TXT` to `build/DOS`.
  - The user's choices: topics, the fixed path `C:\DOS\HELP.TXT`, no paging.
  - In `HELP.TXT` a line `:NAME` starts a topic, in capitals; its text runs to the next `:` line.
    `HELP` lists the names on one line. `HELP dir` upper-cases the topic and prints its lines.
  - `No help for TOPIC`, exit code 1. No `HELP.TXT`: `File not found`, exit code 2. Exit 0
    otherwise. A line past 80 characters is cut (`LINPUT` into `STRING * 80`).
  - `HELP.TXT` has the topics `HELP`, `EXIST`, `DISKFREE`, `DISKINFO`. No shell command has a
    topic yet.
  - `HELP.UXB` defines `SLOT_P1` itself: `#INCLUDE` looks in the source's folder, then `src/bas`,
    so `src/dos` does not see `CBIN.UXI`.
  - `HELP.COM` 1718 bytes, `HELP.TXT` 721. ROM and shell: none. RAM: three `STRING * 80` (246),
    a `UWORD` and three `UBYTE`s.
  - Build 716 ms, the new baseline. The card has 877 KB free. Goldens rewritten and diffed:
    `CMDLETS` (880 to 877, `HELP` lines) ok 1.1 s, `DIRS` (each free count -3) ok 0.8 s, `DISK`
    ($130D $45 to $48) ok 0.4 s. `FILES` ok 0.4 s.
  - Moved to `src/dos`: build 672 ms. `CMDLETS` ok 1.3 s, `DIRS` ok 0.8 s, `DISK` ok 0.4 s. No
    golden changed.
  - `HELP.TXT` rewritten (the user asked): the `HELP` topic says `DISKFREE` and `DISKINFO` work
    at the prompt and in a script, `EXIST` is for scripts, each puts its result in `P1$`,
    `SILENT` prints nothing, not even an error, and an error empties `P1$`. `DISKFREE` and
    `DISKINFO` show one line for the prompt and two for a script. `EXIST` shows a script with
    one file name and says wildcards are not allowed. `DISKINFO` lists `P1$` to `P5$`.
    No line passes 80 characters.
  - The user's rule: `EXIST` is script only and takes one file, no wildcard. `EXIST` does not
    check for `*` or `?` (the user, 2026-10-17): a wildcard check cost 235 bytes and was
    taken out. `EXIST.CBI` 1439 bytes. Build 677 ms. `CMDLETS` ok 1.3 s.
  - `PROMPT$` `$` codes (2026-10-17). `PRINT_PROMPT` in `CMDSHELL.UXB` prints the prompt.
    `$P` the drive and directory, `$N` the drive, `$G` `>`, `$L` `<`, `$B` `|`, `$Q` `=`, `$_`
    a new line, `$$` `$`. The letter is either case (`OR 32`). A `$` before another character
    prints nothing. Empty `PROMPT$` prints the drive and `>`. The text is copied to
    `LEFT_TEXT` first and read with `ContentsAt`.
    - `CMDSHELL.COM` 17799 to 18108 bytes (+309), no RAM beyond 3 local bytes. A form where
      each case sets the character and one `PRINT CHR$` follows cost 18125, so it was dropped.
    - Build 954 ms (the shell 0.3 s, the ROM 0.81), the new baseline.
    - `SHVARS.IN` adds `PROMPT$ = "$p$G"` (prompt `C:\>`) and
      `PROMPT$ = "[$N$Q$L$B$$$X]$_$P$g"` (prompt `[C=<|$]`, a new line, `C:\>`). Golden
      rewritten and diffed (3 lines added, 1 changed). `SHVARS` ok 0.6 s, `SHELL` ok 0.4 s.
  - Short names (2026-10-17): `CASE "RENAME", "REN"` and `CASE "VERSION", "VER"` in the shell
    dispatch. `CMDSHELL.COM` 18108 to 18164 bytes (+56, 28 a name). Build 953 ms, the new
    baseline. `SHELL` ok 0.6 s, `SHFILES` ok 0.6 s.
  - Short names, part 2 (2026-10-17): `DEL`, `MD` and `RD` added to the `DO_ONE_PATH` case,
    which picks the command by the first letter. `CMDSHELL.COM` 18164 to 18326 bytes (+162, 54
    a name, against 28 a name for `REN` and `VER`; cause not looked at). Build 902 ms, the new
    baseline. `SHELL.IN` has a `VER` line. `SHFILES.IN` uses `MD`, `REN`, `DEL` and `RD`.
    `HELP.TXT` has topics `CHDIR`, `DELETE`, `MKDIR`, `RMDIR`, `RENAME` and `VERSION`, each
    followed by a one-line topic for its short name, such as `:REN` with `REN is short for
    RENAME`. `HELP.COM` ends a topic at the next `:` line, so two `:` lines in a row do not
    share one text. `HELP.TXT` "Commanmd" typo fixed. `CMDLETS.OUT` updated: the topic list,
    the `DISKFREE` marker, and free space 876 to 875 KB, since `HELP.TXT` takes one more
    cluster. `SHELL` ok 0.6 s, `SHFILES` ok 0.6 s, `CMDLETS` ok 1.3 s.
  - Boot shell (2026-10-17): `boot.s` runs `C:\CMDSHELL.COM` after the banner, with an empty
    tail (r1 points at the banner's 0). When the shell ends, `boot.s` runs it again. When
    `exec` fails, such as with no `C:\CMDSHELL.COM`, the ROM goes to the monitor and prints
    nothing. A BRK still goes to the monitor. This stands in for `SYSINIT.COM` (PLAN step 8).
    - The byte `boot_shell` (exported, `$C09C` now) is 1 in `build/6502DOS.ROM`. `build.py`
      copies the ROM to `build/TEST.ROM` with `boot_shell` 0, found through the label file;
      `TEST.ROM` boots to the monitor. `tests.py` boots `TEST.ROM`, except for the tests in
      `SHELL_ROM_TESTS`, which boot `6502DOS.ROM`. No golden file changed.
    - Trap: ca65 takes no string in an `=` constant; `SHELL_PATH` is a `.define`.
    - ROM +43 bytes: 26 of code, the flag, and the 16-byte path. `boot.o` CODE 173 bytes. ROM
      bank 0: 5536 bytes free below `$FFCF`. RAM: 0.
    - UXCBASIC's `tests.py` boots `6502DOS.ROM`; its card has no `CMDSHELL.COM`, so it gets the
      monitor. UXCBASIC `ARRAY1` ok 0.5 s.
    - New test `SHBOOT`: `VER`, `END`, `VER`; the second `C>` is the shell run again. Build
      548 ms, the new baseline. `BOOT` ok 0.5 s, `SHBOOT` ok 0.4 s, `SHELL` ok 0.4 s.
    - Docs owed: PLAN section 11 step 8 and section 13 (boot).
  - Console color (2026-10-17): call 46 `con_colour`, entry `$03CA`. Carry set returns the
    color in A; carry clear sets it from A. High nibble background, low nibble foreground.
    `console.s` keeps it in zp `con_colour`; `con_init` sets it to `CON_COLOUR` ($05, green on
    black). `put` and `blank` write it, so FF and a scroll blank in the current color.
    - `cursor_flip` swaps the nibbles of its cell's color (asl, adc #$80, rol twice) instead
      of an eor with a fixed mask; `CURSOR_COLOUR` is gone. A cell whose nibbles match shows
      no cursor.
    - ROM +22 bytes; bank 0: 5514 bytes free below `$FFCF`. Zero page +1: `KERNELZP` ends at
      `$FB`, 4 bytes free.
    - Not tested on screen: the text tests do not see color. No shell command uses the call
      yet; a shell `COLOR` is the next step.
    - Build 919 ms, the new baseline (`CMDSHELL.COM` recompiled, since `api.py` changed).
      `BOOT` ok 0.5 s, `SHELL` ok 0.4 s.
  - Color names (2026-10-17): `DOS.UXI` has `API_CON_COLOUR` and the 16 palette names as
    CONSTs, `BLACK` 0 to `LIGHTGRAY` 15, as `DOS.BLUE` in UXCBASIC. The shell's numbers take
    the same names: `PRINT LIGHTGRAY * 16 + WHITE` prints 241. No `_` in the names, since
    `READ_NAME` does not take it.
    - `COLOR_NUMBER` in `CMDSHELL.UXB`: an `INSTR` in a 176-byte table, 11 characters a
      name, and the position less 1, divided by 11, is the value. EVAL_NUMBER calls it for a
      name that is not a variable; an unknown name is a syntax error. A color name cannot be
      assigned (syntax error).
    - Trap: the table's order is the values' order in `DOS.UXI`; change both together.
    - `CMDSHELL.COM` 18672 bytes, +369. Tried: string `SELECT CASE` +624; a word-count
      function with the table as an argument +428 (a literal argument is copied, 112 more).
    - `SHELL` test gained 3 lines. Build 887 ms, the new baseline. `SHELL` ok 0.6 s, `SHIF`
      ok 0.4 s.
    - Docs owed: PLAN section 7 or the console bullets (the color byte, the cursor rule);
      PLAN line 364 says the color is fixed.
  - Shell `COLOR foreground,background` (2026-10-17): each 0 to 15, else syntax error; both
    are needed. `COLOR WHITE, BLUE`. It calls `DOS.SET_COLOR(background * 16 + foreground)`.
    - `DOS.UXI`: `SUB SET_COLOR(COLOR)` (REG_P 0) and `FUNCT GET_COLOR() AS UBYTE` (REG_P
      1). Neither touches ERROR. An uncalled one costs 0 bytes.
    - `EVAL_PAIR` reads `first,second` into the UWORDs `FIRST_NUMBER` and `SECOND_NUMBER`;
      LOCATE and COLOR share it, 48 bytes less than two copies.
    - `CMDSHELL.COM` 18854 bytes, +182. The `SHELL` test gained 4 lines (the color itself is
      not seen by the text tests).
    - Build 965 ms, the new baseline. `SHELL` ok 0.6 s, `SHSCREEN` ok 0.6 s.
    - Docs owed: PLAN's shell statements list and `HELP.TXT` (COLOR, the color names).
    - Full suite after it: 29 tests, 4 failed on golden churn only. The `DOS.UXI` change
      recompiled the test programs with pyuxc's dead-code pass (`uxc_dead.py`, 2026-10-16),
      1 to 1.6 KB smaller each: `CWD.COM` 2406, `DUP.COM` 3887, `SEEK.COM` 1948.
      Golden files changed: `FILES` (the sizes), `DIRS` FREE 6 more, `CMDLETS` 882 KB free,
      `DISK` F33 cluster `$46`. Each then ok one at a time: `FILES` 0.4 s, `DIRS` 0.7,
      `DISK` 0.4, `CMDLETS` 1.3.
  - Docs step after `COLOR` (2026-10-17); no docs are owed from the bullets above. PLAN §4: the
    `con_*` calls in the table. §6: the color byte, the cursor rule. §8: the boot run, `COLOR`,
    the short names table, the color names and the table trap, the `PROMPT$` codes, `HELP` as a
    DOS utility and the `HELP.TXT` format, `EXIST` with no `SILENT`, `WHICH` renamed `WHERE`.
    §10: `src/cbin`, `src/dos`, `TEST.ROM`, `SHELL_ROM_TESTS`. §11: 7h `COLOR`, 7i4 put off,
    step 8 note. §13: what the ROM prints when the shell will not run. The `api_bad` claim
    (calls 8, 9, 33 to 36) holds: none is `written` in `api.py`.
    - `HELP.TXT` gained topics `COLOR` and `COLORS`: 2844 bytes, no cluster more, free space
      unchanged. Build 523 ms, the new baseline. `CMDLETS` golden rewritten and diffed (the
      topic list only) ok 1.3 s.
  - 4 MB card (2026-10-17): the X16's standard card is 4 MB (the user). `tools/mksd.py`'s
    defaults are now 6016 clusters of 1 sector, so `build/SD.IMG` is 4194304 bytes: 3008 KB of
    clusters after the 1 MB before the partition. PLAN §10 says so. The test card in `tests.py`
    stays 1024 clusters of 2 sectors, so no golden changes and no test ran. Build 502 ms, the
    new baseline.
  - Extended keys (2026-10-17), the DOS way (the user chose it over Esc lead-ins, WordStar keys
    and ANSI input): an extended key gives two characters from `con_in`, 0 then its IBM PC scan
    code. The keys: Up $48, Down $50, Left $4B, Right $4D, Home $47, End $4F, PgUp $49, PgDn
    $51, Insert $52, Delete $53, F1 to F10 $3B to $44. The SMC keycodes are IBM key numbers:
    Up $53, Down $54, Left $4F, Right $59, Home $50, End $51, PgUp $55, PgDn $56, Insert $4B,
    Delete $4C, F1 to F10 $70 to $79. `kbd_get` sets the new zero page byte `con_scan` and
    returns 0; `con_status` reports a key while `con_key` or `con_scan` is set; `con_in` returns
    `con_key` and moves `con_scan` into it. `kbd_special_chars` marks a scan code with bit 7
    (`EXTENDED`); F1 to F10 are a range, not table entries (8 bytes fewer). `api_con_line`
    drops the scan code after a 0. Cost: CODE +36, RODATA +20, ZP +1 (KERNELZP now ends at
    $FC). Trap: UXCBASIC's `GETKEY()` returns 0 both for no key and for the lead-in, so a
    `GETKEY` poll sees the scan code as a plain character ($48 is "H"); a program that wants
    extended keys reads with `API_IN` ($03BB), which waits. `PAUSE` still ends on one press.
    No test can press these keys: x16emu `-bas` pastes ASCII into the keyboard queue. Not yet
    tried by hand. Tests: `ASK` ok 0.6 s, `SHELL` 0.5, `SHBOOT` 0.4. Build 879 ms, the new
    baseline. API.md has it (`con_in`).
  - ANSI output (2026-10-17), a light ANSI.SYS in `con_out`, always on (the user). `console.s`'s
    header lists the sequences: `Esc[r;cH` and `f`, `Esc[nA` to `D`, `Esc[2J`, `Esc[K`,
    `Esc[...m` with 0, 1, 30 to 37 and 40 to 47. Up to 4 parameters, each modulo 256; parameter
    bytes `$30` to `$3F` other than digits and `;` are skipped, so `Esc[?7h` does nothing. Esc
    then a byte other than `[` shows that byte. `Esc[0m` sets `con_default`, the color
    `api_con_colour` last set (boot: `CON_COLOUR`), so a program's reset keeps the user's
    `COLOR`. Bold maps the foreground through `ansi_bright`, now and for each 3x after it, so
    `Esc[37;1m` and `Esc[1;37m` both give white. The ANSI colors are X16 palette entries 0, 2,
    5, 9, 6, 4, 3, 15 (brown for yellow, light grey for white); bright black is 11, red 10,
    green 13, yellow 7, blue 14, white 1; magenta and cyan stay 4 and 3. Not done: 7 reverse,
    `s` and `u` save and restore, `n` status report, `J` other than 2. The normal path costs
    `ldx ansi_state` and `bne`, 5 cycles a byte; Esc goes through `@glyph`. The ansi block sits
    after `vscroll`, reached by `jmp`, so `write`'s branches stay in range. Cost: CODE +305,
    RODATA +26, ZP +1 (`ansi_state`; KERNELZP now ends at $FD, 2 bytes left), KERNELRAM +7 (ends
    at $06B8). About 5080 bytes of ROM stay free. New test `ANSI` (`tests/ANSI.S`): 14
    sequences, the cursor and color after each; the dump was checked by hand against the
    expected values. Tests: `ANSI` ok 0.4 s, `SHELL` 0.4, `SHBOOT` 0.4, `MONITOR` 0.3. Then
    `inc ansi_state` for `Esc[` saved 2 bytes: `ANSI` ok 0.5 s, `SHELL` 0.4. Build 507 ms, the
    new baseline. Not yet seen on screen by hand. API.md (`con_out`) and PLAN section 6 have it.
  - Alt and Ctrl keys (2026-10-17), the IBM PC BIOS codes, each 0 then a scan code from
    `con_in`: Alt+letter the letter's scan code (keycode - 1 for the Q and A rows, keycode - 2
    for the Z row); Alt+1 to Alt+= $78 to $83 (`SCAN_ALT_1`); F1 to F10 from $3B, with Shift
    $54, Ctrl $5E, Alt $68 (`kbd_fkey_mods`, `kbd_fkey_bases`; Alt wins over Ctrl, Ctrl over
    Shift); Ctrl+Left $73, Right $74, End $75, PgDn $76, Home $77, PgUp $84
    (`kbd_ctrl_scans`, for the first 6 entries of `kbd_special_keys`, now reordered). Ctrl:
    letters and `[ \ ]` give $01 to $1D; Ctrl+2 gives 0 then 3, Ctrl+6 $1E, Ctrl+- $1F; Ctrl
    with a control character or Space keeps it; Ctrl with any other key gives nothing. Alt
    with a key other than a letter, a digit, - or = gives nothing. The Alt keycodes are $3C and
    $3E; `MOD_ALT` = $40, so `bit kbd_mods` puts Ctrl in N and Alt in V. `api_con_status` also
    returns `kbd_mods` in X; the gate's `lda gate_a` sets Z from A, so `S_GETIN`'s `beq` holds.
    The Caps Lock letter test lost `cmp #'z' + 1` (`kbd_lower` holds nothing past 'z'); a
    special character goes out through `@code`'s `and #$1F`, since both are below $20. Not
    done: Alt + keypad digits, Ctrl+Alt+Del, the enhanced BIOS codes (Ctrl+Up, Alt+arrows,
    Alt+punctuation, F11, F12). Cost: CODE +82, RODATA +17; about 4980 bytes of ROM stay free.
    No test can press these keys (`-bas` fills the keyboard queue, past `kbd_get`); not yet
    tried by hand; the x16emu Ctrl shortcuts are off on this machine. Tests: `ASK` ok 0.5 s,
    `SHELL` 0.4, `DUP` 0.4 (`API_STATUS`). Build 440 ms, the new baseline. API.md has it
    (`con_in`, `con_status`).
  - Key constants and KEYTEST (2026-10-17, the user's request):
    - `src/bas/KEYS.UXI`, namespace `KEY`, constants only, for any file, with or without
      `DOS.UXI`: `EXTENDED` 0, `BACKSPACE`, `TAB`, `ENTER`, `ESC`, `SPACE`, `CTRL_A`, `CTRL_6`,
      `CTRL_MINUS`; `MOD_SHIFT`, `MOD_CAPS`, `MOD_ALT`, `MOD_CTRL`; the `SCAN_` codes of
      every key `kbd_get` gives (cursor, editing, Ctrl+cursor, F1 to F10 with each modifier,
      Alt+1 to Alt+=, Ctrl+2, Alt+letter). Checklist comment: change it with `console.s`.
    - `DOS.UXI` gained `API_CON_STATUS` ($0388) and `API_CON_IN` ($03BB). CMDSHELL.COM stays
      18854 bytes.
    - `src/bas/KEYTEST.UXB`, `KEYTEST.COM` 2702 bytes on `build/SD.IMG`: polls
      `API_CON_STATUS`, prints the modifiers each time they change, and for each key its
      codes and name. Esc twice ends it. It reads an extended key as `GETKEY()` 0, then
      `GETKEY()` the scan code; the `SCANKEY()` step changes that, and the `KEYS.UXI` header
      with it. Not run: no test can press the keys; for the user to try by hand.
    - Build 1713 ms (every UXB recompiled after the `DOS.UXI` change), the new baseline.
      Tests: `SHELL` ok 0.8 s.
  - VIEW step V1 of 4 (2026-10-17), `src/dos/VIEW.UXB`, `build/DOS/VIEW.COM` 4368 bytes. The
    user chose: build it now on `GETKEY()` 0 then `GETKEY()` (the `SCANKEY()` step changes
    it), an index entry every 16th line, Q or Esc quits, 4 steps (V2 sideways scroll and wrap,
    V3 find with a highlight, V4 G to a line).
    - 29 text rows and a footer on row 29 in `Esc[30;47m`: the name cut to 24, `Line n` (the
      top line), the keys; cut to 79 characters, since column 80 wraps and scrolls. Up, Down,
      PgUp, PgDn, Space (as PgDn), Home, End; Q, q or Esc clears the screen and ends, exit 0.
      No name: `Required parameter missing`, exit 1. Open fails: `DOS.ERRMSG`, exit 2.
    - Its own reader: `DOS.READ_FILE` into a 512-byte buffer, `BUFFER_START` a ULONG. The
      runtime's `LINPUT #` reads 1 byte a call. CR, LF, CR LF end a line; a tab goes to the
      next multiple of 8; BS, BEL, FF, $0F, Esc show as "."; 255 characters a line, the rest
      dropped. A row goes out with one `WRITE 1`, then `Esc[K` when under 80.
    - Index: `INDEX_LOW` UWORD and `INDEX_HIGH` UBYTE arrays, 1024 entries, 3072 bytes, 16384
      lines; a line past them reads on from the last entry. `INDEX_SHIFT` 4 sets the step:
      the user wants it changed for a 60-row screen. Entry 0 is set at start; the others as
      `READ_LINE` passes them. The high byte goes in and out with `ContentsAt(@SEEK_TARGET +
      2)`, no ULONG shift. `GO_TO_LINE` reads on with no seek when the reader is between the
      entry and the target. Lines count to 65535.
    - Down scrolls in hardware with no asm: a CR on the footer row scrolls the screen up, and
      the new line goes on row 28. Up redraws the page. End reads to the end, building the
      index.
    - RAM: 3072 index, 512 buffer, 255 line, 200 strings and words. Not yet tried by hand.
    - New test `VIEW` (`tests/VIEW.IN`): no name, a missing file, then `DOCS\LONG.TXT` (50
      lines) with Space and q: page 1, page 2 (lines 30 to 50, 9 blank rows, `Line 30`). The
      golden was checked by hand. A lone space on a `.IN` line is lost: the Write tool strips
      it; Space and q share a line. `VIEW` ok 0.5 s. Build 647 ms, the new baseline.
    - The user tried V1 by hand: it works (2026-10-17).
  - VIEW step V2a (2026-10-17), sideways scroll; V2 was split into V2a and V2b (wrap).
    `LEFT_COLUMN` is the first column shown. Left and Right move it by `SHIFT_STEP` 8, from 0
    to `SHIFT_MAX` 176, the last multiple of 8 that shows a character of a 255-character line;
    each redraws the page. `SHOW_LINE` writes from `@LINE_TEXT + LEFT_COLUMN`. The footer shows
    `Col n` after `Line n`. `VIEW.COM` 4368 to 4551 bytes (+183), 1 byte of RAM.
    - Tests: the `VIEW` golden changed in its two footers only. `VIEW` ok 0.6 s. Left and Right
      are not tested: the harness types no extended key. Build 618 ms, the new baseline.
  - VIEW step V2b (2026-10-17), wrap. W or w turns `WRAP` on and off and redraws the page.
    With wrap a line takes 1 to 4 rows (`LINE_ROWS`), Left and Right do nothing, and the
    footer shows `Wrap` in place of `Col n`. The footer keys are now `Arrows PgUp PgDn Home
    End  W wrap  Q quits`; Space still pages down.
    - `SHOW_PAGE` fills the 29 rows and sets `PAGE_LINES`, the lines shown in full; the last
      line may show in part, and `AT_END` is then 0. PgDn adds `PAGE_LINES` to `TOP_LINE`.
      `SHOW_LINE(ROW, FIRST)` takes the first column: `LEFT_COLUMN`, or 0, 80, 160, 240.
    - `FIT_BACK(LAST)` gives the top line of the page that ends at line `LAST - 1`: it reads the
      up to 29 lines before `LAST` into `PAGE_ROWS(29)`, then sums back. PgUp and End use it in
      both modes. Down with wrap redraws the page.
    - `VIEW.COM` 4551 to 5079 bytes (+528), 31 bytes of RAM. Still 5 clusters on the test card.
    - Tests: `tests/VIEW.IN` adds `VIEW SCRIPTS\BIG.CMD` and `Wq`: lines 3 and 7 are cut to 255
      and take 4 rows each, 16 blank rows; checked by hand. Footers changed. `VIEW` ok 0.7 s.
      Build 669 ms, the new baseline.
    - `sd/WIDE.TXT` (user card only, not the test card): 300 lines, CR LF, 41039 bytes, for
      trying VIEW by hand. Lengths cycle 20, 0, 79, 80, 81, 120, 159, 160, 161, 200, 240, 241,
      255, 300, 64, 1. Each line starts `Lnnn len mmm`, then a ruler: the tens digit at each
      tenth column, `:` at each fifth, else `.`; the last character is `|`. `sd/README.TXT`
      says so. The user said V2b looks good (2026-10-17).
  - VIEW step V3 (2026-10-17), find. F, f or / prints `Find: ` on the footer row and reads
    `FIND_TEXT` (40 characters) with `LINPUT`; its CR scrolls the screen, and the page is drawn
    again. An empty text only redraws. Case does not count (V3b). The footer keys are now `F find
    N next  W wrap  Q quits`; the movement keys left it for room.
    - `LINE_TEXT` is now a `STRING * 255`: characters at `@LINE_TEXT + 2`; `FIND_NEXT` puts
      `LINE_LENGTH` in the length byte at `@LINE_TEXT + 1` before `INSTR`.
    - `FIND_NEXT(FROM_LINE)` reads on from that line and sets `MATCH_LINE` and `MATCH_COLUMN`
      (from 0) at the first line that has the text. `FIND_FROM` moves `TOP_LINE` to the match
      line when it is not shown in full, and without wrap sets `LEFT_COLUMN` to the match
      column rounded down to 8, at most `SHIFT_MAX`, when the match is not all on screen.
    - F searches from `TOP_LINE`; N or n from `MATCH_LINE + 1`. No match: `MATCH_LINE` is 65535,
      the footer says `Not found: text` (`PUT_FOOTER`, shared with `SHOW_FOOTER`), and the next
      N starts at line 0.
    - `SHOW_LINE`: when `READER_LINE - 1` is `MATCH_LINE`, the part of the first match on the
      row is written again in `Esc[7m` (reversed, V3c), then `Esc[0m`.
    - `VIEW.COM` 5079 to 6325 bytes (+1246): `LINPUT` 209, `INSTR` 147, VIEW's own code 890
      (variants compiled by `sizes.py` in the scratchpad). RAM +48: `FIND_TEXT` 42, the match
      3, `LINE_TEXT` 2, and locals. 7 clusters on the test card, was 5.
    - Tests: `tests/VIEW.IN` adds `VIEW DOCS\LONG.TXT`, `FLine 45`, `nq`: the page from line
      45 with `Line 45` in `Esc[30;43m` on row 0, footer `Line 45`; then `Not found: Line 45`
      and no highlight; checked by hand. `VIEW` ok 0.9 s. Golden churn of the 2 clusters, 874
      to 872 KB free, diffed: `CMDLETS` ok 1.4 s, `DIRS` 0.8, `DISK` 0.4 (the cluster byte $4E
      to $50). `FILES` ok 0.4 without change. Build 1135 ms, the new baseline.
    - Byte savings not yet looked at: the 890 bytes of VIEW's own code. Not tried by hand.
  - VIEW step V3b (2026-10-17), the user's change: find in any case. `TO_UPPER(ADDRESS,
    COUNT)` turns a to z into A to Z in place. F folds `FIND_TEXT` after `LINPUT`, so `Not
    found:` shows it in upper case. `FIND_NEXT` folds each `LINE_TEXT` before `INSTR`;
    `SHOW_PAGE` reads the lines again, so the page and the highlight show them as they are.
    - `VIEW.COM` 6325 to 6476 bytes (+151), still 7 clusters, so no golden churn. RAM +1.
    - `tests/VIEW.IN`: `Fline 45` finds `Line 45`; the golden differs only in the echo and
      `Not found: LINE 45`, diffed. `VIEW` ok 0.9 s. Build 655 ms, the new baseline.
    - The user, 2026-10-17: no G (go to a line). VIEW's steps end at V3.
  - VIEW step V3c (2026-10-17), the user's change: the highlight is the colors reversed. The
    asm was agreed. `console.s` `sgr`: parameter 7 swaps the nibbles of `con_colour` (asl, adc
    #$80, rol twice, as `cursor_flip`), so a second 7 swaps them back; there is no 27. `Esc[0m`
    restores `con_default`. `SHOW_LINE` writes `Esc[7m` in place of `Esc[30;43m`.
    - ROM +16 bytes, counted by hand. `CODE` and `RODATA` end at `$EC3A`; 5012 bytes free below
      `$FFCF`. RAM 0. `VIEW.COM` 6476 to 6472 bytes.
    - `tests/ANSI.S` adds `Esc[7m` twice after bold white: `$10`, then `$01`. The golden's later
      results move 6 bytes, otherwise the same, checked by hand. `ANSI` ok 0.4 s.
    - `VIEW` golden differs only in `[7m` for `[30;43m`, checked by script. `VIEW` ok 1.1 s.
      Build 648 ms, the new baseline.
  - `EXIST` prints nothing (the user's rule) and takes no `SILENT`: `EXIST name` sets `P1$` and
    the exit code only. No name: exit 2, `P1$` stays empty. Header example `EXIST
    DOCS\README.TXT`. `HELP.TXT` `EXIST` topic and the `HELP` topic say it prints nothing.
    `EXIST.CBI` 1733 to 1439 bytes (-294), still 2 clusters. `HELP.TXT` 1177 bytes. Build 781 ms,
    the new baseline. `CMDLETS.IN` drops `EXIST DOCS\*.TXT SILENT` and prints `P1$` after
    `EXIST DOCS`. `CMDLETS` golden rewritten and diffed (the four `EXIST` print lines gone) ok
    1.1 s.
  - `HELP.TXT` is 1204 bytes, 2 clusters (was 1). The card has 876 KB free. Build 584 ms, the
    new baseline. Goldens rewritten and diffed: `CMDLETS` (877 to 876, `HELP` lines) ok 1.4 s,
    `DIRS` (each free count -1) ok 0.7 s, `DISK` ($130D $48 to $49) ok 0.4 s. `FILES` ok 0.4 s.
- `docs/PLAN.md` is draft 3, written 2026-10-14. MS-DOS 2.0 is its model. The user has not
  reviewed it yet.
- PLAN §3 "Banked RAM" designs extended memory blocks after XMS: `xms_alloc`, `xms_free`,
  `xms_move`, a chain of banks per handle, owner and next-bank tables in bank 0. It is step 10
  of §11, not built. The UXCBASIC plan §5 has "Arrays that span RAM banks" to match.
- PLAN §2 lists which parts are UXCBASIC now, which wait for a compiler feature, and which stay
  asm. It also defines `DOS.UXI`, the API library, `src/bas/DOS.UXI`.
- Licence: MIT, in `LICENSE`. `NOTICE` lists third-party code: none in the ROM yet, and the cc65
  build tools. PLAN §9 has the checklist for each file ported from x16-rom.
- ca65 and ld65 V2.19 (Git e11fb5c) are in `tools/cc65/bin`, with the zlib licence in
  `tools/cc65/LICENSE`.
- Step 0 is done:
  - `src/asm/rom.cfg` links ROM bank 0, 16384 bytes, to `build/6502DOS.ROM`.
  - `tools/build.py` builds it. `tools/tests.py` runs the tests in `tests/`.
  - The test output channel is `-echo raw`, in PLAN §10.
- Step 1 is done, for the user to review:
  - `src/asm/mem.inc` holds the PLAN section 3 addresses and the VERA registers.
  - `tools/api.py` lists 39 calls, numbered 0 to 38, with their registers and errors, the 15
    error numbers with their messages, and the find buffer. The registers of each call are a
    first design. Errors 9 and 13 joined PLAN section 4.
  - `tools/genapi.py` writes `build/gen/api.inc`, `build/gen/api.s` and `docs/API.md`.
    `tools/build.py` runs it first. Every call maps to `api_bad` (error 1) until its routine
    exists and api.py marks it `written`.
  - The banner's version comes from `VERSION` in api.py.
- Settled after step 1: the kernel takes `\` and `/` as path separators; `CMDSHELL` options
  start with `-`; an `ALIAS` or `BIND` command comes later (PLAN sections 5 and 8).
- Step 2 is done, for the user to look at in a window:
  - `src/asm/console.s`: VERA setup, the font load, `con_out` with CR, LF, BS, TAB, BEL and
    FF, hardware scroll, `con_in` with a blinking cursor, `con_status`, and the SMC keyboard
    in a US layout with Shift, Ctrl and Caps Lock. ANSI came later (the ANSI output bullet).
  - `src/asm/font.s`: the CP437 font from x16-rom. `src/asm/i2c.s`: the I2C read from
    x16-rom. Both are in `NOTICE`. x16-rom's LICENSE.md does not name the CP437 file; it is
    treated as BSD-2, the rule for unlisted code.
  - `boot.s` clears the kernel zero page, calls `con_init`, turns on the VSYNC IRQ (a 32-bit
    tick counter), prints the banner with CR LF, and echoes keys. `$FFD2` jumps to `con_out`.
  - A headless `-gif` capture showed the green banner on black and the cursor blinking.
    Typing was not tested headless: no test feeds keys yet.
  - ROM use: `boot.s` 127 bytes, `console.s` 488 bytes of code and 134 of key tables,
    `font.s` 2048, `i2c.s` 178, `api.s` 371.
- Step 3 is done:
  - `src/asm/gate.s`: the gate code, copied to `$0310` at boot, and the call entries at `$0340`,
    written by a loop. `api_table` records are 3 bytes: the routine and its ROM bank (`.bank`,
    from `bank = 0` in `rom.cfg`).
  - `src/asm/kernel.s`: the driver chain, `NUL` then `CON`, both in ROM; the SFT in RAM bank 0;
    the handles in the PSP; the calls `open` (devices only), `close`, `read`, `write`,
    `version`, `ticks` and `errmsg`. `kernel_init` calls each driver's init, so `con_init`
    runs from the chain.
  - `src/asm/console.s`: `con_line` and `con_status` calls; keys come from the stock keyboard
    queue at `$A800` first.
  - `src/asm/monitor.s`: `D`, `E`, `F`, `G`, and BRK shows the registers. It reads and writes
    through the gate.
  - `boot.s`: `CHRIN` at `$FFCF`; the IRQ sends a BRK to the monitor; boot ends in the monitor.
  - `tools/tests.py` types keys with `x16emu -bas`: `tests/NAME.S` and `tests/NAME.IN`
    (PLAN section 10).
  - ROM use: `boot.s` 122 bytes, `console.s` 613 + 134 tables, `gate.s` 38 + 45 copied to RAM,
    `kernel.s` 575 + 62 driver headers, `monitor.s` 658 + 29, `api.s` 410, `i2c.s` 178,
    `font.s` 2048. Kernel zero page `$80–$BB`.
- Step 4 is done:
  - `src/asm/sdcard.s`: the SD card block driver, ported from x16-rom `fat32/sdcard.s` (BSD-2,
    in `NOTICE`). One unit, read only, slow SPI loop. The start-up commands come from a table.
  - `src/asm/fat.s`: the drive table at `$0600` (4 drives, 32 bytes each), mounting at boot
    (MBR, first partition of type `$0B` or `$0C`, FAT32 boot sector), the sector buffer at
    `$0400` with the last sector kept, paths with a drive and `\` or `/`, 8.3 names with `*` and
    `?`, directory search, file reads, and the calls `findfirst`, `findnext`, `getdrive`,
    `setdrive`.
  - `src/asm/kernel.s`: `open` finds a device by the last part of the path first, then a file.
    A file opens with access 0 only. The SFT holds a file's drive, clusters, size and position.
    The chain is `NUL`, `CON`, SD card; `kernel_init` gives each block unit a drive letter from
    `C:` and mounts it.
  - `src/asm/monitor.s`: `DIR [path]` and `TYPE path`. API errors print their message.
  - Errors 21 (drive not ready) and 30 (read fault) joined `tools/api.py`. The find buffer is
    63 bytes, with a 32-character name field. PLAN section 5 has the name and path lengths.
  - `tools/mksd.py` writes a FAT32 SD image from a folder. `build.py` makes `build/SD.IMG` from
    `sd`; `tests.py` makes `build/tests/SD.IMG` from `tests/sd`.
  - Not written: long names, delete, rename, mkdir, rmdir, the FSInfo free count.
  - ROM use: `fat.s` 1319 bytes, `sdcard.s` 370 + 53, `kernel.s` 578 + 62, `monitor.s`
    1013 + 47, `api.s` 439. Kernel zero page `$80–$DE`; kernel RAM `$0600–$0690`. ROM bank 0
    holds 7.1 KB of 16 KB.
- Step 5 is done, without the KERNAL file entries, which are step 5b (PLAN section 11):
  - `src/asm/exec.s`: the calls `exec`, `exit` and `exitcode`. `exec` copies the parent's PSP,
    `$0801–$9EFF` and `r0`–`$7F` to 5 RAM banks a level, 4 levels (banks 1 to 20), builds the
    child's PSP in place (handles inherited, the command tail with CR after it), loads the program
    and calls its start: `SYS n` from a BASIC first line, else `$0801`. `exit` and `RTS` close
    the child's handles and copy the parent back. PLAN section 7 has the PSP layout.
  - `src/asm/fat.s`: `file_copy`, the file read without the SFT, copies up to a page at a time
    (about 18 cycles a byte, was about 75). `exec` loads through it.
  - `src/asm/kernel.s`: `handles_inherit` and `handles_close`.
  - `src/asm/console.s`: CR ends a line and an LF right after a CR does nothing; `$0F` shows
    nothing; `con_getin` and `con_plot`.
  - `src/asm/boot.s`: the KERNAL entries `screen_set_charset` (`$FF62`, does nothing), `CHRIN`,
    `CHROUT`, `GETIN` (`$FFE4`) and `PLOT` (`$FFF0`). Segment `KERNALJUMPS` starts at `$FF62`.
  - `src/asm/gate.s`: writes `$47` to `$0372`, the stock charset byte, over the entry of call
    16. `tools/api.py` reserves number 16, so the calls from 16 on moved up by one.
  - `src/asm/monitor.s`: `RUN path [tail]`.
  - `src/bas/ARGS.UXB`: a UXCBASIC program that prints its command tail. `build.py` compiles it
    with `tools/uxb.py` when the COM file is older than the source, and puts it on both SD
    images.
  - `tests/com/CHILD.S`: the program the `EXEC` test runs. `tests.py` assembles `tests/com/*.S`
    to COM files on the test card.
  - ROM use: `exec.s` 386 bytes, `fat.s` 1366, `kernel.s` 608 + 62, `console.s` 645 + 134,
    `monitor.s` 1061 + 50, `api.s` 442. Kernel zero page `$80–$E9`; kernel RAM `$0600–$0691`.
    ROM bank 0 holds 7.4 KB of 16 KB.
- Step 5b is done (PLAN section 7):
  - `src/asm/compat.s`: every KERNAL entry, moved from `boot.s`. The file entries `SETLFS`,
    `SETNAM`, `OPEN`, `CLOSE`, `CHKIN`, `CHKOUT`, `CLRCHN`, `READST`, `LKUPLA`, the command
    channel, and `CHRIN` and `CHROUT` through the channels. Segment `KERNALJUMPS` starts at
    `$FF59`.
  - The PSP holds the logical file table and the two channels, at `$0730–$0745`.
  - `src/asm/kernel.s`: `handle_end`, for `READST`'s `$40`. The `CON` driver sets `con_direct`
    around its reads and writes, and so does `con_line` in `console.s`.
  - `src/bas/SHOW.UXB`: a UXCBASIC program that prints the file its tail names with `LINPUT #`.
  - `tests/KERNAL.S` and `KERNAL.IN`: each entry's results and errors, the status lines, and
    `SHOW.COM` on three files.
  - ROM use: `compat.s` 538 + 26 + 154 bytes of entries, `kernel.s` 649 + 62, `console.s`
    649 + 134, `boot.s` 125. Kernel zero page `$80–$ED`; kernel RAM `$0600–$069C`. ROM bank 0
    holds 8.2 KB of 16 KB.
- The console line editor behind `CHRIN` is done (PLAN section 7):
  - `src/asm/compat.s`: `CHRIN` from the console reads a line with `con_edit` into `CON_LINE`,
    `$0200`, then returns one character a call, CR last. `chrin_next` holds the offset of the
    next one. With `con_direct` set, `CHRIN` still returns a key without echo.
  - `src/asm/console.s`: `con_edit` is `api_con_line` without the echo of CR LF.
    `api_con_line` calls it, then echoes CR LF.
  - `src/asm/monitor.s`: its input line shares `$0200`, and its prompt clears `chrin_next`.
  - `tests/KERNAL.S` reads a typed line and prints it in brackets.
  - ROM use: `compat.s` 571 + 26 + 154, `console.s` 659 + 134, `monitor.s` 1063 + 50. Kernel
    zero page `$80–$EE`.
- `tools/uxb.py` compiles with pyuxc, `UXCBASIC/pyuxc`, into `build/uxc`, and copies
  the program to where the caller asked, as `NAME.COM`. `#INCLUDE` looks in the source's folder, then `src/bas`,
  the folder of `DOS.UXI`. `ARGS`, `ASK` and `SHOW` compile to the same bytes as the GPC UXC,
  in under 0.1 s each. The build with those compiles took 0.83 s.
- Tests after the line editor, one at a time: `KERNAL` ok 0.5 s (new golden file), `BOOT` ok
  0.5 s, `MONITOR` ok 0.5 s, `HANDLES` ok 0.4 s, `DISK` ok 0.4 s, `FILES` ok 0.4 s, `EXEC` ok
  1.1 s.
- Tests after the move to pyuxc: `KERNAL` ok 0.9 s, `EXEC` ok 0.7 s.
- Step 6a of PLAN section 11 is done:
  - `src/bas/DOS.UXI`: each call sets its
    registers, `SYS` to its entry at `$0340`, and takes the carry and A into `DOS.ERROR`. `R0`
    to `R5` are `DIM ... AT $02`. A path goes as the string's address + 1, its length byte.
    `CON_LINE` passes the string itself as the buffer. `SEEK` puts the new position in
    `POSITION_LOW` and `POSITION_HIGH`. `VERSION` gives "0.1.0".
  - Trap: UXCBASIC's `LONG` routines use `$02-$0D`, r0 to r5. A call sets its registers right
    before its `SYS`.
  - `tests.py` compiles each `tests/NAME.UXB` and runs it with `RUN NAME.COM`.
  - `tests/DOSAPI.OUT`: the calls not written give E 1. A file's LF shows as a new line.
- Step 6b part 1 is done: the current directory.
  - `src/asm/fat.s`: `DPB_CWD`, the first cluster of each drive's current directory, set to the
    root at mount. `path_walk` starts at the root after a separator, else at `DPB_CWD`.
    `dir_enter` steps into one directory; `.` and `..` missing, at the root, give the root.
    `component` keeps leading dots in the name. `drive_ready` is `drive_exists` and the
    file-system check. `fcb_fill` fills `fcb_name`.
  - `chdir` (3Bh) and `getcwd` (47h) are written. `getcwd` keeps no text: it walks the `..`
    entries up and finds each directory's name in its parent by cluster, building the path back
    from the buffer's end. Errors 3, 15, 21.
  - `tests/CWD.UXB` and `CWD.OUT`: `chdir`, `getcwd`, relative paths with `.` and `..`, drives.
    `tests/sd/MANY/SUB.DIR/INNER/DEEP.TXT` is new: `SUB.DIR` lies in the second cluster of
    `MANY`.
  - Golden files changed: `DISK` (F33's search state now holds cluster $19), `FILES` (the root
    lists `ASK`, `CWD`, `DOSAPI`), `DOSAPI` (`GETCWD 1` E 15; `CHDIR` E 3 until `mkdir`).
  - ROM use: `fat.s` 1720 bytes (was 1366).
- Build after 6b part 1: 0.48 s (baseline, no UXB compiles).
- Full suite after 6b part 1: 10 tests ok, 5.2 s. `CWD` 0.5 s, `DOSAPI` 0.4 s, `STOCK/DOSAPI`
  0.9 s.
- Step 6b part 2 is done: `seek` (42h).
  - `src/asm/fat.s`: `api_seek` adds the offset to 0, the position or the size, stores the
    position, and walks the chain from `SFT_FIRST` to the cluster that holds it. A position at
    or past the size leaves `SFT_CLUSTER` unused. `file_copy` reads 0 bytes past the size. A
    device gives position 0. `kernel.s` exports `sft_find`.
  - `tests/SEEK.UXB` and `SEEK.OUT`: each origin, cluster edges, the end, past the end, a bad
    origin, `CON`, a closed handle. The test card has 2 sectors a cluster.
  - Golden files changed: `DOSAPI` (`SEEK END`, `SEEK START` E 6, the handle of a failed open),
    `FILES` (the root lists `SEEK.COM`, 10 files).
  - ROM use: `fat.s` 1912 bytes (was 1720).
- Build after 6b part 2: 0.34 s.
- Tests after 6b part 2: `SEEK` ok 0.5 s, `DOSAPI` ok 0.4 s, `FILES` ok 0.4 s, `EXEC` ok
  0.7 s, `KERNAL` ok 0.5 s, `HANDLES` ok 0.4 s.
- Step 6b part 3 is done: FAT32 writes, `create` (3Ch), `write` to a file, `close` writes back.
  - `sdcard.s`: `sd_output`, SD command 8, writes with CMD24. Trap: x16emu R49 writes the
    sector and sends no data response; the driver takes 255 bytes of `$FF` as accepted, and
    any other byte must be `xxx00101`.
  - `fat.s`: the buffer has `buf_dirty`, the copies to write: 1, or `DPB_FATS` for a FAT
    sector. `read_sector` writes it back before it reads another sector; every file `close`
    writes it back. `mount` fills `DPB_FATS`, `DPB_FAT_SIZE` and `DPB_LIMIT` (clusters + 2).
  - A file's `cluster` is 0 when not known, after an open or a seek. `cluster_at` walks from
    `file_first` then; after that `cluster` holds the byte before `pos`, and a step happens at a
    cluster start. `api_seek` only sets the position and clears the cluster. `writing` bit 7
    makes `next_cluster` add a cluster at the end of a chain (`cluster_add`), bit 6 zeroes it
    (a directory). `cluster_free` scans the FAT from `free_next`, one hint for all drives,
    back to cluster 2 once; a full drive is `ERR_ACCESS`, and a write then returns a short
    count. Directory clusters go through `dir_step` and stay eager.
  - The SFT entry adds `SFT_ENTRY` (the sector of the directory entry), `SFT_ENTRY_PTR` and
    `SFT_MODIFIED`. `file_close` writes the size, the first cluster and the archive bit.
  - `file_create`: a blank name, a leading dot or a wildcard gives 3; a directory or a
    read-only file 5. It empties an existing file (`chain_free`) or takes the first free slot.
    The new entry has time and date 0: no clock yet. A 0-byte write does not cut the file.
  - `kernel.s`: `api_create` opens with access 2 through `open_common`; open refuses access 1
    or 2 on a read-only file. `api_close` leaves A undefined (it was `$FF`).
  - `ATTR_*` moved to `mem.inc`. Error 29, write fault, is new. `api.py`: `create` written.
  - `tests.py` gives each test a new copy of the card, `build/tests/RUN.IMG`.
  - `tests/WRITE.UXB` and `WRITE.OUT`: create, cluster edges, append, overwrite, a write past
    the end, emptying, read-only, errors, `CON`, 30 files growing `\DOCS` by a cluster.
    `tools/fatcheck.py build/tests/RUN.IMG` checks the card a test leaves: both FATs equal, no
    lost or shared clusters, after WRITE and after DOSAPI.
  - Golden files changed: `DOSAPI` (writes work; `ACCESS 2` opens and stays open, so `NUL`
    gets handle 4), `KERNAL` (`,S,W` opens; leftover registers), `EXEC`, `HANDLES`, `DISK`
    (A after `close`), `FILES` (`WRITE.COM`, 11 files).
  - `src/bas/DOS.UXI`: the user renamed `TAKE_ERROR`; it is `READ_ERR_STATUS`, as 17
    characters passed the limit of 16.
  - ROM use: `fat.s` 2863 bytes (was 1912), `kernel.s` 692 (649), `sdcard.s` 465 (370).
    Kernel zero page `$80–$F8`, 7 bytes left; kernel RAM to `$06A3`. CODE and RODATA end at
    `$E698`.
- Build after 6b part 3: 0.36 s.
- Tests after 6b part 3, one at a time: `WRITE` ok 0.6 s, `FILES` 0.4, `SEEK` 0.4, `CWD` 0.4,
  `BOOT` 0.3, `MONITOR` 0.4, `EXEC` 0.7, `KERNAL` 0.6, `HANDLES` 0.4, `DISK` 0.4, `DOSAPI` 0.4.
- Compiled programs are `NAME.COM`; no file is `.PRG`. The format is the same: the load address
  `$0801`, then the program. `build.py`, `tests.py` and `uxb.py` write `.COM`; pyuxc still
  writes `NAME.PRG` into `build/uxc`, and `uxb.py` copies it to `NAME.COM`. The test programs in
  asm moved from `tests/prg` to `tests/com`.
- Step 6b part 4 is done: `delete` (41h), `rename` (56h), `mkdir` (39h), `rmdir` (3Ah),
  `diskfree` (36h).
  - `fat.s`: `api_delete` takes files only: a directory gives 2, a read-only file 5.
    `entry_drop` marks the entry `$E5`, then frees the chain from `file_first`.
  - `mkdir` is `file_create` with `ATTR_DIR` in `create_attr`: any name that exists gives 5.
    `dir_make` takes a zeroed cluster and writes `.` and `..` into the buffer, which
    `buf_claim` makes the cluster's first sector without reading it. `..` holds 0 in a
    directory of the root. `api_create` clears `ATTR_DIR` from its A.
  - `rmdir`: 3 for a missing name or a file, 16 for the current directory of the drive, 5 when
    any entry but `.` and `..` is left.
  - `rename` copies bytes 11 to 31 of the old entry to `entry_copy` (21 bytes of kernel RAM),
    takes a slot for the new name (`dir_slot`, growing the directory when full), then marks the
    old entry `$E5`. The new path resolves on its own, as in MS-DOS: `RENAME \DOCS\A.TXT B.TXT`
    moves the file to the current directory. A directory renames only in its own directory: a
    move gives 5. Another drive gives 17.
  - `diskfree` reads every FAT sector up to `DPB_LIMIT` and counts the zero entries: r0
    sectors per cluster, r1 r2 free clusters, r3 512, r4 r5 the clusters from 2. A large card
    has a large FAT: this call is slow there until the FSInfo count is kept.
  - `is_root` and `cluster_is` compare `cluster` with a DPB field; `getcwd` and `rmdir` use
    them.
  - Not done: long-name entries before a deleted or renamed entry stay; the kernel does not
    check for open handles on `delete` or `rename` (`docs/API.md` says to close first).
  - `DOS.UXI`: `DISKFREE(DRIVE)`, with `CLUSTER_SECTORS`, `SECTOR_BYTES`, `FREE_LOW`,
    `FREE_HIGH`, `TOTAL_LOW`, `TOTAL_HIGH`.
  - `tests/DIRS.UXB` and `DIRS.OUT`: each call, its errors, `..` two levels down, a directory
    grown past one cluster, the free count back to its start. `fatcheck.py` passes after it.
  - Golden files changed: `DOSAPI` (the calls give their results; `RENAME IN DOCS` names
    `\DOCS\MOVED.TXT`), `FILES` (`DIRS.COM`, 12 files; each `DOS.UXI` program is 104 bytes
    longer), `EXEC` and `HANDLES` (the bytes of the names and calls typed in). `HANDLES.S`
    record 15 calls `attrib`, not written.
  - ROM use: `fat.s` 3563 bytes (was 2863), `kernel.s` 694 (692). Kernel RAM to `$06B9`. CODE
    and RODATA end at `$E956`.
- Build after 6b part 4: 0.35 s.
- Tests after 6b part 4, one at a time: `DIRS` ok 0.7 s, `CWD` 0.4, `DOSAPI` 0.5, `WRITE` 0.6,
  `FILES` 0.4, `HANDLES` 0.4, `KERNAL` 0.6, `EXEC` 0.7, `SEEK` 0.4, `STOCK/DOSAPI` 0.8.
- Step 6b part 5 is done: `ioctl` (44h) subfunction 6, `dup` (45h), `dup2` (46h). Step 6b is
  done.
  - `kernel.s`: `api_dup` takes the first closed handle (`handle_free`); `api_dup2` closes the
    second handle, ignoring its error, then copies; the same handle twice does nothing. Both
    end in `handle_copy`, which counts the SFT entry once more with `sft_share`. The handles
    share the SFT entry, so they share the position.
  - `api_ioctl`: any subfunction but 6 gives 1. A file gives r0 = 0 at or past its size, else
    `$FF` (`sft_end`, `handle_end` after its `sft_find`). A device calls driver command 6,
    `DRV_INPUT_STATUS`: `CON` is `api_con_status`, `NUL` is `nul_status`, which gives 0. MS-DOS's
    `NUL` reports ready; 6502DOS's gives 0 so that `EOF` is true at once.
  - `open_common` and `handles_inherit` use `handle_free` and `sft_share`; `handle_io` and
    `api_ioctl` use `sft_driver`.
  - `DOS.UXI`: `IOCTL(HANDLE, SUBFUNCTION)`, `DUP(HANDLE)`, `DUP2(HANDLE, SECOND)`, and the
    constant `IOCTL_IN_STATUS`.
  - `tests/DUP.UXB` and `DUP.OUT`: the shared position, `dup2` over an open handle, onto
    itself, to a closed handle, handle 1 sent to a file and back, input status of a file, `CON`
    and `NUL`, every handle open (error 4 at the 18th `dup`). `fatcheck.py` passes after it.
  - Golden files changed: `FILES` (`DUP.COM`, 13 files; each `DOS.UXI` program is 113 bytes
    longer), `DISK` (F33's search state holds cluster $27).
  - Trap: `DISK.OUT` holds a cluster number of `MANY`. A new or longer program on the test card
    that sorts before `MANY` moves it. `DISK` was stale from 6b part 4 until this step.
  - ROM use: `kernel.s` 811 bytes (was 694). Savings applied: `api_ioctl` shares `api_errmsg`'s
    error-1 exit (4 bytes) and enters `handle_end` after its `sft_find` (3 bytes). CODE and
    RODATA end at `$E9CB`.
- Build after 6b part 5: 0.39 s.
- Tests after 6b part 5, one at a time: `DUP` ok 0.5 s, `HANDLES` 0.4, `EXEC` 0.7, `KERNAL` 0.5,
  `DOSAPI` 0.6, `FILES` 0.4, `MONITOR` 0.4, `DISK` 0.4, `STOCK/DOSAPI` 0.8.
- Step 6c is done: the stock harness is gone.
  - Deleted: `src/bas/stock/`, `tests/stock/`, `build/tests/stock/`, `STOCK.IMG` and
    `STOCKRUN.IMG`. `tests/stock/DOSAPI.OUT` differed from `tests/DOSAPI.OUT` only in the stock
    banner, the CBM commands `-echo iso` showed, and the limits the stock head comment listed.
  - `src/bas/uxdos/DOS.UXI` moved to `src/bas/DOS.UXI`; `src/bas/uxdos/` is gone.
  - `tools/uxb.py`: `compile(source, program)`. `#INCLUDE` looks in the source's folder, then
    `src/bas`. A program is older than its inputs when `DOS.UXI` is newer and the source
    includes it.
  - `tools/build.py` compiles each `src/bas/NAME.UXB` once, to `build/bas/`. `tools/tests.py`
    has no stock branch: no `STOCK/NAME`, `-echo iso` or `READY.` cut.
  - PLAN sections 2, 10 and 11 name the one `DOS.UXI`.
- Build after 6c: 0.50 s, with `ARGS`, `ASK` and `SHOW` recompiled.
- Tests after 6c, one at a time: `DOSAPI` ok 0.6 s, `DUP` 0.4, `KERNAL` 0.5, `FILES` 0.4.
- Step 6d is done: pyuxc has a 6502DOS target (PLAN section 11, 6d).
  - The stock ROM is not supported (user, 2026-10-15). pyuxc compiles for 6502DOS and has no
    `--target`. `compile_file`'s `target` is `"stock"` in UXCBASIC's `pyuxc/compare.py` only,
    against the GPC golden output, until the port ends.
  - UXCBASIC's `tests.py` runs on `build/6502DOS.ROM` here: `TEST.COM` on a new SD card image,
    `RUN TEST.COM` typed at the monitor, the output up to the prompt. 155 tests ok, 36 s, the
    slowest 0.6 s. A tests run there needs the ROM built here first. Ten goldens changed: the line
    editor echoes typed keys, file output is no longer in the echo, `FILEBERR`'s error address.
    `FILEINERR` read handle 0, standard input here: its source moved to `pyuxc/cases`, and
    `FILEINCLOSED` reads handle 9. `compare.py` counts a source with no GPC golden as NO GOLDEN.
  - `UXCBASIC/tpl/MKTPL.PY` assembles `UXC.TPL.ASM` twice: `-D UXDOS=0` to
    `tpl/UXC.TPL.BIN`, `-D UXDOS=1` to `tpl/UXDOS/UXC.TPL.BIN`. The 6502DOS table takes
    `tpl/UXDOS/SYS.ASM`, `tpl/UXDOS/R-FILE.ASM` and `tpl/UXDOS/API.ASM` (the call addresses).
    `R-PRINT.ASM` (`R_PRSTR`, `R_PRNL`) and `R-STRING.ASM` (`R_INPUT`'s CR echo) test `UXDOS`.
    Both tables have 251 records with the same ids; MKTPL stops when they differ. The stock
    table is byte for byte the one before; `compare.py`: 572 of 572 match.
  - On 6502DOS: `S_CHROUT` writes one byte to the output handle, `STDOUT` or the handle of
    `PRINT #`; `R_PRSTR` sends a string with one `write`; a line ends with CR LF; `S_CHRIN`
    reads a line with `con_line` into its own 83-byte buffer; `S_PLOT` is `con_cursor`;
    `S_GETIN` is `con_status` then `con_in`; `S_INIT` is an RTS; `S_EXIT` calls `exit` with
    code 0. The KERNAL file records are an RTS each.
  - `OPEN`'s name ends with the mode letter, R, W or A; `R_FILE` cuts the length by 1 for the
    call and puts it back. O.APPEND opens with access 1, creates on error 2, and seeks to the
    end. `chkout`, `chkin` and `EOF` use `ioctl` 6. LINPUT # drops an LF after a CR and seeks
    back 1 over any other byte. `CLOSE` of 0 to 2 does nothing.
  - The jump table has calls 40 `con_out`, 41 `con_in`, 42 `con_cursor` (`tools/api.py`,
    `console.s`). `con_out` and `con_in` go through `CHROUT` and `CHRIN` with `con_direct`
    set. `con_plot` returns carry clear and is `api_con_cursor`. ROM: +26 bytes.
  - Programs: 608 bytes smaller over the 9 UXB programs (`ARGS` 266, `ASK` 703, `SHOW` 976).
  - `tools/uxb.py` compiles again when `tpl/UXDOS/UXC.TPL.BIN` is newer than the program.
  - `tools/tests.py`: the stop check leaves out a CR at the end, the start of a CR LF still
    arriving.
  - Golden files: the stock startup's `$0F` is gone from the 8 that run a UXB program. `DIRS`'s
    FREE counts and `FILES`'s list follow the COM files on the test card; both changed.
    Trap: any COM file added to the card, or one that crosses a 1 KB cluster, moves `DIRS`.
  - New tests: `ASK` (`INPUT` through `con_line`) and `TARGET` (`PRINT #`, `INPUT #`,
    `LINPUT #`, O.APPEND, `EOF`, `READ`, `WRITE`, zones, `POS`, `GETKEY`, FILE NOT OPEN).
  - PLAN sections 10, 11 and 12 describe the target; UXCBASIC's plan section 5, help topic
    Targets, `pyuxc/README.md` and `docs/HANDOFF.md` too.
  - The UXCBASIC plan, section 5, holds `END [code]`: an optional exit code byte, 0 when left out.
- Build after 6d: 0.62 s, with `ASK` and `SHOW` recompiled.
- Tests after 6d, one at a time, all 15: `DOSAPI` ok 0.6 s, `DUP` 0.4, `CWD` 0.4, `DIRS` 0.7,
  `SEEK` 0.4, `WRITE` 0.6, `EXEC` 0.7, `KERNAL` 0.5, `ASK` 0.5, `TARGET` 0.4, `FILES` 0.4,
  `BOOT` 0.4, `DISK` 0.4, `HANDLES` 0.4, `MONITOR` 0.4.
- After 6d, `END [code]` and the monitor's CR LF (user, 2026-10-15). Code done and tested; docs
  not done:
  - UXCBASIC: `END code` is a BYTE expression, then `T_ENDCODE` (`jmp API_EXIT`, at the end
    of `tpl/T-CORE.ASM`; the stock table jumps to `S_EXIT`). `END` alone is `T_END`. A constant
    code is 5 bytes. SM.END in `pyuxc/uxc_stmt.py`. New test `tests/ERRENDSTR` (`END "B"`, TYPE
    MISMATCH). The case `pyuxc/cases/EXERRENDX` (`END 5`, once SYNTAX ERROR) is removed; a copy
    is in the session scratchpad `removed/`. `compare.py` compares the template table with
    golden's record by record, by name, so moved ids do not warn: 571 MATCH, 1 NO GOLDEN before
    ERRENDSTR was added.
  - Trap: a `#rec` fixup holds the target id in one byte. The table has 252 records.
  - `monitor.s`: `RUN` ends with CR LF before the prompt, as `G` does and as MS-DOS `COMMAND`
    does (`CRLF2`). 3 bytes less ROM. The UXCBASIC `tests.py` strips line ends before the prompt,
    so its goldens did not change.
  - New test `tests/ENDCODE.S`: exec `tests/com/ENDCHILD.UXB` with tails A to E; codes 0, 20,
    253, 30 (END in a SUB), 8. `tools/tests.py` compiles `tests/com/*.UXB` too.
  - Goldens regenerated: a blank line after `RUN` and `G` in 11 tests; `DIRS` FREE 1 less,
    `FILES` lists `ENDCHILD.COM`, and `DISK`'s find state shows the next entry index, all from
    `ENDCHILD.COM` on the card. All 16 tests ok, each under 1 s. Build 1.96 s with 3 UXB
    recompiled.
  - Still to do, each a small step: help topic `END` and the Targets bullet in
    `help/UXC-HELP.md`; the UXCBASIC plan §5 item marked done, plus two new items (a run-time
    error exits with code 0; a second `JMP S_EXIT` follows a final `END`, 3 bytes, after the
    port); `pyuxc/README.md` line on the table warning; UXCBASIC HANDOFF; PLAN §10 on
    `tests/com/*.UXB`.
- A run-time error exits with code 0: the user accepts it (2026-10-15).
- Docs are updated every 3 or 4 steps, not after each step (user, 2026-10-15). HANDOFF still
  follows each step.
- Screen and prompt step (user, 2026-10-15):
  - `console.s`: the screen is 80 by 30. `ROWS` is 30; `VERA_DC_VSCALE` is `$40` (2 to 1 down,
    `lsr a` from the HSCALE `$80`, 1 byte). The font stays 8 by 8.
  - `monitor.s`: the prompt is `>>`. `LINE_MAX` is 79, the prompt then 78 characters. `error`
    puts X + 2 spaces before `^ Error`. ROM: +4 bytes. CODE and RODATA end at `$E9E7`.
  - Goldens: all 16 regenerated; each diff was only the prompt and the caret one column right.
  - UXCBASIC `tests.py`: `PROMPT = ">>"`, `RUN_LINE = PROMPT + "RUN TEST.COM"`. `ARRAY1` ok
    0.5 s there; its full suite not run.
  - `SHOW.COM` with no tail prints `NO FILE`, as written; with a name, in either case, it works.
  - `build/SD.IMG` was not rebuilt: the user's x16emu window held it open. The ROM was linked.
    The build time was not taken.
- Tests after the screen and prompt step: all 16 ok, one at a time, each under 1 s; and a full
  suite run, 16 ok, 8.9 s.
- Step 6e part 1 is done (user, 2026-10-15): the KERNAL entries leave the ROM.
  - `src/asm/compat.s` and `tests/KERNAL.*` are gone; a copy is in the session scratchpad
    `removed6e/`. Gone with them: the file entries, the command channel, `GETIN`, `PLOT`,
    `screen_set_charset`, `LKUPLA`, `READST`, the PSP's `$0730–$0745`, `con_direct`,
    `chrin_next`, `con_getin`, `con_edit` (folded into `api_con_line`), `handle_end`.
  - `console.s` holds the two entries x16emu needs, segment `KERNALJUMPS` from `$FFCF`:
    `CHRIN` is `jmp con_in`, `CHROUT` is `jmp con_out`. They are not API. `api_con_cursor`
    is the routine `con_plot` was.
  - `gate.s` no longer writes `$0372`. `mem.inc` drops `KERNAL_MODE`, `CON_LINE` (now
    `MONITOR_LINE = $0200`) and the PSP channel names. Call 16 stays reserved in `tools/api.py`:
    "Free: the next new call takes it", so calls 17 on keep their numbers.
  - ROM: CODE and RODATA end at `$E762`, was `$E9E7`: 645 bytes less. Kernel zero page
    `$80–$F4`; kernel RAM `$0600–$06AE`.
  - UXCBASIC's tests `ASM1`, `ASM2`, `SYS1`, `DIMAT` still call `$FFD2`, which still works.
- Build after 6e part 1: 0.67 s, the new baseline. `build/SD.IMG` was written.
- Tests after 6e part 1, one at a time, all 15: `BOOT` ok 0.6 s, `MONITOR` 0.4, `ASK` 0.4,
  `HANDLES` 0.4, `EXEC` 0.7, `ENDCODE` 0.5, `DOSAPI` 0.5, `TARGET` 0.5, `FILES` 0.4, `DISK`
  0.4, `DUP` 0.4, `CWD` 0.4, `DIRS` 0.7, `SEEK` 0.4, `WRITE` 0.6. No golden changed. UXCBASIC
  there: `ASM1` 0.5, `ASM2` 0.5, `SYS1` 0.6, `DIMAT` 0.5, `EXPR2` 0.5, `POINTER` 0.5, `ARRAY1`
  0.5, all ok.
- Step 6e part 2 is done (2026-10-15): UXCBASIC's tests no longer call `$FFD2`.
  - `ASM1`, `ASM2`, `DIMAT` and `SYS1` moved to `pyuxc/cases`, where they still match their
    GPC golden. Their copies in `tests/` call `con_out` at `$03B8`: `ASMBYTES`, `ASMOPS`,
    `DIMADDR`, `SYSREGS`, the old `.OUT` files renamed. An `ASM` call saves X and Y around it,
    since the API changes them.
  - `ERRSYS` keeps `SYS $FFD2`: it does not compile, so it never runs.
  - Tests: `ASMBYTES` ok 0.8 s, `ASMOPS` 0.5, `DIMADDR` 0.5, `SYSREGS` 0.5. `compare.py` on the
    8 names: 4 MATCH, 4 NO GOLDEN.
- Step 6e part 3 is done (2026-10-15): UXCBASIC's tests no longer write the sector buffer.
  - `EXPR2` and `POINTER` moved to `pyuxc/cases`, where they still match their GPC golden. Their
    copies in `tests/` are `EXPRPEEK` and `POINTERS`, the old `.OUT` files renamed.
  - `EXPRPEEK`, `POINTERS`, `DIMADDR` and `SYSREGS` use `$9E00–$9E11`, the top of program RAM,
    in place of `$0400–$0411`.
  - `ERRATKIND` keeps `AT $0400`: it does not compile, so it never runs. `RECORD1` only reads
    the PSP at `$0700`.
  - Tests: `EXPRPEEK` ok 0.7 s, `POINTERS` 0.6, `DIMADDR` 0.5, `SYSREGS` 0.5. `compare.py` on the
    4 names: 2 MATCH, 2 NO GOLDEN.
- Step 6e part 4 is done (2026-10-15): `RECORD2` moved to `pyuxc/cases`, where it still matches
  its GPC golden. Its copy in `tests/` is `RECSTR`, with `RECORD2.OUT` and `RECORD2.IN` renamed.
  `RECSTR`'s `F` record and its two `POKE`s use `$9E00–$9E01` in place of `$0600–$0601`, the
  kernel variables. Tests: `RECSTR` ok 0.7 s. `compare.py` on `RECORD2` and `RECSTR`: 1 MATCH,
  1 NO GOLDEN.
- Step 6e part 5 is done (2026-10-15), and with it step 6e: `ZP_MODE` (`$27`) in UXCBASIC's
  `tpl/ZP.ASM` is defined only when `UXDOS == 0`. The stock table's `S_INIT` and `S_EXIT` use
  it; the 6502DOS table does not, so `$27` is free there. `MKTPL.PY` 0.28 s; both tables are byte
  for byte the same as before, so no test ran.
- Docs step done (2026-10-15); no docs are owed:
  - UXCBASIC `help/UXC-HELP.md`: a new topic `END`, linked from Control and Targets; the Targets
    bullet gives the exit code. `help/MKHELP.PY` rebuilt `help/HELP-TXT/`: 33 topics, 0.16 s.
    The copies in UXCBASIC's `disk/` and `build/` were not refreshed.
  - UXCBASIC plan §5: `END [code]` marked done, with the run-time error's code 0 and the 3 bytes
    of `JMP S_EXIT` after a final `END` (after the port). Its test names are the new ones.
  - UXCBASIC `pyuxc/README.md`: `compare.py` names the changed records, matched by name.
  - UXCBASIC HANDOFF: 156 tests, the prompt `>>`, the seven copies, `ZP_MODE`, `END [code]`.
    `compare.py` run for it: 571 MATCH, 9 NO GOLDEN of 580, 2.2 s.
  - `tools/api.py`: `con_cursor` says 30 rows. `tools/genapi.py` 0.11 s; `api.s` and `api.inc`
    unchanged, only `docs/API.md`.
  - `CLAUDE.md`: the `$0372` line says only UXCBASIC's stock table uses it.
  - PLAN: 6d's `END code`; 6e's checklist is now the table of moved tests, `ERRSYS`,
    `ERRATKIND` and `ZP_MODE`. PLAN is up to date.
- `END` range (2026-10-15): a constant exit code outside 0 to 255 stops the compile with
  `EXIT CODE OUT OF RANGE`, in `sm_end` in UXCBASIC's `pyuxc/uxc_stmt.py`. The check is at
  compile time: 0 ROM bytes, 0 cycles. A variable's code is still its low byte. New test
  `ERRENDRANGE` in UXCBASIC's `tests/`. `tests/com/ENDCHILD.UXB` here says `END 253`, not
  `END -3`.
- Full suite (2026-10-15), after the `END` range step: 6502DOS 15 ok, 8.1 s, slowest `ASK`
  0.9 s; UXCBASIC 157 ok, 37 s, slowest `EXPR1` 0.6 s. `compare.py`: 571 MATCH, 10 NO GOLDEN
  of 581, 1.6 s.
- The shell is a small BASIC (user, 2026-10-15). The design is in PLAN section 8, from the
  user's `docs/1st run - new shell.txt`; PLAN section 11 step 7 has its parts 7a to 7i. The
  user's choices:
  - One shell, still `CMDSHELL.COM`. `CMDBASIC`, `.BAT`, `AUTOEXEC.BAT` and `!SHELL=` are gone.
  - Commandlets are `.CBIN`, the `.COM` format. A name is looked for as `.CBIN`, `.COM`, `.CMD`.
  - `A` to `Z` and the slots `P1` to `P9` are `WORD`. Strings are 80 characters at most.
  - The slots lie in RAM bank 0 at `$A400`, 747 bytes, reached by two new calls, `slots_get`
    and `slots_put`. They are asm: ask before writing them.
  - A `.CMD` script loads whole into a RAM bank. A script run by name ends its caller.
  - `RUN name` ends the script, then runs `name`.
  - `IF` has no `THEN` and no `ELSE`: one statement after the condition, or a block to `ENDIF`.
  - Redirection is the words `TO`, `APPEND`, `FROM`; the pipe `|` stays. Script arguments and
    `-` options stay.
  - `STARTUP.CMD` runs at boot.
  - A number prints with no spaces around it: `PRINT 42` gives `42`.
  - Number expressions: `+ - * /`, brackets and a unary minus. The six comparisons work only in
    `IF`. No `MOD`, `AND`, `OR` or `NOT`.
  - Strings join with `+`. The six comparisons work on strings, in `IF`.
  - A file argument is a string expression when it starts with a quote, `A$` to `Z$` or
    `CURDIR$`; any other word is text up to a space. `MKDIR A` makes the directory `A`.
  - `COPY` takes `*` and `?` and copies into a directory. `FILES` prints as the monitor's `DIR`.
    `CURDIR$` is `C:\DOCS`, and `C:\` at the root.
  - Still open, in PLAN section 13: the script's bank before `bank_alloc`, system variables in
    the environment, `END`'s exit code.
- Trap for 7b: UXCBASIC has no string arrays and no recursion; SUBs cannot call each other in a
  loop. `A$` to `Z$` go in one byte array; expressions need an explicit stack, not recursive
  descent.
- Step 7a, redone (2026-10-15): `src/bas/CMDSHELL.UXB`, 3616 bytes as a COM file. It reads a
  line with `DOS.CON_LINE` at the prompt, the drive letter and `>`, and runs `PRINT`, `CLS`,
  `VERSION` and `END`. `VER`, `ECHO` and `EXIT` are gone.
  - A cursor walks `LINE_TEXT`: `CURRENT_CHAR`, `SKIP_SPACES`, `READ_NAME` (a letter, then
    letters, digits and `$`, in capitals).
  - `PRINT` takes items separated by `;`: a quoted string, which may lack its closing quote, or
    a whole number. A `;` at the end keeps the line. UXCBASIC prints a number with a space
    before and after: `PRINT 42` gives ` 42 `.
  - A bad item, or text after `CLS`, `VERSION` or `END`, prints `Syntax error` on a line of its
    own. An unknown name prints `Bad command or file name`.
  - Golden files changed: `SHELL` (new `.IN`); `FILES`, `DIRS` and `DISK` were stale since the
    first 7a put `CMDSHELL.COM` on the test card: `FILES` lists it, `DIRS` FREE is 4 less,
    `DISK`'s F33 state holds cluster `$2C`, and X after a failed open is `$04`, a leftover.
- Build after 7a: 4.24 s cold, the first of the session; 0.43 s warm, the new baseline.
- Tests after 7a, one at a time: `SHELL` ok 0.4 s, `FILES` 0.4, `DIRS` 0.8, `DISK` 0.4.
- Step 7b (2026-10-15): `CMDSHELL.COM` is 6532 bytes.
  - `name = expression`, `INPUT name`, `PRINT` of expressions separated by `;`.
  - `A` to `Z` are `NUMBER_VARIABLES(26) AS WORD`. `A$` to `Z$` are `STRING_VARIABLES(2106)`,
    81 bytes each, read and written with `ContentsAt`.
  - `EVAL_NUMBER` works the order of the operators and the brackets with two stacks of 16,
    `OPERATOR_STACK` and `VALUE_STACK`. A 17th open operator is a syntax error.
  - `EVAL_STRING` joins quoted strings and string variables into `STRING_RESULT`, 255 at most;
    a store cuts it to 80.
  - Errors: `Syntax error`, `Type mismatch`, `Division by zero`. Each prints on a line of its
    own and sets `FAILED`, which stops the statement.
  - A number after `+` in a string, as `N$ + 1`, and `A$ = 5`, give `Syntax error`, not
    `Type mismatch`.
  - Trap: UXCBASIC names are 16 characters at most; `build.py` exits 0 when a compile fails.
  - Golden files changed: `SHELL`; `FILES` (the size); `DIRS` FREE 3 less; `DISK` F33 cluster
    `$2F`.
- Build after 7b: 0.82 s with the shell compile, the new baseline.
- Tests after 7b, one at a time: `SHELL` ok 0.4 s, `FILES` 0.4, `DIRS` 0.8, `DISK` 0.4.
- Step 7c (2026-10-15): `CMDSHELL.COM` is 9817 bytes, 3285 more.
  - `FILES [pattern]`: the monitor's `DIR` format, 23 columns, then `N File(s)`. A directory's
    name lists the names in it; no pattern lists the current directory. Sizes are `ULONG`.
  - `LIST file` writes the file to handle 1 through `COPY_BUFFER`, 1024 bytes, and adds a new
    line when the file does not end in a line feed.
  - `COPY from to`: one `FINDFIRST` loop for one file or many. `to` is a directory when it ends
    in `\`, `/` or `:`, or names one; then each file keeps its name. A wildcard with a file `to`
    gives `Target must be a directory`. It prints `N File(s) copied`. A drive that fills gives
    `Insufficient disk space`.
  - `DELETE`, `RENAME`, `MKDIR`, `RMDIR`, `CHDIR`: one call each. An API error prints the
    kernel's message from `DOS.ERRMSG`.
  - `CURDIR$` is read only: `CURDIR$ = "X"` gives `Syntax error`.
  - Trap: `COPY` onto the same file, as `COPY A.TXT .\A.TXT`, empties it. The shell does not
    compare the two paths.
  - `DELETE` takes no wildcard.
  - Byte saving applied: `LAST_ARGUMENT` and `END_SEARCH` share the argument end and the count
    line, 64 bytes.
  - New test `SHFILES`. Golden files changed: `FILES` (the size); `DIRS` FREE 3 less; `DISK`
    F33 cluster `$32`.
- Build after 7c: 0.75 s with the shell compile, the new baseline.
- Tests after 7c, one at a time: `SHFILES` ok 0.7 s, `SHELL` 0.5, `FILES` 0.4, `DIRS` 0.8,
  `DISK` 0.4.
- Steps since the last full suite: 1. It ran after A2d, 2026-10-29: 83 tests, 1 failed, 147.3 s,
  the longest `GUIPICK` 4.4 s. `SHTAB`'s golden was stale: `TREE -?` prints TREE's help since
  the help switch, not `Invalid switch`. Golden updated, read, `SHTAB` ok 2.0 s.
- UXCBASIC: 174 tests, 0 failed, 43 s. `compare.py`: 566 MATCH, 5 RESULT, 31 NO GOLDEN of 602,
  1.7 s. The RESULTs are `STRLR`, `STRNS`, `EXERRCONSTSTR`, and the two below, all expected:
  `EXERRPOS` (`POS(2)`) now compiles, and `EXERRPOSVAR` says `POS NEEDS 0 TO 3`.
- VARBANK step (2026-10-15): string heaps with GC, in `src/asm/strings.s`, 553 bytes. Not yet
  in PLAN or `DOS.UXI`.
  - Calls: 16 `str_alloc` (A length, r0 descriptor address; out A the heap's bank, r1 the length
    byte), 43 `str_free` (r0), 44 `str_gc` (out r0 free bytes), 45 `str_heap` (A bank, r0 the
    first block). Errors 8 and 9. Call 16 is no longer reserved.
  - A heap is one RAM bank: `HEAP_BUMP` `$A000`, `HEAP_FLOORS` `$A002`, a word for each exec
    depth 0 to 4, then the blocks. VARBANK is bank 21, the first after the save banks; no
    allocator exists, so it is fixed. VARBANK has 32 system descriptors at `HEAP_SYSTEM`
    `$A00C`, its blocks from `$A04C`.
  - Block: owner (2), length (1), text. Owner 0 is free. A descriptor holds the address of the
    length byte, so it points at a length-prefixed string. No level byte: the owner's address
    tells exit what to keep.
  - `PSP_HEAP`, `$0701`: the running program's heap bank. Boot and `exec` set it to VARBANK.
    `str_heap` with a bank above 21 makes that bank a new empty heap, all floors at r0.
  - `str_alloc` refuses a descriptor at `$0000-$0001`, `$9F00-$9FFF` or `$C000` up. A full heap
    runs GC once, then gives 8. A new string on a descriptor makes its old block dead: no free
    needed before a reassign. `str_free` of a 0 descriptor does nothing; one whose block does
    not point back gives 9.
  - GC: one pass from `floor[exec_depth]` to the bump pointer, 18 cycles a byte moved; a block
    that need not move is skipped. `exec` (`heap_exec`, after `handles_inherit`) sets the child's
    floor in VARBANK to the bump pointer. `exit` (`heap_exit`, after `handles_close`) runs GC on
    VARBANK where an owner below `$A000` is dead: it keeps the system strings and drops the
    child's.
  - Kernel zero page `$80-$FA`, 5 bytes left; kernel RAM to `$06B1`. CODE and RODATA end at
    `$E99D`.
  - Not done: `keep` (call 28) is not written, so its VARBANK rule waits. A program's own bank
    is not freed at exit until `bank_alloc` exists.
  - Trap: a GC inside `str_alloc` moves strings. A caller copying from a heap string must read its
    descriptor again after the call.
  - New test `HEAP` (`tests/HEAP.S`, child `tests/com/HEAPKID.S`). Its dumps stop where banked
    RAM holds bytes no block wrote: x16emu fills banked RAM with random bytes.
  - Golden files changed: `EXEC` and `ENDCODE` (X after `exec` is `$02`, a leftover, was `$FF`);
    `FILES` (`HEAPKID.COM`, 17 files), `DIRS` FREE 1 less, `DISK` (F33 state, X after a failed
    open).
- Build after the VARBANK step: 0.41 s.
- Tests after the VARBANK step, one at a time: `HEAP` ok 0.4 s, `EXEC` 0.7, `ENDCODE` 0.5,
  `BOOT` 0.4, `DOSAPI` 0.6, `DIRS` 0.8, `FILES` 0.4, `DISK` 0.4, `HANDLES` 0.4.
- Shell strings step (2026-10-15): the shell's strings are on VARBANK. `CMDSHELL.COM` is 10390
  bytes, 573 more; its BSS is 2054 bytes less.
  - Choices: `A$` to `Z$` have their descriptors in the shell's RAM, `STRING_VARIABLES(26) AS
    UWORD`. `P1$` to `P9$` are VARBANK's system descriptors 0 to 8, so they outlive a program.
    The number slots `P1` to `P9` are dropped; a program's error goes back in its exit code.
    Strings hold up to 255 characters.
  - `lib/HEAP.UXI`: the heap calls, in `NAMESPACE HEAP`, after `#INCLUDE "DOS.UXI"`:
    `STR_ALLOC`, `STR_FREE`, `STR_GC`, `STR_HEAP`, `STR_SET` (descriptor, text), `STR_READ`
    (into `DOS.CALL_TEXT`), `STR_GET`. Inside it, the names of `DOS.UXI` take `DOS.`:
    `DOS.REG_A`, `DOS.R0`, `DOS.ERROR`. A separate file because pyuxc links every SUB of an
    include: in `DOS.UXI` they added 520 bytes to each of the 7 test programs.
  - `STR_SET` and `STR_READ` select the bank in `PSP_HEAP` at `$00`, and restore the caller's.
  - `tools/uxb.py` rebuilds a program when any `src/bas` file it includes is newer.
  - Shell: `NAME_KIND` takes `P1$` to `P9$`; `DESCRIPTOR_OF()` gives a string variable's
    descriptor. `DO_ASSIGN` and `DO_INPUT` take it before `EVAL_STRING` changes `NAME_TEXT`.
    A full heap prints `ERRMSG(8)`.
  - New test `SHVARS`: 195 characters, `P1$` to `P9$`, `P0$` and `P10$` errors, 40 assigns that
    overrun the heap so GC runs. Golden files changed: `FILES` (the size), `DIRS` FREE 1 less,
    `DISK` F33 cluster `$34`.
  - PLAN sections 2, 8, 10 and 13 follow the step: `HEAP.UXI`, the rebuild rule, string
    file arguments, the open question of reading an exit code.
- Build after the shell strings step: 0.70 s, the new baseline.
- Tests after the shell strings step, one at a time: `SHVARS` ok 0.5 s, `SHELL` 0.4,
  `SHFILES` 0.6, `FILES` 0.5, `DIRS` 0.4, `DISK` 0.4.
- Step 7d (2026-10-15): the shell runs programs by name. `CMDSHELL.COM` is 11586 bytes, 1196
  more.
  - A line whose first name is no statement runs a program: the word up to the first space is
    the name. `RUN name` takes the name as a file argument, so `RUN "TO" + "OL"` works, and it
    skips the statement names: `RUN FILES` looks for a program.
  - `FIND_PROGRAM`: a name with `*` or `?` finds none. A name with an extension is taken as
    typed, else `NAME.CBIN`, then `NAME.COM`. A name with a directory is looked for there
    only; any other in the current directory, then in each directory of `PATH$`, split at `;`,
    empty parts skipped, a `\` added when missing. `.CMD` waits for 7e. Not found prints `Bad
    command or file name`.
  - `RUN_PROGRAM`: frees `P1$` to `P9$`, then reads each argument with `READ_ARGUMENT` (a string
    expression or a word) into the next slot, up to 9, and onto the tail after a space. Then
    `DOS.EXEC`; its error prints `ERRMSG`. The exit code is not read.
  - `PATH$` is VARBANK system descriptor 9, `DOS.PATH_STRING` `$A01E` in `HEAP.UXI`. `NAME_KIND`
    and `DESCRIPTOR_OF` take it, so `PATH$ = "C:\BIN"` sets it until `SETSYS` (7f).
  - `READ_WORD` split out of `READ_ARGUMENT`. `CLS`, `VERSION` and `END` each call
    `EXPECT_END`.
  - pyuxc's name limit: the shell needs 525 names, past the 496 of `TOO MANY NAMES`. In
    `UXCBASIC/pyuxc/uxc_defs.py` `K_SYM_BANKS` is 4 and `K_SY_MAX` 1008; the output is
    the same. UXCBASIC HANDOFF notes it. Of the 525: 178 hidden `%C` call records, 161
    variables, 74 SUBs, 74 constants, 30 temps. `DOS.UXI` and `HEAP.UXI` give 223.
  - New test `SHRUN`, child `tests/com/SLOTKID.UXB`: it prints its tail, `P1$`, `P2$`, `P9$`
    and `PATH$`, sets `P1$` to `DONE`, frees `P2$`, ends with code 5. Golden files changed:
    `FILES` (the size, `SLOTKID.COM`, 18 files), `DIRS` FREE 5 less, `DISK` F33 cluster `$35`.
- Build after 7d: 2.2 s, the ROM rebuilt too (2.1 s); the shell compile 0.2 s. New baseline 2.2 s.
- Full suite after 7d: 20 tests ok, 9.7 s, slowest `SHRUN` 0.8 s, `EXEC` 0.7.
- Step 7e is split in three: 7e1 scripts that run line by line, 7e2 labels, `GOTO`, `GOSUB` and
  `RETURN`, 7e3 `IF` and `ENDIF`, `REPEAT` and `ENDREP`.
- Step 7e1 (2026-10-15): scripts. `CMDSHELL.COM` is 12885 bytes, 1299 more.
  - `FIND_IN` tries `NAME.CMD` after `NAME.COM`. `RUN_PROGRAM` changes the name to capitals,
    fills the slots as for a program, then calls `LOAD_SCRIPT` when the path ends in `.CMD`.
  - `LOAD_SCRIPT`: reads the whole file into bank 22 (`SCRIPT_BANK`) at `$A000`, the caller's
    bank selected again after the read. The kernel's `file_copy` writes with the caller's bank
    selected, so `READ_FILE` into `$A000` works. A file past 8192 bytes gives `Insufficient
    memory` (error 8). The script that ran it ends, also when the load fails.
  - `SCRIPT_NEXT` is the next line's address, `SCRIPT_END` the address past the last byte; a
    script runs while `SCRIPT_NEXT < SCRIPT_END`. `READ_SCRIPT_LINE` copies a line into
    `LINE_TEXT`: it ends at LF, a CR is dropped, it is cut at 127 characters. Lines are not
    echoed.
  - The main loop sets `IN_SCRIPT` for a script line. An error in a script line prints `in
    PATH line N` after the message and ends the script, unless `ONERROR(1)`.
  - `ONERROR(1)` and `ONERROR(0)` (`DO_ONERROR`): the argument is a number expression, and
    `RESUMING` takes its low byte. Every load starts with `ONERROR(0)`. At the prompt it has no
    effect.
  - `END` in a script ends the script; at the prompt it ends the shell. `RUN` ends the script,
    then runs the name.
  - `STARTUP.CMD` in the root of the current drive runs when the shell starts, nested shells
    included. (Since the boot drive step: `C:\STARTUP.CMD`.) It gets no arguments; the slots stay as they are.
  - Trap: bank 22 is fixed. A child that writes it, such as a child `CMDSHELL` running a
    script, overwrites the parent's script.
  - New test `SHSCRIPT` with the scripts in `tests/sd/SCRIPTS`: CR LF and LF lines, a last line
    with no LF, an error, `ONERROR`, a chain to another script, `RUN` and `END` in a script,
    an empty script, `BIG.CMD` of 8193 bytes, `STARTUP.CMD` in a nested shell. Golden files
    changed: `FILES` (the size, `SCRIPTS`, 19 files), `DIRS` FREE 20 less, `DISK` F33 cluster
    `$36`.
- Build after 7e1: the shell compile 0.2 s, the ROM 1.05 s; `build.py` rebuilt the ROM again.
  The total was not measured (`bc` is missing); about 1.3 s, the new baseline.
- Tests after 7e1, one at a time: `SHSCRIPT` ok 0.8 s, `SHRUN` 0.8, `SHELL` 0.5, `SHVARS` 0.6,
  `SHFILES` 0.6, `FILES` 0.4, `DIRS` 0.8, `DISK` 0.5.
- `ONERROR(N)` (2026-10-15) replaces `ON ERROR RESUME NEXT` and `ON ERROR STOP`. It reuses
  `EVAL_NUMBER`, so `CMDSHELL.COM` is 12731 bytes, 154 less. `ON_ERROR` would cost 23 bytes
  more, since `READ_NAME` does not take `_`. `RESUME.CMD`, `SHSCRIPT.IN`, `SHSCRIPT.OUT` and the
  size in `FILES.OUT` changed. Build 0.73 s, the new baseline. Tests: `SHSCRIPT` ok 0.7 s,
  `FILES` 0.4, `DIRS` 0.9, `DISK` 0.5.
- Docs step (2026-10-15); no docs are owed:
  - The VARBANK docs and UXCBASIC's `END` docs were already in place: PLAN sections 3, 4 and 7,
    `HEAP.UXI` in section 2, `END 253` in UXCBASIC's help topic `END` and plan §5.
  - PLAN section 3: bank 22 is the shell's script, banks 23 and up the environment and the
    allocator; VARBANK's system descriptors 0 to 8 are the slots, 9 is `PATH$`.
  - PLAN section 8: `ONERROR(n)` in the Flow row; `PATH$` is descriptor 9. Running a name has
    the 7d rules: the first word, `RUN`, capitals, wildcards, the extension order, the
    directory search, the error, the slots and the tail. A new subsection Scripts has the 7e1
    rules, with the bank 22 trap.
  - PLAN section 11: 7e is split in 7e1, 7e2 and 7e3. Section 13: the script bank question is
    replaced by whether each shell takes its own script bank, and whether `STARTUP.CMD` comes
    from the boot drive. Descriptors 10 to 31 are open.
- Boot drive step (2026-10-15): `STARTUP.CMD` is read from `C:\STARTUP.CMD`, the boot drive,
  in place of the current drive's root. `C:` is the only boot drive. `CMDSHELL.COM` is 12692
  bytes, 39 less: the `CHR$` and `DOS.GETDRIVE` call are gone. `FILES.OUT` size changed. Build
  0.76 s, the new baseline. Tests: `SHSCRIPT` ok 0.9 s, `FILES` 0.5, `DIRS` 0.8, `DISK` 0.5.
  - Docs owed: PLAN section 8 Scripts (`STARTUP.CMD` in the root of `C:`), section 13 (the boot
    drive question is answered).
  - The script bank question is closed by the DOS-way step.
- DOS-way step (2026-10-15): a script is read as MS-DOS 2.0 reads a batch file (its
  `TCODE3.ASM` `BATOPEN`, `TCODE5.ASM` `GETBATBYT`): no script bank. Bank 22 is free.
  - `START_SCRIPT` (was `LOAD_SCRIPT`) keeps the full path in `SCRIPT_PATH`: a path without a
    drive takes the current drive and directory, so a `CHDIR` in the script keeps its file.
    `C:NAME.CMD` is kept as it is (trap comment). The position is `SCRIPT_HIGH:SCRIPT_LOW`.
    `SCRIPT_ACTIVE` is set while a script runs; `SCRIPT_NEXT`, `SCRIPT_END`, `SCRIPT_BANK`
    are gone.
  - `READ_SCRIPT_LINE`: opens, `DOS.SEEK`s, reads 128-byte chunks into `COPY_BUFFER` up to
    the LF, adds the bytes taken to the position, closes. The end of the file ends the script
    after its last line runs. An open or read error is reported, the line is empty, and the
    script ends. The 8 KB limit is gone.
  - Measured with a scratch program, 100 open, seek, read 128, close: `C:\SCRIPTS\HELLO.CMD`
    at 0, 0.55 ticks a line, about 9 ms; `\DOCS\LONG.TXT` at 0, 0.50; at 3000, 0.91 (the FAT
    walk after a seek); `BIG.CMD` at 8000, 0.68. A line from the bank cost almost nothing.
  - `tests/sd/SCRIPTS/BIG.CMD` is rewritten, still 8193 bytes so free space is unchanged:
    `CHDIR \DOCS`, a line cut at 127 characters that crosses a 128-byte chunk, `CHDIR \`, `END`,
    then padding. `SHSCRIPT.IN` runs it as `SCRIPTS\BIG` (a relative path).
  - `CMDSHELL.COM` 13011 bytes, 319 more than 12692 (13110 before the drive-path cut, 99
    saved). Build 0.65 s, the new baseline. Tests: `SHSCRIPT` ok 1.0 s, `FILES` 0.4 (size
    changed), `DIRS` 0.8, `DISK` 0.5.
  - A read-ahead buffer of the script's own is on the to-do list (Next item 2).
  - Docs owed: PLAN section 3 (bank 22 is free), section 8 Scripts (the DOS way, the full
    path, no size limit, the edit-while-running trap), section 13 (the script bank question
    is closed).
- `PSP_TOP` step (2026-10-15, approved with its asm): `exec` saves only the parent's used RAM.
  - `PSP_TOP` = `$0702` (`mem.inc`): the last page `exec` saves. Boot and `tail_copy` (for
    the child) set it to `>PROGRAM_END`. `parent_copy` copies from `PSP` while the page just
    copied is below `PSP_TOP`, and stops at `PROGRAM_END` whatever `PSP_TOP` holds. The copy
    back restores the PSP first, so `PSP_TOP` is the parent's from the second page on.
  - The init went into `tail_copy`: in `api_exec` the first `bcs @no_memory` fell out of range.
  - ROM +16 bytes: boot 5, `tail_copy` 5, `parent_copy` 6 (the clamp). ROM bank 0 ends at
    `$E9AD`, 5665 bytes free before `KERNALJUMPS`.
  - UXCBASIC: a new template `T_TOP` at the end of `tpl/UXC.TPL.ASM` (`#hi lda, S0` /
    `sta $0702`), record 252 in both tables. `lk_link` emits it after `sb_pools` for the
    6502DOS target only, with S0 = the BSS end (`lk_bss + bs_n`): its high byte is the page
    of the last byte, or one page more when the end is page-aligned. The stock output and
    the goldens are unchanged. A program grows 5 bytes, 6 when it had no startup work (the
    `BIT` turns back into `JSR`, plus `RTS`). The GPC compiler's `TPL.COUNT` check now fails
    against the new table; GPC is frozen.
  - The shell stores `$56` (its end is `$5600`, aligned): 80 pages copied in place of 152,
    each way. 72 pages x 256 bytes x about 16 cycles x 2 is about 590,000 cycles, about 74 ms
    a run at 8 MHz (counted, not timed). `ARGS` stores `$0A`, `SHOW` `$0D`.
  - Trap to document: a program that writes RAM above its top page, by `POKE` or
    `ContentsAt`, loses it across an `exec`.
  - Build 1.02 s with all four COMs recompiled, the new baseline. Tests: `EXEC` ok 1.2 s,
    `SHSCRIPT` 0.9, `SHRUN` 0.8, `FILES` 0.5 after its 13 sizes were raised (+5, `ENDCHILD`
    +6). The UXCBASIC tests were not run.
  - Docs owed: PLAN section 7 (the PSP table, the `exec` copy, the trap); UXCBASIC's
    `UXCBASIC.PLAN.md` or help on the startup store.
- Step 7e2 (2026-10-16): labels, `GOTO`, `GOSUB`, `RETURN`. `CMDSHELL.COM` is 14219 bytes,
  1203 more than 13016.
  - `NAME:` alone on a line is a label; it does nothing when it runs. A label has 2 characters
    at least: one letter and a colon is a drive, as in `C:\BIN\TOOL 4` (SHRUN caught it). `D:`
    alone still gives `Bad command or file name`. Text after a label's colon is a syntax error.
  - `READ_OPEN_LINE(HANDLE)` is the line reader split out of `READ_SCRIPT_LINE`: it seeks to the
    script position, reads the line, counts it in `SCRIPT_LINE`, and returns 10 when an LF ended
    it. `CLOSE_KEEP_ERROR` closes and keeps `DOS.ERROR`.
  - `DO_GOTO`: reads the label into `SEARCH_DIRECTORY`, keeps the position in `BACK_LOW`,
    `BACK_HIGH`, `BACK_LINE`, opens the script once and reads lines from 0 (a seek a line) until
    a line is `NAME :` with the name. Spaces may come before the name and the colon; text after
    the colon is not checked in the scan. Found: `SCRIPT_ACTIVE` is set again, since a `GOTO` on
    a last line with no LF had cleared it. Not found: `Label not found`, the position put back,
    so the error's line number is the `GOTO`'s and `ONERROR(1)` goes on after it.
  - `DO_GOSUB` pushes the `BACK_` position after a good `DO_GOTO`. The stack holds 16
    (`GOSUB_SIZE`; `GOSUB_LOW`, `GOSUB_HIGH`, `GOSUB_LINE`, 96 bytes of BSS); a 17th gives
    `ERRMSG(8)`, `Insufficient memory`. `DO_RETURN` pops; an empty stack gives `RETURN without
    GOSUB`. `START_SCRIPT` empties the stack.
  - At the prompt `GOTO`, `GOSUB` and `RETURN` check their syntax, then do nothing.
  - New test `SHGOTO`, scripts `GOTO.CMD`, `GOSUB.CMD`, `NOLABEL.CMD`, `DEEP.CMD` in
    `tests/sd/SCRIPTS`. Golden files changed: `FILES` (the size), `DIRS` FREE 5 less, `DISK`
    F33 cluster `$37`.
  - Docs owed: PLAN section 8 (the label rules; "the shell finds a script's labels once, at
    load" is wrong now: `GOTO` scans the file), section 11 (7e2 done).
- Build after 7e2: 0.73 s, the new baseline.
- Tests after 7e2, one at a time: `SHGOTO` ok 0.7 s, `SHRUN` 0.9, `FILES` 0.4, `DIRS` 0.8,
  `DISK` 0.4, `SHSCRIPT` 0.8, `SHELL` 0.5.
- Size pass after 7e2 (2026-10-16): `CMDSHELL.COM` is 14063 bytes, 156 less. Each change was
  measured alone by compiling a variant with pyuxc (`DIM` storage is not in the file).
  - `DO_GOTO`: a label shorter than 2 sets `CURSOR = 1`, so `EXPECT_END` reports the syntax
    error (-25). The label goes in `SEARCH_DIRECTORY`, free outside `FIND_PROGRAM`, and
    `LABEL_TEXT` is gone (-3, 128 bytes of BSS). Not found: `REPORT_DOS(DOS.ERROR)`, then
    `Label not found` when `FAILED` is 0 (-3). `IF DOS.ERROR THEN EXIT DO` (-2).
  - `IF FAILED OR IN_SCRIPT = 0 THEN RETURN` is two `IF`s in `DO_GOTO`, `DO_GOSUB`,
    `DO_RETURN` (-11 each).
  - `DO_GOSUB` full: `REPORT_DOS(DOS.ERR_NO_MEMORY)` (-37). `STORE_STRING`:
    `REPORT_DOS(DOS.ERROR)` (-47).
  - `IF DOS.ERROR <> 0 THEN RETURN` drops the `<> 0` in `IS_DIRECTORY` and twice in
    `COPY_HANDLE` (-6).
  - Measured and not taken: three `GOSUB_` slots in place of `BACK_` (+72; an array access
    costs about 12 bytes); `OR` split in a `RETURN 1` test (+3 to +6); one close path in
    `DO_GOTO` (+3). Open: `RETURN without GOSUB` as `Syntax error` saves 22.
  - Pyuxc compiles `IF A OR B = 0` larger than two `IF`s; `IF X <> 0` 2 bytes larger than
    `IF X`.
  - Build 0.83 s (compile 0.2, ROM 0.63), the new baseline.
  - Full suite: 22 tests, all ok after one golden update, 12.9 s. `DOSAPI` failed first: its
    `FIND *` now lists the `SCRIPTS` folder of 7e1. No test passed 5 s.
- Docs step (2026-10-16); no docs are owed. `RETURN without GOSUB` stays.
  - PLAN section 3: banks 22 and up are the environment and the allocator.
  - PLAN section 7: `PSP_TOP` in the PSP table; `exec` copies from the PSP to `PSP_TOP`; the
    trap of RAM written above it.
  - PLAN section 8 Scripts: the DOS-way read, the full path, no size limit, the edit trap,
    `C:\STARTUP.CMD`, the label, `GOTO`, `GOSUB` and `RETURN` rules. The bank 22 trap and "labels
    once, at load" are gone.
  - PLAN section 11: 7e1 no longer names a RAM bank. Section 12: `T_TOP`. Section 13: the script
    bank and boot drive questions are gone.
  - UXCBASIC: help topic Targets has the start-up page store (`MKHELP.PY` 0.14 s, 33 topics);
    its HANDOFF has `T_TOP` and the symbol limits.
- Step 7e3 is split in two: 7e3a `IF` and `ENDIF` with the six comparisons, 7e3b `REPEAT` and
  `ENDREP`.
- Step 7e3a (2026-10-16): `IF`, `ENDIF` and the comparisons. `CMDSHELL.COM` is 14674 bytes, 611
  more than 14063. The shell ends at `$5DD9` (pyuxc link values): 21976 bytes used, 16679 free
  of `$0801–$9EFF`. New BSS: `LEFT_TEXT` 256 bytes, `SKIP_DEPTH` 1, the locals of `DO_IF`.
  - `DO_IF` (a `FUNCT`): the left expression is a string when `IS_STRING_START` says so, else a
    number; a left string is kept in `LEFT_TEXT`. The comparison is read as bits, `<` 1, `=` 2,
    `>` 4, from any run of `<`, `=`, `>`; none is a syntax error. The right expression is of the
    same kind (else `Syntax error` or `Type mismatch`, as in an assignment). `RELATION` is 1, 2
    or 4; the condition holds when `MASK AND RELATION` is not 0. WORD compares are signed:
    `-1 < 0` holds.
  - With text after the condition `DO_IF` returns the result, and `RUN_LINE` runs the rest of
    the line as a statement: `RUN_LINE` is a `DO` loop, `IF DO_IF() THEN CONTINUE`, `RETURN`
    at the end. So `IF A=1 IF B=2 PRINT "X"` works; UXCBASIC has no recursion.
  - A condition alone on the line starts a block. In a script, a block whose condition fails
    sets `SKIP_DEPTH = 1`. While `SKIP_DEPTH` is not 0, `RUN_LINE` reads only the first name:
    `IF` runs `DO_IF` (a block adds 1), `ENDIF` takes 1; any other line is skipped. A taken
    block keeps no state: `ENDIF` outside a skip checks its syntax and does nothing, so a `GOTO`
    out of a block is safe. At the prompt a block `IF` does nothing.
  - While skipping, `REPORT_ERROR` sets `FAILED` and prints nothing, and `RUN_LINE` clears
    `FAILED`. A division by 0 divides by 1 instead, so a skipped `IF A/B=1` block still counts.
    Trap (comment on `DO_IF`): a skipped `IF` line with a syntax error opens no block.
  - `SKIP_DEPTH` is set to 0 at the prompt (main loop) and on a script read error
    (`READ_SCRIPT_LINE`), so the error prints. `START_SCRIPT` runs only when not skipping.
  - Measured and not taken: `ELSEIF` for the relation (+3), the mask read from `CODE - 59`
    (+0), the division guard folded into one `IF` (-1, it stores a quotient on the error path).
    The division guard costs 20 bytes, the quiet `REPORT_ERROR` 9.
  - New test `SHIF`, script `tests/sd/SCRIPTS/IF.CMD`: all six comparisons on numbers and
    strings, a signed compare, lower case, `IF` in `IF`, a taken block, a skipped block with a
    nested block, a skipped division by 0, a skipped single-line `IF` and a broken line, `GOTO`
    after `IF`, a script that ends inside a skipped block; at the prompt the errors and a block
    `IF`. Golden files changed: `FILES` (the size), `DIRS` FREE 2 less, `DISK` F33 `TXT8`.
  - Docs owed: PLAN section 8 (the `IF` rules: the block skip, nesting, the prompt, the trap),
    section 11 (7e3 split in 7e3a and 7e3b).
- Build after 7e3a: 0.72 s, the new baseline.
- Tests after 7e3a, one at a time: `SHIF` ok 0.5 s, `SHGOTO` 0.7, `SHSCRIPT` 0.8, `SHVARS` 0.6,
  `SHELL` 0.5, `FILES` 0.4, `DIRS` 0.8, `DISK` 0.5 (the last three after their golden update).
- Step 7e3b (2026-10-16): `REPEAT n` and `ENDREP`. `CMDSHELL.COM` is 15295 bytes, 621 more than
  14674. The shell ends at `$6069`: 22632 bytes used, 16023 free of `$0801–$9EFF`. New BSS:
  `FLOW_TIMES` 32 bytes and the locals.
  - The GOSUB stack is now the flow stack: `FLOW_LOW`, `FLOW_HIGH`, `FLOW_LINE`, `FLOW_TIMES`,
    `FLOW_COUNT`, `FLOW_SIZE` 16. A GOSUB entry has `FLOW_TIMES` 0; a REPEAT entry the runs it
    has left, from n down to 1. `BACK_LOW`, `BACK_HIGH`, `BACK_LINE` are locals of `DO_GOTO`.
  - `PUSH_FLOW(TIMES)` pushes the script position (the line after the one running); a full
    stack gives `Insufficient memory`. `JUMP_FLOW` sets the position from entry `FLOW_COUNT` and
    sets `SCRIPT_ACTIVE`. `DO_GOSUB` pushes first, then pops when `DO_GOTO` fails.
  - `DO_REPEAT`: n below 1 sets `SKIP_DEPTH = 1`, so the body is skipped. `DO_ENDREP`: the top
    entry must be a REPEAT, else `Syntax error` and the stack is unchanged; with 1 run
    left it pops, else it counts down and jumps. `DO_RETURN` pops the REPEAT entries above the
    last GOSUB, so a `RETURN` inside a loop works. At the prompt both check syntax only.
  - While skipping, `REPEAT` adds 1 to `SKIP_DEPTH` and `ENDREP` takes 1, as `IF` and `ENDIF`
    do; `ENDIF` and `ENDREP` each close a block of either kind.
  - Trap (comment on the flow stack): a `GOTO` out of a loop leaves its entry on the stack; 16
    of them fill it.
  - Measured: the `ENDREP` body costs 259 bytes; `FLOW_TIMES(FLOW_COUNT - 1)` alone 61, a
    plain index variable `TOP` saved 9; `IF FAILED = 0 THEN RETURN` / `IF IN_SCRIPT` in
    `DO_GOSUB` saved 4 on `IF FAILED AND IN_SCRIPT`. Not taken: the skip branch split in two
    `ELSEIF`s (+12); count-first `ENDREP` (+13).
  - New test `SHREPEAT`, script `tests/sd/SCRIPTS/REPEAT.CMD`: a loop, nested loops, `REPEAT 0`
    with a nested loop skipped, a negative count in lower case, a loop in a taken and in a
    skipped `IF` block, `GOSUB` in a loop with `RETURN` from inside a loop, `ENDREP` with an
    empty stack and with a GOSUB on top (under `ONERROR(1)`), a script that ends in a loop; at
    the prompt the syntax errors. Golden files changed: `FILES` (the size), `DIRS` FREE 1 less.
  - Docs owed: PLAN section 8 (the `REPEAT` rules: n below 1, the shared stack and its 16
    entries, `RETURN` in a loop, the `GOTO` trap, the error), section 11 (7e3 done).
- Build after 7e3b: 1.14 s (compile 0.2, ROM 1.05; the ROM step was 0.63 s), the new baseline.
- Tests after 7e3b, one at a time: `SHREPEAT` ok 0.9 s, `SHGOTO` 0.7, `SHIF` 0.5, `SHSCRIPT`
  0.8, `FILES` 0.4, `DIRS` 0.8, `DISK` 0.5 (`FILES` and `DIRS` after their golden update).
- Step 7e4 (2026-10-16): the shell's chains on one value are `SELECT CASE`. `CMDSHELL.COM` is
  15291 bytes, 4 less than 15295.
  - `RUN_LINE`: the statement names are one `SELECT CASE NAME_TEXT`, with `CASE "DELETE",
    "MKDIR", "RMDIR", "CHDIR"` in place of a chain of `OR`s. The assignment and the label come
    first, each with its own `RETURN`. The skip branch is a second `SELECT CASE NAME_TEXT`.
  - `APPLY_OPERATOR` and `DO_ONE_PATH` select on their `UBYTE`.
  - Measured and not taken: `PRIORITY` as a `SELECT CASE` (+6): a `CASE` body that ends in
    `RETURN` still gets a jump out. `EVAL_STRING`'s chain tests `CODE` and `NAME_TEXT`, two values.
  - Golden files changed: `FILES` (the size). The shell still takes 15 clusters, so `DIRS` and
    `DISK` are unchanged.
- Build after 7e4: 0.75 s, the new baseline.
- Tests after 7e4, one at a time: `SHELL` ok 0.6 s, `SHSCRIPT` 0.8, `SHIF` 0.6, `SHGOTO` 0.7,
  `SHREPEAT` 0.8, `SHFILES` 0.6, `FILES` 0.4 (after its golden update).
- Docs step (2026-10-16); no docs are owed.
  - PLAN section 8 Statements: `IF` in `IF`; blocks and `REPEAT` work in a script only.
    Variables: a number comparison is signed. Scripts: the stack that `GOSUB` and `REPEAT` share,
    the block skip, the skipped error and division, the two traps, `REPEAT n` below 1,
    `ENDREP` with no `REPEAT`, `RETURN` in a loop, the end of a skip, the prompt.
  - PLAN section 11: 7e in five parts, 7e3a, 7e3b and 7e4 named.
  - UXCBASIC: help topic `SELECT CASE`, linked from Control (`MKHELP.PY` 0.13 s, 34 topics);
    plan section 1 has `SELECT CASE` in the Control row, its rules and errors, and `ENDSELECT`
    in the two-word ends. Its HANDOFF owes nothing for it.
- No jump out, in pyuxc (2026-10-16). A body before `ELSEIF`, `ELSE` or a `CASE` (of `SELECT
  CASE` or `ON CASE`) that ends in `RETURN`, `GOTO`, `EXIT`, `CONTINUE` or `END` has no `JMP`
  to the end. A statement after `IF c THEN` does not count. The 6502DOS table only, so
  `compare.py` still matches GPC: 571 MATCH, 16 NO GOLDEN, 1.4 s. The pyuxc README,
  "Differences from GPC UXC", has the rule; UXCBASIC's HANDOFF has the rest.
  - The shell: 15291 to 15285 bytes. UXCBASIC test `JUMPOUT` ok 0.7 s, 644 to 620 bytes. Every
    other UXCBASIC test PRG is unchanged.
  - Build 0.84 s (the stale `.COM` files deleted first: `uxb.py` does not see a pyuxc change),
    the new baseline.
  - Full suite: 24 tests, 23 ok in 17.4 s, the slowest seen `SHREPEAT` 2.3 s. `FILES` failed on
    the shell's size only; after its golden update, ok 0.5 s.
  - Docs owed: UXCBASIC's help and plan section 1 lack the rule.
- `ENDREP` with no `REPEAT` on top of the stack gives `Syntax error` (2026-10-16). The shell:
  15285 to 15262 bytes (-23). Build 0.75 s, the new baseline. `SHREPEAT` ok 0.9 s and `FILES`
  ok 0.4 s, their goldens updated.
- `PRIORITY` is a `SELECT CASE` (2026-10-16). The shell stays 15262 bytes. Build 0.85 s, the
  new baseline. `SHVARS` ok 0.7 s, `SHELL` ok 0.5 s.
- `FLOW_TIMES` is `UBYTE` (2026-10-16). `REPEAT n` with n above 255 gives `Syntax error`, in a
  script only. The shell: 15262 to 15148 bytes (-114), BSS 16 bytes less.
  - The type change alone saved 165 bytes; the guard `IF NUMBER_RESULT > 255` costs 51.
    Measured and not taken: `IF NUMBER_RESULT AND $FF00` (+14 on that).
  - `REPEAT.CMD` has `REPEAT 256` after `ONERROR(1)`; `SHREPEAT.OUT` has its `Syntax error`.
  - Build 0.72 s, the new baseline.
  - Tests: `SHREPEAT` ok 0.8 s, `SHGOTO` 0.7, `FILES` 0.5 (its golden updated), `DIRS` 0.8,
    `DISK` 0.5.
  - Docs owed: PLAN section 8 (`REPEAT n` above 255).
- Docs step (2026-10-16); no docs are owed. PLAN section 8 Scripts has `REPEAT n` above 255.
  UXCBASIC help topics `IF` and `SELECT CASE` (`MKHELP.PY` 0.12 s, 34 topics) and plan section
  1, under IF, have the no-jump-out rule.
- Read-ahead buffer (2026-10-16). `SCRIPT_BUFFER(128)` with `BUFFER_COUNT` and `BUFFER_INDEX`;
  the byte at `BUFFER_INDEX` is at the script position. `READ_NEXT_LINE` takes the line from
  the buffer and opens the script into `SCRIPT_HANDLE` only to refill it; `CLOSE_SCRIPT` closes
  it after the line. `GOTO` scans through the buffer with one open. `START_SCRIPT`,
  `JUMP_FLOW` and a failed `GOTO` call `EMPTY_READ_AHEAD`. `READ_OPEN_LINE` and
  `CLOSE_KEEP_ERROR` are gone. The read no longer uses `COPY_BUFFER`.
  - Names are 16 characters at most (pyuxc `NAME TOO LONG`).
  - The shell: 15148 to 15187 bytes (+39). The new globals are 132 bytes (the buffer 128, the
    handle 2, the count and the index 1 each); the BSS total is not measured.
  - Build 1.03 s (ROM step 0.89 s), the new baseline.
  - Tests: `SHSCRIPT` ok 0.8 s (was 1.0), `SHGOTO` 0.6, `SHREPEAT` 0.6, `SHRUN` 0.7, `FILES`
    0.5 (its golden updated), `DIRS` 0.8, `DISK` 0.5. `BIG.CMD` (8193 bytes), `IF.CMD`,
    `REPEAT.CMD` and `GOSUB.CMD` cross refills.
  - Not measured: the time a line in the emulator.
  - Proposal, not taken: `JUMP_FLOW` keeps the buffer when the target is in it (a loop body
    under 255 bytes then reads no file). Cost: the buffer's file position, 4 bytes, and a guess
    of 40 bytes of code.
- Read-ahead in `COPY_BUFFER` (2026-10-16). `SCRIPT_BUFFER` is gone: the read-ahead is the
  first 255 bytes of `COPY_BUFFER`, and `COPY_HANDLE` (`LIST`, `COPY`) calls
  `EMPTY_READ_AHEAD` first. A refill reads 255 bytes, not 128.
  - The shell: 15187 to 15183 bytes (-4). Globals: 128 bytes less.
  - Build 0.76 s (ROM step 0.63 s), the new baseline.
  - `tests/sd/SCRIPTS/RUNS.CMD` starts with `LIST "C:\HELLO.TXT"` (70 bytes, one cluster, so
    free space is unchanged); `SHSCRIPT.OUT` gains one line.
  - Tests: `SHSCRIPT` ok 0.7 s, `SHGOTO` 0.6, `SHREPEAT` 0.5, `FILES` 0.4 (its golden updated),
    `SHFILES` 0.6, `DIRS` 0.8.
  - Trap for the docs: a script edited while it runs takes up to 255 bytes from the read-ahead.
- 7f1 (2026-10-16): `PROMPT$` and `EDITOR$`. They are VARBANK system descriptors 10 and 11,
  `DOS.PROMPT_STRING` `$A020` and `DOS.EDITOR_STRING` `$A022` in `HEAP.UXI`. `NAME_KIND` takes
  them in a `SELECT CASE` with `PATH$`; `DESCRIPTOR_OF` tells them apart by length 7 and the
  first letter. The prompt prints `PROMPT$`, and the drive and `>` when `PROMPT$` is empty.
  `EDITOR$` is a variable only: nothing reads it yet.
  - The shell: 15183 to 15321 bytes (+138). The prompt as one string joined with `CHR$` was 35
    bytes more; the `SELECT CASE` and the `OR` chain are the same size.
  - Build 0.85 s (ROM step 0.73 s), the new baseline.
  - `SHVARS.IN` sets both, prints them, sees the `X16>` prompt, and empties `PROMPT$`.
  - Tests: `SHVARS` ok 0.6 s, `FILES` 0.4 (its golden updated). Full suite: 24 tests, 0
    failed, 13.6 s; the slowest `DIRS` 0.9 s.
- 7f2 (2026-10-16): `SETSYS`. `DO_SETSYS`: alone, it prints `PATH$=`, `CURDIR$=`, `PROMPT$=`
  and `EDITOR$=`, each with its value, one a line. `SETSYS name = expression` takes a name of 5
  or more characters followed by `=`, then calls `DO_ASSIGN`, which rejects a name that is no
  variable. So `SETSYS CURDIR$ = ...`, `SETSYS A$ = ...` and `SETSYS PROMPT$` are syntax errors.
  `PRINT_SYSTEM(DESCRIPTOR)` prints a VARBANK string on a line. `READ_CURDIR` sets `NAME_TEXT` to
  the drive and directory; `EVAL_STRING` and `DO_SETSYS` share it.
  - The shell: 15321 to 15589 bytes (+268), no RAM. The first form was +376: a label as a
    string parameter of `PRINT_SYSTEM` cost 66 bytes more than a `PRINT` of it before the call,
    and the shared `READ_CURDIR` saved 42.
  - Build 0.80 s (ROM step 0.67 s), the new baseline.
  - `SHVARS.IN` gains 7 `SETSYS` lines: two sets, the list, three errors, one empty set.
  - Tests: `SHVARS` ok 0.6 s, `FILES` 0.4 (its golden updated), `SHFILES` 0.6.
  - The user chose the `BIND` store (2026-10-16): a VARBANK string slot.
- 7f3 (2026-10-16): `BIND`. The aliases are VARBANK system string 12, `DOS.BIND_STRING`
  (`$A024`, in `HEAP.UXI`): `NAME=command`, a CR after each. `BIND` alone prints the string.
  `BIND name = command` replaces the alias of that name with the rest of the line; an empty
  command removes it. A store past 255 characters reports error 8, "Insufficient memory".
  `FIND_ALIAS` reads the store into `DOS.CALL_TEXT` and finds `CR NAME=` in it, after a CR put
  in front. In `RUN_LINE`'s `CASE ELSE`, a word that is a whole name (`LEN` of the word read
  equals `LEN(NAME_TEXT)`) goes to `EXPAND_ALIAS`, which makes `LINE_TEXT` the command plus
  the rest of the line, and the line runs again. `BOUND` stops a second expansion, so
  `BIND V=XV` with an alias `XV` runs a program `XV`. A built-in name never reaches an alias.
  - Helpers: `APPEND_LINE(FIRST, PAST)` and `APPEND_CALL(FIRST, PAST)` add part of `LINE_TEXT`
    or `DOS.CALL_TEXT` to `STRING_RESULT`; `EVAL_STRING` uses `APPEND_LINE` too.
    `SYNTAX_ERROR()` replaces the 17 calls of `REPORT_ERROR("Syntax error")`: -386 bytes.
  - The shell: 15589 to 16012 bytes (+423): `BIND` +809, `SYNTAX_ERROR` -386. No RAM but
    `ALIAS_END`, a byte. The first form was +1054: a string join costs 115 to 135 bytes, an
    `APPEND_TEXT` with two computed arguments 57 to 72, `DOS.STR_GET` 37 against
    `DOS.STR_READ` 13.
  - Trap found: `IF CURRENT_CHAR() AND CURSOR = X` is a bitwise `AND`: 46 AND 1 is 0.
  - LEFT$ and RIGHT$ are pyuxc built-ins now (UXCBASIC HANDOFF). In the shell they cost more
    than `MID$` for one use each, their runtime records being 17 and 38 bytes, so the shell
    keeps `MID$`.
  - Builds: 0.83 s, 0.98 s, 0.87 s (ROM step 0.72 s), the last the new baseline.
  - New test `SHBIND`: list, set, an alias with arguments, `V.COM` not taken for `V`, one
    expansion only, removal, syntax errors, a full store, an alias in the middle of the store.
  - Tests: `SHBIND` ok 0.4 s, `SHVARS` 0.5, `SHELL` 0.4, `SHRUN` 0.6, `FILES` 0.3 (golden:
    the shell size), `SHFILES` 0.6, `SHIF` 0.4, `SHGOTO` 0.5, `SHREPEAT` 0.5, `SHSCRIPT` 0.7,
    `DOSAPI` 1.0.
- 7g1 (2026-10-16): `TO file`. `START_REDIRECT` finds the word `TO` outside quotes, in any
  case, after a space and before a space or the end. It reads the file with `LAST_ARGUMENT`
  (a word, a quoted string or a string variable), cuts `LINE_TEXT` before the space in front
  of `TO`, creates the file, keeps handle 1 in `SAVED_OUTPUT` with `DUP`, and `DUP2`s the file
  onto handle 1. `RUN_LINE` calls it before the `SELECT CASE`, for every statement but `IF`
  and `BIND`, then reads the name again. `END_REDIRECT` runs after `RUN_LINE` in the main loop
  and at the start of `REPORT_ERROR`, so errors print on the screen.
  - Facts: `IF A = 2 PRINT "NO" TO N.TXT` creates no file. An error in the statement leaves the
    file with what was written before it. A child program inherits the redirected handle 1.
    `RUN X.CMD TO F` leaves `F` empty: the script's lines run after the redirect ends. An alias
    whose command has its own `TO` ends the first one, leaving that file empty.
  - The shell: 16012 to 16451 bytes (+439). RAM: `SAVED_OUTPUT`, 2 bytes.
  - Build 0.82 s (pyuxc 0.2 s, ROM step 0.62 s), the new baseline.
  - New test `SHREDIR`: a quoted `TO`, lower case, `FILES`, `IF` both ways, an error, the
    syntax errors, a bad drive, an alias with `TO`, a child program.
  - Tests: `SHREDIR` ok 0.5 s, `SHBIND` 0.4, `SHIF` 0.4, `FILES` 0.4 (golden: the shell size),
    `SHSCRIPT` 0.7, `SHRUN` 0.7.
  - Docs owed (PLAN section 8, Redirection): the facts above.
- 7g2 (2026-10-16): `APPEND file`. The scan of `START_REDIRECT` calls `READ_NAME` after each
  space outside quotes, and stops at `TO` or `APPEND` before a space or the end. `APPEND` opens
  the file with access 1 and seeks to its end (`SEEK` from 2); a missing file is created.
  `LEN(NAME_TEXT) - 2` keeps which word was found, since `LAST_ARGUMENT` may read a name.
  - The shell: 16451 to 16581 bytes (+130). RAM: none.
  - Build 0.78 s (pyuxc 0.2 s, ROM step 0.62 s), the new baseline.
  - `SHREDIR` gains: `APPEND` creating then adding, lower case, `FILES ... APPEND`, a quoted
    `APPEND`, `TO X APPEND` (a syntax error).
  - Tests: `SHREDIR` ok 0.5 s, `FILES` 0.4 (golden: the shell size), `DIRS` 0.8 (golden: 2 fewer free
    clusters on every line; it had not run since the read-ahead step, and the shell went from 16
    to 17 clusters at 7g1; the other cluster is not traced), `SHBIND` 0.4, `SHIF` 0.5, `SHSCRIPT` 0.7.
  - `tools/tests.py --help` is not an option: it runs the full suite.
  - Docs owed (PLAN section 8, Redirection): `APPEND` with the `TO` facts.
- 7g3 (2026-10-16): `FROM file`. `api_con_line` (`console.s`) checks handle 0 with `sft_find`:
  when its SFT entry is a file (flags bit 7 clear), it reads the line from handle 0 with
  `api_read`, one byte at a time into the buffer, without echo. It skips LF, drops the
  characters past the most, and ends the line at CR, at the end of the file (`r1` = 0) or on an
  error. The end of the file gives an empty line. `pointer` keeps the buffer address, since
  `r0` points at each byte. The keyboard path echoes CR LF before it stores the line, which
  shares the store with the file path.
  - The shell: `FROM` opens the file with access 0 and `DUP2`s it onto handle 0. `SAVED_OUTPUT`
    is now `SAVED_HANDLE`, and `REDIRECTED` (1 byte) holds the handle sent: 1 for `TO` and
    `APPEND`, 0 for `FROM`. `LEN(NAME_TEXT) - 2` gives 0 for `TO`, 2 for `FROM`, 4 for
    `APPEND`. One redirect a statement.
  - Bug fixed from 7g1: the scan found the word only after a space, but `RUN_LINE` calls it
    with `CURSOR` past the spaces after the name, so `ASK FROM F` and `VERSION TO F` did not
    redirect. `START_REDIRECT` now starts at `CURSOR - 1`.
  - Facts: a child program reads its `INPUT` from the file (`ASK FROM Q.TXT` gives
    `NAME? AGE? [BOB] 42`, on one line, since nothing echoes). `INPUT A FROM NONE.TXT` gives
    `File not found`.
  - ROM: about +86 bytes, counted by hand (`CODE` and `RODATA` end at `$EA03`; 5579 bytes free
    before `KERNALJUMPS`). RAM: none in the ROM; the shell's `REDIRECTED`, 1 byte.
  - The shell: 16581 to 16670 bytes (+89: `FROM` +80, the fix +9).
  - Build 0.76 s (pyuxc 0.2 s, ROM step 0.62 s), the new baseline. A ROM-only rebuild took 0.53 s.
  - `SHREDIR` gains: `INPUT N$ FROM`, `ASK FROM` (a child), `FROM` a missing file,
    `VERSION TO V.TXT` (the fix).
  - Tests: `SHREDIR` ok 0.6 s, `ASK` 0.4, `SHELL` 0.4, `SHVARS` 0.5, `FILES` 0.4 (golden: the
    shell size), `DIRS` 0.8, `SHRUN` 0.7, `SHIF` 0.4, `SHBIND` 0.4.
  - `tests.py --update` takes 2.0 s a test: it waits out the end. A new test needs an empty
    `NAME.OUT` first; `tests.py` finds tests by their `.OUT`.
  - Saving candidate, not applied: the file path of `api_con_line` adds `pointer` and Y into
    `r0` for each byte (13 bytes, about 20 cycles a byte). Incrementing `r0` instead needs
    `api_read` to keep `r0`; not checked.
  - Docs owed: API.md `con_line` (reads handle 0 when it is a file); PLAN section 8,
    Redirection (`FROM`, the one-redirect rule, no echo).
- 7g4 (2026-10-16): the pipe, `A | B`. `START_PIPE` finds a `|` outside quotes, keeps the text
  after it in `PIPE_TEXT` (128), cuts the line, creates the pipe file and sends handle 1 to it.
  `RUN_LINE` calls it before `START_REDIRECT`, for every statement but `IF` and `BIND`. The
  main loop calls `RUN_PIPE` when `PIPE_NUMBER` is set: it sends handle 1 back, sends handle 0
  to the pipe file just written, runs `PIPE_TEXT` with `RUN_LINE`, and goes on while that
  statement starts a pipe of its own. The pipe files are `C:\PIPE1.$$$` and `C:\PIPE2.$$$`, in
  turn; `RUN_PIPE` deletes both at the end. The pipe keeps its own saved handles,
  `PIPE_OUTPUT` and `PIPE_INPUT`, so a stage may have its own `TO`, `APPEND` or `FROM`.
  `REPORT_ERROR` sends handle 1 back from the pipe, so an error shows on the screen and ends
  the line. An alias whose command has a `|` puts its rest before `PIPE_TEXT`, with a `|`.
  - New `SEND_HANDLE(FILE, HANDLE)` (returns the saved handle) and `RESTORE_HANDLE(SAVED,
    HANDLE)`; `START_REDIRECT` and `END_REDIRECT` use them.
  - Facts: `PRINT "A|B"|ASK` gives `[A|B]`. `IF A = 2 PRINT "NO" | INPUT N$` runs neither
    side. `PRINT 1 TO | PRINT 2` is a syntax error and runs no `PRINT 2`. No pipe file is left.
  - The shell: 16670 to 17427 bytes (+757). RAM: 147 bytes (`PIPE_TEXT` 129, `PIPE_PATH` 13,
    `PIPE_OUTPUT`, `PIPE_INPUT`, `PIPE_NUMBER`), outside the file.
  - Measured by compiling variants: the alias join costs 79 bytes; the delete loop is 31 bytes
    smaller than two `DELETE`s of literals.
  - Build 0.77 s (pyuxc 0.2 s, ROM step 0.63 s), the new baseline.
  - `SHREDIR` gains: a pipe into `INPUT`, a quoted `|` with no spaces, a chain of three, an
    alias with a `|`, errors on each side, `FILES C:\PIPE*.*`, an `IF` that fails, a stage with
    `TO`.
  - Tests: `SHREDIR` ok 0.8 s, `FILES` 0.4 (golden: the shell size), `SHBIND` 0.4, `SHIF` 0.5,
    `SHELL` 0.4.
  - Full suite: the first run failed 3. `DIRS` (every `FREE` 1 less: the shell is one cluster
    more) and `DISK` (the cluster of `MANY` in the find buffer, `$38` to `$3B`: the shell grew
    3 clusters since 7f1) got new goldens. `SHSCRIPT` failed from 7g3: `HELLO FROM CHAIN` in
    `tests/sd/SCRIPTS/CHAIN.CMD` redirected from a file `CHAIN`; the line is now
    `HELLO WITH CHAIN`. Rerun: 26 passed, 15.1 s.
  - Fact for the docs: a word `TO`, `APPEND` or `FROM` among a program's arguments is a
    redirect; in quotes it is an argument.
  - Saving candidates, not applied: drop the alias join (79 bytes; the rest after the alias
    would then be lost, or a syntax error); one scan in place of the two of `START_PIPE` and
    `START_REDIRECT` (not measured).
  - Docs owed: PLAN section 8, Redirection (the pipe facts above, the argument fact).
- Docs step after 7g (2026-10-16); no docs are owed. PLAN section 8 Redirection has the facts of
  7g1 to 7g4. API.md `con_line` reads a file on handle 0.
- 7h1 (2026-10-16): `LOCATE`, `BEEP`, `PAUSE`. The user chose: rows and columns from 0, BEEP
  prints the BEL and the console makes no sound yet, PAUSE prints nothing.
  - `LOCATE row,column` takes two number expressions, row 0 to 29 and column 0 to 79, and sets
    `POS(1)` and `POS(0)`. A value out of range, a missing comma or more after the column gives
    `Syntax error`; a string gives `Type mismatch`.
  - `BEEP` prints `CHR$(7)`. `PAUSE` waits for a key with `GETKEY()` and drops it. The key
    comes from the keyboard, even under `FROM`. Both take nothing after the name.
  - The shell: 17427 to 17740 bytes (+313). RAM: none. `CLS` and `BEEP` as one case with
    `CHR$((ASC(NAME_TEXT) - 66) * 5 + 7)` was 16 bytes more than two cases.
  - Build 782 ms (the first 978). Tests: new `SHSCREEN` ok 0.4 s, `SHELL` 0.4, `FILES` 0.4
    (golden: the shell size).
  - `tools/tests.py --help` runs every test: a `--` argument other than `--update` is ignored.
  - Docs owed: PLAN section 8 (`LOCATE` from 0 and its range, `BEEP` is the BEL, `PAUSE` and the
    keyboard).
- 7h2 (2026-10-16): `WAIT seconds`. The user chose: no key ends it.
  - `DOS.UXI` has `API_TICKS` ($03B2) and `FUNCT TICKS() AS UWORD`, the low word of `r0`. It
    leaves `DOS.ERROR` as it is.
  - `DO_WAIT` takes one number expression. A value below 0 gives `Syntax error`; a string gives
    `Type mismatch`. Each second reads `TICKS` and waits until 60 more have passed: the UWORD
    difference is right across the wrap.
  - Without `-warp`, `WAIT 2` took 2.01 s (scratchpad script). The tests run with `-warp`, so
    they do not time it.
  - The shell: 17740 to 17936 bytes (+196: `WAIT` 179, `TICKS` 17). Every program that
    includes `DOS.UXI` grows 17 bytes: pyuxc keeps a FUNCT that nothing calls. RAM: none.
    Tried and larger: a FOR loop (+33), `SYS` inline in the shell (+20), one start and a
    running target (+41).
  - Build 836 ms. Tests: `SHSCREEN` 0.6 s (golden: the `WAIT` lines), `FILES` 0.4 (golden: the
    sizes), `SHELL` 0.4.
  - Docs owed: PLAN section 8 (`WAIT`, 60 ticks a second, no key ends it).
- Docs step after 7h (2026-10-16); no docs are owed. PLAN section 8 Statements has `LOCATE`,
  `BEEP`, `PAUSE` and `WAIT`.
- 7i scope, the user's choice (2026-10-16): no `MOUNT`, no `FORMAT`. `FREE` is renamed
  `DISKFREE` and shows the free kilobytes of a disk. `MEM` waits for PLAN section 11 step 10
  (`bank_alloc`). The commandlets live in the card folder `\DOS`. `HELP` reads its text from
  `HELP.TXT` on the card. Order: `EXIST`, `DISKFREE`, `DISKINFO`, `WHICH`, `HELP`.
- 7i1 (2026-10-16): `EXIST name [SILENT]`, `src/cbin/EXIST.UXB`.
  - `FINDFIRST` with the directory, hidden and system bits: a directory and a wildcard match.
    `P1$` is `1` or `0`; prints `Found` or `File not found`. `SILENT` in capitals prints
    nothing. Exit code 0, 1, or 2 with no name (`Required parameter missing`, `P1$` stays
    empty).
  - `tools/build.py` compiles each `src/cbin/NAME.UXB` to `build/DOS/NAME.CBI` and puts the
    folder `build/DOS` on the card as `\DOS` (mksd takes a folder in `extra`). `tools/tests.py`
    adds `build/DOS` to the test card.
  - Trap: the kernel keeps 3 characters of an extension, so `NAME.CBIN` is `NAME.CBI` on disk.
    mksd rejects a 4-character extension.
  - The shell's `PATH$` is empty at boot, so `EXIST` runs only after `PATH$ = "C:\DOS"`.
  - `EXIST.CBI` 3239 bytes on the card; ROM and the shell: 0 bytes. About 2.9 KB of it is
    `DOS.UXI` and `HEAP.UXI` (`ARGS.COM`, with no include, is 271 bytes): pyuxc keeps the
    FUNCTs nothing calls.
  - Build 917 ms (one compile, 0.1 s). Tests: new `CMDLETS` 0.6 s; `FILES` 0.4 (golden: `DOS`,
    20 files), `DIRS` 0.8 (golden: FREE 5 less), `DISK` 0.4 (golden: F33 cluster `$40`),
    `SHFILES` 0.7.
- pyuxc leaves out uncalled SUBs (2026-10-16; UXCBASIC handoff, "Removing unused code", S1).
  `EXIST.CBI` 1594 bytes, `CMDSHELL.COM` 17708. Goldens: `FILES` (shell size), `DIRS` (FREE 2
  more), `DISK` (F33 cluster `$3E`). `CMDLETS`, `FILES`, `DIRS`, `DISK` and the 11 shell tests
  pass, 0.3-0.8 s. Build 922 ms; a later one 3000 ms (the ROM step 2.87 s, nothing else
  changed).
  - Trap: `uxb.py` does not count the compiler as an input. After a compiler change, delete
    `build/bas/*.COM` and `build/DOS/*.CBI` so the build compiles them again.
- One card (2026-10-16): `build.py` also puts the files and folders of `tests/sd` on
  `build/SD.IMG` (`DOCS`, `HELLO.TXT`, `MANY`, `SCRIPTS`). `fatcheck.py` finds no problems.
  Build 522 ms, the new baseline. No ROM change, no test touched.
  - The ROM boots to `CMDSHELL` since the boot shell step (2026-10-17), ahead of `SYSINIT.COM`.
- `CD` (2026-10-16): the shell takes `CD` as a second name of `CHDIR`. `DO_ONE_PATH` runs
  `CHDIR` for any first letter but D, M and R. The kernel's path parser takes `/` and `\`, so
  `CD C:/DOCS` works.
  - The shell: 17708 to 17723 bytes. S3 saved 12 and `CD` costs 27: the `"CD"` literal and one
    more string compare in the `SELECT CASE`. RAM and ROM: 0 bytes.
  - `SHFILES` gains `CD C:/DOCS`, `cd \` and a `PRINT CURDIR$` after each.
  - Build 1105 ms (the shell compile 0.3 s, the ROM 0.95 s), the new baseline.
  - Tests: `SHFILES` 0.6 s, `FILES` 0.4 (golden: the shell's size), `DIRS` 0.7, `DISK` 0.4.
    Full suite: 28 tests, 27 ok, `DOSAPI` failed, 14.2 s. Its golden predated `\DOS` on the test
    card: `FIND *` now lists `DOS`. Updated; `DOSAPI` ok 0.5 s.
- Names: layer 1 is `UXDOS.SYS`, the shell is `CMDSHELL.COM`.
- `DOS.UXI` (PLAN section 2):
  - `NAMESPACE DOS`, each call a `SUB` or `FUNCTION` that sets `DOS.ERROR`.
  - UXCBASIC reserves `OPEN`, so the handle calls are `OPEN_FILE`, `CREATE_FILE`,
    `CLOSE_FILE`, `READ_FILE` and `WRITE_FILE`. Names are 16 characters at most, so the
    error constants are `ERR_` and the asm names of `api.inc`, cut where too long.
  - Every source uses UXCBASIC's `AS` types, with no `$` or `%` mark: a number is `UBYTE` or
    `UWORD`, a string `AS STRING * n`, a string parameter or result `AS STRING`.
  - A function is `FUNCT ... END FUNCT`. A sub ends with `END SUB`.
- UXCBASIC state, 2026-10-14: `LONG` and `ULONG` are done. Records (`TYPE ... END TYPE`) are
  done to step 5 of 7: record parameters and the help topic are not. PLAN section 12 and
  `DOS.UXI` still describe 32-bit values as two words.
- A VSYNC IRQ sampler of the GPC runtime and its scripts are in `attic/gpc/tools/prof`: `profrun.py` runs
  a sampled compile, `profmap.py` ranks the samples by label.
- No git repository. Do not run `git init` until the user says so.

## Run

- `python tools/build.py`, then `python tools/tests.py`. `BUILD.BAT` runs `build.py`. `--card` also
  writes `build/SD.IMG`.
- `BUILDGUI.EXE`, from `MKGUI.BAT`, runs the builds and single tests in a window.
- In a window: `RUNHOST.BAT` on the folder `card`, or `RUNCARD.BAT` on `build/SD.IMG`. Both add
  `-scale 2 -noemucmdkeys`. With `-noemucmdkeys`, Ctrl and Alt keys
  reach the X16, and the emulator's Ctrl hotkeys (reset, paste, fullscreen) are off.
  The ROM boots to the shell. `-rom build\TEST.ROM` boots to the monitor; there try `DIR`,
  `TYPE C:\README.TXT`, `RUN ARGS.COM ONE TWO`, `RUN SHOW.COM README.TXT`,
  `RUN CMDSHELL.COM`, `D C000`.

## Next

- Build GUI (the user, 2026-11-06): a tkinter front end for `tools/build.py` and the test
  runners, frozen with PyInstaller `--onefile --windowed`, the exe in the repo root. The exe
  runs the repo's Python on `build.py` and the test runners as subprocesses. A single rebuild
  compiles only stale programs. `card/sys/basic` holds only `HELPBAS.HLP` and `HELPBAS.IDX`;
  the GUI has no BASIC group. Steps: G1 `build.py --list` and `--only`; G2 the build tab and
  the log; G3 the tests tab, one test at a time, timed, with a diff; G4 the build baseline and
  the kill by PID; G5 the PyInstaller spec and `MKGUI.BAT`; G6 docs.
  - G1 done: `tools/build.py --list` prints each program as group, name, `stale`, `fresh` or
    `rom`, source and program, split by tabs; `--only NAME...` compiles the named stale
    programs after genapi and the templates, with the copies the full build makes for them.
    `rom` programs (BASIC, ROMSHELL, XBASE) need a full build. `targets()` is the one map
    of programs; `compile_bas`, `compile_scom` and `compile_utils` read it. `uxb.stale()`
    holds the check `uxb.compile` makes. `--list` 0.33 s, `--only TREE` 0.18 s. Full
    build 1550 ms, the new baseline; the ROM and every COM and SCOM file are byte for byte
    the same. Committed.
  - G2 done: `tools/gui/buildgui.py`, run with the repo's Python. The Build tab is a tree of
    `--list`, one branch a group, stale rows orange and rom rows grey; Full build with
    `--release` and `--card` ticks; Build selected runs `--only` on the selected programs,
    a selected group standing for its programs, rom programs left out; Refresh. Output
    streams to the log pane with the exit code and time; the tree is read again after each
    run. Frozen, ROOT is the exe's folder and the Python is the Python313 path. A headless
    smoke test filled 7 groups, 47 programs, and ran `--only TREE` in 0.19 s. The user ran
    it: `--only REG`, `--card` and `--release` work. Committed.
  - Force done: `build.py --force` reruns MKTPL.PY and compiles every program, stale or
    not; `uxb.FORCE` makes `uxb.stale()` True. The GUI's Full build has a `--force` tick.
    Forced full build 20.59 s, outer 20746 ms, the new baseline for a forced build; no
    tracked file on the card changed. Committed.
  - G3 done: `tools/tests.py --list` prints each test as group (`tests` or `msbasic`), name
    and `stopped` or `run`, split by tabs, in 0.13 s. The GUI's log pane sits under the tabs,
    shared. The Tests tab is a tree of `--list`, stopped tests grey; Run test runs tests.py on
    the one test selected, `--host` when ticked, `--msbasic` for an msbasic test. A failed
    test's log is the runner's expected and got output. A headless smoke test filled 163
    tests and 31 msbasic tests. The user ran BOOT: it fails, as expected now. Committed.
  - G4 done: the log pane has Stop and Clear log. Stop runs `taskkill /PID pid /T /F` on the
    run's process, which takes the emulator a test started with it. Each run that is not
    stopped writes its time to `build/gui-baselines.json`, keyed by the script and its
    switches, or `test`. A run past 2 times its baseline plus 5 s logs one warning and the
    status reads "past baseline"; it is not killed. A full build without Force takes the
    larger of its own baseline and the Force build's with the same switches. A smoke test
    stopped a dummy run with a child after 6.18 s, the child gone, the baseline kept. Committed.
  - G5 built: `tools/gui/buildgui.spec` makes `BUILDGUI.EXE`, one file, no console.
    `MKGUI.BAT` runs it with the Python313 path, the exe in the repo root and the work folder
    `build/pyinstaller`. Without PyInstaller, `MKGUI.BAT` says so and exits 1. First build:
    exit 0, 26.8 s, the baseline; the exe is 11.4 MB. `.gitignore` lists `/BUILDGUI.EXE`. The
    user ran it and built from it (2026-11-06): it works. Committed.
  - Python 3.13.17 installed per user with winget (2026-11-06), with tkinter 8.6 and
    PyInstaller 6.22.3. `CLAUDE.md`, `MKGUI.BAT` and `buildgui.py` name Python313, as
    `BUILD.BAT`, `RUNUXCTESTS.BAT`, `MSBASIC/Makefile` and README already did. Python312
    stays installed, unused. `BUILD.BAT` on 3.13: exit 0, the ROM 1.52 s, outer 1783 ms, the
    new baseline. Committed.
  - G6 done: README's build table names `--force`, `--only`, `MKGUI.BAT` and `BUILDGUI.EXE`;
    PLAN's tools section has the new switches and the GUI; Run names the GUI. Committed.

- Fonts (the user, 2026-10-30): revisit them. `GUI.F08` replaces `$DB`, the solid block, with a
  GUI glyph, so block art such as `splash.dot` breaks under that font.
- XT (the user, 2026-10-30): port XFMGR2, the Prog8 file manager at
  `C:\dev\CmdrX16\dos_tools\XFMGR2`, to UXCBASIC as `XT.COM`. The plan is `docs/XFMGR.PLAN.md`,
  steps X1 to X15, one a compact. Asm approved for this plan. Done: X1 to X15, commit `078cb94`.
- Beta 1 (the user, 2026-10-25). Order: scope, the API freeze, the known bugs, a full suite,
  a clean 4 MB release image, the README, the owed doc batches, NOTICE credits, then the
  version text and a tag.
  - Scope: PLAN section 11 steps 8 (`SYSINIT`), 9 and 10 wait until after beta 1. EDIT ships
    as it stands (E1, E1b), as beta. EDIT's E2 on wait (docs/EDIT.PLAN.md).
  - PLAN section 13, settled: an API path points at the length byte (`R-FILE.ASM` passes
    it); `END n` gives exit code n, `END` 0; EDIT is the editor on 6502DOS. Deferred and
    marked unstable in the docs: the rest of the PSP, ROM banks past 4, `A:` and `B:`,
    FAT12/16, drivers, the 65C816, `xms_move` overlap, bank lists, string heap descriptors,
    `docs/SHELL.md`, a child seeing `PATH$`, and the calls not written (`attrib`,
    `filetime`, `getvect`, `setvect`).
  - Decided (the user, 2026-10-25), one step each:
    - B1 done: `ERRORLEVEL`, a shell number that cannot be set, the exit code of the last
      program run, from `exitcode`. In `COLOR_NUMBER`, `src/bas/CMDSHELL.UXI`. `SHELL.IN`
      runs `C:\DOS\VIEW` with no name (1) and with `NOSUCH.TXT` (2), and `ERRORLEVEL = 5`
      (Syntax error). SHELL ok 0.6 s. Build 2969 ms, the new baseline.
    - B2 done: a UXCBASIC run-time error gives exit code 255, not 0. `error_body` in
      `UXCBASIC/tpl/R-ERROR.ASM` ends with `lda #255` / `jmp API_EXIT` when `UXDOS` is 1;
      the stock table still jumps to `S_EXIT`. +2 bytes in a program that has `R_ERROR`.
      `tests/com/ENDCHILD.UXB` tail F divides by zero; `ENDCODE` runs A to F and dumps
      $1200-$123F. ENDCODE ok 4.5 s (exitcode A=$FF, X=0). Build 9724 ms (templates
      rebuilt, all programs recompiled), the new baseline.
    - B3 done: when exec of `C:\ROMSHELL.COM` fails, `src/asm/boot.s` prints
      `Cannot run C:\ROMSHELL.COM: ` and the message from `errmsg` (into `MONITOR_OUT`),
      CR LF, then goes to the monitor. `print` writes the text at `banner` + X; the banner and
      the CR LF use it too. +72 bytes in ROM bank 0. No test boots without the shell: a
      one-off boot of `6502DOS.ROM` with no SD card printed
      `Cannot run C:\ROMSHELL.COM: Read fault`, then `>`, in 0.8 s. BOOT ok 0.4 s, SHBOOT ok
      0.4 s. Build 1740 ms, the new baseline.
    - Docs done, not committed: PLAN section 8 (`ERRORLEVEL`, the ROM's message), section 11
      step 6d (exit code 255), section 13 (settled items out; a lead line marks the rest
      unstable; the four calls not written listed), `tools/api.py` conventions (a call not
      written gives error 1, its registers may change; API.md regenerated), UXC-HELP `END`
      and the 6502DOS topic (exit code 255), the `tools/tests.py` docstring (ROMSHELL).
  - Item 5, the known bugs: the help-topic clear; GUIPICK's path past 68 columns and a typed
    folder name taken as a file; why the old image lacked the mixed-case root names; a
    recheck of every ROMSHELL error message. The user's SAVE error: fixed (the user,
    2026-10-25), dropped.
    - Done, the help-topic clear: `SHOW_TEXT` in `src/dos/TED.UXB` and `src/dos/EDIT.UXB`
      clears the screen when the topic's heading matches, or before the list with no topic.
      A topic not in HELP.TXT leaves the screen as it is. TED.COM 11686 bytes (+36), EDIT.COM
      40163 (+37). TED golden: only the `ESC[0m ESC[2J` after `zz` went. TED ok 2.3 s, EDIT ok
      3.1 s (its golden has no clear). Build 3494 ms, the new baseline.
    - Done, the full suite (2026-10-25): 105 tests, 6 failed, 142.3 s. Five goldens stale,
      updated: EDIT2 (only the `ESC[2J` after the missing topic went), FILES, HDIR, HDIRARG,
      TREE (the template's +2 bytes in every program, ENDCHILD.COM 380, EDITBIG.COM new,
      CMDSHELL.COM 21596). Re-run alone: EDIT2 ok 3.5 s, FILES 0.4, HDIR 1.6, HDIRARG 1.4,
      TREE 2.0. GUIPICK hit 5.0 s in the suite and was cut off; alone it is ok in 4.0 to
      4.1 s (four runs).
  - Done, GUIPICK split: `tests/GUIPICK.UXB` keeps cases 1 to 12 and ends with the folder and
    the listings; the new `tests/GUIPICK2.UXB` has the typed paths, old cases 13 to 16 as its
    1 to 4, on its own PICKT (zed.TXT; Sub with Al2.TXT, in.TXT and the two long folders).
    The keys split at the same place (GUIPICK.IN 423 bytes, GUIPICK2.IN 237). The results
    match the old ones. GUIPICK ok 3.2 s, GUIPICK2 ok 1.4 s.
  - Done, GUIPICK's two bugs: both were fixed in step L3e (commit 933a539); the item 5 list
    came from the older L3b note. `PICKFILE` cuts a path past 68 characters to `C:\...` and its
    last 62, at form columns 3 to 70, inside the frame at column 73 (PLACE counts columns from
    the form's corner). `TAKE_TYPED` opens a typed folder. GUIPICK2 covers both: case 1 (Sub
    opens Sub) and case 3 (the two long folders). No code change, no test run.
  - Done, the lost root names: cause not found; the image is gone. The 08:46Z build of
    2026-10-24 wrote both names (the folder `sd` holds `startup.cmd` and `Utils`, so every
    build does). No tool wrote `build/SD.IMG` before the 12:38Z build, which found neither, so
    the X16 lost them on the user's card. On a copy of today's card, COPY and DEL of
    `LongNameFile.txt` and TED's save of `startup.cmd` (COPY to `TED.$$$`, DEL, REN) keep both
    names; `mksd.read` lists them. The 05:31 snapshot holds them too:
    `C:\Users\Admin\AppData\Local\Temp\claude\c--dev-6502DOS\79091fcb-7891-4816-8bdf-1055f537b253\scratchpad\build_before\SD.IMG`. 
  - Done, the card guard: `pull_card` in `tools/build.py` never deletes from `card/` a path the
    build stages, or a path under a staged folder the image lacks. It prints `card: kept PATH;
    the image lacks NAME`. Deletes the X16 made of other paths still reach `card/`. A scratch
    card checked both cases. `build.py` runs `main()` only as a script. Build: 1.70 s, the ROM
    1.53 s, the new baseline.
  - Done, the ROMSHELL error messages: the new test `ROMERR` (`.IN` and golden local) runs
    `ROMSHELL.COM` and gives each message of the shell once: `Syntax error`, `Type mismatch`,
    `Division by zero`, `Bad command or file name`, `Target must be a directory`,
    `Label not found`, `RETURN without GOSUB`, and the line `in C:\SCRIPTS\NOLABEL.CMD line 7`;
    and from `DOS.ERRMSG`: `Path not found`, `File not found`, `Access denied`,
    `Invalid drive`, `Insufficient memory`. Each reads as in the RAM shell's goldens; `DEEP`
    reaches depth 17 in both. `Insufficient disk space` is not covered: no test card fills.
    No code change. ROMERR ok 0.6 s. Item 5 is done.
  - Done, item 4, the full suite: 107 tests, 132.9 s. 103 passed. FILES, HDIR, HDIRARG and TREE
    failed: their goldens of the root lacked `GUIPICK2.COM` and had the old size of
    `GUIPICK.COM`. Goldens updated; FILES ok 0.4 s, HDIR ok 1.5 s, HDIRARG ok 1.4 s, TREE ok
    2.0 s. The slowest test is EDIT2, 3.4 s.
  - Done, item 9, the release card: `python tools/build.py --release` builds as usual, then
    fills `build/release` with `SD.IMG` (4 MB), `6502DOS.ROM`, `LICENSE` and `NOTICE`. That
    `SD.IMG` holds the folder `sd` less `RELEASE_SKIP` (`WIDE.TXT`), `CMDSHELL.COM`,
    `ROMSHELL.COM`, `MSBASIC.COM`, `DOS` and `UTILS`: no `TEST`, nothing from `card`, no
    `pull_card`. The three themes `CUSTOM-DARK`, `-GRAY`, `-LIGHT.GTH` moved from `card/Utils` into
    `sd/Utils` (the user, 2026-10-25); GUIDEMO reads `UTILS\CUSTOM-LIGHT.GTH`. `stage_card` takes
    the folder to fill and a skip list. fatcheck: no problems. A one-off boot of the release ROM
    on a copy of the card runs `startup.cmd`, `VER`, `FILES`, `FILES UTILS` in 4.5 s. Build 2.05 s
    with `--release`, the new baseline. Trap: `tools/tests.py` ends with a bare `main()`, so
    importing it runs the full suite; the boot script
    `C:\Users\Admin\AppData\Local\Temp\claude\c--dev-6502DOS\1d3e0f4f-21be-4c39-b31a-0b29dc715b21\scratchpad\relboot.py`
    execs it without that line.
  - Done, items 7, 8 and 10 (2026-10-25), not committed.
    - Item 7: `README.md` rewritten: what 6502DOS is, the status, running the release in
      x16emu, the shell with an example, the card, building (`build.py --release`), the
      folders, the documents, the licence.
    - Item 10: `NOTICE` adds Microsoft BASIC for the 6502 (MIT, with its text) and msbasic
      (BSD-2), in ROM bank 2 and `MSBASIC.COM`, and the Unlicense of the MSBASIC changes; and
      64tass among the build tools.
    - Item 8, the owed docs: PLAN gains the `--release` bullet, the calls `con_screen`,
      `con_getkey` and `bank_call` in section 4's table, `BANK`, `INI`, `VERA`, `GUI` and
      `PICKFILE` in the library table, `CALL` and the short names `DIR` and `TYPE` in
      section 8, entries for `TED` and `EDIT`, the `\X` trap as a hex escape, and the folder
      table's `lib/` and `src/bas/` rows. EDIT.PLAN: E1 done with its sizes, the memory table.
      UXC-HELP: the loader is 147 bytes, `INI.UXI` in the two library lists, the menu
      separator; MKHELP run. `HELP.TXT`: topics `EDIT` and `TED`. `docs/1st run - new
      shell.txt` deleted.
    - Build 1.82 s (2.01 s wall), the new baseline. Goldens refreshed for the two new topics,
      diffed (one line each): CMDLETS ok 3.0 s, TED ok 2.4 s. EDIT ok 3.0 s, EDIT2 ok 3.7 s.
    - Left open, the user's call: UXC-HELP topics for `PICKFILE.UXI`, `VERA.UXI` and
      `CONS.UXI`; the GUI.UXI contract fixes (line 5174).
  - Done, item 3's version text (2026-10-25), not committed. No asm.
    - `tools/api.py` `VERSION_LABEL = "Beta 1"`; `genapi.py` puts it in `VERSION_TEXT`, so the
      banner reads `6502DOS V0.1.0 Beta 1` (+7 bytes, bank 0). The shell's `VERSION` prints
      the same label from a literal in `CMDSHELL.UXI` (CMDSHELL.COM +16 bytes). The API version
      stays 0.1.0. `HELP.TXT`'s `VERSION` example matches.
    - Build 1.96 s with `--release` (2.07 s wall), the new baseline; `build/release` rebuilt.
    - The banner line in 107 goldens (121 lines) set by a script. Full suite: 107 tests,
      106 ok, 148.4 s; FILES failed on the size of CMDSHELL.COM only, golden refreshed and
      diffed (one line), FILES ok 0.5 s.
  - Done, the beta 1 commit and the annotated tag `v0.1.0-beta1` (2026-10-25). The user
    pushes the commit and the tag (`git push --follow-tags`).
  - Done, the Windows release folder (after the tag, so not in `v0.1.0-beta1`; uncommitted).
    `build.py --release` now empties `build/release` and fills it with `SD.IMG`, the ROM,
    `LICENSE`, `NOTICE`, the files of `tools/release` and, in `x16emu`, the emulator and its DLLs
    from `EMU` (`C:\8bitProgramming\x16emu`). x16emu.exe loads only `SDL2.dll`, `zlib1.dll` and
    `libwinpthread-1.dll` (`EMU_FILES`), found by reading its PE imports. `tools/release` holds
    `RUN.BAT` (`x16emu\x16emu.exe -rom 6502DOS.ROM -sdcard SD.IMG -rtc -nohostfs %*`) and
    `x16emu/LICENSE-*.txt` for x16emu (BSD-2), SDL2 (zlib), zlib (zlib) and winpthreads (MIT and
    BSD-3), taken from each project's repository. The card stages in `build/release-card`. NOTICE,
    README "Running it" and PLAN's `--release` bullet updated. The folder is 7 MB.
    - Build 2.50 s with `--release`, the new baseline (the emulator copy is the rise).
    - RUN.BAT booted the release with x16emu off PATH: banner, startup.cmd, shell. Killed by PID.
  - Done, the release zip, committed by the user as `bfebbae` "1st release" and pushed.
    `build.py --release` then zips `build/release` to
    `release/6502DOS-0.1.0-beta1-win.zip` (`RELEASE_ZIPS`), under the folder `6502DOS`; the
    name comes from `api.VERSION` and `api.VERSION_LABEL`. The zip is tracked in git. The zip
    is 2.1 MB. README and PLAN updated. Not in the tag `v0.1.0-beta1`.
    - Build 3.40 s with `--release`, the new baseline (the zip is the rise).
- Done, TED in RAM banks (2026-10-26, the user's ask), committed in b79363e. `src/dos/TED.UXB` takes
  EDIT's gap buffer: `SELECT_PLACE`, `BYTE_AT`, `TEXT_COPY` (with EDIT's ASM page copy, the
  user's yes), `MOVE_GAP`, `GROW`, `MAKE_ROOM`, `PAGE_BANK`, `RUN_BUFFER`, and EDIT's
  run-at-a-time `LOAD` and banked `WRITE_PART`. `COPY_CLIP` is gone; `TAKE` and `PASTE` use
  `TEXT_COPY`. The text holds 65535 bytes in up to 8 banks, was 23040 in low RAM. A file over
  65535 bytes prints `File too large`, no free bank `Insufficient memory`; both exit code 2.
  - TED.COM 11686 to 12467 bytes (+781); `PSP_TOP` $3C to $41 (`PAGE_BANK` 256, `RUN_BUFFER`
    255). Build 3565 ms wall (the ROM rebuilt, 2.82 s), the new baseline.
  - New test `TEDBIG` (`.IN` and golden local): runs `EDITBIG.COM` for the 40800-byte
    `C:\BIG.TXT`, then TED types TOP at the start, 30 PgDn, END on the last line, Ctrl+S,
    Ctrl+Q; HEAD, TAIL, FILES 40806. TED ok 2.4 s, TEDBIG ok 2.7 s.
  - Docs owed to the next batch: PLAN line 990 (TED's text is in RAM banks, 65535 bytes) and
    line 993 (no free bank, exit code 2).
- Utilities, the current work (the user, 2026-10-26). In this order:
  1. Done, committed in e29322f (2026-10-26): calls 53 `absread` and 54 `abswrite`, as MS-DOS INT
     25h and 26h, in `fat32dos.s`. A = the drive (0 A:, 2 C:), X = the count, r0 = the
     buffer, r1 r2 = the first sector of the whole card, the MBR at 0, so a volume that does
     not mount still reads. The library's dirty sector is written first; after a write its
     sector is read again. The free count and the boot sector's fields stay as read at boot.
     Bank 1 110 bytes (6041 free), bank 0 6 bytes (6555 free), 6 gate bytes. Test `ABSIO`:
     ok, 1.0 s; `DISK` ok, 0.9 s.
  2. `CHKDSK`: lost chains, cross-links, sizes against chains, orphan long-name entries, the
     FS-info free count. It ships read-only (the user, 2026-10-27); `-F` is parked for V2.0.
     `tools/fatcheck` holds the checks on the host.
     - Done, committed in 3c4ea38 (2026-10-27): `src/dos/CHKDSK.UXB`, read-only, `CHKDSK [d:]`.
       Reads the card with `DOS.ABSREAD`/`DOS.ABSWRITE` (new wrappers in `lib/DOS.UXI`). Walks
       directories with a frame stack (MAX_DEPTH 32), a cluster bitmap in RAM banks (8 KB =
       65536 clusters a bank), then one FAT pass: free, bad, lost; FAT 2 compare; FS-info free
       count. Exit 0 clean, 1 usage, 2 card, 3 problems. Orphan long names and lost-chain
       counts not yet; `-F` not yet.
     - Clean test card (256 MB, 259081 clusters) gives no false errors, and the KB lines add up
       (18 + 664 + 3497 bad + 254900 = 259079).
     - The earlier timings were void: `tests.py` rebuilds `build/tests/SD.IMG`, and the scratch
       timer reused a stale image.
     - Timed in ticks, emulated: bitmap clear 0.2 s, walk 0.5 s, FAT pass 33.6 s. The FAT
       pass is now one ASM block a FAT sector (the user's choice): it compares FAT 2 and counts
       free, bad and lost entries. The pass now takes 14.1 s. It is read-bound: 4050 reads at
       about 17.8K cycles each, and 8 sectors a call cost the same as 1.
     - `tests/CHKDSK.IN` does one full run plus the error cases. Golden written and read: correct.
       A normal run takes 5.2 s, which fails the 5 s limit.
     - The user picked the auto-tx fast read, ported from x16-rom (committed in e29322f, 2026-10-26).
       `sdcard.s`: `sd_fast` bit 7 selects a fast loop in `read_sector`: the first transfer
       starts with a write, then `SPI_AUTOTX` ($04) is set, and each read of `VERA_SPI_DATA`
       starts the next; 4 bytes a pass, 12 cycles a byte. The fast write loop is not ported.
     - Trap found: a read of `VERA_SPI_DATA` during a transfer returns the last byte and starts
       nothing. x16emu R49 holds a transfer busy 6.4 cycles at 8 MHz. A first read 6 cycles
       after the trigger shifted every byte by one: "Drive not ready" at boot. x16-rom's
       doubled `ldy #0` is this delay.
     - Why stock CMDR-DOS defaults to off: x16-rom PR #306 (2024-03) says the fast modes "have
       not been well-tested yet". Before it, the ROM and x16emu set auto-tx on the wrong bit.
       VERA's FPGA has had auto-tx since 2020-04. VERA docs added the bit 2025-03. No bug
       report found.
     - The user picked the MS-DOS way to switch it (2026-10-27, committed in e29322f): `ioctl`
       subfunction 5, write control data. X = drive (0 current, 1 A:), r0 data, r1 count;
       returns r1 = bytes taken; error 15 for a missing drive. The kernel calls driver command
       12, `DRV_IOCTL_OUTPUT` (mem.inc). `sd_control` (sdcard.s): bit 0 of the first byte sets
       `sd_fast` bit 7. The SD header has `DEV_IOCTL` and 13 vectors. `sd_init` clears
       `sd_fast`: slow is the default, as on stock. `api_setdrive` and subfunction 5 share the
       new `drive_driver`. `fat32glue.s` and `fat32.s` are back to HEAD (the library's
       `sdcard_set_fast_mode` does nothing). `tools/api.py` has the text; `lib/DOS.UXI` has no
       wrapper yet.
     - Free now: bank 0 6467 bytes, bank 1 6041. RAM: `sd_fast` 1 byte.
     - New `tests/CHKDSK.S` makes 3 `ioctl` 5 calls (A: error 15; count 0; C: fast on) and
       `CHKDSK.IN` dumps them, then runs the shell. Golden rewritten and read: correct; it also
       gains the blank line after the sizes that `CHKDSK.UXB` prints.
     - Build 2601 ms (`CHKDSK.COM` recompiled), the new baseline. `CHKDSK` ok 3.7 s, `ABSIO`
       ok 1.2 s (slow loop), `DISK` ok 1.2 s, `DOSAPI` ok 1.8 s.
     - The default stays off (the user's choice, 2026-10-27). No user command switches it yet;
       a program calls `ioctl` 5.
     - Estimate for a 4 GB card, from the 14.1 s slow FAT pass on the test card (2024 FAT
       sectors) and about 8.5K cycles a fast read: 4 KB clusters (about 950K, FAT 7400
       sectors, 15 bitmap banks) slow about 52 s, fast about 35 s; 32 KB clusters (the SD
       Formatter's choice, about 119K, FAT 930 sectors, 2 banks) slow about 6.5 s, fast about
       4.3 s. A real card adds its wait for the data token on each read; x16emu adds none.
     - Trap found: a UBYTE times a constant stays 8-bit: `FRAME_ENTRY(DEPTH) * 32` wrapped at
       entry 8. `ERRORS` is a reserved name.
     - `-F` parked for V2.0 (the user, 2026-10-27): it worked and passed its test, at
       +8345 bytes. `attic/chkdsk-v2` holds it: `CHKDSK.UXB` with `-F` (its header lists each
       fix and its design), and the test `CHKFIX.PY`, `CHKFIX.IN` and `CHKFIX.OUT` (the
       `.IN` and `.OUT` ignored by `.gitignore`). To bring it back: copy `CHKDSK.UXB` to
       `src/dos` and the `CHKFIX` files to `tests`.
       - Not fixed by it: cross links and invalid sub-directory entries. Its lost-chain range
         scans run in BASIC, about 2K cycles a cluster.
       - Open for V2.0: the kernel keeps the free count it read at boot, and its next
         allocate or free writes that count back to the FS info sector, undoing `-F`'s fix.
         Fixing it needs asm, for example `abswrite` reloading the count when it writes the
         FS info sector.
     - `tests.py` runs `card(image)` from `tests/NAME.PY` on the test's card when that file
       exists. `CHKFIX` uses it; it stays.
     - The shipped `CHKDSK.UXB` is read-only: `-F` gives Invalid switch, and the lines Errors
       found, -F parameter not specified and Corrections will not be written to disk are gone.
       `CHKDSK.COM` 12976 bytes. `CHKDSK.IN` tests the bad switch with `-X`; its golden is
       rewritten for the size change and read: correct.
     - Trap found: a name is at most 16 characters (`NAME TOO LONG`).
     - Build 2442 ms, the new baseline. `CHKDSK` ok 3.9 s.
  3. A font builder and editor, next after `CHKDSK` (the user, 2026-10-27): builds and edits
     8x8 fonts in the layout of `src/asm/font.s`, such as `sd/Utils/GUI.F08`. Plan agreed
     with the user, 2026-10-27:
     - `src/utils/fontedit/FONTEDIT.UXB` to `\UTILS\FONTEDIT.COM`. `FONTEDIT [file]` loads
       the file, or starts from the live font in VRAM `$1F000` as `UNTITLED.F08`. A name with
       no extension takes `.F08`. Files are raw 2048 bytes, as `FONT.COM` loads.
     - Screen: an 8x8 grid at the left, each pixel 2x2 cells, a space whose background shows
       the pixel, so the grid needs no glyph. The 8 row bytes in hex beside it. A 16x16 map of
       the 256 glyphs at the right, drawn in the live font. The glyph's code in hex, decimal
       and as itself. A key list and `GUI.STATUS_LINE`. Drawn with `VERA.FILL` and
       `VERA.PUT_CELL`.
     - Keys: arrows move; Space toggles a pixel; Tab switches grid and map; PgUp, PgDn the glyph
       before or after; in the map a typed character picks its glyph. Later: I invert, H and V
       flip, Ctrl+arrows shift, C clear, Ctrl+C and Ctrl+V copy and paste, U undo (one level),
       R revert the glyph. F2 save, F3 open, Esc quit (asks when not saved).
     - Live writing to VRAM is an option, F5, off at the start. The start font goes back to
       VRAM at the end.
     - Builder: import a glyph range from another `.F08`; export a ca65 `.byte` source in the
       layout of `font.s`, an option.
     - Mouse: version 2. A layer 0 strip of old against new glyphs: version 2.
     - Estimate: 14 to 17 KB of code, about 4.1 KB of RAM (the font, the start font).
     - Steps: 1 grid, map, toggle, glyph pick, live option, load, save, test `FONTED`; 2 the
       glyph operations; 3 `PICKFILE` for open and save, the quit prompt; 4 import, export;
       5 version 2.
     - Step 1 done. `FONTEDIT.COM` 15542 bytes. The grid frame is at row 2,
       column 2, 18 by 18; the map frame at row 1, column 40, 38 by 20; the keys at rows 24
       to 26. Pixel colors: off $B0, on $10, the cursor $20 off and $A0 on. F2 save, F5 live.
       Save asks for the name in `GUI.INPUTBOX`, as THEMED does.
     - Trap: the monitor's `RUN` does not fill the system strings, so a program's parameters
       need the shell: `FONTED.IN` runs `CMDSHELL.COM` first.
     - Test `FONTED` (`.IN` and golden local): `FONTEDIT T`, Tab, `A`, Enter, Space, Right,
       Space, F2, Enter, Esc, then the new helper `tests/com/FONTHEX.UXB` prints
       ` 2048  D8 3C 66 66 7E 66 66 00`: row 0 of `A` was $18. FONTED ok 1.7 s.
     - A new test needs an empty `NAME.OUT` before `tests.py NAME --update` finds it.
     - Build 2637 ms with the FONTEDIT compile.
     - Step 2 done. `FONTEDIT.COM` 17707 bytes. In the grid: I invert, H mirror,
       V flip, C clear, U undo, R revert. Anywhere: Ctrl+arrows roll the glyph (pixels wrap),
       Ctrl+C copy, Ctrl+V paste. `EDIT_GLYPH(CHANGE)` makes each change from `UNDO`, which
       `START_EDIT` fills first. Undo is one level and swaps, so U again redoes. R reads the
       glyph's 8 bytes from `FILE_NAME` with `DOS.SEEK`, or from the start font when the file
       does not open. Ctrl+Up and Ctrl+Down come as Up and Down with `KEYMODS()` bit
       `MOD_CTRL`. `DOS.STOP_KEY(DOS.STOP.OFF)` at the start, so Ctrl+C is a key. Keys list at
       rows 24 to 28.
     - Test `FONTOPS` (`.IN` and golden local): `FONTEDIT T2`, picks `A`, then I, U, U, U, V,
       Ctrl+Left, Ctrl+C, PgDn, Ctrl+V, H, PgDn, C, R, F2. `FONTHEX` gives 65
       `00 CC CC FC CC CC 78 30`, 66 `00 33 33 3F 33 33 1E 0C`, 67 the console's `C`. FONTOPS
       ok 1.7 s, FONTED ok 1.6 s. Ctrl+Up and Ctrl+Down have no test: a `.IN` sets no modifier.
     - Build 2792 ms.
     - Step 3 done. `FONTEDIT.COM` 24626 bytes (+6919: `PICKFILE.UXI` and
       `BANK.UXI`). F2 saves under `FILE_NAME`; when `NAMED` is 0 (UNTITLED) it runs F4's
       Save As. F3 opens through `GUI.PICKFILE("Open", "*.F08", PICKED)`; F4 saves through
       `GUI.PICKFILE("Save As", ...)` and asks before it replaces a file. `ADD_EXTENSION` adds
       `.F08` when the name after the last `\` has none, for the parameter, Open and Save As.
       `LOAD_FONT` checks the size by `DOS.SEEK` to the end before it reads, so a bad file
       leaves `FONT` as it was. `ASK_SAVE`, as EDIT's: Yes saves, No goes on, Esc stays; for
       Esc and F3. R reads the start font while UNTITLED. `GUI.INPUTBOX` and `ASK_NAME` are
       gone.
     - Trap: PICKFILE's field starts as the mask, and typed keys add to it. A `.IN` sends 5
       Backspaces before a name. Alt+Y is `\XE0\X15`, Alt+N `\XE0\X31`.
     - Test `FONTFILE` (`.IN` and golden local): `FONTEDIT` with no file, Space, F2 saves as
       `T3`, I, F4 `T3`, Alt+Y, C, F3, Alt+N, opens `T3`, V, F2, Esc. `FONTHEX T3.F08 0` gives
       `FF FF FF FF FF FF FF 7F`. FONTFILE ok 2.3 s. The goldens of FONTED and FONTOPS are
       rewritten for the screen change, their bytes the same: FONTED ok 1.7 s, FONTOPS ok
       1.8 s.
     - Build 3007 ms, the new baseline.
     - Step 3a: F5 (live) is on at the start when the command line names a file that exists.
       The font panel draws with the console's font, so with live off it showed the console's
       glyphs, not the file's. 24664 bytes (+38). FONTED ok 1.7 s, FONTOPS ok 1.8 s, FONTFILE
       ok 2.3 s; their files do not exist at the start, so live stays off. Build 3054 ms, the
       new baseline.
     - Steps 1 to 3a committed in 982513a.
     - Step 4 done, committed. `FONTEDIT.COM` 27290 bytes (+2626). F6 imports: PICKFILE,
       then `GUI.INPUTBOX` with mask `XX-XX XX`, first-last and where to, in hex; a blank
       target is the first's own place. `RANGE` keeps the last field, `00-FF` at the start.
       Glyphs past $FF are cut. Import clears the undo. F7 exports ca65 source in `font.s`'s
       layout: a comment line naming `FILE_NAME`, `.export font`, `.segment "RODATA"`,
       `font:`, then per glyph `; $XX` and 8 `.byte %bbbbbbbb` lines, CR LF. Each glyph is one
       `WRITE` of a 143-byte block from `BLOCK_TEXT`. `CHECK_FONT` (open, size check) is shared
       by `LOAD_FONT` and import; `SHOW_LOAD_ERROR` by Open and Import. `ADD_EXTENSION` takes
       the extension. The keys rows show F6 and F7; PgUp PgDn moved to row 0.
     - Test `FONTIO` (`.IN` and golden local): `FONTEDIT S`, I, F2 makes `S.F08`; `FONTEDIT
       T4`, F6 `S`, `000141` (glyphs 0-1 to $41), F2, F7 `T4`, Esc. `FONTHEX` gives 65 all FF,
       66 the smiley; `HEAD -n 16 T4.S` shows the header and glyph 0. FONTIO ok 2.9 s. FONTED
       ok 2.0 s, FONTOPS ok 2.1 s, FONTFILE ok 2.4 s, goldens the same: the keys rows go to
       VRAM, not to the output.
     - Trap: the test card's `UTILS` is `build/UTILS`, with no `.F08`. `GREP` over the 34 KB
       export takes about 1.6 s, too slow for a test.
     - Writing the header with `WRITE` in place of `PRINT #` costs 92 bytes more: the
       libraries already link `PRINT #`. Build 3038 ms, the new baseline.
     - Next: step 5, version 2 (the mouse, the old-and-new strip); the user decides when.
  4. `SI`: the CPU (65C02 or 65C816), the ROM and VERA versions, the RAM bank count, the card
     size, the clock, a speed test.
     - Done, not committed: `src/utils/si/SI.UXB`, `UTILS\SI.COM`, 3810 bytes. A line each:
       CPU and MHz, ROM version, VERA version, RAM KB, banks and free banks, the size of C:,
       the clock.
     - The CPU comes from an `ASM` block with `REP #$02`, as POST does. The speed comes from an
       `ASM` loop of 20 cycles a pass, counted over 60 VSYNCs; 50000 passes are 1 MHz.
     - The bank total comes from `BANK_OWNER` ($AC00 in RAM bank 0): $FF at bank 64 or 128
       means the machine lacks it. The free count comes from `bank_alloc` with 0.
     - Trap: the loop reads the kernel's `ticks` at $80 directly (`TICKS_ADDRESS`). If
       `KERNELZP` moves, that constant has to move with it.
     - The clock is read before the speed test, so the test does not move it on.
     - Test `SI` (`.IN` and golden local): `DATE 2026-10-18`, `TIME 13:45`, `C:\UTILS\SI`.
       The emulator gives 65C02, 8 MHz, V47.0.2, 512 KB, 64 banks, 53 free and 253 MB. SI ok
       1.7 s.
     - `SI.COM` and `UTILS\SRC\SI` are new card files, so the goldens of `HDIR`, `HDIRARG`,
       `FILES`, `TREE` and `CHKDSK` change at the next full suite.
     - Build 2045 ms, the new baseline.
  5. `ZIP` and `UNZIP`, in `src/utils/zip`: BASIC wrappers, with `ASM` doing the work. Agreed
     with the user (2026-10-27):
     - ZIP compresses with deflate's fixed codes (block type 1): LZ77 over a hash of the last
       match, about 1.5 KB of asm. A file that grows is stored. UNZIP inflates block types
       0, 1 and 2.
     - The 32 KB window is 4 RAM banks from `BANK.ALLOC`. DOS reads and writes take a
       buffer at $A000-$BFFF in the selected bank.
     - The command lines are Info-ZIP's: `ZIP [-r] archive file...`, `UNZIP [-l] [-o]
       [-d folder] archive [names]`.
     - Version 1 keeps folders: `-r` stores paths with /, and UNZIP makes the folders.
       A ZIP64, encrypted or non-deflate entry gives an error. No file dates, no `-t`.
     - The asm may use $50-$7F.
     - Steps: 0 `JSR SUBNAME` in pyuxc; 1 UNZIP -l, BASIC only; 2 CRC-32 asm, extract the
       stored entries, -o, -d, folders; 3 inflate asm; 4 ZIP store, CRC, central directory,
       -r; 5 ZIP deflate asm.
     - Step 0 done, not committed: `JMP name` or `JSR name` in an `ASM` block reaches a SUB
       without parameters when the block has no label of that name (`as_sub_find` in
       `UXCBASIC/pyuxc/uxc_asm.py`). It records a call as `CALL` does, so the pools and the
       dead-code pass see it. A label that names a SUB gives `DUPLICATE LABEL`; a SUB with
       parameters or a FUNCTION gives `ASM CALLS A SUB WITHOUT PARAMETERS`. A SUB without
       parameters compiles to its body and an RTS, with no frame. Help and
       `UXCBASIC.PLAN.md` updated. UXCBASIC tests (`.OUT` local): ASMSUB ok 1.8 s,
       ERRASMSUB ok 0.0 s, ASMOPS ok 1.9 s, ASMBYTES ok 1.8 s, ERRASMLABEL ok 0.0 s,
       ERRASMITEM ok 0.0 s.
     - Build 12368 ms, exit 0, with every program: a new pyuxc recompiles them all, as a new
       `DOS.UXI` does. The baseline stays 2045 ms for a build that leaves pyuxc alone.
     - Trap: a block holds 32 labels, so inflate spreads over SUBs, each with one block. The
       hot decode loop stays in one block.
     - Step 1 done, not committed: `src/utils/zip/UNZIP.UXB`, 6625 bytes, BASIC only.
       `UNZIP -l archive [names]` lists length, date, time and name, then the totals, as
       Info-ZIP does, with ISO dates. An archive name without `.` that does not open is tried
       with `.ZIP`. The end record is searched back from the end in 512-byte blocks, over the
       last 65557 bytes. names match with `*` and `?`, any case, `\` as `/` (`MATCHES`). No
       `-l` prints `Invalid function` until step 2. Errors: exit 1 for the command line, 2 for
       the archive (`Not a ZIP archive`, `ZIP64 and split archives are not supported`).
     - Test UNZIPL ok 1.8 s. `tests/UNZIPL.PY` writes its own small card: TEST.ZIP, BIG.ZIP
       (its end record 3 blocks back), EMPTY.ZIP and NOTZIP.TXT, made with Python's zipfile,
       and the programs. `tests/sd` is unchanged, so no other golden moves.
     - Trap: `CONST X AS ULONG = 65535 + 22` is 21. Constants that are not LONG fold at 16
       bits (help, LONG constants). Write the sum as one literal.
     - Build 1802 ms, exit 0, the new baseline.
     - Step 2 done, not committed: `UNZIP [-o] [-d folder] archive [names]` extracts stored
       entries, Info-ZIP's lines (`extracting:`, `creating:`, `skipping:` with the reason,
       `bad CRC x  (should be y)`). Folders on the path are made (`MAKE_FOLDERS`, which skips
       the folder it made last). An existing file asks `replace NAME? [y]es, [n]o, [A]ll,
       [N]one:` on a `CON_LINE`; `-o` replaces without asking. A leading `/` is cut; a name
       with `:` or a `..` folder is skipped as `unsafe name`. Encrypted and deflated entries
       are skipped. Exit 3: a file that cannot be written (at once), or an entry skipped or
       with a bad CRC (at the end).
     - CRC-32 asm: `CRC_TABLES` fills four 256-byte tables (`CRC_TABLE0`-`3`) at the start
       of an extract; `CRC_ADD` adds `CRC_COUNT` bytes at `CRC_DATA`, about 64 cycles a byte.
       The count runs down the low byte and the high byte once per wrap (-12 cycles a byte,
       0 bytes). `CRC` is a ULONG at $50, `CRC_DATA` $54, `CRC_COUNT` $56, `CRC_BITS` $58.
     - Trap: scalar and string locals of a SUB start undefined. `MATCHES` never cleared
       `STAR`, so a name that did not match was picked once an earlier call left it set.
     - `UNZIP.COM` 10992 bytes. Build 2166 ms (with the compile), exit 0, the new baseline. Test UNZIPX (new, `tests/UNZIPX.PY` card: TEST.ZIP and
       BAD.ZIP with a corrupt, an encrypted and two unsafe entries) ok 2.6 s. UNZIPL's `.IN`
       lost the no-`-l` line; UNZIPL ok 1.9 s. A `--update` run takes 4.5 s, a plain run
       not.
     - Step 3 done, not committed: UNZIP inflates block types 0, 1 and 2. The asm SUBs, each
       one block, keep X and talk through $59-$79: `INF_NEXT_BYTE` (calls the BASIC
       `INF_REFILL` at the end of `BUFFER`), `INF_GET_BITS`, `INF_DECODE`, `INF_DISTANCE`,
       `INF_CODES` (the symbol loop and the match copy), `INF_STORED`, `INF_OUT_PAGE` (calls
       the BASIC `INF_FLUSH` at the end of a bank), `INF_SOURCE_PAGE`. BASIC does the block
       headers (`INFLATE`), the dynamic code lengths (`DYNAMIC_CODES`) and the code tables
       (`BUILD_CODE`, `FIXED_CODES`, kept between fixed blocks).
     - The decode is canonical, a bit at a time: `DELTA` is the code so far less the first
       code of its length; below that length's count it indexes the symbols. About 70 cycles
       a bit. The bit buffer `INF_BITS` holds a 1 over the unused bits, so an empty buffer
       reads 0 after `lsr`. A match copy is about 45 cycles a byte.
     - The window: 4 banks from `BANK.ALLOC`, taken at the first deflated entry. A window
       offset is 15 bits, the bank's number in bits 13 and 14, so a match source is the output
       offset less the distance, AND $7FFF. A full bank is written by `WRITE_BLOCK`, which the
       stored path shares. The caller's bank is selected again after `INFLATE`.
     - Errors: a code over 15 bits, a length symbol 286 or 287, a distance symbol over 29,
       block type 3, a stored length whose complement is wrong, a bad repeat in the code
       lengths, or data past the packed size set `INF_ERROR`; the line gets `invalid
       compressed data` and exit code 3. A distance past the data written is not checked;
       the CRC catches it.
     - `UNZIP.COM` 15104 bytes (+4112). RAM: about 1.3 KB of arrays, and 32 KB of banks.
     - Build 2274 ms, exit 0, the new baseline. Test UNZIPD (new, `tests/UNZIPD.PY` card:
       DEFL.ZIP with fixed, dynamic, stored-in-deflate, a 36000-byte file with 12000-byte
       matches round the window, an empty entry; BADD.ZIP with block type 3 and a packed size
       cut short) ok 3.4 s. UNZIPX's golden: `DOCS/LONG.TXT` now extracts; UNZIPX ok 2.8 s.
       UNZIPL ok 2.0 s.
     - Speed-ups not taken: a 9-bit first-level lookup per code (about 3 times faster
       decode, about 1.2 KB RAM, a slower build per block); an 8-bit `DELTA` for the first 8
       bits (about -10 cycles a bit); a copy loop without bank switches when the source and
       the output share a bank (about -15 cycles a byte).
     - Steps 0-3 committed: `2ff41bd` (pyuxc), `4434604` (UNZIP).
     - Step 4 done, not committed: `src/utils/zip/ZIP.UXB`, `ZIP [-r] archive files`, stored
       entries only. `ZIPFILE.UXI` (same folder) holds what ZIP and UNZIP share: the record
       CONSTs, `BUFFER`/`RECORD`/`HEADER`, CRC-32 (`CRC_TABLES`, `CRC_ADD`), `FAIL`,
       `DECIMAL`, `SEEK_TO` and `READ_END`, the end record search. UNZIP calls `READ_END`.
     - Update the Info-ZIP way (the user, 2026-10-27): new entries go to `ZIPTEMP.$$$` and
       their central entries to `ZIPLIST.$$$`, both in the archive's folder. Then the old
       archive's entries whose names were not added are copied raw (local header, data, a
       data descriptor when flag bit 3 is set, PK 7 8 or not), each central entry with its
       new local offset. Then LIST and the end record go after TEMP, the old archive is
       deleted and TEMP renamed. New entries come first. Every line says `adding:`, never
       `updating:`.
     - The name table: 4 banks, 4096 slots of 8 bytes (the CRC-32 of the name in capitals,
       then the place of its central entry in LIST plus 1), at most 3072 used. A key that
       matches is checked against the name read back from LIST. It also drops a name given
       twice.
     - The walk: `FINDFIRST` with `ATTR_DIRECTORY`, so hidden and system files are left out.
       `-r` keeps the 41 bytes of the find buffer before `FIND_ATTR` (the search state; the
       kernel's `findnext` reads only those) for each folder in `FIND_STACK`, up to 16 deep.
       A folder adds `NAME/`. The entry name is the path as typed, cut of a drive and leading
       `\`, `.\`, `..\`. The archive and the work files are left out by name.
     - The local header gets its CRC and sizes after the data: a seek back to offset 14 and
       a 12-byte write. A write inside a file overwrites (`lib_write`).
     - Date and time come from the find buffer. Version made by 20 (MS-DOS), needed 10;
       the external attributes' low byte is the FAT's.
     - Errors: exit 1 for the command line; 2 for a bad old archive; 3 for `zip warning: name
       not matched`, `could not open for reading`, `too many files`, `folder too deep` (at
       the end), and for `zip error: Nothing to do!` or a failed write (at once, the work
       files deleted, the old archive untouched).
     - `ZIP.COM` 14105 bytes, `UNZIP.COM` 15111 (+7). Test ZIPS (new, `tests/ZIPS.PY` card:
       plain files, `DOCS` with an empty folder, a 5000-byte file, OLD.ZIP with stored,
       deflated and data-descriptor entries) ok 3.3 s. Python's `zipfile.testzip` passes
       NEW.ZIP, TREE.ZIP and the updated OLD.ZIP read off the run image.
     - Build 1800 ms, exit 0, the new baseline (the COMs were current, so nothing compiled).
     - Full suite: 59 tests, 0 failed, 105.6 s (`STOPPED_TESTS` skips 52).
     - Step 4 committed `5525e65`.
     - Step 5, ZIP deflate (asm approved: 1 try per hash slot, a stored block for each block
       that does not shrink). Committed `f09ac37`.
       - Design in `ZIP.UXB` (comment above the zero page DIMs): the window is a 32 KB ring
         in 4 banks, loaded 512 bytes at a time by `DEF_REFILL` (BASIC, called from asm). The
         head table, 4096 slots, is 1 bank (lo bytes at `$A000`, hi at `$B000`), cleared per
         file. The output bank holds one block (7168 input bytes or less). Matches go back at
         most 31743 bytes. Zero page `$59–$7E`; `SAVED_X` at `$7E` keeps BASIC's X (the
         expression stack) across asm that calls BASIC. `DEFLATE_BANKS` = 6, on top of the
         4 name-table banks.
       - Routines: `DEF_PUT_BITS`, `DEF_AT_CURSOR`, `DEF_CUR_PAGE`, `DEF_SRC_PAGE`,
         `DEF_CLEAR_HEAD`, `DEF_LOOK`, `DEF_FIND`, `DEF_LITERAL`, `DEF_MATCH`, `DEF_BLOCK`,
         plus `DEF_REVERSE`, `DEF_POWER`, `DEF_LIT_TABLES`, `DEF_LEN_TABLES` and
         `DEF_DIST_TABLES` (all asm), and `DEFLATE_FILE`, `WINDOW_PUT`, `OUT_FLUSH`,
         `PUT_BITS` and `SAVING` (BASIC). `DEFLATE_FILE` picks a stored block when it is
         smaller. A file of up to 32768 bytes that does not shrink is rewritten as stored from
         the window, and the local header is patched from offset 4 (22 bytes).
       - Traps hit: an ASM block takes at most 32 label references (`K_ASM_LABELS`), which
         is why `DEF_BLOCK` is split; a label may not share a SUB's name (`finish`/`FINISH`);
         names are at most 16 characters.
       - Size: `ZIP.COM` 18290 bytes (it was 14105). Still to cut: `SAVING` 719 bytes (ULONG
         `*` and `/`), and `DEF_REFILL` 375.
       - Tests: ZIPS ok 4.5 s, golden updated (BIG.BIN deflated 92%, 5000 to 400 bytes, the
         bytes match). New ZIPDEF (`tests/ZIPDEF.PY` tracked; .IN and .OUT local), files
         EMPTY, TEXT (3883), MIX (16000), RAND (8000), HALF (10008); ZIP then UNZIP -d OUT.
         ZIPDEF ok 3.6 s, golden made: TEXT deflated 92%, MIX 86%, RAND stored 0%, HALF 78%.
         Python's `zipfile.testzip` passes DEF.ZIP, and every file in it and in `OUT` matches
         its source.
       - CRC bug fixed (2026-10-27): a read that ended at `$BFFF` returned with the next RAM
         bank selected, so `CRC_ADD` read the window's chunk at `$BE00` from the wrong bank.
         Scratch test ZIPTMP (S8000 to S33000) ok, every CRC right, then deleted.
       - ROM fix (asm, the user approved): `x16_banked_copy` (`fat32.s`, read and write)
         does `inx` and `stx bank_save` when the copy ends at or crosses `$BFFF`.
         `bank_save` was an alias of `saved_bank`, which `lib_bank` restores. Now
         `bank_save` is its own `KERNELZP` byte in `fat32glue.s`, and `lib_set_bank`
         (`fat32dos.s`) copies `saved_bank` to it before `lib_read` and `lib_write`, so
         `read`, `write` and `exec_rest` return in the caller's bank. It also fixes
         `R_RGLOAD`, which returns `$00` as the region's bank, for an 8192-byte region.
         Cost: ROM +7 bytes, zero page +1. `DEF_REFILL` lost its re-select: `ZIP.COM`
         18290 bytes (-15). Build 2425 ms, the new baseline. Tests: ZIPS ok 3.3 s, UNZIPX
         ok 2.8 s, RGMULTI ok 1.3 s, WRITE ok 2.1 s, SEEK ok 1.3 s.
       - Diagnostic scripts, copied to `build/zipdiag/`: `check.py` (testzip and a byte compare of a card's
         archive), `diag.py` (decodes fixed and stored blocks token by token), `crcs.py`,
         `crcsim.py`, `sizes.py` (bytes per SUB).
     - HELP topics `ZIP` and `UNZIP` (2026-10-28), at the end of `src/dos/HELP.HLP`, taken
       from the header comments of `ZIP.UXB` and `UNZIP.UXB`. HELP.HLP 21584 bytes (was
       20135). Build 2068 ms, the new baseline. CMDLETS golden updated (the topic list gains
       `ZIP UNZIP`, nothing else): CMDLETS ok 3.4 s. `HELP UNZIP` checked by a scratch test,
       then deleted. `SI` has no HELP topic yet. Committed `7a7d161`.
  6. `BE` dropped (the user, 2026-10-28): the shell has `INPUT` and `PAUSE`. The user reviews
     the menu options themself.
  7. `PUSHD` and `POPD` (the user, 2026-10-28), in `C:\DOS`: `src/dos/PUSHD.UXB`,
     `src/dos/POPD.UXB` and their shared `src/dos/DIRSTACK.UXI`.
     - The stack is 6 folders, the keys `DIRSTACK1` (oldest) to `DIRSTACK6` of
       `C:\6502DOS.REG`, each a full path. The depth is the slots up to the first empty one,
       so a push or a pop is one `reg_set`.
     - `PUSHD [folder]` saves the current folder, then changes to folder and its drive; with
       no folder it saves and stays (the user's pick). A full stack prints `Directory stack
       full`; a bad folder prints its error message; both change nothing. `POPD` on an empty
       stack prints `Directory stack empty`. A popped folder that is gone is still taken off.
     - Switches, either case, alone: `-L` lists newest first, `-C` empties, `-H`/`-?` set P1$
       and exec `C:\DOS\HELP.COM` with the topic. Exit code 1 on each error.
     - `POPD -C` is in `sd/startup.cmd` (after `FONT`) and in the ignored `card/startup.cmd`
       (after `diskinfo c:`), which overrides it on `build/SD.IMG`.
     - HELP topics `PUSHD` and `POPD` at the end of `HELP.HLP`.
     - `PUSHD.COM` 3150 bytes, `POPD.COM` 3031. Build 2394 ms, then 1810 ms, the new baseline.
     - Tests (`.IN`/`.OUT` local): PUSHD (new; errors, push, list, pop, full stack, `-c`)
       ok 4.2 s; PUSHDHLP (new; `POPD -h`, `PUSHD -?`) ok 2.5 s; CMDLETS golden updated (the
       topic list gains `PUSHD POPD`) ok 3.8 s. A scratch boot of `build/SD.IMG` twice on one
       image: `PUSHD \UTILS` on the first, `PUSHD -L` empty on the second. Committed 7556797.
  8. HELP index (the user, 2026-10-28), committed 95c0499. `HELP.HLP` read line by line from the
     top took 3.2 s at 8 MHz for the last topic and for the topic list.
     - `C:\DOS\HELP.IDX`: line 1 is the size of `HELP.HLP` after a space; each line after it is
       `NAME position`, the byte position of the `:NAME` line. CR LF. `tools/build.py`
       (`write_help_index`) and `HELP -R` write the same bytes; checked on a scratch image.
     - HELP opens the index, and uses it when its size line is the size of `HELP.HLP` (a seek to
       the end, not `DOS.SIZE`, which cost 322 bytes). It seeks to the position and checks the
       line is `:TOPIC`. A missing index, a wrong size or a wrong line reads `HELP.HLP` from the
       start, as before. A topic not in a good index prints `No help for` at once.
     - `HELP -R` (either case) writes the index from 255-byte reads and prints `75 topics`. A
       write error prints its message, exit code 2.
     - `HELP POPD` 3.2 s to about 0.4 s; `HELP` 3 s to about 0.3 s. The HELP topic gains two
       lines on `-R`.
     - `HELP.COM` 1619 to 4002 bytes (+2383): `-R` about 1080, 32-bit `STR$` and `LVAL` about
       440. `HELP.IDX` 925 bytes. Build 3508 ms, 2246 ms, then 2277 ms, the new baseline.
     - Trap: numbers DIMed in a SUB are not zeroed; `TOPICS` printed 15380 until set to 0.
     - Tests (`.IN`/`.OUT` local): HELPIDX (new; delete the index, `HELP CD`, `HELP -r`,
       `HELP CD`) ok 1.8 s; CMDLETS ok 2.3 s.
     - EDIT still scans `HELP.HLP` for its help key; the user keeps EDIT for other work first.
  9. HELPBAS and TED use the index (the user, 2026-10-28), committed 95c0499.
     - HELPBAS takes HELP's index code and `-R`: `C:\DOS\HELPBAS.IDX`, the same format, written
       by `build.py` for both files. The topic list keeps its wrap before column 79 through
       `LIST_NAME`. `HELPBAS -R` prints `97 topics`; its index matches the build's byte for byte.
       `HELPBAS XOR` (last topic) about 1.7 s to about 0.6 s at 8 MHz. `HELPBAS.COM` 1675 to
       4189 bytes. The HELPBAS topic in `HELP.HLP` gains two lines on `-R`.
     - TED: `SEEK_TOPIC` reads `HELP.IDX` byte by byte in UWORDs, no `LINPUT`, `LVAL` or 32-bit
       math, so it skips the index when `HELP.HLP` is 64 KB or more. It checks the size line and
       the `:TOPIC` line at the position; a good index without the topic seeks to the end, so No
       help for comes at once. `TOPIC_AT` gives a topic letter as a capital, shared with
       `SHOW_TEXT`. Shift+F1 on POPD about 0.9 s to about 0.1 s past the base. `TED.COM` 12467 to
       13642 bytes (+1175): the scan about 890, the position check 273; shifts instead of `* 10`
       cost 58 more. The topic list (no topic) still scans `HELP.HLP`.
     - Builds 2839 ms, 2440 ms, 2043 ms, the new baseline.
     - Tests: TED golden updated (its topic list was stale since ZIP; HEAD failed it too) ok
       2.8 s; HELPBIDX (new, local; delete the index, `HELPBAS atn`, `-r`, `atn`, `nosuch`) ok
       1.7 s; HELPIDX ok 2.8 s. TED Shift+F1 on MEM, PUSHD and ZZ gives the same screens with and
       without `HELP.IDX`; HELPBAS's list and No help the same with and without its index.
     - Full suite: 64 tests, 0 failed, 96.0 s. Steps since the full suite: 0.
  10. Help switch, part 1 of 3 (the user, 2026-10-28), committed 95c0499. Each DOS and UTILS
      program with a topic in `HELP.HLP` runs `HELP NAME` for `-H` or `-?` (either case) as its
      first parameter, as PUSHD and POPD do. EDIT is left out; the user keeps it for other work.
     - `lib/HELPSW.UXI`: `HELP_SWITCH(TOPIC)` reads the command tail at `$0781` byte by byte:
       spaces, `-`, `h` or `?` (`OR $20`), then a space or the CR. It runs `HELP.COM` with the
       tail `TOPIC` and ends with HELP's exit code; HELP that does not run prints its error
       message, exit code 1.
     - HELP: with P1$ `-H` or `-?` it takes the topic from the first word of its tail, or
       `HELP` when that word starts with `-`, so `HELP -?` is `HELP HELP`. The exec'd HELP
       still sees P1$ `-H`, so no `SYS_STRINGS_SET`. `HELP.COM` 4002 to 4231 bytes.
     - `DIRSTACK.UXI` drops its `SYS_STRINGS_SET` and the space before the topic: `PUSHD.COM`
       3150 to 2798, `POPD.COM` 3031 to 2679 bytes.
     - Part 1: TREE, MORE, HEAD, TAIL, GREP, each about +375 bytes: the sub with its string
       parameter 44, the tail check 156, `DOS.EXEC` 117, the error and exit code 65. With
       `UCASE$(SYS_STRINGS_GET)` and `SYS_STRINGS_SET` it was about +815. An inline `SYS` for
       the exec saves 33 more; not taken. Each header gains `-H or -? as the first parameter
       runs HELP NAME.` The HELP topic in `HELP.HLP` gains two lines on it.
     - Builds 3001 ms, 3225 ms, the new baseline.
     - Tests: HELPSW (new, local; the five with `-h`, `-?`, `-H`, then `HEAD -x`) ok 4.6 s;
       PUSHDHLP 1.2, PUSHD 3.9, HELPIDX 1.8, MORE 1.5, HEAD 1.8, TAIL 2.2, GREP 3.1, XCOPYS 2.9,
       all ok. Steps since the full suite: 1.
  11. Help switch, part 2 of 3, committed 95c0499: XCOPY, VIEW, TED, HELPBAS, by the scratchpad
      script `addsw.py`, as part 1.
     - `XCOPY.COM` 6929 to 7304, `VIEW.COM` 6189 to 6566, `TED.COM` 13642 to 14018,
       `HELPBAS.COM` 4189 to 4566 bytes.
     - Build 3967 ms, the new baseline.
     - Tests: HELPSW2 (new, local; the four, then `HELP -?` and ERRORLEVEL 0) ok 4.5 s; XCOPY
       3.5, VIEW 2.3, TED 3.0, HELPIDX 2.3, HELPBIDX 1.9, all ok. Steps since the full suite: 2.
  12. Help switch, part 3 of 3, committed 95c0499: HDIR, HELPED, THEMED, ZIP, UNZIP, by
      `addsw.py`. Every program with a `HELP.HLP` topic but EDIT now takes the switch.
     - HDIR drops `SHOW_USAGE`, `SHOW_HELP` and its `?`/`h` switch letters: `-2h` is now
       Invalid switch. Its header loses `[-?]`, as do its `HELP.HLP` topic and `PLAN.md`.
     - `HDIR.COM` 13303 to 13070, `HELPED.COM` 15745 to 16180, `THEMED.COM` 14366 to 14801,
       `ZIP.COM` 18290 to 18663, `UNZIP.COM` 15111 to 15486 bytes.
     - Build 4780 ms, the new baseline.
     - Tests: HELPSW3 (new, local; the five, and `HDIR -2h` with ERRORLEVEL 1) ok 4.5 s;
       HDIRRED 1.8, HELPED 2.2, THEMED 2.4, UNZIPD 3.4, UNZIPL 1.9, UNZIPX 2.8, ZIPDEF 3.5,
       ZIPS 3.4, HELPIDX 2.3, all ok. Steps since the full suite: 3.
  13. Next: `DELTREE`, then `SUBST`. Talk them through first.
  - Ideas kept, not picked: `UNDELETE` (needs a check that the x16-rom library keeps the high
    word of a deleted entry's cluster), `MIRROR`, `DISKEDIT`, `WIPEINFO`, `NC` (two-panel
    file manager on the GUI library), `NCD` (needs a child to set the shell's folder), `FF`
    (or a wider `WHERE`), `DS`, `ATTRIB` (needs the `attrib` call), `FC`/`COMP`, `SORT`, `WC`,
    `TOUCH`, `HEXDUMP`, `CAL`, `CALC`, `ASCII`, `SWEEP`.
- New machine (2026-10-26): Python is 3.12 (`...\Python312\python.exe`); make 4.4.1 is on
  PATH from the WinGet links. Build 4400 ms wall (the ROM 3.30 s). The build with the new
  calls took 10495 ms (the ROM 10.28 s): a new `DOS.UXI` recompiles every program. The
  baseline stays 4400 ms for a build that leaves `DOS.UXI` alone.
- Steps since the last full suite: 6 (the ZIP CRC fix, the ROM `bank_save` fix, ZIPDEF, the
  ZIP and UNZIP HELP topics, PUSHD and POPD, the HELP index). Full suite after ZIP step 4 (2026-10-27): 59 tests,
  0 failed, 105.6 s.
- Before it, full suite after FONTEDIT step 4 (2026-10-27): 116 tests,
  5 failed, 230.7 s. `CHKDSK`, `FILES`, `HDIR`, `HDIRARG` and `TREE` failed on the card's new
  files only: `FONTEDIT.COM`, `UTILS\SRC\FONTEDIT`, `FONTHEX.COM`, `FONT.COM`, `CHKDSK.COM`, the
  untracked `tests/REGLIB.UXB`'s `REGLIB.COM`, and `CMDSHELL.COM` at 21850 bytes. Goldens
  updated; reruns: `CHKDSK` ok 3.8 s, `FILES` 1.3 s, `HDIR` 2.6 s, `HDIRARG` 2.4 s, `TREE` 3.3 s.
  The five goldens list `REGLIB.COM`: without `tests/REGLIB.UXB` they fail.
- Tests dropped (the user, 2026-10-27): `FILES`, `HDIR`, `HDIRARG` (they list the card's root,
  so any program change breaks them), and `BASBOOT`, `BASRUN`, `BASLOAD`, `BASEDIT`, `BASHELP`,
  `HELPBAS`. Their `.IN` and `.OUT` were local only; a copy is in the scratchpad folder
  `dropped_tests` of session 7e7e2a6e. `SHELL_ROM_TESTS` in `tools/tests.py` is now `SHBOOT`
  alone; `SHBOOT` ok 1.4 s. 106 tests are left. The suite is reviewed with the user after each
  release.
- The banner (the user, 2026-10-27): `tools/tests.py` leaves out the boot banner, up to the line
  `For the Commander X16`, from the output and the golden before it compares (`after_dos_banner`,
  the `cut` argument of `boot`). `BOOT` alone checks the banner, so a new version changes one
  golden. The goldens keep their banner lines. Checked: `ASK` with a golden of version `V9.9` ok
  1.0 s, `BOOT` ok 0.8 s.
- Tests stopped (the user, 2026-10-27): `STOPPED_TESTS` in `tools/tests.py` holds 52 tests that
  the full run skips; a test named on the command line still runs. Files kept. The full run is
  54 tests: `BANK*` (but `BANKCALL`), `BOOT`, `EXEC`, `FAR`, `GUI*`, `HEAP`, `HELPED`, `LFN`,
  `MEMCMD`, `MONITOR`, `ROM3`, `ROMERR`, `SCRSIZE`, `SH*`, `STRLIB`.

0. PLAN section 11 step 6, CBM DOS leaves: 6a to 6e done. Full suite passed after the `END`
   range step.
1. The user reviews `docs/PLAN.md` and `docs/API.md`, and tries `RUN SHOW.COM` in a window.
2. Step 7 of PLAN section 11: `CMDSHELL`, the BASIC shell. 7a to 7c and the shell strings
   step, 7d, 7e1, 7e2, 7e3a, 7e3b, 7e4 and the docs steps done.
   `SELECT CASE` is in pyuxc (2026-10-16); UXCBASIC's HANDOFF has the syntax and the tests. It
   compiles to the same code as an `IF`/`ELSEIF` chain: a test source of three selects was
   409 bytes both ways. 7e4 is done: the shell uses it.
   The docs step after 7e4, the pyuxc no-jump-out step, `FLOW_TIMES` as `UBYTE` and the docs
   step after it, the read-ahead buffer, 7f1 (`PROMPT$`, `EDITOR$`), 7f2 (`SETSYS`) and 7f3
   (`BIND`) are done, and the docs step after them (PLAN section 3: system descriptors 10 to
   12; section 8: the system variables, `SETSYS`, the prompt, Aliases, the read-ahead; section
   13: descriptors 13 to 31 still open). 7g1 (`TO`), 7g2 (`APPEND`), 7g3 (`FROM`) and 7g4 (the pipe) are done.
   The docs step after 7g, 7h1 (`LOCATE`, `BEEP`, `PAUSE`), 7h2 (`WAIT`) and the docs step
   after 7h are done. `DATE` and `TIME` have their clock calls now (the clock step, Next). 7i1 (`EXIST`), 7i2 (`DISKFREE`) and
   7i3 (`DISKINFO`) are done, and the docs step after them (PLAN section 8: `CBIN.UXI`,
   `DISKFREE`, `DISKINFO`). 7i4 is done as `WHERE`. 7i5
   (`HELP`), `PROMPT$` codes, short names, the boot shell, console color and `COLOR` are done,
   and the docs step after them, the 4 MB card, extended keys, ANSI output and Alt and Ctrl
   keys. Next, agreed with the user on 2026-10-17:
   - UXCBASIC, in `UXCBASIC.PLAN.md` first, then pyuxc: `GETKEY()` stays a UBYTE; on an
     extended key `S_GETIN` reads both bytes, returns 0 and keeps the scan code. `SCANKEY()`
     gives that scan code, 0 after a plain key or no key. `KEYMODS()` gives the modifiers held
     now: 1 Shift, 4 Caps Lock, 64 Alt, 128 Ctrl. The `GETKEY` help says PETSCII; fix it to
     the 6502DOS codes.
   - Then a `DOS.UXI` key reader on `API_IN`. VIEW did not wait for it (the user, 2026-10-17).
   - `VIEW file`, a DOS utility in `src/dos`, command line only, not for scripts (the user,
     2026-10-17). Agreed so far: 29 rows of text and a footer of one row with the keys;
     PgUp, PgDn, the arrows, Home, End; Left and Right scroll sideways, with an option to wrap;
     find, with the match highlighted; the line number in the footer; Space pages down. Keys
     come as 0 and a scan code (extended keys, above). V1, V2a (sideways), V2b (wrap), V3 and
     V3b (find) and V3c (reversed highlight) are done (State). G was dropped (the user,
     2026-10-17). VIEW's steps and its docs are done.
   - Next (the user, 2026-10-17): three pyuxc features, in `UXCBASIC/pyuxc`, one step each,
     then VIEW uses them. The design is in `docs/UXCBASIC.PLAN.md` section 5, the last three
     entries (written 2026-10-17; no code yet).
     1. String `CONST`s: `CONST SGR_REVERSE$ = CHR$(27) + "[7m"`. Done 2026-10-17; UXCBASIC's
        HANDOFF has it.
     2. Line continuation, ` _` at the end of a line. Done 2026-10-17; UXCBASIC's HANDOFF
        has it.
     3. FreeBASIC escapes in `!"..."`. Done 2026-10-17; UXCBASIC's HANDOFF has it.
     4. `src/bas/CONS.UXI`, `NAMESPACE CONS` (2026-10-17): `CSI$`, `CUU$` `CUD$` `CUF$` `CUB$`,
        `CUP_HOME$`, `ED$` (`Esc[2J`), `EL$`, `SGR_RESET$` `SGR_BOLD$` `SGR_REVERSE$`, and
        `SGR_FG_` and `SGR_BG_` with `BLACK` `RED` `GREEN` `YELLOW` `BLUE` `MAGENTA` `CYAN`
        `WHITE`. Each is built on `CSI$` with `+`. Checked by a scratch compile with pyuxc: the
        include alone adds 0 bytes (95 both ways); `PRINT CONS.SGR_REVERSE$` is 158 bytes,
        against 162 for `PRINT CHR$(27); "[7m"`; a second use adds 10 bytes, and the literal is
        stored once; every sequence's bytes were checked in the PRG. No test in `tests/` yet;
        VIEW is its test.
     5. VIEW uses `CONS.UXI` (2026-10-17): no `CHR$(27)` is left. `CONST FOOTER_SGR$ =
        CONS.CSI$ + "30;47m"` serves the footer and the `Find: ` prompt. `VIEW.COM` 6472 to 6422
        bytes (-50), RAM 0. Build 745 ms, the new baseline. `VIEW` ok 1.1 s, the golden
        unchanged.
     6. Docs batch (2026-10-17):
        - `tools/api.py`, so `docs/API.md`: `con_status` gives the modifiers in X; `con_out`
          lists the ANSI sequences; `con_in` lists every scan code, Alt and Ctrl.
        - PLAN section 2: `KEYS.UXI` and `CONS.UXI`. Section 6: ANSI, the ANSI colors,
          extended keys, Alt, the `GETKEY()` trap. Section 8: `VIEW`. Section 10: the
          `src/bas` row.
        - `src/dos/HELP.TXT`: topic `VIEW`, for the command line only.
        - UXCBASIC: `help/UXC-HELP.md` has a section String CONSTs in topic CONST, and new
          topics Line continuation and Escaped strings; `help/MKHELP.PY` made the `.HLP` files,
          36 topics. UXCBASIC's HANDOFF has it. The copies in `disk/HELP-TXT/` and
          `build/HELP-TXT/` stay old until `build.py UXC.HELP` runs. `UXCBASIC.PLAN.md`'s CONST
          entry no longer says a string CONST stops the compile.
        - HELP.TXT grew past a cluster, so the test card has 1 KB less free: `CMDLETS.OUT` and
          `DIRS.OUT` each lost 1 from every free count. Build 425 ms, the new baseline. Tests:
          `CMDLETS` ok 1.5 s, `DIRS` ok 0.8 s.
     7. Screen size (2026-10-17), the user's option B. Step 1 done: `api_con_cursor` with carry
        set also returns the screen's rows in r0L (30) and columns in r0H (80). ROM +8 bytes,
        RAM 0. Build 517 ms, the new baseline. `ANSI` ok 0.5 s; no test reads r0 yet. Owed in
        the docs batch: `tools/api.py` `con_cursor` (out r0L rows, r0H columns), so API.md.
        The rest, as the user asked: POS(2) the rows and POS(3) the columns in pyuxc, filled
        at startup or by a future SCREEN command from `con_cursor`; a wrapper in `CONS.UXI`;
        `SCREEN_ROWS` and `SCREEN_COLS`. BIND cannot name `POS(2)`, an expression. The user
        chose the live form (option B): no stored copy, no startup code.
        Step 2 done: UXCBASIC `POS(2)` gives the rows and `POS(3)` the columns, by new records
        T_POSROWS and T_POSCOLS, 8 bytes each use: `phx`, `sec`, `jsr S_PLOT`, `lda $02` or
        `$03`, `plx`. RAM 0. `POS(2) = v` and `POS(3) = v` stop with `POS NEEDS 0 OR 1`; a read
        past 3 or of a variable stops with `POS NEEDS 0 TO 3`. Test `POSSCREEN` ok 0.6 s, `POS`
        ok 0.5 s. MKTPL 0.23 s.
        Step 3 done: `CONS.UXI` has `FUNCTION SCREEN_ROWS() AS UBYTE` and `SCREEN_COLS()`,
        returning `POS(2)` and `POS(3)`. No BIND. Dead-code stripping leaves them out of a
        program that does not call them: `VIEW.COM` stays 6422 bytes. One call of each costs
        14 bytes more than `POS(2); POS(3)` (212 against 198). Test `SCRSIZE` (`tests/SCRSIZE.UXB`)
        ok 0.4 s, `VIEW` ok 0.9 s. Build 1.29 s, the new baseline. The feature is complete; the
        docs batch is owed: `api.py`/API.md `con_cursor`, the UXC-HELP POS topic, PLAN.
   - Library refactor, agreed with the user on 2026-10-17. The compiler repo keeps the language;
     every `.UXI` library lives in 6502DOS. The repos stay apart. Each file holds one
     namespace of the same name. BINDs that rename built-ins stay and grow: the coming editor
     lists a namespace's members after `STR.`, so every built-in of a kind gets a BIND in its
     namespace. Constants and BINDs cost 0 bytes; dead-code stripping drops uncalled FUNCTIONs.
     `VIEW.COM` (6422 bytes) checks that. No asm. Steps, one at a time:
     1. A new `lib/` folder in 6502DOS. Move `DOS.UXI`, `HEAP.UXI`, `CONS.UXI` and `KEYS.UXI`
        from `src/bas` into it. Point `uxb.py`'s include folder (`LIBRARY_FOLDER`) and
        `build.py` at it.
        Step 1 done: `lib/` holds the four files; `uxb.py` `LIBRARY_FOLDER` is `lib`; `build.py`
        needed no change. `api.py` names `lib/KEYS.UXI` and `lib/CONS.UXI`. `src/cbin/CBIN.UXI`
        stays, for commandlets only. Build 1.56 s with every program recompiled, the new
        baseline. `VIEW.COM` stays 6422 bytes. Tests: `VIEW` ok 1.1 s, `CMDLETS` ok 1.5 s,
        `DIRS` ok 0.8 s. `CMDLETS` and `DIRS` failed first on stale free counts: step 3's
        `SCRSIZE.COM` on the test card takes one cluster, so each free count in
        `CMDLETS.OUT` and `DIRS.OUT` is one less (871 is 870). Docs owed: PLAN names
        `src/bas/*.UXI` at lines 63 to 74, 211 and 923.
     2. `KEYS.UXI` holds `NAMESPACE KEYS` (now `KEY`); update its callers.
        Step 2 done: `KEYS.UXI` holds `NAMESPACE KEYS`. `VIEW.UXB` and `KEYTEST.UXB` write
        `KEYS.`; no other file used `KEY.`. Build 0.80 s, two programs recompiled, the new
        baseline. `VIEW.COM` stays 6422 bytes. Test: `VIEW` ok 1.0 s. `KEYTEST` has no test.
        Docs owed: PLAN line 73 names `KEY.SCAN_UP` and `KEY.MOD_CTRL`.
     3. `HEAP.UXI` holds `NAMESPACE HEAP` (now a second `DOS`); update `CMDSHELL`,
        `DISKFREE`, `DISKINFO` and `EXIST`.
        Step 3 done: `HEAP.UXI` holds `NAMESPACE HEAP`, and its callers write `HEAP.`:
        `CMDSHELL`, `DISKFREE`, `DISKINFO`, `EXIST`, `HELP`, `VIEW`, `tests/com/SLOTKID` and
        the comment of `CBIN.UXI`. Build 1.29 s, six programs recompiled, the new baseline.
        `VIEW.COM`, `HELP.COM` and `CMDSHELL.COM` keep their sizes. Tests: `CMDLETS` ok 1.5 s,
        `SHRUN` ok 0.7 s, `VIEW` ok 0.9 s, `SHVARS` ok 0.5 s. Docs owed: PLAN lines 66 and
        211 to 212 say `HEAP.UXI` is in namespace `DOS`.
     4. `CONS.UXI` takes `LOCATE`, `PrintAt`, `print_bool`, `PRINT_USING` and the BINDs of
        UXCBASIC's `lib/CONSOLE.UXI` (`LOCATE`, `CursorCol`, `CursorRow`, `nl`, `spc`, `PRINT`,
        `INPUT`, `LINPUT`), plus new BINDs for the other console built-ins.
        Step 4 done: `CONS.UXI` binds `PRINT`, `INPUT`, `LINPUT`, `POS` and `NEWLINE` (PRINT
        alone), and holds `SUB LOCATE(ROW, COLUMN)`, `SUB PRINT_AT(ROW, COLUMN, TEXT$)` and
        `SUB PRINT_BOOL(VALUE)`. `KEYS.UXI` binds `GETKEY`. A BIND takes a word, not a word
        with arguments, so `CursorCol` (`POS(0)`), `CursorRow` and `spc` (`PRINT " ";`) are
        not bound: `CONS.POS(0)` and `CONS.LOCATE` serve. `PRINT_USING` was an empty SUB and
        is not ported. The top-level `BIND con` and `BIND txt` are not ported. The new test
        `CONSLIB` runs them. Build 1.31 s, the new baseline. Tests: `CONSLIB` ok 0.4 s,
        `SCRSIZE` ok 0.5 s, `VIEW` ok 1.0 s, `FILES` ok 0.4 s, `DIRS` ok 0.8 s, `CMDLETS` ok
        1.7 s, `SHFILES` ok 0.6 s, `SHREDIR` ok 0.9 s, `SHRUN` ok 0.7 s, `SHSCRIPT` ok 0.8 s.
        `CONSLIB.COM` takes one cluster: `DIRS.OUT` and `CMDLETS.OUT` show 869 free, not 870.
        `FILES.OUT` lists `CONSLIB.COM` and `SCRSIZE.COM`, 23 files.
        pyuxc leaves out the string literals that no code left in names (`ds_strip` in
        `uxc_dead.py`), so `PRINT_BOOL`'s "true" and "false" cost a program nothing when it
        does not call it. `VIEW.COM` is 6419 bytes, `SCRSIZE.COM` 239, `KEYTEST.COM` 2697.
        `tools/uxb.py` recompiles a program when a file of pyuxc is newer than it. Build
        1.96 s with every program compiled, the new baseline. Tests: `SCRSIZE` ok 0.6 s,
        `VIEW` ok 0.9 s, `CONSLIB` ok 0.4 s, `FILES` ok 0.4 s (golden rewritten: 7 programs
        shrink 2 to 13 bytes), `DIRS` ok 0.8 s, `DUP` ok 0.4 s, `SEEK` ok 0.4 s, `WRITE` ok
        0.6 s, `SHRUN` ok 0.7 s, `CMDLETS` ok 1.4 s.
        BIND to a word: pyuxc holds at most 64 (`K_ALIASES`) in a program. `CONS` takes 5
        and `KEYS` 1.
     5. A new `lib/STR.UXI` with `NAMESPACE STR`: the BINDs of UXCBASIC's `lib/STRINGS.UXI`
        plus every other string built-in.
        Step 5 done: `lib/STR.UXI` binds `LEN`, `ASC`, `VAL`, `LVAL` (new), `CHR$`, `STR$`,
        `MID$`, `INSTR`, `LEFT$`, `RIGHT$` and `AddressOf` (`AddrOf`). These are all the string
        built-ins in pyuxc's reserved words (`nm_word` in `uxc_name.py`). `InStrRev` is ported as
        `FUNCTION INSTR_REV(TEXT$, FIND$, START)`: the last match that starts at or before
        `START`, with `START` 0 meaning the whole text. It calls `INSTR` once for each match up
        to `START`. The ported backward scan cost 325 bytes more (scratch `revcost.py`). The
        TODO notes of `STRINGS.UXI` (TRIM, PAD, StartsWith, UPPER) are not ported. Scratch
        compile: the include and `STR.MID$` add 0 bytes (415 bytes all three ways). New test
        `STRLIB` (`tests/STRLIB.UXB`), checked by hand, ok 0.5 s; `STRLIB.COM` 1981 bytes.
        Golden churn only: `FILES` ok 0.4 s, `DIRS` 0.8, `CMDLETS` 1.4, `DISK` 0.4. Build 575 ms with no compile, the new baseline. Full suite after it, the
        7th step: 34 tests, 0 failed, 18.3 s. `STR` takes 11 of a program's 64 BINDs.
     6. The user, 2026-10-17: the working ideas of UXCBASIC's `lib/DISK_FILEIO.UXI` (`EXISTS`,
        `SIZE`, `COPY`) move into `DOS.UXI` as `DOS` functions, and `DISK_FILEIO.UXI` is deleted.
        Step 6 done in 6502DOS: `DOS.UXI` ends with a section of whole-file routines built on
        the calls. `FUNCT EXISTS(PATH) AS UBYTE` gives 1 when a file or directory matches,
        through `FINDFIRST`. `FUNCT SIZE(PATH) AS ULONG` gives a file's size, through
        `FINDFIRST`; a directory gives error 2. Both end a search in progress and set the
        `FOUND_` variables. `SUB COPY(SOURCE, TARGET)` copies 256 bytes at a time through
        `CALL_TEXT`, so it takes no RAM. The new `CONST DISK_FULL = 255` is its error when the
        target takes fewer bytes than it is given. The other stubs of `DISK_FILEIO.UXI` were
        empty and are not ported. Scratch compile (`doscost.py`): a program of `DOS.UXI` alone
        is 40 bytes; with one call of `EXISTS` 716, `SIZE` 781, `COPY` 865, all three 1471.
        No program in the build changed size. `tests/DOSAPI.UXB` section 7 tests them, the
        golden checked by hand: `DOSAPI` ok 0.5 s. Golden churn only: `FILES` ok 0.4 s, `DIRS`
        0.8, `CMDLETS` 1.4, `DISK` 0.4. Build 1.41 s with seven programs recompiled, the new
        baseline.
        UXCBASIC's `lib/DISK_FILEIO.UXI` and its copy `disk/DISK_FILEIO.UXI` are deleted.
        UXCBASIC's HANDOFF line 274 and `UXCBASIC.PLAN.md` line 1328 still name the file; the
        docs batch fixes them.
     7. UXCBASIC: delete `lib/`; move `STRINGS.UXI` into `tests/` for `STRLR` and `STRNS`; the
        UXC-HELP topic at about line 405 points to the 6502DOS library.
        Step 7 done: `lib/` is gone. `STRINGS.UXI` is `tests/STRINGS.UXI`. `lib/CONSOLE.UXI`,
        which no source included, is deleted. `tests.py`, `pyuxc/compare.py` and
        `pyuxc/golden.py` no longer search `lib/`. `build.py` no longer copies `lib/` onto
        `disk/`. The Strings topic of UXC-HELP says `STR.UXI` in the 6502DOS library binds the
        built-ins in `NAMESPACE STR`; `MKHELP.PY` rebuilt the pages, 0.17 s. `disk/CONSOLE.UXI`,
        `disk/STRINGS.UXI` and `disk/STRINGS2.UXI` stay; `disk/STR-TEST.UXB` includes
        `STRINGS2.UXI`. No asm, no 6502DOS build. Tests in UXCBASIC: `STRLR` ok 0.7 s, `STRNS`
        ok 0.5 s.
     8. `genapi.py` writes the `API_*` constants that `DOS.UXI` now holds by hand.
        Step 8 done: `genapi.py` writes one `API_` CONST for each call in `api.py`, 47, into
        `lib/DOS.UXI` between the lines `UXI_BEGIN` and `UXI_END`, packed to 100 columns. It
        writes the file only when the block changes, so a build that changes nothing in
        `api.py` recompiles nothing. The 25 hand-written values all matched. The new names
        include the calls not yet written in the kernel (`API_ATTRIB`, `API_GETDATE` and so
        on), which give error 1. Build 1.48 s with every program recompiled, the new
        baseline. `VIEW.COM` stays 6419 bytes. Tests: `DOSAPI` ok 0.9 s, `FILES` ok 0.3 s (no
        size changed), `SHELL` ok 0.5 s.
        Step 8b done (2026-10-18), the end of the library refactor: `genapi.py` also writes
        `DOS.UXI`'s `ERR_` and `FIND_` CONSTs into the block, now marked "generated by
        tools/genapi.py" and "end of the generated CONSTs". `api.py`'s `UXI_ERROR_NAMES` gives
        the short UXCBASIC name of the four errors whose name runs past pyuxc's 16 characters
        a name part (`TOO_MANY`, `BAD_ACCESS`, `NOT_SAME`, `NO_MORE`); `genapi.py` fails on
        any other name past 16. The asm names are unchanged. New in `DOS.UXI`:
        `ERR_WRITE_FAULT` (29) and `FIND_BUFFER_SIZE` (63). `FIND_ATTRIBUTES` is now
        `FIND_ATTR`, as in asm; only `UPDATE_FOUND` used it. `HEAP.UXI` drops its four
        `API_STR_*` CONSTs and calls `DOS.API_STR_*`. No asm. Every program keeps its size.
        Build 1.49 s with every program recompiled, the new baseline. Tests: `DOSAPI` ok
        0.7 s, `SHVARS` ok 0.5 s.
        The full suite after it failed 4 on the prompt step's column 0, not on 8b. `SHELL.OUT`
        and `SHSCREEN.OUT` were back at their committed text, dated 07:01 on 2026-10-18 while
        `/tests` was in `.gitignore`; `FILES.OUT` (`CMDSHELL.COM` 18864) and `SHREDIR.OUT`
        (the prompt on a new line after `INPUT`'s `? `) were never rewritten. All four
        rewritten and diffed: only the prompt moved. `FILES` ok 0.4 s, `SHELL` 0.5,
        `SHREDIR` 0.9, `SHSCREEN` 0.7.
     9. Docs batch (2026-10-17), no code, no build:
        - `tools/api.py`, so `docs/API.md`: `con_cursor` gives the screen's rows in r0L and
          columns in r0H on a get. `genapi.py` 0.21 s; `DOS.UXI` unchanged.
        - UXC-HELP topic POS: POS(2), POS(3), both errors. `MKHELP.PY` 0.20 s, 36 topics.
        - PLAN section 2: a table of `lib/` (five files, their namespaces), the generated
          `API_` block, dead-code stripping, the 64-BIND limit. Section 4: `con_cursor`.
          Section 10: the `lib/` row, the include search, pyuxc as a rebuild input. 6a: `lib/`.
        - UXCBASIC, by the doc-style agent: `docs/HANDOFF.md` rewritten to the current state,
          103 lines; the old 694 lines appended to `docs/HISTORY.md`. `UXCBASIC.PLAN.md`: the
          old layout lines (`examples/`, `disk/`, `DISK_FILEIO.UXI`, `BANK.UXI`, `CONSOLE.UXI`,
          `compare.py`). `pyuxc/README.md` rewritten as a reference, 155 lines. `CLAUDE.md`'s
          line counts.
        - Fixed in the docs step after break (2026-10-18), by the doc-style agent, each
          example compiled: UXC-HELP "What UXCBASIC is", "Using this help" (no X16 viewer
          here), "Compiling" (was "Compiling from UXCEDIT", now pyuxc's command line and
          result line), "Including files", "Files" and its four sections (6502DOS paths and
          handles, 8 SFT entries, two `handle_io` traps); `UXCBASIC.PLAN.md` section 3 (the
          pyuxc layout, `tests.py`, `RUNUXCTESTS.BAT`).
        - Still stale: `UXCBASIC.PLAN.md` lines 3 to 6 and 13 (UXC.PRG, UXCEDIT, "Unix-style
          X16", PETSCII), sections 4 and 5 (`run.py`, UXCEDIT), section 3's `#DEFINE UXC.*`
          and `.LST` lines (pyuxc has neither). `MKHELP.PY`'s docstring names
          `src/UXC.HELP.BASL`, which is only in `attic/gpc`.
     - Names follow ECMA-48 (CUU, CUD, CUF, CUB, CUP, ED, EL, SGR).
     - The user, 2026-10-17: the ANSI string CONSTs go in `NAMESPACE CONS`, as the key codes are
       in `NAMESPACE KEYS` (`lib/KEYS.UXI`). VIEW then writes `CONS.SGR_REVERSE$`.
     - Not chosen: escapes in plain strings (clash with paths such as `"C:\DOS\HELP.TXT"`),
       `$` codes (clash with `PROMPT$`), and named escapes like `/x(CUD 4)`.
   - Done (2026-10-18): the shell prompt starts in column 0. `PRINT_PROMPT` calls
     `START_LINE` (`CMDSHELL.UXB`), which prints a new line when `POS(0) > 0`;
     `REPORT_ERROR` calls it too. No asm. `CMDSHELL.COM` 18854 to 18864 bytes (+10;
     the check inline in both places was 18871). Build 972 ms, the new baseline.
     Goldens rewritten and diffed: `SHELL` (`PRINT "A";`, then the prompt on the next
     line), `SHSCREEN` (after `LOCATE 29,79` and `LOCATE 5,6` the prompt moves to a new
     line). Tests: `SHELL` ok 0.4 s, `SHVARS` 0.6, `SHRUN` 0.7, `SHSCREEN` 0.6, `SHBOOT`
     0.4. PLAN section 8 has it.
   - Bug, to do (the user, 2026-10-18): `VIEW.COM` must eat the keyboard queue between Up and
     Down arrow moves.
   - 7i4 `WHERE` done 2026-10-18: `src/cbin/WHERE.UXB`, `WHERE name [SILENT]`, for the
     command line and scripts. The user's choices: the first match only, the one the shell
     runs; a name with no extension tries `.CBIN`, `.COM`, `.CMD`; `*` or `?` names nothing.
     The look-up copies the shell's `FIND_PROGRAM`, but a match in the current directory is
     printed after the drive and the current directory: `C:\ARGS.COM`. Aliases and the
     statements are not looked up. `P1$` is the path, empty when not found. `File not found`
     exit 1, `Required parameter missing` exit 2. `WHERE.CBI` 3160 bytes. Build 884 ms, the new
     baseline. `tests/WHERE.IN` new; `WHERE` ok 1.1 s. `TREE` golden gains `WHERE.CBI` in
     `\DOS`; `TREE` ok 1.1 s, `CMDLETS` ok 1.7 s. Owed to the doc batch: the `HELP.TXT` topic
     `WHERE` (`(Command line or Script)`), PLAN section 8 entry, section 11 7i4 no longer put
     off. Steps since the full suite: 2.
   - `GREP` done 2026-10-18: `src/dos/GREP.UXB`, `GREP [-i] [-n] [-v] [-c] pattern [file]`,
     for the command line. The user's choices: a small regex (`^` `$` `.` `*` `[a-z]` `[^...]`),
     the four switches, one file or handle 0. `\` before a letter or a digit is a plain `\`,
     so `C:\DOS` matches itself. The pattern compiles to atoms, each a list of ranges; the
     matcher steps a list of states over the line, with no backtracking. A line over 512
     characters is taken as two or more lines. Exit code 0 when a line is written or counted,
     1 when none is, 2 on an error. Trap: a name part is 16 characters at most (`NAME TOO
     LONG`). `GREP.COM` 5046 bytes. Build 1206 ms, the new baseline. `tests/GREP.IN` new;
     `GREP` ok 1.6 s. `TREE` golden gains `GREP.COM`; `TREE` ok 1.1 s. Owed to the doc
     batch: the `HELP.TXT` topic `GREP` (`(Command line)`), PLAN sections 8 and 11. Steps
     since the full suite: 3.
   - Doc batch done 2026-10-18: `HELP.TXT` topics `WHERE` `(Command line or Script)`, after
     `UPTIME`, and `GREP` `(Command line only)`, after `TAIL`; the `HELP` topic names `WHERE`
     with the commandlets that work at the prompt and in a script. Every line is 80 at most.
     PLAN section 8 entries for `GREP` and `WHERE` after `TAIL`; section 11 step 7i: 7i4 is no
     longer put off, and `GREP` follows `TAIL`. No docs are owed. Build 642 ms, the new
     baseline. `CMDLETS` failed on the `HELP` list (gains `WHERE` and `GREP`), as expected;
     updated, `CMDLETS` ok 1.7 s. Steps since the full suite: 4.
   - `XCOPY` done 2026-10-18: `src/dos/XCOPY.UXB`, `XCOPY source [target] [-s] [-e] [-p] [-l]
     [-y]`, for the command line. The user's choices: all five switches; a target file that
     exists asks `Overwrite path (Y/N/A)?`, `-y` does not ask; a missing target is made with
     the directories above it; the source is a directory or a directory and a pattern, the
     pattern used at every level; a target in the source refuses; the MS-DOS exit codes 0 1 2
     4 5. `-p`'s N skips the file, as in MS-DOS; Esc at a question stops with exit code 2.
     Ctrl+C ends it with exit code 0, as any program. `-e` takes `-s` with it. Hidden and
     system names are skipped. The walk is `TREE`'s, with the find state saved a level. The
     roots are made full by `CHDIR` and `GETCWD`; the guard compares them, and on a refusal
     the directories made for the target are removed. The target file is checked by an open,
     not `DOS.EXISTS`, which would end the search. `XCOPY.COM` 7137 bytes. Build 949 ms, the
     new baseline. Trap: `\X` in a test line is x16emu's hex escape, so `Q:\X` is typed as
     `Q:` and a byte. A `--update` run lasts 2 s, so the test is split: `tests/XCOPY.IN` (the
     errors, plain copies, the questions) ok 1.3 s, `tests/XCOPYS.IN` (`-s`, `-e`, `-l`) ok
     1.1 s. `TREE` failed on `XCOPY.COM` in `\DOS`, as expected; updated, ok 1.3 s. Owed to the
     doc batch: the `HELP.TXT` topic `XCOPY` (`(Command line only)`), the `CMDLETS` golden's
     `HELP` list after it, PLAN sections 8 and 11. Steps since the full suite: 5.
   - Tab completion in the shell (the user, 2026-10-18): the ROM hook and the shell, files and
     commands, Tab cycles as in cmd.exe and Shift+Tab goes back. Two steps.
     1. ROM hook, done 2026-10-18. `api_con_line`: buffer byte 1 is the length of the text kept
        from offset 2, which is shown and edited, as the MS-DOS 0Ah template. Tab ends the line
        with no echo. Returns the end key in A ($0D or $09) and `kbd_mods` in X. A file on
        handle 0 still reads from offset 2. The monitor clears byte 1 and calls again on Tab.
        `DOS.UXI`: `CON_LINE` clears the line and calls again on Tab; new `FUNCT CON_EDIT(LINE)`
        keeps the text and returns the end key, and sets `CON_EDIT_MODS`. ROM +35 bytes, counted
        by hand: `RODATA` ends at `$EDCE`, 4608 bytes free below `$FFCF`. `CMDSHELL.COM` and
        `DOSAPI.COM` +25 (the `CON_LINE` loop). Build 3214 ms: `DOS.UXI` changed, so every
        program recompiled; the baseline stays 949 ms. Tests: `SHVARS` ok 0.8 s, `ANSI` ok
        0.4 s, `FILES` failed on the two sizes, as expected; updated, ok 0.4 s; `DIRS` ok 0.8 s.
        No test types a Tab yet: step 2 adds them (`\X09` in a `.IN` line). Shift+Tab cannot be
        typed by x16emu -bas. Steps since the full suite: 6.
     2. The shell: on Tab, `CON_EDIT` at the prompt, complete the last word. A file or
        directory name, `\` after a directory; the first word also built-ins and `.COM`/`.CMD`
        on PATH$. Done 2026-10-18, see 2b. Design: save `POS(0)` after the prompt; `DO WHILE
        DOS.CON_EDIT(LINE_TEXT) = 9`; redraw by locating the row and column of the prompt end,
        spaces over the old text, locate again; the match list is the built-ins (first word, no
        directory part, prefix compared with `UCASE$`), then `FINDFIRST` of the stem + `*`
        (+ `.*` when the name part has no dot), then `.COM`/`.CMD` on PATH$ (first word).
        Shift+Tab is `CON_EDIT_MODS AND 1`.
     1b. UXCBASIC `UCASE$` and `LCASE$`, done 2026-10-18, asm approved. `R_CASE` 54 bytes,
        `T_UCASE`/`T_LCASE` 12 bytes a call; about 28 cycles a letter. A literal is folded by
        the compiler. The 3 new records pushed `R_RELEM` and `R_RMAX` past id 255, which a
        fixup byte cannot hold: new fixup kind `F_REC_HI` (6), record <arg> + 256, in
        `MACROS.ASM`, `MKTPL.PY`, `uxc_defs.py`, `uxc_code.py`. Help topic and PLAN done.
        Build 3087 ms (templates changed, all recompiled). Tests: `CASE` (new) ok 0.9 s,
        `RECORD3` ok 0.8 s, `RECSTR` failed 0.8 s on a step 1 bug, fixed in 1c.
     1c. Step 1 bugs, fixed 2026-10-18, asm approved. `S_CHRIN` (`tpl/UXDOS/SYS.ASM`) called
        `con_line` with byte 1 left from the last line, so the second `INPUT` line started
        with the first one's text. On Tab, `CON_LINE`'s loop and the monitor called again, and
        the kept text showed twice: `INPUT A$` with `ab` Tab `c` showed `? ababc`. Fix: new
        API call 49 `con_edit` (`$03D3`, `api_con_edit` in `console.s`) has the step 1
        contract; `con_line` clears byte 1 and drops Tab, as before step 1. The two share the
        body; `con_end_key` (1 byte of RAM) is `$09` for `con_edit` and `$0D` for `con_line`,
        and the compare with Enter comes first. The monitor and `DOS.CON_LINE` are back to their
        pre-step-1 code; `DOS.CON_EDIT` calls `API_CON_EDIT`. ROM +10 bytes over step 1:
        `RODATA` ends at `$EDD8`, 4598 bytes free below `$FFCF`. `CMDSHELL.COM` 19179 and
        `DOSAPI.COM` 8562, 25 less each. Build 2903 ms. Tests: `RECSTR` ok 0.8 s, `MONITOR`
        ok 0.7 s, `ASK` ok 0.7 s, `SHVARS` ok 0.9 s, `FILES` failed on the two sizes, as
        expected; updated, ok 0.4 s, and the golden equals HEAD again; `DOSAPI` ok 0.9 s,
        `INPUT2` ok 0.8 s. A throwaway shell test of `INPUT` with Tab showed `? abc`.
        Owed to the doc batch: PLAN's `con_line` row (line 261) and a `con_edit` row.
        Full suite, the 7th step: shell 47 tests, 0 failed, 33.2 s; UXCBASIC 185 tests, 0
        failed, 48 s; none past 5 s.
     2b. Shell Tab completion, done 2026-10-18 (UXCBASIC only). `CMDSHELL.UXB`: the prompt
        reads with `DOS.CON_EDIT` until Enter; each Tab runs `COMPLETE_WORD`. It clears the
        line from the screen (locate the prompt end, spaces, locate again; `PROMPT_COLUMN` is
        `POS(0)` after the prompt), then puts match `COMPLETE_INDEX` of the last word in its
        place. `FIND_MATCH` counts the matches in order: the names of `BUILTIN_NAMES$` (a
        first word with no directory part and no dot, `UCASE$` prefix), then `FINDFIRST` of
        the stem + `*` (+ `.*` with no dot in the name part), with directories and a `\` on
        each, names starting with `.` left out, then `*.COM` and `*.CMD` in each directory of
        PATH$ for a first word, shown without the extension. Shift+Tab goes back; both wrap.
        A line Tab did not leave (`COMPLETE_TEXT`) starts again. `START_PATH` and
        `NEXT_DIRECTORY` walk PATH$, for `FIND_PROGRAM` too. Trap: a UXCBASIC name is at most
        16 characters (`NAME TOO LONG`). CMDSHELL passed 4096 fixups (`TOO MANY FIXUPS`):
        pyuxc `K_FIX_BANKS` 4 to 8, `K_FX_MAX` 8192, UXCBASIC PLAN line 405 done.
        `CMDSHELL.COM` 21024, +1845: built-ins 506 (the list 208), PATH programs 202. The
        CONST used in place, not copied to `LEFT_TEXT`, saved 17 bytes and a 208-byte copy a
        match; the `MID$` prefix form and a `FOR` redraw were bigger. Builds 3007 ms (the
        compiler changed, all recompiled), 1049 ms. Tests: `SHTAB` (new: files, a directory
        argument, lower case, built-ins cycling and wrapping, typing after Tab, two
        directories, no match, PATH$) ok 0.7 s; `SHRUN` ok 0.9 s, `SHELL` ok 0.5 s, `FILES`
        failed on the size, as expected; updated, ok 0.4 s; `DIRS` ok 0.8 s, `DISK` ok
        0.5 s, `CMDLETS` ok 1.7 s, `TREE` ok 1.1 s. x16emu -bas cannot type Shift+Tab, so no
        test covers it. Owed to the doc batch: the shell's Tab in `HELP.TXT` and PLAN
        section 8. Steps since the full suite: 1.
   - Command history in the shell (the user, 2026-10-18): the last 8 lines, Up and Down. The
     lines live in VARBANK system strings 13 to 20 (`HEAP.SYS_STRINGS_SET` and `_GET`), 13 the
     newest; on Enter 19 to 20 down to 13 to 14 move, then the line goes to 13. An empty line
     or a repeat of the newest is not kept. Two steps.
     1. `con_edit` ends on an extended key, done 2026-10-18, asm approved. `api_con_edit`
        returns as `con_getkey` does: A = $0D, $09 or 0 for an extended key; X = the scan
        code, 0 for Enter and Tab; Y = `kbd_mods`. `con_line` still drops the extended keys
        (`con_end_key` = $0D). The scan code rides in X through the tail. ROM +12 bytes,
        counted by hand. `DOS.UXI`: new `REG_AX AS UWORD AT $030C` (REG_X * 256 + REG_A);
        `CON_EDIT` returns `REG_AX`, a UWORD as `WAITKEY()` gives it (`KEYS.KEY_UP` and so
        on), and `CON_EDIT_MODS = REG_Y`. `REG_AX` in place of `REG_X * 256 + REG_A` saved
        32 bytes. `tools/api.py` contract updated; `docs/API.md` regenerated. `CMDSHELL.COM`
        21031, +7 (the UWORD compare with 9). Builds 3171 ms, 2811 ms (`DOS.UXI` changed,
        all recompiled). Tests: `SHTAB` ok 0.6 s, `SHELL` ok 0.5 s, `FILES` failed on the
        size, as expected; updated, ok 0.4 s. No test types an extended key. Steps since the
        full suite: 2.
     2. The shell, done 2026-10-18. The slots are a ring, not a shift: `HISTORY_NEXT` (0 to
        7) is the slot the next line goes to, and `HISTORY_SLOT(BACK)` gives the descriptor
        BACK lines before it (1 the newest). `HISTORY_BACK` counts the lines Up went back;
        Down past the newest gives an empty line. The prompt loop: `KEY_TYPED =
        DOS.CON_EDIT(LINE_TEXT)`; 13 ends it; any other key runs `CLEAR_LINE` (the redraw
        taken out of `COMPLETE_WORD`), then 9 runs `COMPLETE_WORD` and the rest `RECALL_LINE`,
        which acts on Up and Down only. `KEEP_LINE` after the loop. Trap: `#INCLUDE
        "KEYS.UXI"` stops the compile with TOO MANY NAMES (`K_SY_MAX` 1008), so the shell has
        its own `KEY_UP` $4800 and `KEY_DOWN` $5000. The shell is near that limit.
        `CMDSHELL.COM` 21459, +428. Builds 721 ms (NAME TOO LONG), 860 ms (TOO MANY NAMES),
        1082 ms. Tests: `SHTAB` ok 0.7 s, `SHELL` ok 0.5 s, `FILES` failed on the size, as
        expected; updated, ok 0.4 s. No test types an arrow. Steps since the full suite: 3.
        Option, its own step: a pasted 0 takes the next queued byte as its scan code (about
        10 bytes of asm), so a test could type the arrows. Owed to the doc batch: Up and Down
        in `HELP.TXT` and PLAN section 8.
   - To do, commands the user listed (2026-10-17). None is in PLAN section 11 yet; each needs a
     step and a talk with the user first.
     - Search and text: `FIND` (text in files), `SORT`, `GREP` (done), `HEAD` (first n lines), `TAIL` (last n lines), `WC` (line, word
       and byte counts). `FC` (text compare) and `COMP` (binary compare) are for version 2.0.
     - Files: `XCOPY` (done), `MOVE`, `MORE` (paged display), `ATTRIB`, `TREE`. The
       shell already has `COPY`, `RENAME` or `REN`, and `DELETE` or `DEL`.
     - System: `TIME`, `DATE`, `UPTIME`.
     - Settings (the user, 2026-10-28): a `.SCOM` program, `src/scom/`, that reads and writes
       a key of `C:\6502DOS.REG` with `reg_get` (call 55) and `reg_set` (call 56). Its name,
       one program or two (read, write), and its syntax are to settle with the user.
     - Paths: `PUSH` saves the current path, and `POP` loads it back (the user, 2026-10-17).
     - The API calls `attrib` (8) and `filetime` (9) go to `api_bad`: `ATTRIB` needs asm
       first.
     - Clock, the user's order (2026-10-18), asm approved. Steps:
       1. Done 2026-10-18, the clock calls. `src/asm/clock.s`: `getdate`, `setdate`,
          `gettime` and `settime` (33 to 36) on the MCP7940N, I2C device `$6F`, years 2000 to
          2099. A read takes three registers, then the first again, and starts over when it
          changed. `getdate` works out the weekday from the date (Sakamoto, checked against
          Python for every day of 2000 to 2099). `setdate` checks the days of each month and
          February 29, and writes the weekday with VBATEN. `settime` writes the seconds as 0
          first, then the minutes, the hours and the seconds with ST. `i2c_write_byte` is new
          in `src/asm/i2c.s`. `tools/api.py` marks the four calls written. `lib/DOS.UXI`:
          `GETDATE`, `SETDATE`, `GETTIME`, `SETTIME`, `TICKS_LONG` (all 32 bits) and the
          variables `YEAR`, `MONTH`, `DAY`, `WEEKDAY`, `HOURS`, `MINUTES`, `SECONDS` and
          `TICK_COUNT`, 12 bytes of RAM in each program. ROM +353 bytes: `clock.s` 289 of
          code and 31 of tables, `i2c_write_byte` 33; KERNELRAM +3, to `$06BC`. CODE and
          RODATA end at `$EDAB`. No other program changed size. Build 2566 ms, all programs
          compiled, the new baseline. New test `CLOCK`; golden `FILES` gains `CLOCK.COM`.
          Tests: `CLOCK` ok 0.4 s, `DOSAPI` 0.6, `FILES` 0.4, `SHFILES` 0.6, `DIRS` 0.8,
          `SHELL` 0.5. The tests boot x16emu without `-rtc`.
       2. Done 2026-10-18, the commandlets `C:\DOS\DATE.CBIN`, `TIME.CBIN` and
          `UPTIME.CBIN`, from `src/cbin/DATE.UXB`, `TIME.UXB` and `UPTIME.UXB`, on
          `CBIN.UXI` as `DISKFREE` is. Not shell built-ins (the user, 2026-10-18). ISO, 24
          hours. `DATE [yyyy-m-d] [SILENT]` prints `Sun 2026-10-18`; P1$ `2026-10-18`, P2$
          `Sun`, P3$ to P5$ the year, month and day. `TIME [h:mm[:ss]] [SILENT]` prints
          `13:45:07`; P1$ `13:45:07`, P2$ to P4$ the hours, minutes and seconds. Each number
          of a time is 1 or 2 digits, the seconds 0 when left out. With an argument they set
          the clock, print nothing and read it back into the P$. A bad argument prints
          `Invalid date` or `Invalid time` unless SILENT, sets P1$ to "" and gives exit code
          1. `UPTIME [SILENT]` prints `0 days 00:00:03`; P1$ the seconds since boot, P2$ the
          days, P3$ `00:00:03`. VSYNCs times 21 over 1250, in two parts so the product stays
          in 32 bits. Sizes: `DATE` 2897 bytes, `TIME` 2698, `UPTIME` 2968. CMDSHELL
          unchanged. Build 935 ms, the 3 compiled, the new baseline. Test `CLOCKCMD` ok 2.0
          s, then 1.2 s. Trap: the emulator's RTC runs on host time, so the test reads the
          time back only straight after a set.
       3. Done 2026-10-18, the docs batch, no code. PLAN: `DATE` and `TIME` out of the
          shell's statements and 7h; the commandlets list and their text in section 8; 7i6;
          the RTC under the drivers; `HEAP.SYS_STRINGS_GET`, not `DOS.`. UXCBASIC.PLAN: the
          power-of-2 rule of `ex_power`. `HELP.TXT`: topics `DATE`, `TIME` and `UPTIME`,
          each `(Command line or Script)`. Build 523 ms, the new baseline. Test `CMDLETS`
          ok 2.0 s, its golden gains the 3 topics in the `HELP` list.
   - `TREE` done 2026-10-18: `C:\DOS\TREE.COM` from `src/dos/TREE.UXB`, for the command line,
     no P$ and no SILENT (the user, 2026-10-18). `TREE [d:][path] [-F]` draws a tree, the
     layout the user gave (2026-10-18): a blank line, `ROOT` or the start path, then one line a
     directory, depth first, `" +- "` and the name, 4 columns in a level. A `" |  "` bar runs
     down past the lines of a directory that has a later directory beside it; the last one is
     `" +- "` too. `-F` (or `-f`) lists each directory's files under its line, 4 columns in,
     after a bar when it has a directory, then a line of the bars alone (trailing spaces). A
     start with no directories prints `No sub-directories exist`. The path may be relative or
     hold `..`: `CHDIR` checks it, `GETCWD` gives it from the root, and the old directory
     comes back. UXCBASIC has no recursion, so `STATES` keeps the 21 bytes before `FIND_ATTR`
     of each level's find buffer, 32 levels, and `FINDNEXT` resumes from them. Each directory
     costs a look-ahead scan to the next directory beside it, for the bar, and the resume
     scans that stretch again; `-F` adds a scan for a sub-directory and one for the files. A
     directory 32 levels down, or whose path passes 237 characters, is listed, not entered.
     Errors, exit code 1: `Invalid drive`, `Invalid path` (a file too), `Invalid switch`,
     `Too many parameters`; a read error prints its message, exit code 2. `TREE.COM` 3595
     bytes; RAM 672 of states, 32 of path lengths, 5 strings of 255. ROM and shell: none.
     Build 785 ms, the new baseline. `TREE` ok 1.0 s; `DISK` 0.5 and `FILES` 0.4 ok, no golden
     change. Traps: a number DIMed in a SUB keeps its value from the last call, only a string
     is cleared, so `LIST_FILES` sets `ANY_FILE = 0`; a name over 16 characters is an error
     (`NAME TOO LONG`); a one-line `IF` takes no `ELSE`. Owed to the doc batch: the
     `HELP.TXT` topic `TREE` (it changes the `CMDLETS` golden's `HELP` list), PLAN section 8
     and 11.
   - `MORE` done 2026-10-18: `C:\DOS\MORE.COM` from `src/dos/MORE.UXB`, for the command line,
     not for scripts (the user). `MORE [file]` reads the file, or handle 0 with no file, in
     512-byte blocks and writes runs of it with `WRITE 1`. After the screen's rows less 1
     (`CONS.SCREEN_ROWS() - 1`, 29) it prints `-- More --` on the last row, waits on
     `WAITKEY()` (the keyboard, not handle 0, so it works after a `|`), then `POS(0) = 0` and
     `Esc[K` clear the prompt. The prompt shows only when another byte follows. Rows are counted
     as `console.s` writes them: CR ends a line, an LF right after a CR does nothing, an LF
     alone moves a row, the 80th column wraps, a tab goes to the next multiple of 8, BS back a
     column, FF clears (count 0), BEL and $0F nothing; each escape sequence byte counts as a
     column. Ctrl+Z ends the text. Before each read, `IOCTL_IN_STATUS` 0 ends it: a read of
     `CON` waits for keys, so `MORE` alone at the prompt prints nothing. A second name: `Too
     many parameters`, exit 1. Open fails: `DOS.ERRMSG`, exit 2. Any key goes on; there is no
     Q. `MORE.COM` 2131 bytes; RAM 512 buffer, 255 name, 12 of numbers. ROM and shell: none.
     Build 771 ms, the new baseline. New test `MORE` (`tests/MORE.IN`): a missing file, two
     names, `README.TXT` (no prompt), `LONG.TXT` and `LIST DOCS\LONG.TXT | MORE` (29 lines,
     the prompt, key `x`, lines 30 to 50; the `x` line's CR gives the shell an empty line);
     checked by hand. `MORE` ok 0.7 s; `DISK` 0.4 and `FILES` 0.4 ok, no golden change. Owed
     to the doc batch: the `HELP.TXT` topic `MORE`, PLAN section 8 and 11.
   - `HEAD` done 2026-10-18: `C:\DOS\HEAD.COM` from `src/dos/HEAD.UXB`, for the command line,
     no P$ and no SILENT (the user, 2026-10-18). `HEAD [-n count] [file]`, Unix form, count 0
     to 65535, 10 when left out (the user). No file reads handle 0, with the `IOCTL_IN_STATUS`
     check of `MORE`. A CR, an LF, or CR LF ends a line; the first byte after the last line end
     stops it, so the LF of a CR LF is written. Ctrl+Z ends the text. `-n` or `-N`. Errors, exit
     code 1: `Invalid switch`, `Required parameter missing` (`-n` alone), `Invalid parameter`
     (not digits, or past 65535), `Too many parameters`; open fails: `DOS.ERRMSG`, exit 2. The
     count is built digit by digit with an overflow check, 248 bytes less than `LVAL`.
     `HEAD.COM` 2583 bytes; RAM 512 buffer, 2 strings of 255, 13 of numbers. ROM and shell:
     none. Build 724 ms, the new baseline. New test `HEAD` (`tests/HEAD.IN`): the errors,
     `README.TXT`, `LONG.TXT` (10 lines), `-n 3`, `-n 0`, `LIST ... | HEAD -N 2`; checked by
     hand. `HEAD` ok 0.9 s, `MORE` 0.7 ok. Next: `TAIL`, the same form. Owed to the doc batch:
     the `HELP.TXT` topic `HEAD`, PLAN section 8 and 11.
   - `TAIL` done 2026-10-18: `C:\DOS\TAIL.COM` from `src/dos/TAIL.UXB`, the form, switches,
     errors and exit codes of `HEAD`. A pipe and `FROM` give handle 0 a file, so `TAIL` seeks:
     it takes the start (seek from the position) and the end (seek from the end), reads back
     from the end in blocks of 512 until count line ends, then seeks to the byte after and
     copies forward up to a Ctrl+Z or the end. A device stays at 0, so start = end gives no
     text, and `TAIL` alone at the prompt prints nothing. A line end in the last byte of the
     text ends no line before it; the CR of a CR LF is no line end of its own; a Ctrl+Z met
     on the way back resets the count. The scan reads only the tail, so a Ctrl+Z before it is
     not seen. Positions are word pairs with a hand borrow: a `ULONG` form was 4274 bytes,
     830 more. `TAIL.COM` 3444 bytes; RAM 512 buffer, 2 strings of 255, 22 of numbers. ROM and
     shell: none. Build 792 ms, the new baseline. New test `TAIL` (`tests/TAIL.IN`): the
     errors, `README.TXT`, `LONG.TXT` (10), `-n 3`, `-n 0`, `-n 60`, `LIST ... | TAIL -N 2`,
     a CR LF file by `PRINT TO`/`APPEND` with `FROM`, `TAIL` alone; checked by hand. No Ctrl+Z
     test: the shell has no `CHR$`. `TAIL` ok 1.2 s. Owed to the doc batch: the `HELP.TXT`
     topic `TAIL`, PLAN section 8 and 11.
   - Doc batch done 2026-10-18: `HELP.TXT` topics `TREE`, `MORE`, `HEAD`, `TAIL`, each
     `(Command line only)`. PLAN section 8 entries for the four after `VIEW`; section 11 step
     7i names `VIEW`, `TREE`, `MORE`, `HEAD`, `TAIL` as the DOS utilities after it. Four
     `HELP.TXT` lines past 80 characters, cut by `HELP`, are split in two: the `P1$` line of
     `DATE`, the seconds line of `TIME`, and the count lines of `HEAD` and `TAIL`. Every line
     is now 80 at most. Build 743 ms, the new baseline. Goldens changed: `CMDLETS` (the `HELP`
     list gains `TREE MORE HEAD TAIL`) and `TREE` (`-F` lists `HEAD.COM`, `MORE.COM`,
     `TAIL.COM` in `\DOS`; `MORE.COM` was missing since the `MORE` step). Full suite: `TREE`
     failed on that; updated, `TREE` ok 1.3 s.
     Trap: `tests.py` stops reading at the first byte that departs from the golden, so a
     stale golden shows output cut mid-line, as if the program hung.
   - `TREE` switch `-F` done 2026-10-18: the user's rule, switches start with `-`, never `/`.
     `TREE.UXB` tests the first character for `-`; `TREE.COM` 3595 bytes, no change. `-F`
     in `TREE.UXB`, `HELP.TXT`, PLAN section 8 and `tests/TREE.IN` (`-F`, `-f`, `-X`). Build
     744 ms. `TREE` ok 1.1 s, `CMDLETS` ok 1.6 s. Steps since the full suite: 1.
   - `HELP.TXT`: the user marks each topic as for scripts, the command line, or both
     (2026-10-17).
   - Done: `PROMPT$` `$` codes (see State). No `$T`, `$D`, `$V`, `$H` or `$E`. `HELP.TXT` has
     no `PROMPT$` topic.
   - Long file names are needed (the user, 2026-10-16). Talk the design over with the user
     before a step goes into PLAN section 11. PLAN section 5 has the target: 32 characters a
     name, 255 a path.
     - The user's choice (2026-10-18): take the x16-rom FAT32 library (X16Community/x16-rom,
       `fat32/fat32.s`, master `fbe32a6`, Frank van den Hoef and Michael Steil, 2-clause BSD)
       for its testing; it replaces `fat.s`. The limits stay 32 and 255. Not started: the
       open questions below go to the user first. `src/asm/sdcard.s` is already a port of its
       `sdcard.s`, with the notice.
     - Measured with our ca65 against stubs: `fat32.s` code 7977 bytes, of it 483 the 65816
       `fat32_read_long` and `fat32_write_long`; `match.s` 453 (CMDR-DOS policy: ISO-8859-15,
       `*` ends a part, `,` refused). BSS 1199 bytes, of it `lfn_buf` 640 (20 entries);
       `fat32_dirent` 278 (name 256). Zero page 8 bytes, and the KERNAL's `krn_ptr1` (2) and
       `bank_save` (1). Our `fat.o` is 3563 bytes.
     - What it does: `read_dirent` collects LFN entries into `lfn_buf` with index and checksum
       checks, and falls back to the 8.3 name with the case flags of byte 12. Every create
       writes an LFN, even for an 8.3 name; the 8.3 alias is 8 hex digits of the entry's LBA,
       `~`, its slot, `~`, so no `~1` search. `delete_entry` marks the LFN entries too. Rename
       is create, then delete. One shared `sector_buffer`; `FAT32_CONTEXTS` 4 (8 fit in the
       256-byte limit). The cwd is per volume; `fat32_walk_tree` gives the names up to the
       root. Paths are Unix: `/`, no drive. Free space reads the FSInfo count.
       `mount` needs an MBR partition of type $0B or $0C and 2 FATs: `mksd.py` images pass.
       Its BSS sits in RAM bank 0; `x16_banked_copy` selects `bank_save` for a buffer at
       `$A000-$BFFF` and goes back to bank 0.
     - Trap: `add_lfn_entry` has no bound: an LFN of more entries than `lfn_buf` holds
       overwrites what follows. A smaller `lfn_buf` needs a check on the entry count.
     - Trap: ca65 V2.19 has no `.macpack longbranch` file here, and a cheap local label is not
       seen inside a macro (`jmi @stream_save`, `jcc @error`).
     - Draft layout: ROM bank 1 holds the library, its callbacks, a layer for our calls, and
       the SD driver. The gate already calls a routine in any ROM bank. RAM bank 0 holds the
       BSS and a 256-byte path buffer. Bank 0 drops `fat.s`.
     - The user's answers (2026-10-19): keep the case as typed on create; Windows wildcard
       rules; grow the find buffer from 63 bytes to about 84; keep the library's hex 8.3
       aliases. The asm of F1 to F7 is approved.
     - Steps: F1 two ROM banks and the far calls; F2 the library in bank 1, unused, with the
       callbacks and the SD glue (65816 code dropped); F3 reads on it (open, read, seek,
       close, exec load, findfirst, findnext); F4 writes (create, write, delete, rename,
       mkdir, rmdir, free space); F5 chdir and getcwd; F6 the 32/255 limits, LFN in `mksd.py`
       and `fatcheck.py`, new tests, the shell's 12-character pipe path; F7 delete `fat.s`,
       docs. Each step runs the tests of the code it touches.
     - Done, F1 (2026-10-19): `rom.cfg` links banks 0 and 1; `build/6502DOS.ROM` is 32768
       bytes. `src/asm/far.inc` holds `FARCALL target [, entry]` (6 bytes a call), `JSRFAR`
       and the IRQ entry and exit. `jsrfar` (bank 0, `gate.s`) and `jsrfar1` (bank 1,
       `bank1.s`) read the 3 bytes after the JSR, push the caller's bank and end in the gate's
       tail at `gate_far`; A, X, Y and C go in and out. About 140 cycles a call. No RAM, no
       zero page: they share `gate_a`, `gate_x` and `gate_vector` with the gate.
       - Trap, found in x16emu's source (`vp6502`): an interrupt's vector pull selects ROM
         bank 0, but `$01` reads the interrupted bank until written. So bank 0's vectors serve
         every interrupt. `irq_entry` saves A and the bank, `irq_exit` selects the bank and
         RTIs; both sit at `$FFA0` with the same 14 bytes in each bank, since a write to `$01`
         goes on at the next address in the new bank. `irq` and `nmi` in `boot.s` exit
         through `irq_exit`; a BRK drops the bank and goes to the monitor in bank 0. x16-rom's
         `__irq` does the same in RAM. Bank 1's own vectors point at its copy.
       - `bank1.s` holds `b1_probe` at `$C000` for the new test `FAR` (`tests/FAR.S`): it
         waits for an IRQ in bank 1, writes "B" through `FARCALL CHROUT, jsrfar1`, and returns
         `api_con_colour`'s A with carry set going in: A $05, X $5A, Y $A5, carry clear. F2
         puts the library's jump table at `$C000`: move the probe, or drop `FAR`.
       - Cost: bank 0 +74 bytes (`jsrfar` 49, `irq` and `nmi` 11, entry and exit 14), about
         4430 bytes free below `$FFA0`; bank 1 holds 96. An IRQ costs about 22 cycles more.
         RAM and zero page: none.
       - Build 1.14 s, the new ROM-only baseline. Tests: `FAR` ok 0.8 s, `MONITOR` 0.7 (has a
         BRK), `BOOT` 0.8, `SHBOOT` 1.0, `CLOCK` 0.9, `BREAK` 0.9, `SHELL` 1.1. Steps since the
         full suite: 4.
       - Docs owed: PLAN §3 (ROM banks, `jsrfar`, the vector-pull trap), §9 (the ROM layout);
         `mem.inc`'s `GATE_PAGE` comment names jsrfar and the IRQ vectors, which are not there.
       - Committed by the user.
     - Done, F2 (2026-10-19): the library in bank 1, linked, not called.
       - `src/asm/fat32.s`, `fat32_match.s`, `fat32_lib.inc`, `fat32_regs.inc`: copies of
         x16-rom `fat32.s`, `match.s`, `lib.inc`, `regs.inc` (master `fbe32a6`), made by
         `port_fat32.py` in the session scratchpad, from the upstream copy in the old session's
         `scratchpad/x16fat`. Each header names the changes and holds the BSD-2 text. Changes:
         code in `B1CODE`, variables in `FATBSS`; `fat32_read_long`, `fat32_write_long` and
         the MVN trampoline gone; the 2 long branches written out; `krn_ptr1` and `bank_save`
         imported at the top; `regs.inc` takes `mem.inc` and `ram_bank = RAM_BANK`.
       - `src/asm/fat32glue.s` (bank 1): the library's zero page (`fat32_bufptr`,
         `fat32_lfn_bufptr`, `fat32_ptr`, `fat32_ptr2`, `krn_ptr1`, 10 bytes); `bank_save` is
         kernel.s `saved_bank`; `fat32_size`, `fat32_dirent`, `fat32_errno`, `fat32_readonly`,
         `skip_mask`, `sector_lba`; `sdcard_read_sector` and `sdcard_write_sector` fill BLK_*
         and FARCALL `sd_input`/`sd_output` (now exported), carry flipped;
         `sdcard_set_fast_mode` does nothing; `to_lower` ASCII only. No `sdcard_init`: the
         library does not call it. Trap: `fat32_init` does not clear the glue's variables;
         the caller sets `fat32_readonly`. No library jump table: bank 0 calls by FARCALL.
       - RAM bank 0: `FATBSS` $A100-$A6CC (1485 bytes, rom.cfg `FATRAM` to $A7FF), the sector
         buffer `FATBUF` $A900-$AAFF (`FATBUFRAM`), past `KBD_QUEUE` at $A800. `mem.inc` has
         `FAT32_RAM` and `FAT32_BUFFER`.
       - Zero page: moved to KERNELRAM, from `fat.s` `path_len`, `path_index`, `path_drive`,
         `fcb_limit`, `sft_entry` (back to zero page or gone in F7), from `kernel.s`
         `io_refused`, `open_access`, `open_flags`, `open_create`. KERNELZP is full, $80-$FF.
         `fcb_name` and `free_next` cannot move: the find buffer copies `dpb` to `pos+1`, and
         `fat_entry` takes `free_next` and `cluster` by zero page address. KERNELRAM ends $06C5.
       - Cost: bank 0 CODE +35 bytes; 4445 bytes free below $FFA0. Bank 1 B1CODE 8050 bytes,
         8212 free below $FFA0.
       - Build 758 ms, the new baseline. Tests: `FAR` ok 0.6 s, `DISK` 0.4, `DIRS` 0.9,
         `FILES` 0.4, `HANDLES` 0.4, `WRITE` 0.6. The user stopped testing there (low tokens);
         then `SHELL` ok 0.9 s, `BOOT` 0.4, `SHBOOT` 0.5, `EXEC` 0.9 (build 1.93 s, rc 0).
         Steps since the full suite: 5.
       - Committed by the user (F1 and F2 in ab76f5e and 8fb9ae1).
     - F3 split: F3a open for reading, read, seek, close, exec load; F3b findfirst and
       findnext (the find buffer grows, `match.s` needs Windows `*` rules: today `*` ends the
       part, so `A*.TXT` matches `ABC.DOC`).
     - Done, F3a (2026-10-19), committed by the user as 7081af3 "Step 3". Build 756 ms:
       - New `src/asm/fat32dos.s` (bank 1): `lib_init` (`fat32_init`, `fat32_readonly` 1,
         `skip_mask` 0, `sector_lba` all $FF), `lib_open` (path at r0 in the caller's bank,
         read byte by byte with `path_char`; drive checks on fat.s's `DPB`; `\` to `/` into
         `lib_path`; `*` or `?` gives error 2; the library's cwd set from `DPB_CWD`; the
         directory part by `fat32_chdir`, error 3 when missing; returns A = the context,
         `file_size`, and `cluster` = context then 7 zeros for the SFT), `lib_read`,
         `lib_seek`, `lib_close` (context in A, RAM bank 0 selected), `errno_errors` table.
       - `fat32_regs.inc`: `FAT32_CONTEXTS` 8, `FAT32_VOLUMES` 1. `fat32.s` exports
         `fat32_cwd`. `mem.inc`: the `DPB_` fields moved there from fat.s; `SFT_LIB` = $01 in
         `SFT_FLAGS`, the context in `SFT_CLUSTER`. fat.s exports `DPB`, `current_drive`.
       - kernel.s: `open_common` sends access 0 (no create) to `lib_open`, flags `SFT_LIB`;
         `@refused` closes the context when no handle or SFT entry is free; `handle_io` sends
         `SFT_LIB` reads to `lib_io` (adds r1 to `SFT_POS`); `api_close` closes the context
         only when `SFT_REFS` reaches 0; `bank_return`. fat.s: `api_seek` keeps the context and
         calls `lib_seek`; `buf_flush` calls `lib_forget` after each write (sets `sector_lba`
         to $FF). exec.s: `lib_open`, `exec_read`, `exec_close` (`exec_file` in KERNELRAM);
         every failure after the open closes the file.
       - boot.s copies `SHELL_PATH` to `MONITOR_LINE` before `API_EXEC`: bank 1 cannot read
         ROM bank 0, where the path lies.
       - Bug fixed in `lib_io`: `cpx` in the add loop clobbered the carry, so `SFT_POS` went
         wrong (15 read as $03000F) and IOCTL status said end of file early (DUP failed).
         Now a straight add, 2 bytes shorter.
       - Trap: tools/tests.py stops at the first line that departs from the golden, and the
         "got" printed after that line is cut short. A cut-off line is not a bug; capture the
         whole output with `--update` on a copy.
       - Goldens updated (not committed; their own commit): `EXEC`, `HANDLES`, `DISK`. Only
         leftovers changed, none in a call's contract: X after a failed open or exec ($FF or
         7 to 0), A after a close (0 to 1).
       - Tests: `SHBOOT` ok 0.5 s, `EXEC` 0.7, `BOOT` 0.4, `HANDLES` 0.4, `FILES` 0.4, `DISK`
         0.4, `DIRS` 0.8, `WRITE` 0.7, `FAR` 0.4, `SHELL` 0.5, `DUP` 0.4, `SEEK` 0.4, `TAIL`
         1.2, `HEAD` 0.9, `GREP` 1.6, `SHSCRIPT` 0.8, `XCOPY` 1.3. Steps since the full suite:
         6; F3b is the 7th, so the full suite runs after it.
       - `lib_path` $A574, `lib_len` $A674, `lib_slash` $A675; `fat32_errno` $A792,
         `sector_lba` $A795. FATBSS $A100-$A798.
     - Done, F3b (2026-10-19), committed 1a12853 (code) and 1331cb4 (goldens). Build 1.54 s (7
       commandlet compiles), ROM only
       about 0.9 s, the new baseline:
       - findfirst and findnext on the library: `api_findfirst` and `api_findnext` live in
         `fat32dos.s`, bank 1; the gate calls them there (api_table holds the bank). fat.s lost
         its find code, `FIND_STATE` and the find-buffer order rule on its zero page (`dpb` to
         `pos+1`): `fcb_name` and `free_next` may move now.
       - Find buffer 63 to 83 bytes (`tools/api.py`): the search 0-40 (`FIND_PATTERN` 0, 33
         bytes, the name part ended by 0 and zero-filled; `FIND_SEARCH` 33, findfirst's A;
         `FIND_POS` 34, 7 bytes: cluster, sector in it, offset in `sector_buffer`), `FIND_ATTR`
         41, `FIND_TIME` 42, `FIND_DATE` 44, `FIND_SIZE` 46, `FIND_NAME` 50. A pattern over 32
         characters gives error 2. The volume label never matches ($08 dropped from the doc).
         find_put copies up to the end of the name only.
       - `fat32dos.s`: `lib_enter` (bank, path, context, chdir) shared by `lib_open` and
         `api_findfirst`; `lib_drop` closes and frees the context on a fault. `path_copy` sets
         `lib_wild` (bit 7: the name part holds `*` or `?`); a wildcard in a directory part
         gives error 3 (was 2) for open and find. The find buffer is built in `lib_path`
         (`lib_find`): the pattern copy runs forward, so it cannot overrun its source.
       - `fat32.s` adds `fat32_tell_dir` and `fat32_seek_dir` (import `fat32_dir_pos`, which
         fat32dos.s sets to `lib_find + FIND_POS`). `fat32_match.s` `match_name`: Windows
         rules: `*` any run, dots too, by one backtrack point (`star_pattern`, `star_name`);
         `?` one character; a trailing `.` or `.*` matches the end of a name with no dot.
         `*.` lists the names with no dot; `*` lists every name.
       - `DIR_` entry fields moved from fat.s to `mem.inc`. Monitor `MONITOR_FIND` is
         `MONITOR_OUT + $20` (an assert keeps it below `GATE_PAGE`).
       - LFN in `tools/mksd.py` (the user, 2026-10-19: commandlets named `.CBIN`): a name that
         is not 8.3, up to 32 characters, goes in as a long name as typed, with an alias
         `BASE~N.EXT`. build.py compiles commandlets to `build/DOS/NAME.CBIN`. Stale `.CBI`
         outputs in build/DOS must be deleted by hand once (done here). fatcheck.py already
         skips LFN entries.
       - `lib/DOS.UXI` `DIM FIND_BUFFER(FIND_BUFFER_SIZE)`. TREE and XCOPY `STATE_SIZE` 41,
         `STATES_SIZE` 1312: RAM +640 bytes each.
       - Cost: bank 0 CODE -164 bytes; bank 1 B1CODE +483 (end $E2FD, 7330 free below $FFA0);
         FATBSS +3 ($A100-$A79B).
       - Tests: `DISK` ok 0.5 s (DISK.IN dumps $1300-$1352), `DOSAPI` 0.9 (`FIND *` became
         `FIND *.`, `FIND \DOCS\*O*.TXT` added), `CWD` 0.5, `WRITE` 0.7, `MONITOR` 0.4, `DIRS`
         0.9, `TREE` 1.4, `XCOPY` 1.5, `XCOPYS` 1.3, `SHFILES` 0.7, `SHELL` 0.5, `FILES` 0.5,
         `SHTAB` 0.5, `WHERE` 1.2, `CMDLETS` 1.5.
       - Full suite (step 7), 34.7 s: 46 ok, 3 failed. Fixed, rerun: `TREE` ok 1.2 s (`.CBIN`
         names), `CLOCKCMD` ok 1.5 s (UPTIME 4 to 5 s: lookups through the library are
         slower). Still failing: `SHRUN`: `COPY ARGS.COM BIN\TOOL.CBIN` creates through fat.s,
         which cuts the name to `TOOL.CBI`, so `TOOL` is not found. F4 (create on the library)
         fixes it; the golden stays as it is.
       - Goldens updated (their own commit): `DISK`, `DOSAPI`, `FILES` (DOSAPI.COM size),
         `TREE`, `CLOCKCMD`. Test sources changed: `DISK.IN`, `DOSAPI.UXB`.
       - Steps since the full suite: 0.
       - Docs owed: API.md is generated; PLAN wildcard rules (§ names: `*` fills with `?`),
         the `.CBIN`/`.CBI` trap (PLAN line ~654), the 8.3-only line, §3, §9; NOTICE;
         `GATE_PAGE` comment.
     - F4 split (2026-10-20): the user's choice: a library create, mkdir or rename of a name
       that fits 8.3 gets that name, upper case, as its short name; a long name keeps the hex
       alias. So fat.s still finds every name the library makes, and the steps stay small: F4a
       create, write, close; F4b delete, rename, mkdir, rmdir, diskfree; F5 chdir, getcwd.
     - Done, F4a (2026-10-20), committed 493144d. Build 845 ms, ROM only:
       - Every file handle is the library's now. `lib_open` (bank 1) takes A = access and
         carry set to create with `create_attr` (masked to read only, hidden, system, archive);
         access 1 or 2 on a read-only file gives 5; a blank or wildcard name on create gives 3.
         kernel.s `open_common` sends every non-device open there; exec.s passes A = 0, carry
         clear. `api_close` closes every non-device through `lib_close`.
       - `lib_io` (bank 1, replaces the kernel's) takes Y = the SFT entry, X = 1 read or 0
         write, moves `SFT_POS`. `lib_write`: a position past the size first takes zeros
         (`fat32_write_byte`, a byte at a time); a full drive (errno 0) gives r1 short, carry
         clear; sets `SFT_FILE_SIZE` from the context. `errno_errors` maps errno 0 to 5.
       - Two sector buffers: the library's writes empty fat.s's (`buf_forget`: `buf_drive` =
         $FF after a create, a write, a close). fat.s `lib_forget` empties the library's only
         when it holds `BLK_SECTOR`, the sector just written: a blind empty would lose a file's
         data not yet written, since `save_sector_buffer` writes to `sector_lba`. It keeps carry:
         `buf_flush` returns the carry after it (bug found: fat.s reads failed after a write).
       - `fat32.s`: `fat32_create` takes A = the attributes; `fat32_close` sets the archive bit
         of a file written; `create_shortname` makes a name that fits 8.3 (no `+,;=[]~`, no
         byte under `!` or over `~`) its own short name, upper case, else the hex alias
         (`short_limit`, 1 byte). Upstream bug fixed: `fat32_write` looped to its start, so the
         `ror krn_ptr1` took a stale carry as the stream flag: an overwrite across a sector end
         repeated one byte. It loops to `fat32_write_again` now.
       - `fat32_readonly` 0: the library writes. fat.s lost `file_io`, `file_close`,
         `file_copy`, `cluster_at`, `walk`; kernel.s lost its `lib_io` and the `SFT_MODIFIED`
         store. `file_find` and `file_create` stay for delete and mkdir.
       - Trap until F4b: fat.s `DEL` marks only the 8.3 entry, so a file the library made
         leaves its long-name entries orphaned. The library skips them (checksum); fatcheck
         skips long-name entries.
       - Names the library creates keep the case as typed: `DIR` shows `out.txt`, `Mixed.Txt`.
       - Cost: bank 0 CODE -579 bytes (4947 free below $FFA0); bank 1 B1CODE +387 (end $E480,
         6943 free); FATBSS +7 ($A100-$A7A2); KERNELRAM -3.
       - Tests: `SHRUN` ok 0.9 s (fixed), `WRITE` 1.1, `DUP` 0.5, `SEEK` 0.5, `HANDLES` 0.4,
         `FILES` 0.4, `DOSAPI` 0.7, `DISK` 0.5, `DIRS` 1.0, `EXEC` 0.7, `SHFILES` 0.8,
         `SHREDIR` 1.3, `SHSCRIPT` 1.1, `SHVARS` 0.8, `XCOPY` 1.7, `XCOPYS` 1.2, `TARGET` 0.5,
         `CLOCK` 0.4, `TED` 1.1, `SHELL` 0.5, `BOOT` 0.4, `SHBOOT` 0.5, `CMDLETS` 1.5, `WHERE`
         1.1, `TREE` 1.3, `GREP` 1.7, `HEAD` 1.0, `TAIL` 1.3, `MORE` 0.9, `VIEW` 1.0. No golden
         changed. fatcheck after creates, a long name, a mkdir and a DEL: no problems.
       - Steps since the full suite: 1.
       - Docs owed, added: PLAN on the short-name rule and the case kept on create.
     - Done, F4b (2026-10-20), committed b6bb965. Build 713 ms, ROM only:
       - `api_delete`, `api_rename`, `api_mkdir`, `api_rmdir`, `api_diskfree` live in
         `fat32dos.s`, bank 1, on the library. fat.s reads only now: it lost delete, rename,
         mkdir, rmdir, diskfree, `file_find`, `file_create`, `dir_make`, `dir_slot`,
         `buf_flush`, `buf_claim`, `lib_forget`, the cluster allocation and freeing, and the
         variables `free_next`, `buf_dirty`, `writing`, `free_pass`, `entry_copy`,
         `rename_drive`. It keeps chdir, getcwd, seek, mount and the path walk for F5.
       - `lib_enter` points `fat32_ptr` at the name part. `cwd_set` gives the library the
         drive's current directory with cluster 0 for the root, as a `..` entry holds it, so a
         directory made in the root gets `..` = 0. `name_check`: a blank name, only dots, or `*`
         `?` gives 3 on create, mkdir and the new name of rename, 2 on delete and the old name.
         `dir_change` maps a missing directory to 3. `drive_check` is split out of `path_start`.
       - rmdir: `fat32_chdir` into the name gives its cluster; equal to `DPB_CWD` gives 16. The
         library refuses a read-only directory (5).
       - rename: `lib_enter` on the new path (its directory checked, cluster kept in `lib_dir`),
         the path copied to `lib_new`; then `lib_enter` on the old path. Directories differ and
         `fat32_chdir` into the old name succeeds: a directory moved, 5. Then `fat32_rename`
         with both paths from the current directory. Trap: `lib_new` is fat.s's
         `SECTOR_BUFFER` ($0400); `lib_close` empties that buffer by `buf_drive`.
       - diskfree: the free clusters are the library's FS info count (`fat32_free_clusters`,
         exported); sectors per cluster and the clusters still come from fat.s's DPB. The
         FS info count equals a count of the FAT on the test card, before and after writes.
         `tools/api.py` says so.
       - Upstream bug fixed in `mount`: `cluster_count` was the partition's sectors minus the
         card-relative `lba_data`, 0 on the test card, so `find_free_cluster` never stopped at
         the end of the FAT and could hand out a cluster past the volume on a full drive. It is
         now the cluster past the last (1026 on the test card). A scratch run filled the drive:
         694 clusters exactly, then a short write with no error, mkdir 5, delete back to 694
         free; fatcheck clean.
       - The F4a trap is gone: the library's delete marks the long-name entries too.
       - Cost: bank 0 CODE -1430 bytes (6377 free below $FFA0); bank 1 B1CODE +505 (end $E679,
         6438 free); FATBSS +1 ($A100-$A7A3); KERNELRAM -25 ($0600-$06AA); KERNELZP -4 (ends
         $FB).
       - Tests: `DIRS` ok 1.2 s, `DOSAPI` 0.6, `SHFILES` 0.7, `CMDLETS` 1.5, `XCOPYS` 1.3,
         `SHRUN` 0.8, `CWD` 0.5, `DISK` 0.4, `WRITE` 0.9, `GREP` 1.8, `SHSCRIPT` 1.0, `SHTAB`
         0.5, `TREE` 1.3, `WHERE` 1.1, `XCOPY` 2.2, `FILES` 0.5, `HANDLES` 0.5, `SEEK` 0.5, `DUP`
         0.5, `EXEC` 0.8, `SHELL` 0.5, `BOOT` 0.4, `SHBOOT` 0.5, `SHREDIR` 1.5, `CLOCKCMD` 1.7;
         after the `cluster_count` fix again `DIRS` 1.3, `DOSAPI` 0.7, `WRITE` 0.9, `XCOPY` 1.5,
         `XCOPYS` 1.6, `SHFILES` 0.8, `SHRUN` 0.8, `DISK` 0.4, `CMDLETS` 1.7, `TREE` 1.4. No
         golden changed. A scratch shell run of long names (MD, COPY, REN across directories,
         DEL, RD): fatcheck clean.
       - Proposal for F7: the SFT state copy is 22 bytes, from `cluster` to `entry_ptr`; the
         library needs the context byte only, so `file_first`, `entry_sector` and `entry_ptr`
         (10 zero page bytes) and most of `SFT_STATE` can go.
       - Steps since the full suite: 2.
       - Docs owed, added: PLAN on rmdir of a read-only directory, the dots-only name, diskfree
         from FS info; NOTICE on the two upstream fixes.
     - Done, F5 (2026-10-20), committed 9730384. Build 731 ms, ROM only, the new baseline:
       - `api_chdir` and `api_getcwd` live in `fat32dos.s`, bank 1, on the library. fat.s lost
         them and the code only they used: the directory search, the cluster chain, `path_walk`,
         `dir_enter`, `drive_ready`, `lba_add`, and the zero page `search_attr` and `ptr`. It
         keeps the drive table, `mount`, `read_sector`, `path_last` (the kernel's device names),
         getdrive, setdrive and seek.
       - chdir: `lib_enter`, then `dir_change` on the name part unless it is empty; a wildcard
         gives 3. The library's current directory goes back to `DPB_CWD`, cluster 0 as
         `DPB_ROOT`.
       - getcwd: `fat32_open_tree` and `fat32_walk_tree` give each directory's entry in its
         parent, long names included. The path is built backward in `lib_path`; the length
         byte goes where the first `\` is, and the result is copied to r0 in the caller's bank.
         Over 254 characters gives 3. chdir does not check the length yet (F6).
       - `drive_enter` (bank switch, drive 0 the current one, then `drive_check`) is shared by
         getcwd and diskfree: 13 bytes saved.
       - Upstream change in `find_dirent`: `.` and `..` in the root name the root, as fat.s
         had it, so `CD ..` at the root and `\..\DOCS` work for every library call. The faked
         root entry fails a search for files only, so `OPEN ..` at the root gives 2.
         `fat32_walk_tree` now calls `find_dir`: it called `find_dirent` with A = the high byte
         of a ROM address, which reads as files only.
       - Cost: bank 0 CODE -734 bytes (7111 free below $FFA0); bank 1 B1CODE +260 (end $E77D,
         6178 free); KERNELZP -3 (ends $F8).
       - Tests: `CWD` ok 0.7 s, `DIRS` 1.0, `DOSAPI` 0.7, `SHELL` 0.5, `SHFILES` 0.7, `TREE`
         1.4, `XCOPY` 1.6, `CMDLETS` 1.5, `SHRUN` 0.8, `XCOPYS` 1.3, `WHERE` 1.1, `SHBOOT` 0.5;
         after `drive_enter` `CWD` 0.6, `DISK` 1.0, `DIRS` 1.1. No golden changed. A scratch
         test (deleted): `CD \..`, `CD \..\DOCS`, `CD ..\..\.`, `CD ./`, `CD D*` 3, `OPEN ..`
         and `OPEN \` 2, a long-name directory shown as created, 7 levels of 32-character
         names to 252 characters, the 8th gives getcwd 3; fatcheck clean.
       - For F7: `mount` still fills `DPB_FAT`, `DPB_BASE`, `DPB_FATS` and `DPB_FAT_SIZE`,
         which nothing reads now.
       - Steps since the full suite: 3.
       - Docs owed, added: PLAN on `.` and `..` in the root and long names from getcwd; NOTICE
         on the `find_dirent` change.
     - F6 split (2026-10-20), the user's answers: a long name over 32 characters made on a PC
       reads as its 8.3 alias everywhere; the shell's pipe files go to the directory in a
       `TEMP$` variable, `PIPE_PATH` 128. F6a the limits in the ROM; F6b `fatcheck.py` LFN
       checks and new tests (a PC name over 32 in `tests/sd`, goldens in their own commit);
       F6c the shell's `TEMP$` pipe directory.
     - Done, F6a (2026-10-20), committed b005cc4. Build 965 ms, ROM only, the new baseline:
       - `name_check` refuses a name part over `NAME_MAX` (32) characters: 3 on create, mkdir
         and the new name of rename.
       - `cwd_build`, split out of `api_getcwd`, builds the path in `lib_path`; `api_chdir`
         calls it before it sets `DPB_CWD`, so a directory whose path is over 254 characters
         gives 3 and getcwd always fits. A chdir now walks the tree up to the root.
       - Upstream change in `read_dirent`: a long name over 32 characters reads as the entry's
         short name, so find, open, chdir, getcwd and delete use the alias; delete still marks
         the long-name entries (`lfn_count`).
       - `tools/mksd.py`: long names up to 255 characters, as a PC writes them.
       - Cost: bank 1 B1CODE +35 bytes (end $E7A0, 6143 free). Bank 0, RAM, zero page: none.
       - Tests: `CWD` ok 0.7 s, `DIRS` 1.2, `DOSAPI` 0.8, `SHFILES` 0.8. No golden changed. A
         scratch test (deleted), with a 39-character `.txt` in `tests/sd/DOCS`: `FILES DOCS`
         shows `THISNA~1.TXT`, `LIST` by the alias works, by the long name gives 2; a 32-character
         MD and COPY work, 33 gives 3 on MD, COPY and REN; 7 levels of 32 characters, the 8th
         CD gives 3; fatcheck clean.
       - For F6c: the shell's `CURDIR$` is cut at 128 characters.
       - Steps since the full suite: 4.
       - Docs owed, added: PLAN §5 (a name over 32 shows as its alias; chdir refuses a path over
         254); NOTICE on the `read_dirent` change.
     - Done, F6b (2026-10-20), committed ee6fa0f, goldens e7431de. Build 1534 ms, the ROM and
       3 programs, the new baseline:
       - `tools/fatcheck.py` checks each run of long-name entries: the orders count down from
         the entry with bit 6 to 1, each entry holds the run's checksum, type 0 and cluster 0,
         and the run ends at the 8.3 entry whose checksum it holds. A run cut by a deleted entry,
         another run or the end of the directory is an orphan. A scratch check on copies of the
         card with a bad checksum, a broken order, a deleted 8.3 entry and a cluster in a
         long-name entry: each reported.
       - `tools/mksd.py`: a long name of exactly 13·n characters takes n entries, with no 0 and
         no padding.
       - `tests/sd/MANY/SUB.DIR/INNER` holds `Notes from the PC with a long name.txt` (38,
         `NOTESF~1.TXT`), `Twenty-six characters.text` (26, two full entries) and the directory
         `A directory with a longer name too` (34, `ADIREC~1`) with `IN.TXT`.
       - `tests/LFN.IN`, new: FILES, LIST by the long name and by the alias, CD by the alias and
         `CURDIR$`, CD by the long name gives Path not found, REN of a long name to a long name,
         DEL by the alias. fatcheck after: no problems.
       - Shell `FILES`: a name and size over 22 characters get one space between them; the
         count went negative and printed about 250 spaces. CMDSHELL.COM +32 bytes.
       - `TREE.UXB` and `XCOPY.UXB` leave room for `\` and a 32-character name (33), not 13:
         TREE enters a directory whose path is up to 217 characters, XCOPY up to 222 less the
         root.
       - Tests: `LFN` ok 0.5 s (new), `TREE` 1.4, `XCOPYS` 1.5, `CMDLETS` 1.6, `DIRS` 1.1,
         `DOSAPI` 0.7, `CWD` 0.5, `FILES` 0.4, `SHFILES` 0.8, `XCOPY` 1.5, `WHERE` 1.6.
         Golden files changed: `LFN` (new), `TREE` and `XCOPYS` (the files in `INNER`),
         `CMDLETS` and `DIRS` (free space), `FILES` (the size of CMDSHELL.COM).
       - Steps since the full suite: 5.
       - Docs owed, added: PLAN on fatcheck's long-name checks; TREE and XCOPY path room.
     - Done, F6c (2026-10-20), committed bfb262e, goldens 787e021. Builds 3022 ms (HEAP.UXI
       changed, 17 programs compiled), then 1312 ms, the ROM and the shell, the new baseline:
       - `TEMP$` is a shell system variable, VARBANK system string 13, `HEAP.TEMP_STRING`
         ($A026). The shell's history ring moved from strings 13 to 20 to 14 to 21.
         `NAME_KIND`, `DESCRIPTOR_OF` (`PATH$` and `TEMP$` both have 5 characters: P picks
         `PATH$`) and `SETSYS`, which lists `TEMP$=` last, know it.
       - The first `|` of a line names both pipe files: `TEMP$`, a `\` unless it ends in `\`,
         `/` or `:`, then `PIPE1.$$$`. An empty `TEMP$` puts them in the root of the current
         drive, as MS-DOS 2.0 does; before, they were in `C:\`. A `TEMP$` over 118 characters
         gives Path not found. `PIPE_PATH` is `STRING * 128`, and `PIPE_DIGIT` holds the
         address of its digit.
       - Bytes: CMDSHELL.COM 21491 to 21759 (+268). The pipe-path block is 177 of it. Building
         the path in `PIPE_PATH`, with no `C:\` default, saved 47 bytes over a first form in
         `STRING_RESULT`.
       - Tests: `SHREDIR` ok 1.6 s (new lines: `TEMP$` with and without the `\`, a pipe of 3
         parts, the files gone after, a missing directory and a 129-character `TEMP$` give
         Path not found), `SHVARS` 0.6 (sets and prints `TEMP$`), `FILES` 0.5 (the size),
         `HEAD` 1.2, `MORE` 0.9, `SHELL` 0.5, `SHFILES` 0.8, `SHIF` 0.6, `SHRUN` 0.9, `TAIL`
         1.3, `GREP` 1.9. `GREP` failed once on its first run and passed 10 times after; the
         failing output was not kept. Golden files changed: `SHREDIR`, `SHVARS`, `FILES`.
       - `fatcheck.py` lists about 108 lost clusters on every test card: they are the free part
         of the program block that `tests.py` reserves with `mksd.make(reserve=256)`, which the
         FAT marks as used. Not a problem.
       - Steps since the full suite: 6.
       - Docs owed, added: PLAN section 8 on `TEMP$` (the system variables, `SETSYS`, the pipe
         files at line 773), HEAP.UXI's slot list in PLAN at line 213, HELP.TXT.
     - F7 split (2026-10-20): F7a deletes `fat.s`; F7b is the doc batch.
     - Done, F7a (2026-10-20), committed 253276d, goldens f32e071. Build 786 ms, ROM only, the new baseline:
       - `src/asm/fat.s` is gone. `kernel.s` holds the drive table (`drives_init`,
         `drives_add`), `api_getdrive`, `api_setdrive`, `api_seek` and `path_device`, which
         replaces `path_last` and `component`: the last part of the path after `\`, `/` or `:`,
         up to 8 characters before a dot, for the device names.
       - The library mounts the volume when a call first takes a context; fat.s's `mount`,
         `read_sector` and its sector buffer are gone. A drive with no file system gives its
         error at that point (no media or no FS: Not ready), not at `drive_check`.
       - DPB: `DPB_DRIVER` (2) and `DPB_CWD` (4, 0 for the root), `DPB_SIZE` 8. `cwd_set` maps
         the volume's root cluster to 0 with `fat32_root`. diskfree takes the sectors per
         cluster and the clusters from the library (`fat32_sectors_per_cluster`,
         `fat32_cluster_count`, exported from `fat32.s` with `fat32_root`).
       - SFT: `SFT_CONTEXT` 5, `SFT_POS` 6, `SFT_FILE_SIZE` 10, `SFT_STATE` 9. The zero page
         `file_context`, `file_pos`, `file_size` (kernel.s) take lib_open's result.
       - RAM: `$0400-$05FF` is free. api_rename's new path is `RENAME_PATH`, `$AB00-$ABFF` in RAM
         bank 0. The glue's `blk_request` sets `BLK_UNIT` to 0.
       - Cost: bank 0 CODE -583 bytes (end $D80C); bank 1 B1CODE -53 (end $E76B); KERNELZP -30
         (ends $DA); KERNELRAM -98 ($0600-$0648).
       - Tests: `BOOT` ok 0.5 s, `SHBOOT` 0.5, `DISK` 0.5 (golden: X after setdrive, $40 to
         $10, a leftover), `SEEK` 0.4, `CWD` 0.5, `DOSAPI` 0.7. Full suite (step 7), 38.6 s: 50
         ok, the slowest 1.8 s.
       - Steps since the full suite: 0.
       - Docs owed, added: PLAN's RAM table (`$0400-$05FF` free, `$0600` no sector buffer,
         bank 0 `$AB00`), PLAN line 377 (the kernel's sector buffer), section 6 (who fills
         the block request), the DPB and SFT fields if PLAN lists them.
     - Done, F7b (2026-10-20), the doc batch of F1 to F7a. Build 726 ms, the new baseline; the
       ROM is byte-identical:
       - PLAN §3: `$0300-$030B` and `$0400-$05FF` free, `$0600` kernel variables, RAM bank 0's
         FAT32 areas, ROM bank 1, `FARCALL` and `jsrfar`, the vector-pull trap, the SFT holds
         the context, system descriptors 13 `TEMP$` and 14 to 21 the history. §5: Windows
         wildcards, 32-character names, case kept, the 8.3 alias, a name over 32 as its alias,
         the `name_check` errors, chdir's 254, rmdir and rename's 5, one volume `C:`, `.` and
         `..` in the root. §6: the library in bank 1, the glue fills the block request, the
         mount on the first call, the sector buffer at `$A900`, diskfree from FS info. §8:
         `TEMP$`, `SETSYS`, the pipe files, `.CBIN` as a long name, DISKFREE, TREE's 217, the
         command history. §9: the FAT32 port. §10: `rom.cfg`, `mksd.py` long names,
         `fatcheck.py` and its lost-cluster trap. §13: two items settled.
       - NOTICE: the four FAT32 files. `mem.inc`: the `GATE_PAGE` comment, "color". Long
         comment lines rewrapped in `fat32.s` and `mksd.py`.
       - `HELP.TXT`: new topic `SETSYS` (Command line or Script), with `TEMP$`.
       - Tests: `CMDLETS` failed on the `HELP` list (`SETSYS` added), as expected; updated, ok
         1.5 s. Golden changed: `CMDLETS`.
       - Steps since the full suite: 1.
       - Docs still owed, from before the F steps: written in S3, below.
     - Done, SCOM (2026-10-20, the user): commandlets are `.SCOM`, scriptable COM files, not
       `.CBIN`. The 8.3 alias ends in `.SCO`. `src/cbin/` is `src/scom/`, `CBIN.UXI` is
       `SCOM.UXI`. Changed: the shell's and `WHERE`'s search order, `build.py` (`SCOM`,
       `SCOM_OUT`, `compile_scom`), `tests.py`, PLAN, `HELP.TXT` `WHERE`, UXCBASIC HANDOFF's
       folder table, `SHRUN.IN`. Entries above this one keep the old name.
       - Build 1913 ms, 8 programs recompiled, the new baseline.
       - Tests: `WHERE` ok 1.3 s, `TREE` 1.4, `SHRUN` 0.8, `CMDLETS` 1.6. Goldens changed:
         `WHERE`, `TREE`, `SHRUN`.
       - Steps since the full suite: 2.
   - Spaces in names (2026-10-20, the user). The shell splits arguments at spaces, so
     `TED MY FILE.TXT` edited `MY`. A quoted argument keeps its spaces. Three steps:
     - Done, S1: `TED` prints Too many parameters and gives exit code 1 for a second
       argument, as `MORE` does. `TED.IN` adds `TED MY FILE.TXT` and a save to
       `"MY NOTES.TXT"`, read back with `TYPE`.
       - `TED.COM` 10748 to 10819 bytes, +71; no ROM change.
       - Build 1013 ms, the new baseline. `TED` ok 1.2 s; golden changed.
       - Steps since the full suite: 3.
     - Done, S2: Tab takes the word after the last space outside quotes, and skips a quote
       at its start. A match with a space goes in quotes; a directory's closing quote is
       left off, so a name can follow it: `CD Z` Tab gives `CD "Z DIR\`. `SHTAB.IN` adds
       `"Q R.TXT"` and `"Z DIR"`.
       - `CMDSHELL.COM` 21759 to 21966 bytes, +207, over the estimate. Each string
         assignment costs about 40 bytes. Skipping the quote with `CURSOR` and
         `CURRENT_CHAR`, in place of `MID$`, saved 98. A closing quote on a word the user
         typed is not stripped; that would cost 48 more.
       - Build 1234 ms, the new baseline. `SHTAB` ok 0.6 s, `FILES` ok 0.4 s; both
         goldens changed (`FILES` the shell size only).
       - Steps since the full suite: 4.
     - Done, S3 (2026-10-20), with the doc batch owed from before the F steps. No docs are
       owed.
       - `HELP.TXT`: new topic `PROMPT` after `COLORS` (Tab, Shift+Tab, Up and Down, quotes,
         the tail drops them); new topic `XCOPY` (Command line only) after `GREP`.
       - PLAN §4: the `con_line` row (Tab does nothing) and a `con_edit` row. §8: Arguments
         (a quoted argument keeps its spaces), `XCOPY` after `GREP`, Tab completion before
         Command history. §11 step 7i: `XCOPY` follows `GREP`.
       - Build 743 ms, the new baseline. `CMDLETS` failed on the `HELP` list (`PROMPT`,
         `XCOPY` added), as expected; updated, ok 1.8 s. Golden changed: `CMDLETS`.
       - Steps since the full suite: 5.
       - Gap found, by reading the code, not tested: `FIND_MATCH` looks for `*.COM` and
         `*.CMD` on `PATH$`, not `*.SCOM`, so a commandlet's name does not complete.
     - Done, S4 (2026-10-20, the user): Tab completes `.SCOM` programs on `PATH$`.
       `FIND_MATCH` looks for `*.SCOM`, then `*.COM`, then `*.CMD` in each `PATH$` directory,
       the order the shell runs them. `HELP.TXT` `PROMPT` and PLAN §8 Tab completion say so.
       - `CMDSHELL.COM` 21966 to 22056 bytes (+90).
       - Build 1212 ms (the shell recompiled), the new baseline.
       - `SHTAB.IN`: `WHE`, Tab, ` HEAD` gives `WHERE HEAD` and `C:\DOS\HEAD.COM`. `SHTAB`
         failed on the new line, as expected; updated, diffed, ok 0.7 s. `CMDLETS` ok 1.6 s.
         Golden changed: `SHTAB`.
       - Steps since the full suite: 6. The next step runs the full suite.
     - Full suite after M0 (step 7), 39.5 s: 50 tests, 49 ok, the slowest 1.6 s. `FILES`
       failed on the size of CMDSHELL.COM (22056, from S4); updated, ok 0.4 s, golden
       1ce2fb5. Steps since the full suite: 0.
   - MSBASIC in ROM (planned 2026-10-20), after F7b. Steps M0 to M5; each asm step asks first.
     - Facts:
       - The `sim` build is 12068 bytes. It goes in ROM bank 2, `$C000-$FFFF`; the ROM image
         grows from 32 KB to 48 KB.
       - The `sim` zero page is `$00-$12`, `$5B-$DF` and `$F0-$F9`: 162 bytes. `CHRGET` is at `$C3`. `TXTPTR` sits inside `CHRGET` and 19 places read
         `(TXTPTR),y`, so it must stay in zero page.
       - A program owns `$22-$7F`, 94 bytes. The kernel owns `$80-$FF`; `$DB-$FF` is unused.
       - `exec` saves a parent's `r0` to `$7F` and its pages from `$0700` to `PSP_TOP`.
         It does not save `$0200-$05FF`. BASIC's RAM data goes at `$0801`, before the
         program text, so it survives a child.
       - The console obeys `Esc[r;cH`, `Esc[2J`, `Esc[K` and `Esc[..m` (0, 7, 30-37, 40-47),
         so `CLS` and `LOCATE` work as in the sim. It has no `Esc 7`, `Esc 8` or
         `Esc[38;5;n`, so `TEXTAT` and `COLOR` use `con_cursor` and `con_colour`.
     - Done, M0 (2026-10-20), the zero page audit, no code: `MSBASIC/docs/6502dos-zeropage.md`.
       - 89 bytes need zero page: `(zp),y`, `sty zp,x`, `sta 0,x` on `TEMPST`, `SHIFT_RIGHT`'s
         `sty n,x` on `RESULT`, `FAC` and `ARG`, and `CHRGET` with `TXTPTR`. 71 bytes do not.
       - The proposed layout fills `$22-$7F`: the 89, then `CURLIN`, `VALTYP` and `EOLPNTR`.
         66 bytes move to the RAM data at `$0801`: about 328 instructions take the absolute
         form, about +328 bytes of ROM and 1 cycle each.
       - Traps found: `REASON` relies on zero page wrap in the `TEMP1` block; `INPUTBUFFER` at
         `$0200` is the monitor's line, and `exec` does not save it.
       - The user took the proposed layout (2026-10-20).
     - Decided by the user (2026-10-20):
       - The start is a stub, `MSBASIC.COM`.
       - `EXIT` ends BASIC and returns to the shell. `END` ends the program and returns to
         BASIC's prompt, as now.
       - `INPUTBUFFER` is on page `$08`, after the stub and the 66 bytes of RAM data, 81 bytes,
         with the 5 bytes `INPUTBUFFER-5` to `-1` in front. The program text starts at `$0901`.
       - The `6502dos` target may use 65C02 opcodes. The `sim` target and `make verify` stay
         NMOS.
     - Why page `$08` for `INPUTBUFFER`:
       - `$0200` fails: it is `CON_LINE` and the monitor's line, `exec` does not save it, and
         `INPUTBUFFER-5` to `-1` land in `$01FB-$01FF`.
       - The buffer must not cross a page (`INPUTBUFFERX,x`). No program text or string may share
         its page: `flow1.s` and `string.s` test `#>INPUTBUFFER` for direct mode.
       - The `CONFIG_INPUTBUFFER_0200` code in `program.s` stays: it copies `LINNUM` in front
         of the buffer, as any buffer outside zero page needs.
     - Trap for M1: the cold start does `ldx #$FB` and `txs`, and `ldx #STACK_TOP`, `txs` on each
       error. That throws away the stack of the shell that ran BASIC, and `STACK+STACK_TOP+1`
       writes over it. The `6502dos` target must take its stack top from the `S` it starts with.
     - M1, a `6502dos` target in `MSBASIC/` (`defines_6502dos.s`, `6502dos.cfg`):
       - the M0 layout;
       - `K_OPEN`, `K_CLOSE`, `K_READ`, `K_WRITE` on the API through the gate entries at
         `$0340`, with `OPEN` modes as in 6d;
       - `ISCNTC` on `con_break` in `BREAK_CATCH`, `K_JIFFY` on the clock, `POS(1)` on
         `con_cursor`, and the VERA primitives on the hardware;
       - bank 2's IRQ entry at `$FFA0` and its vectors at `$FFFA`, as in `bank1.s`.

       `make verify` and `make test` must still pass. The target is not in the ROM yet.
     - M2, bank 2 in the ROM:
       - `build.py` builds the `6502dos` target and links it as bank 2.
       - `MSBASIC.COM`, a stub of a few bytes, clears the screen, selects ROM bank 2 and jumps
         to the cold start.
       - `QUIT [n]` ends BASIC and returns to the shell with exit code n.
       - `MSBASIC NAME.BAS` loads NAME.BAS and runs it.
       - Tests `BASBOOT` and `BASRUN`.
     - M3, files: `OPEN`, `CLOSE`, `PRINT#`, `INPUT#`, `GET#` on the SD card. `LOAD` and
       `SAVE` of program text. One test.
     - M4, `tests.py` runs MSBASIC's `tests/*.bas` on the ROM against their `.out`.
     - M5, docs: PLAN sections 2, 3 and 11, `HELP.TXT`, `MSBASIC/CLAUDE.md` and
       `MSBASIC/docs/changes.md`.
   - Rename (2026-10-20, the user): `UXDOS16` is `6502DOS` in every tracked file but `attic/`,
     and in the memory notes. The ROM is `build/6502DOS.ROM`, with `.MAP` and `.LBL`; pyuxc's
     target is `"6502dos"`; `UXCBASIC/tests.py`'s `UXDOS16_REPO` is `DOS_REPO`. The name
     `tpl/UXDOS` stays; the MSBASIC target is `6502dos` since M1. Same length, so no size changed.
     - Build 4.26 s, every program recompiled (the `lib` files changed): the full-build
       baseline. Tests: `BOOT` ok 0.5 s, `SHBOOT` 0.5, `DISK` 0.5, `CMDLETS` 1.6, `TARGET`
       0.4, UXCBASIC `ARRAY1` 0.5. 50 goldens changed in the banner only.
     - Steps since the full suite: 1.
   - Decisions recorded (2026-10-20), docs only, no test: `INPUTBUFFER` on page `$08`, 65C02
     for the `6502dos` target. Doc edits go in one commit per batch. Steps since the full
     suite: 2.
   - Done, M1 (2026-10-20), code and docs in one commit. The user renamed
     the target: `uxdos` is now `6502dos` (files) and `DOS6502` (the ca65 symbol; a symbol
     cannot start with a digit; the Makefile maps it with `DEFINE_6502dos`).
     - New files in `MSBASIC/src/`: `defines_6502dos.s`, `6502dos_zp.s`, `6502dos_extra.s`,
       `6502dos_iscntc.s`, `6502dos.cfg`. The Makefile builds `6502dos` in `make all`, with
       `-I ../src/asm -I ../build/gen` (mem.inc, far.inc, api.inc).
     - Shared changes, each behind `DOS6502` or the new `CONFIG_HOSTED` (sim and 6502dos):
       `.ifdef SIM` became `CONFIG_HOSTED` where both targets share it; `SIM_UPPER` moved to
       `extra.s` as `UPPER`; `macros.s` has `bne_far`, `beq_far`, `bcs_far` (long branches in
       6502dos only, 7 sites); `defines.s` takes `STACK` from mem.inc.
     - Layout: zero page as M0 at `$22-$7F`; RAM data 66 bytes at `$0810`; `INPUTBUFFER` at
       `$0860`; `IORAM` (handle_io, the GOTO and variable caches, the DOS variables, 645
       bytes) at `$9C00`, and `MEMSIZ` is `$9C00`, no RAM scan. `$C000` holds `jmp COLD_START`
       for the stub.
     - Cold start sets `BREAK_CATCH` and keeps `S` in `DOS_STACK`; `STKINI` goes back to it.
       `ISCNTC` polls `con_status` and `con_break` once in 256 calls (I2C is slow); `K_JIFFY`
       waits for a tick on `API_TICKS` and forces the next poll. Console lines come through
       `con_line` into `INPUTBUFFER-2`, with no CRDO after; a Ctrl+C in the line breaks a
       running program. `K_READ`/`K_WRITE` are one-byte `read`/`write`; `K_READ` drops LF.
       `K_OPEN` as 6d: read `open` 0, write `create`, append `open` 1, create on error 2, seek
       to the end. `POS(1)` is `con_cursor`'s row. `TEXTAT` keeps the cursor and the color with
       `con_cursor`/`con_colour`; `COLOR fg[,bg]` is `con_colour` (0-15). `CLS` and `LOCATE`
       stay ANSI. `SCREEN` does nothing. VPEEK/VPOKE drive VERA's address 0.
     - Size: bank 2 holds 11821 bytes, +410 over the sim's 11411 bytes of code; 4563 bytes free.
       The IRQ entry at `$FFA0` matches banks 0 and 1 but the `jmp irq` operand (0; never run).
     - Tests: `cbmbasic1`, `cbmbasic2` and `sim` binaries are byte for byte as before;
       `make verify` matches; `make test` 31/31 ok, 1.7 s. The 6502dos image is not run yet:
       that needs M2. MSBASIC build 980 ms (`make all` after the docs).
     - Docs: `MSBASIC/docs/6502dos-zeropage.md` (was `uxdos-zeropage.md`) has the real RAM map
       and cost; `MSBASIC/docs/changes.md` has a `6502dos target` section; `MSBASIC/CLAUDE.md`
       lists the target and its files.
     - The 6502DOS API name `con_colour` (`API_CON_COLOUR`) breaks the "color" spelling rule.
       Renaming it is a separate step.
     - A 65C02 savings pass over the 6502dos code is a later separate step.
   - Done, M2 (2026-10-20), code and docs in one commit, the goldens in the next. The user
     replaced `EXIT` (to the shell) with `QUIT [n]`, n the exit code, 0 by default; `EXIT [DO]`
     stays. The user added the screen clear and `MSBASIC NAME.BAS`.
     - `tools/build.py`: `build_basic()` builds the 6502dos target with the repo's ca65/ld65
       (`-D DOS6502 -I MSBASIC/src -I src/asm -I build/gen`), to `build/MSBASIC.BIN` and
       `build/MSBASIC.LBL`, appends it to `6502DOS.ROM` as bank 2 (ROM 49152 bytes; TEST.ROM
       too), and assembles `MSBASIC/src/6502dos_com.s` to `build/bas/MSBASIC.COM`, 14 bytes
       (`$0801`, `lda #FF / jsr API_CON_OUT / lda #2 / sta ROM_BANK / jmp ROM`; 12 of the 15
       code bytes), on the card root.
     - `tools/cc65/asminc/longbranch.mac`, new, copied from `C:\8bitProgramming\cc65\asminc`:
       the repo's ca65 found no `.macpack longbranch` without it.
     - `QUIT`: `CONFIG_QUIT` in `defines_6502dos.s`, the keyword in `token.s` after `COLOR`,
       the code in `6502dos_extra.s`. 18 bytes with the keyword.
     - `MSBASIC NAME.BAS`, 118 bytes: `DOS_BOOT` in `6502dos_extra.s` ends the cold start
       (`init.s` jumps to it). It opens the first word of the command tail as logical file 0,
       entry 0, and makes it the input, with no OK first. `INLIN` reads a line of logical file 0
       with `CURDVC` not 0, so no CRDO follows it; at the end of the file it closes it, calls
       `IO_CLRCH` and returns the line `RUN`. `IO_CLALL`, the clear after each line entered,
       keeps the input while `HIO_IN` is a file (`IO_CLROUT`, new). A missing file: ?FILE NOT
       FOUND ERROR, then OK. The file needs CR LF line ends (`K_READ` drops LF);
       `.gitattributes` gives `tests/sd/*.BAS` CR LF.
     - Bug fixed, `program.s` end of `PARSE_INPUT_LINE`: `dec TXTPTR+1` is assembled only when
       `>(INPUTBUFFER-1) <> >INPUTBUFFER`. With INPUTBUFFER at `$0860` it made TXTPTR `$075F`,
       so every direct statement gave ?SYNTAX ERROR. 6502dos 2 bytes less; others unchanged.
     - Bank 2: 11955 bytes used, 4429 free (was 11821 / 4563).
     - Tests, in `SHELL_ROM_TESTS`: `BASBOOT` (`MSBASIC`, `PRINT 1+1`, `QUIT 300` (?ILLEGAL
       QUANTITY), `QUIT 7`, `VER`, `MSBASIC`, `QUIT`, `VER`) and `BASRUN` (`MSBASIC HELLO.BAS`
       with `tests/sd/HELLO.BAS`, 3 lines; `LIST`, `QUIT 3`, `MSBASIC NOSUCH.BAS`, `QUIT`,
       `VER`). The goldens show the FF before each banner. `BASRUN` ok 0.5 s, `BASBOOT` 0.6,
       `SHBOOT` 0.5. MSBASIC `make all verify` ok, `make test` 31/31, 1.1 s. ROM build 983 ms,
       the new baseline.
     - MSBASIC's `Makefile` calls the ca65 and ld65 of `C:\8bitProgramming\cc65\bin`, not
       `tools/cc65/bin`.
     - Steps since the full suite: 5.
     - Next: M3, files. `LOAD` and `SAVE` can open their file as `DOS_BOOT` does.
   - BASIC help (2026-10-20), the user's request, in steps: (1) `HELPBAS.COM` and
     `HELPBAS.HLP`; (2) `HELP [topic]` in MSBASIC, direct mode only, reading the same file.
     - Step 1 done. `src/dos/HELPBAS.UXB`, `HELP.UXB` with the path `C:\DOS\HELPBAS.HLP`; the
       topic list starts a new line before a name that would pass column 79. 1769 bytes.
     - `src/dos/HELPBAS.HLP`: 91 topics, one for each keyword of the 6502dos target, plus
       `LABELS` and `ST`, in A to Z order; 8791 bytes. No topics for `LOAD` and `SAVE` (stubs)
       or `USR`. Lines of 80 characters at most. CR LF line ends (`.gitattributes`), because
       MSBASIC's `K_READ` drops LF; UXC `LINPUT` takes CR LF.
     - Facts checked in the source: PRINT's comma zones are 14 columns (no `CONFIG_CBM_ALL`);
       `GET`, `GET#`, `INPUT` and `DEF` give ?ILLEGAL DIRECT; `CLEAR` closes the files; `FRE`
       over 32767 is negative.
     - Test `HELPBAS`, in `SHELL_ROM_TESTS`: `PATH$ = "C:\DOS"`, `HELPBAS`, `HELPBAS print`,
       `HELPBAS str$`, `HELPBAS NOSUCH`, `VER`. The boot shell has no `PATH$`. ok 1.5 s.
     - Goldens changed: `CMDLETS` and `DIRS` (free space), `TREE` (also `HELLO.BAS` and
       `MSBASIC.COM` of M2, which had not updated it). `CMDLETS` ok 1.6 s, `DIRS` 1.1, `TREE`
       1.4, `BASBOOT` 0.5, `BASRUN` 0.5. Build 1340 ms, the new baseline.
     - Docs owed to the batch: a `HELP.TXT` topic `HELPBAS`, PLAN's utilities list.
     - Steps since the full suite: 6.
     - Step 2 done (2026-10-20). The user chose ?SYNTAX ERROR in a program and approved the asm.
       `HELP [topic]`, `CONFIG_HELP`, in `6502dos_extra.s`; the keyword follows `QUIT` in `token.s`.
       311 bytes: 6 for the keyword, 273 of code, 32 of text. Bank 2: 12266 bytes used, 4118 free
       (was 11955 / 4429). No new RAM: the topic and a `:NAME` line go in `HIO_NAME` after the
       path; the handle and the found flag use `DOS_ROW` and `DOS_COLUMN` (TEXTAT's).
     - A token in the topic is spelled out with `KW_INIT`/`KW_NEXT`; `(` is dropped, so
       `HELP TAB(` finds `TAB`. A missing topic prints `NO HELP FOR NAME`; a missing file gives
       ?FILE NOT FOUND ERROR. The list matches `HELPBAS`'s.
     - Speed: `K_READ` is one API call a byte. A topic near the end of the file, or a missing
       one, takes 1.2 s at real speed; `HELP ABS` 0.02 s. A buffered `K_READ` would speed this
       and every file read of BASIC: a later step, if the user wants it.
     - `HELPBAS.HLP`: topic `HELP`, 92 topics, 8997 bytes.
     - Test `BASHELP`, in `SHELL_ROM_TESTS`: `MSBASIC`, `HELP`, `help print`, `HELP str$`,
       `HELP tab(`, `HELP nosuch`, `10 HELP` and `RUN` (?SYNTAX ERROR IN 10), `QUIT`. ok 1.6 s.
       Its golden needed a 10 s update window (`--update` stops at 2 s); the scratch script
       ran `tests.py` with `UPDATE_SECONDS` raised. `tests.py` calls `main()` at import.
     - Goldens changed: `HELPBAS` (the list has `HELP`), `DISK` (from the files added to
       `\DOS`).
     - Tests: `BASHELP` ok 1.6 s, `HELPBAS` 1.6, `DISK` 0.4, `CMDLETS` 1.7, `DIRS` 1.2, `TREE`
       1.5, `BASBOOT` 0.6, `BASRUN` 0.5. MSBASIC `make all verify` ok (1353 ms), `make test`
       31/31 (1336 ms). ROM build 1083 ms, the new baseline.
     - Full suite: 54 tests, 52.1 s. 3 failed from M2's `HELLO.BAS` and `MSBASIC.COM` on the
       card root, which M2 had not run: `DOSAPI` and `FILES` list them; `SHTAB` now completes
       `LIST HEL` to `HELLO.BAS`. Goldens updated, then ok: `DOSAPI` 0.7 s, `FILES` 0.4, `SHTAB`
       0.7.
     - Step 3 done (2026-10-20): `LOAD "name"` and `SAVE "name"` of program text, in
       `6502dos_extra.s`; the details are in `MSBASIC/docs/changes.md`. +114 bytes, 1 byte of
       RAM (`DOS_LOADRUN`). Bank 2: 12380 bytes used, 4004 free. `sim` +4 bytes, from
       `HIO_GETNAME`, which `OPEN`, `LOAD` and `SAVE` share.
     - LOAD does a NEW, then reads the file as `MSBASIC NAME.BAS` does (both through `DOS_LOAD`),
       then OK; in a program it runs the loaded program. A missing file keeps the program.
     - SAVE drives LIST from the new label `LIST_LINE` (no blank first line) and points
       `GOSTROUT` at `SAVE_END`, which closes the file at RESTART's OK. It ends a program.
     - `HELPBAS.HLP`: topics `LOAD` and `SAVE`, 94 topics, 9287 bytes.
     - Test `BASLOAD`, new, in `SHELL_ROM_TESTS`: SAVE, NEW, LOAD, LIST, RUN, a missing file, a
       LOAD in a program (chains to `HELLO.BAS`), `HELP SAVE`, then `TYPE T.BAS` in the shell.
     - Tests: `BASLOAD` ok 0.7 s, `BASBOOT` 0.5, `BASRUN` 0.5, `BASHELP` 1.6, `HELPBAS` 1.4,
       `CMDLETS` 1.5, `DIRS` 1.1, `TREE` 1.5, `DISK` 0.4, `FILES` 0.5. Goldens changed:
       `BASHELP` and `HELPBAS` (the list has LOAD and SAVE). MSBASIC `make all verify` ok
       (1127 ms), `make test` 31/31 (1019 ms). ROM build 966 ms, the new baseline.
     - Step 4 done (2026-10-20), the user's three picks, details in `MSBASIC/docs/changes.md`:
       - `K_READ` reads a file 64 bytes a call into `DOS_BUF`; a read of another handle seeks
         the holder back by its unread bytes. +90 bytes, RAM +67 (`IORAM` 713 of 768).
         `K_OPEN` empties the buffer when it hands out the holder's handle again (+11);
         `DOS_BOOT` empties it at the cold start (+6).
       - `LIST_NUMBER`: a file gets no space before LIST's line number, so SAVE writes
         `10 PRINT`. +23.
       - `HELP_FOUND` starts as the topic length; the two topic CR checks are gone. -7.
       - Bug fixed: `ISCNTC`'s poll changed Y, and LIST then listed a wrong line
         (`8369 3:PRINT`), at random, one poll in 256. `phy`/`ply`, +2.
       - +125 bytes. Bank 2: 12505 used, 3879 free. `sim`, `cbmbasic1`, `cbmbasic2` unchanged.
       - `BASLOAD` gained a program that reads `T.BAS` and `HELLO.BAS` a byte each in turn with
         `GET#`, which drives the seek-back. Its golden: that part, and `TYPE T.BAS` with no
         leading spaces.
       - Tests: `BASLOAD` ok 0.6 s, `BASHELP` 0.7 (was 1.6), `BASRUN` 0.5, `BASBOOT` 0.5,
         `HELPBAS` 2.0. MSBASIC `make all verify` ok (1108 ms), `make test` 31/31 (1001 ms).
         ROM build 949 ms, the new baseline.
     - Step 5 done (2026-10-20), step A of the user's FILES/KILL/NAME request:
       - `KILL "name"` (17 bytes) and `NAME "old" AS "new"` (62 bytes; GW-BASIC's syntax, the
         user's pick). NAME's new name taken: ?FILE EXISTS ERROR (new message, 6 bytes); other
         failures ?FILE NOT FOUND. NAME keeps the old name in `DOS_BUF` after `DOS_GIVEBACK`,
         the seek-back of `K_READ` made a routine (+7). Keywords 12. +104 bytes in all. Bank 2:
         12609 used, 3775 free. RAM unchanged (`IORAM` 713 of 768).
       - SAVE over an existing file: the user wants it to overwrite and saw an error once. Not
         reproduced: SAVE replaced the same file twice, longer then shorter (over 1 KB),
         `HELLO.TXT`, a long name, lowercase, a name with a space, `DOCS\README.TXT`, no
         extension. SAVE is unchanged. Any `create` failure there shows as ?FILE NOT FOUND.
         Ask the user for the exact message and steps.
       - `HELPBAS.HLP`: topics KILL and NAME; SAVE says no space before a line number and that
         a file of that name is replaced. `BASLOAD` tests SAVE over T.BAS, NAME, NAME onto
         HELLO.BAS (EXISTS), NAME of a missing file, KILL twice.
       - Trap: `tools/build.py` cannot write `build/SD.IMG` while the user's emulator runs
         (PermissionError at mksd); the ROM and `build/DOS` are written before it. Tests use
         their own card.
       - Trap: `tests.py --update` cut `HELPBAS.OUT` at 2 s; its golden was spliced by hand.
       - Tests: `BASLOAD` ok 0.8 s, `BASHELP` 1.2, `HELPBAS` 2.4, `BASRUN` 0.8, `BASBOOT` 0.9.
         `make all verify` ok (1459 ms). ROM build 1205 ms, the new baseline.
     - Step 6 done (2026-10-20), step B: `FILES ["pattern"]`, details in
       `MSBASIC/docs/changes.md`. The shell's format, hidden, system and directories listed, a
       directory's name lists its names, no pattern the current directory, `ISCNTC` each name.
       The find buffer is `DOS_BUF` plus 19 bytes; `FILES_COUNT` 4. +275 bytes (estimate was
       185), RAM +23 (`IORAM` 736 of 768). Bank 2: 12884 used, 3500 free. `sim`, `cbmbasic1`,
       `cbmbasic2` unchanged.
       - `HELPBAS.HLP`: topic FILES. `BASLOAD` tests `FILES "*.BAS"`, `FILES "DOCS"`,
         `FILES "NOSUCH.*"`, `HELP FILES`. Checked by hand once: plain `FILES` (the card root,
         29 files), `FILES "docs\"`, FILES in a program followed by PRINT.
       - Tests: `BASLOAD` ok 0.8 s, `BASHELP` 0.7, `HELPBAS` 1.6 (golden list spliced from
         BASHELP's), `BASRUN` 0.6, `BASBOOT` 0.5. `make all verify` ok (1035 ms). ROM build
         979 ms, the new baseline; `build/SD.IMG` was written.
     - Step 7 done (2026-10-20): the GW-BASIC full-screen editor (the user's request: "what
       GW-BASIC does"). The user asked what `EDIT n` is; it is not built, and no answer came.
       - ROM call 50 `con_screen` (`console.s`): the arrows, Ctrl+Left and Ctrl+Right a word,
         Home, End, Ctrl+Home, Ctrl+End, Esc, Ins (a cursor move ends insert mode), Del,
         Backspace, Tab. Enter returns the cursor's row, trimmed, from the start column on the
         start row. A line is one row (`LINE_MAX` 80). A Ctrl+C caught in mode 2 ends the line
         empty: `con_in` returns 0 then, while `con_end_key` is $FF. `con_file` is the handle-0
         test, shared with `con_read`. VERA port 1 (`VERA_DATA1`, new in `mem.inc`) shifts a
         row for Del and insert.
       - The paste queue: `KBD_EXTENDED` $E0 then a scan code is an extended key; `\XE0\X48` in
         a `.IN` is Up. Trap: x16emu -bas ends the paste at `\X00`. `kbd_pop` is the queue's
         shift as a routine.
       - MSBASIC `inline.s` calls `con_screen` in place of `con_line`: 0 bytes.
       - Bank 0 +618 bytes (CODE +573, RODATA +45; estimate was 450), 7076 free below $FFA0.
         KERNELRAM +3 (`scr_row`, `scr_col`, `scr_insert`).
       - Not done: the insert-mode cursor shape, lines longer than a row. `EDIT n` and the
         F-key soft keys were started, then cancelled by the user and moved to
         `MSBASIC/TODO.md` section 6 with their design.
       - New test `BASEDIT` (in `SHELL_ROM_TESTS`): insert, Del, Backspace, Esc, Ctrl+Left,
         Ctrl+C, Up onto a listed line to fix it, INPUT past its prompt. ok 0.5 s.
       - Tests: `BASBOOT` ok 0.7 s, `BASRUN` 0.5, `BASLOAD` 0.9, `BASHELP` 0.8, `HELPBAS` 1.5,
         `SHTAB` 0.6, `SHELL` 0.5, `SHVARS` 0.6. `make verify` ok (792 ms). ROM build 932 ms
         after a 3767 ms build that recompiled everything for the new `DOS.UXI`.
     - `.IN` files untracked (bda8b39); `.gitignore` drops `tests/*.IN`, `UXCBASIC/tests/*.IN`.
     - Done, M4 (2026-10-20, 72b6511): `tools/tests.py --msbasic [name ...]` types each
       `MSBASIC/tests/name.bas` into MSBASIC at the shell, then `QUIT`, and compares the
       transcript after the banner with `name.out` (the sim's), or `name.rom.out` where the
       target differs by design. `--msbasic --update` writes `name.rom.out`; both are local.
       - Test changes: `labels.bas` names its label `FINISH`, not `QUIT` (a 6502dos keyword: the
         line `400 QUIT:` left BASIC). `vera.bas` pokes VRAM 0 with 66 before it reads it; the
         ROM read random values there. Sim goldens regenerated, only the echoed lines changed.
       - `name.rom.out` written for `hexbin` (FRE(0) -28008), `vera` (real VRAM), `textat` (no
         Esc 7/8 or color codes; `con_cursor`/`con_colour`).
       - 31 tests, run one at a time: 28 ok, 0.5 to 1.0 s each (`pause` 1.0). 3 fail, waiting
         on the user:
         - `files`: the 8th OPEN gives ?FILE NOT FOUND, the sim ?FILE LIMIT at the 11th. The
           kernel's handles run out first. Fix proposed: in `handle_io.s`'s open, under
           `DOS6502`, `cmp #ERR_TOO_MANY_FILES` / `beq @toomany`, 4 bytes. Then a `rom.out`.
         - `linein`: lines of 80 and more are cut at 79 (`con_screen` is one row; known).
         - `screen`: `con_screen` returns the whole row, so text left on the row right of a
           typed line joins it: `COLOR 2:COLOR 255,4:PRINT "C"` typed on a row with old output
           gave ?SYNTAX ERROR. Shown also with `PRINT 1` on a row holding `JUNK` at column 40:
           ` 1  0`. GW-BASIC's editor does the same. Option: clear the rest of the start row
           when `con_screen` starts. Plus the color codes, which need a `rom.out`.
       - `tests.py`'s docstring: `\XE0` escaped, which ended a SyntaxWarning at each run.
       - ROM build 1933 ms (recompiled after the revert of `console.s`). `BASBOOT` 0.5 s and
         `BOOT` 0.4 s still ok with the normal mode. MSBASIC `make all` 819 ms; sim `labels` and
         `vera` ok.
     - Done, the 65C02 savings pass over `6502dos_extra.s` (2026-10-20), the user's request:
       -31 bytes, `IORAM` -1 (`DOS_TICK`). Details in `MSBASIC/docs/changes.md`. Bank 2: 12853
       used, 3531 free. `IORAM` 735 of 768.
       - `TA_INK` merges by `eor`/`and #$0F`/`eor` (-5, -6 cycles) and shares `DOS_SETCOLOR`
         with `TA_RESTORE` (-2); `COLOR` ends in `TA_INK` (-13); `DOS_R0NAME` for `K_OPEN`,
         `KILL`, `FILES_FIRST` (-9); `K_JIFFY` keeps the tick on the stack (-2).
       - Checked by hand with `VPEEK(1,1)` after `CLS`: `COLOR 3,5` gives $53, `TEXTAT ..,2`
         then $52, `COLOR 12` and a `TEXTAT` with no color $5C.
       - Not done, a proposal: the shared sources assemble as 65C02 for `6502dos`, but use no
         65C02 opcode outside `.ifdef DOS6502`. `stz` and the like there need an `.ifdef` or
         a macro at each site.
       - Tests: `--msbasic` `textat` ok 0.7 s, `pause` 1.2, `hexbin` 0.7, `vera` 0.6; `screen`
         and `files` fail as before. `BASLOAD` 0.9, `BASBOOT` 0.5, `BASHELP` 1.5, `BASRUN` 0.7.
         MSBASIC `make all verify` ok (1236 ms), `make test` 31/31 (1246 ms). ROM build 1007 ms,
         the new baseline.
     - Full suite after the 65C02 pass: 56 tests, 0 failed, 48.2 s; the longest `SHREDIR`
       2.0 s. Steps since the full suite: 0.
     - Done, the card keeps the X16's files (2026-10-20), the user's request: a BASIC program
       saved on `build/SD.IMG` was lost at the next build. HostFS (`-fsroot`) is out: x16emu
       traps the stock KERNAL's entry points, and 6502DOS reads the card by SPI.
       - `mksd.read(image)` returns each file and folder of a FAT32 image: the path, the bytes,
         the time.
       - `build.py` `make_card`: gathers `sd`, the build outputs, `tests/sd` and `card` in
         `build/card`, `card` winning a shared name, then writes `SD.IMG` and `build/SD.SUM`
         (each path and its SHA-1). Before that, `pull_card` copies into `card` what the X16
         added or changed since `SD.SUM`, and deletes from `card` what it deleted. Without
         `SD.SUM`, only paths not in `build/card` are copied. It prints `card: kept`/`deleted`.
         `SD.IMG` open in x16emu: exit 1, "close x16emu".
       - `card/` is gitignored. A build file deleted on the X16 comes back at the next build.
       - Checked with a fake X16 save (an image rewritten by `mksd.make`): a new file, a
         long-named folder and a changed `README.TXT` reached `card/` and the next image; a
         second build kept nothing; deleting them on the card emptied `card/`.
       - ROM build 1314 ms, the new baseline (+0.3 s: the copy to `build/card` and the read
         back). `BOOT` ok 0.5 s. Steps since the full suite: 1.
       - Docs owed: PLAN's card paragraph (line 1112) names `build.py` writing `SD.IMG` from
         `sd` only.
     - Done, test files in `C:\TEST` (2026-10-20), the user's request, to keep the root for
       their own folders (`PROGRAMMING\BASIC` samples): `make_card` puts the `src/bas` COM
       files but `CMDSHELL.COM` (ARGS, ASK, KEYTEST, SHOW) and the `tests/sd` entries in the
       card's folder `TEST`. The test card `build/tests/SD.IMG` is unchanged. ROM build 1179 ms,
       the new baseline. `BOOT` ok 0.5 s. Steps since the full suite: 2.
     - Done, lower-case 8.3 names (2026-10-20): `mksd` gave a name that fits 8.3 only its 8.3
       entry, so the user's `sd/programming/basic` showed as `BASIC`. A name that fits 8.3 with
       a lower-case letter now also gets a long name, as typed, with its upper-case 8.3 name as
       the alias. `startup.cmd` now shows in lower case too. `tests/sd` has no such name, so the
       tests are unchanged. ROM build 1363 ms, the new baseline. `BOOT` ok 0.5 s. Steps since
       the full suite: 3.
     - Done, LIST with no space (2026-10-20): MSBASIC's `LIST` printed a space before each line
       number, the sign place of `FOUT`. `LIST_NUMBER` moves to `float.s` for `CONFIG_HOSTED`
       and always skips it, so `sim` and the ROM match. 6 bytes and 7 cycles a line saved in
       bank 2; `sim` 17 bytes more; `make verify` matches. The 19 local `.out` goldens with
       LIST output and `hexbin.rom.out`, `textat.rom.out` are updated. ROM `bitfn`, `hexbin`,
       `textat`, `block` ok 0.5 to 0.6 s; ROM `files` fails only on the known FILE LIMIT line.
       ROM build 1275 ms, the new baseline. Steps since the full suite: 4.
     - Done, HDIR (2026-10-20): a HotDIR port from the user's FreeBASIC source
       (github.com/jakebullet70/HotDir). `src/utils/hotdir/HDIR.UXB` compiles to the card's
       `UTILS\HDIR.COM`, 13372 bytes; its source goes to `UTILS\SRC\HOTDIR`. `build.py`
       `compile_utils` does each `src/utils/FOLDER`; `tests.py` puts `build/UTILS` on the test
       card. The user's choices: the name `HDIR`, `src/utils/hotdir`, a short X16 list of
       extension colors, the extras `-a` (skip hidden and system), `-t` dates (and `-d`), plain
       output when redirected, `C:\UTILS` in `PATH$` (the user's `sd/startup.cmd`).
       - Switches `-1`..`-9`, `-l`, `-n -e -d -s`, `-t`, `-a`, `-c`, `-?`, combinable. 256
         names at most, 43-byte records in an 11 KB table, insertion sort of an index array.
         Pause at each full screen; Esc or Ctrl+C there ends it. The footer is the counts and
         `DISKFREE`'s free space and size.
       - Tests `HDIR` 1.3 s, `HDIRARG` 1.2 s, local `.IN`/`.OUT`. `TREE` and `FILES` goldens
         updated for the folder `UTILS` in the root; `SHTAB`, `WHERE`, `CMDLETS`, `DIRS`,
         `BASBOOT` ok. Build 1595 ms, the new baseline. Steps since the full suite: 5.
     - Done, HDIR plain output (2026-10-20; the user agreed the asm): `api_ioctl` subfunction
       0, device info: r0 = the driver's `DEV_` bits for a device, 0 for a file. +26 bytes in
       the kernel. `DOS.UXI`: `IOCTL_INFO` and `DEVICE_CHAR`, `_CLOCK`, `_NUL`, `_STDOUT`,
       `_STDIN`. HDIR is plain when handle 1 lacks `DEVICE_STDOUT` (a file, `NUL`): no colors,
       no pause, no `-c` clear, lines drawn with `-`, `|`, `+`. The footer counts its own
       columns, not `POS(0)`, which is the screen's column. HDIR 13713 bytes (+341).
       - Tests `HDIRRED` 0.7 s (new, local: `HDIR -1c TO \OUT.TXT`, `HDIR DOCS TO NUL`),
         `HDIR` 1.3 s, `HDIRARG` 1.1 s, `MORE` 0.8 s, `HEAD` 1.0 s. Build 1598 ms, the new
         baseline (a full rebuild after the kernel and `DOS.UXI` change took 4065 ms). Steps
         since the full suite: 6.
     - Done, the doc batch (2026-10-20). `HELP.TXT`: topics `HELPBAS` and `HDIR`. PLAN:
       `HELPBAS`, the card's `\UTILS`, `HDIR`, the `src/utils` folder row, `ioctl` subfunction
       0 under the driver header, the card paragraph (`card`, `SD.SUM`, `\TEST`), section 11's
       utilities. `MSBASIC/CLAUDE.md`: `HELP`, `LOAD`, `SAVE`, `KILL`, `NAME`, `FILES`,
       `K_READ`'s buffer, `con_screen`. `MSBASIC/TODO.md` section 6. No docs are owed.
       - The `CMDLETS` golden's topic list gains `HELPBAS HDIR`; the free counts are
         unchanged. `CMDLETS` ok 1.6 s. Build 1964 ms, the new baseline. Steps since the full
         suite: 7; the full suite is due next.
     - Open: the user's SAVE error, not reproduced; wait for the message and steps.
   - Banked RAM review (the user, 2026-10-20). The fixed save banks 1 to 20 hold 160 KB of a
     512 KB machine. Banks 1 to 5 (level 0) take the boot's RAM when `boot.s` runs the shell
     with `exec`, and nothing restores it: `boot.s` runs the shell again when it ends. Banks 6
     to 10 (level 1) save the shell while a program runs. Banks 11 to 20 serve levels 2 and 3.
     The order proposed; only 1 is agreed:
     1. Done (2026-10-20), the packed save stack (the user's choice over fixed levels: depth 0
        is also the monitor, whose tests at $1000 exec and need their RAM back). Each `exec`
        saves the pages from `PSP` to `PSP_TOP` and a page of zero page right after the save
        of the level before, in banks 1 to `SAVE_BANKS` (10). `save_bank` and `save_page`
        (KERNELZP, `EXEC_LEVELS + 1` bytes each, relative so reset's zeroing starts level 0
        at bank 1 `$A000`) hold where each level's save starts. `next_page` steps to the next
        save page and returns carry set at VARBANK: the save fails with error 8, and
        `api_exec` restores `RAM_BANK` and closes the file. `EXEC_LEVELS` stays 4 for the
        heap floors. Boot sets `PSP_TOP` to `>PSP` before it runs the shell, so it saves 2
        pages; `@monitor` sets it back to `>PROGRAM_END`. VARBANK is bank 11 (`HEAP.UXI`,
        `tests/HEAP.S`). Frees 80 KB (banks 12 to 21). Two full-size saves fit (306 of 320
        pages); a UXCBASIC program saves only to its end, which `uxc_link` puts in `PSP_TOP`.
        - CODE +36 B (bank 0), KERNELZP +10 B (now `$80-$E4`). A save costs about 12 cycles
          a page more (the `jsr next_page`). Boot's shell `exec` copies 2 pages, not 153.
        - X after `exec` is now `exec_depth`; the call promises no X. The goldens of `EXEC`
          (also: the `N` chain is 2 deep, exit code 9), `HEAP` and `ENDCODE` take it.
        - `tools/api.py`: `exec` describes the save and error 8; `str_heap` says bank 11.
        - Build 4308 ms (all programs recompiled for `HEAP.UXI`), then 1355 ms, the new
          baseline. Tests: `EXEC` ok 0.7 s, `HEAP` 0.5, `BOOT` 0.4. Full suite 52.4 s: 6 of
          59 failed, re-run one at a time after a golden update: `ENDCODE` ok 0.5 (X), `DUP`
          0.4 (stale since 6a0177e: `IOCTL 0` is now subfunction 0), `DOSAPI` 0.7 (stale since
          6188bdd: the root has `UTILS`), `BASRUN` 0.5, `BASLOAD` 0.8, `BASEDIT` 0.4 (stale
          since 8a795f5: LIST prints no space before a line number). Steps since the full
          suite: 0.
        - No test runs boot's re-run of the shell: no shell command ends the shell.
        - Done, the doc batch (2026-10-21). PLAN section 3: the memory map (save banks 1 to
          10, VARBANK bank 11, banks 12 and up free) and VARBANK; section 7: the packed save,
          boot's `PSP_TOP`, the nesting rule; section 13: the allocator question names banks 1
          to 10. Items 2 to 5 stay here until agreed. No docs are owed. No build, no test.
          Steps since the full suite: 1.
     2. PLAN step 10: a kernel allocator, GPC `BANKMGR` style (lowest free bank, free, count)
        with an owner byte per bank in a 256-byte table in bank 0 (`$AC00`), so `exit` frees a
        program's banks. Owner = a unique PSP id, so `keep` needs no re-tag. `exec` takes its
        save banks from it, only as many as `PSP_TOP` needs. `str_heap` checks the owner.
        Boot counts the banks. Calls 29 and 30 take a size in A (XMS-style blocks later). XMS
        chains and `xms_move` wait for a RAM disk or arrays that span banks. No fixed bank
        numbers (`CLAIM n`) in 6502DOS. About 110 B ROM, in ROM bank 1.
        - Done, 2a (2026-10-21; the user said go): `src/asm/banks.s`, in ROM bank 0 beside
          `exec`, which calls it. `BANK_OWNER` `$AC00` in RAM bank 0: 0 free, `BANK_SYSTEM`
          $FF for bank 0, the save banks, VARBANK and the banks the machine lacks, else
          `exec_depth` + 1 of the taker; `BANK_FIRST` $80 marks a run's first bank.
          `bank_init` (reset, after `heap_init`) probes bank 64, then 128: missing when a byte
          written there reads back wrong or lands in bank 0. Call 29 `bank_alloc`: A = a size,
          the lowest run of that many free banks that follow each other; A = 0 counts the free
          banks. Error 8. Call 30 `bank_free`: A = a run's first bank of the running program,
          else error 9; frees the run. `bank_exit` in `exec_unwind`, before `dec exec_depth`,
          frees the ending program's banks (256 entries, about 4400 cycles).
          - CODE +189 B, KERNELRAM +1 (`bank_want`). Not in this step: `exec`'s save banks from
            the allocator (2b), `str_heap` checks the owner and `HEAP.S` takes its bank from
            `bank_alloc` (2c), `MEM`, `keep`.
          - New test `BANKS` (`tests/BANKS.S`, child `tests/com/BANKKID.S`): counts, runs,
            a run past a lone free bank, errors 8 and 9, a child's 3 banks freed at exit.
          - Build 1403 ms, the new baseline. Tests: `BANKS` ok 0.4 s, `EXEC` 0.7, `HEAP` 0.5,
            `BOOT` 0.3. Docs owed: PLAN section 3 (the owner table, the probe, the run calls,
            bank 0 not bank 1), section 4's row, section 11 step 10 in part. Steps since the
            full suite: 2.
        - Done, 2b (2026-10-21; the user said go): each `exec` save is its own run from
          `bank_alloc`, (`PSP_TOP` - `>PSP` + 2 pages + 31) / 32 banks, from `$A000` of its first
          bank; no packing. `save_bank` (KERNELZP, `EXEC_LEVELS` bytes) holds each level's first
          bank; `save_page` and `next_page` are gone (the page step is inline). The save is
          tagged as the parent's (`exec_depth` + 1 before the `inc`), so the parent's
          `bank_free` frees it at the end of the copy back, in `parent_copy`. No free run gives
          error 8. `SAVE_BANKS` is gone; VARBANK stays 11 (`= 11` in `mem.inc`). `bank_init`
          frees banks 1 to the top and marks VARBANK system: 62 free on x16emu. A full save
          takes 5 banks, boot's shell save 1. The depth is now bound by `EXEC_LEVELS` (4).
          - CODE +11 B, KERNELZP -6 B (now `$80-$DE`). A save or copy back costs about 14
            cycles a page less (no `jsr next_page`), plus the scan of `bank_alloc`.
          - `tools/api.py`: `exec` says a run from `bank_alloc`.
          - Goldens: `BANKS` (new bank numbers; the save takes 12 to 16), `EXEC` (the `N`
            chain is 4 deep, exitcode 11; X after `exec` is now the bank after the freed run),
            `HEAP` and `ENDCODE` (X only). `tests/BANKS.S` and `tests/EXEC.S` comments updated.
          - `str_heap` still refuses banks below VARBANK (`HEAP.S` result 10, bank 5): 2c.
          - Trap: a test whose output departs from its golden shows "got" cut at the first
            differing line, which looks like a hang after `G 1000`. Run `--update` and diff.
          - Build 1847 ms, the new baseline. Tests: `BANKS` ok 0.4 s, `EXEC` 0.8, `HEAP` 0.5,
            `ENDCODE` 0.6, `BOOT` 0.4, `SHELL` 0.5. Docs owed: as 2a, plus PLAN section 3's map
            rows for banks 1 to 10, section 7's packed save (now runs), section 13's allocator
            question (answered). Steps since the full suite: 3.
        - Done, 2c (2026-10-21; the user said go): `str_heap` takes bank 11 as before; any
          other bank must have `BANK_OWNER` & ~`BANK_FIRST` = `exec_depth` + 1 (a bank of any
          run the program took), else error 9. It reads `BANK_OWNER` with `RAM_BANK` 0 and puts
          the caller's back by hand, not by `bank0`.
          - CODE +18 B. Not checked: a program that frees its heap's bank keeps `PSP_HEAP` on
            it until its exit.
          - `tests/HEAP.S` takes its bank from `bank_alloc` (`heap` at `$54`, one result more)
            in place of bank 22. Result 10 (bank 5) is a free bank, still error 9. Golden:
            `bank_alloc` gives 1, `str_alloc` A = 1, the results after it shift 3 bytes; SNAP3
            is the same. `tools/api.py` `str_heap` text and the `lib/HEAP.UXI` comments updated.
          - Trap: `git stash` then `build.py` regenerates `docs/API.md` from the stashed
            `api.py`, and `stash pop` then refuses. `git checkout -- docs/API.md`, then pop.
          - Build 1414 ms, the new baseline. Test: `HEAP` ok 0.7 s. Docs owed: as 2b, plus PLAN
            section 3's `str_heap` rule. Item 2 left: `MEM`, `keep`. Steps since the full
            suite: 4.
        - Done, 2d `MEM` (2026-10-21; the user said go): `src/scom/MEM.UXB`, `MEM [SILENT]`.
          `bank_alloc` with A = 0 gives the free banks; it prints `53 banks free, 424 KB` and
          sets `P1$` to the count. The call is inline, not a `DOS.UXI` wrapper: pyuxc keeps a
          FUNCT nothing calls, so a wrapper would grow every program. The saves of the
          programs that ran `MEM` are not free: from the monitor through the shell, 62 less 9.
          `HELP.TXT` has a `MEM` topic, and the `HELP` line names it.
          - `MEM.SCOM` 1511 bytes. ROM: none. No asm.
          - New test `MEMCMD` (`tests/MEMCMD.IN`, local): `MEM`, `MEM SILENT`, `P1$`. Golden
            `CMDLETS`: the topic list gains `MEM`.
          - Builds: 4134 ms (every `.UXB` compiled, the first build with a new `.UXB`), then
            1499 and 1381 ms; 1381 ms is the new baseline. Tests: `MEMCMD` ok 0.5 s, `CMDLETS`
            1.7. Docs owed: as 2c, plus PLAN section 8's `MEM` entry (no longer waits) and
            section 11 step 10's `MEM`. Item 2 left: `keep`. Steps since the full suite: 5.
        - Done, the doc batch (2026-10-21; the user said go). PLAN section 3: the memory map
          rows, Banked RAM (the owner table, the probe, the run calls, `exit`; XMS blocks marked
          not written), the `str_heap` rule and its trap; section 4's row for calls 29 and 30;
          section 7: the save as a run, its size, the parent frees it, the depth; section 8:
          `MEM`; section 11 step 10; section 13: the allocator question is gone. No docs are
          owed for item 2. No build, no test. Steps since the full suite: 6.
        - Done, 2e `keep` (2026-10-21; the user said go for the asm): call 28. `api_keep` in
          `exec.s` gives the program's banks to `BANK_KEPT` (`$FE`, `mem.inc`), which nothing
          frees, then ends as `exit` does with `exitcode` X = 3. `bank_exit` takes the new owner
          in Y: 0 frees, `exec_unwind` passes 0. `keep` with no program running is error 1. The
          kept program's handles close and its VARBANK strings drop, as with `exit`. The IRQ hook
          waits for `setvect`. `tools/api.py`: call 28 written.
          - ROM +18 bytes: `api_keep` 15, `ldy #0` 2, `tya`/`sta` for `stz` 1. `exit` +2 cycles,
            plus 2 a freed bank. `keep` scans the owner table twice, about 8800 cycles.
          - New test `KEEP` (`tests/KEEP.S`, `tests/com/KEEPKID.S`; `.IN` local): keep from the
            monitor (error 1), a child keeps 2 banks (code 7, X = 3), the count stays 60 after
            `BANKKID` exits at the same depth, `bank_free` of a kept bank (error 9).
          - Build 1466 ms, the new baseline. Tests: `KEEP` ok 2.0 s, `BANKS` 0.4, `EXEC` 0.7.
          - Full suite (step 7): 62 tests, 5 failed, 45.1 s. `FILES`, `HDIR`, `HDIRARG`, `TREE`:
            the root gains `BANKKID.COM` and `KEEPKID.COM`, `C:\DOS` gains `MEM.SCOM`.
            `CLOCKCMD`: `UPTIME` reads 6 s, not 5. Goldens regenerated, each diff only that;
            each 2.0 s.
          - Docs owed: PLAN section 3 (`keep is not written` in String heaps; `BANK_KEPT` in
            Banked RAM), section 7's `keep` bullet, section 11 step 10. Item 2 is done. Steps
            since the full suite: 0.
     3. UXCBASIC ROM-able output (PLAN section 12 item 6), then `CMDSHELL` in ROM banks (it is
        about 19 KB, so two banks). New commands stay `.SCOM` files on disk; a `BIND` alias
        can replace a ROM built-in. `CONFIG.SYS` `SHELL=` loads a disk shell instead.
        Parts (the user, 2026-10-21): 3a pyuxc only; 3b and 3c are asm, ask first.
        - Done, 3a (2026-10-21; the user said go, `#ORG`/`#DATA` spelling): pyuxc only.
          `#ORG address` puts the code at the address, with no `T_STUB` and no load address
          in the file. `#DATA address` puts the variables, then the array space, at the
          address, outside the file; the startup's one `T_ZERO` then clears both (`vr_n +
          bs_n` from VAR 0). Each once (`#ORG TWICE`, `#DATA TWICE`). `sb_scan` reads them
          (`dd_place_scan` in `uxc_dead.py`), so ON CASE tables see `lk_org`; `dd_keep_line`
          skips them in pass 2. Link: code past `$FFFF` is `PROGRAM TOO BIG`; data that
          meets the code is `#DATA OVERLAPS THE CODE`. `g.lk_size` is the file's bytes.
          - Without the directives the output is byte for byte the same: 103 programs
            (the tests, `src/bas`, `src/scom`) compiled by HEAD and by the new pyuxc.
          - New test `DATASEP` (`#DATA $6000`): the variables read 0, the addresses $6000,
            $6002, $6003, the string block at $6007, the array at $6013. It cannot show the
            clear of dirty RAM; checked by hand that `#ORG $C000` + `#DATA $0801` clears
            `$0801` for `vr_n + bs_n` bytes and stores page `$08` in `PSP_TOP`.
          - Test: `DATASEP` ok 0.6 s. No ROM build. Docs owed: `UXC-HELP.md` on `#ORG` and
            `#DATA`, UXCBASIC PLAN's ROM-able entry, PLAN section 12 item 6. Steps since the
            full suite: 1.
          - Left for 3b (asm): writable bytes inside runtime records (`R_ESTKH` 32,
            `R_KEY.mods` 1, `R_PRLONG.buffer` 13, `S_CHROUT` `got`/`out` (`out` starts at
            `STDOUT`), `S_CHRIN` `next`/`line` 84, `R_FIN.got`), and 6502DOS `R_FILE`'s
            `dec`/`inc` of a name's length byte, which is a literal for `OPEN("X", ...)`.
        - Done, 3b1 (2026-10-21; the user said "go asm"): no runtime record writes its own
          code.
          - Data records (`tpl/MACROS.ASM`): `#data size, zero` writes `.byte size, $FE +
            zero` and no code. Fields are `=` names in the `.block`. `#recdw` is a data word
            holding another record's address. MKTPL reads them (fixup count 254 or 255).
          - pyuxc: `rt_close` adds every record a used record names, before the startup, so
            the data records are known (`g.rt_dn_all`). They follow the temp pools, outside
            the file; `T_TOP` covers them. `rt_data_zero` emits `T_STZ` (new, `stz abs`) for
            each one with zero = 1. `rt_data_place` sets their addresses after the layout; a
            data record that joins later is `DATA RECORD LINKED LATE`. `dd_runtime_bytes`
            skips them.
          - Records: `R_ESTKH` data 32. New data `R_KEYMODS` 1 (zeroed), `R_LBUF` 13 (for
            `R_PRLONG`), `R_LINE` 84 (`next` zeroed, `line`; for `S_CHRIN`). `ZP_OUT` `$2B`
            (the output handle; `S_INIT` sets `STDOUT`, `chkout`/`clrchn` write it) and
            `ZP_GOT` `$2E` (the byte `S_CHROUT` writes and `R_FIN.getc` reads; `r0` points
            at it, no address word).
          - Sizes, 103 programs against 3a: every one smaller, 1671 bytes in all. 58 by 8
            (`S_CHROUT` 11 fewer, `R_PRSTR` 1 fewer, `S_INIT` 4 more), INPUT ones by 89 to
            102, LONG print by 53, files by 17 or 18, `KEYMODS` users by 5 or 6.
            `CMDSHELL.COM` 22048 (8 fewer). 6502DOS table 6866 to 6701 bytes. Cycles:
            `S_CHROUT` 9 fewer a character, `R_PRSTR` 1 fewer a string, `getc` 7 fewer a
            byte. Startup: 4 more each zeroed data record, 5 for `S_INIT`.
          - Checked by hand: `INPUT1` stores 0 at `$0BC8` (`R_LINE`, past the file's end
            `$0AAB`), and `PSP_TOP` gets page `$0C`.
          - Build 4258 ms, 24 programs compiled (2.8 s), the new baseline for a build that
            recompiles all. Tests: `PRINTS` ok 0.8 s, `INPUT1` 0.5, `LONGIN` 0.6, `LONG1` 0.5,
            `FILEW` 0.6, `FILER` 0.5, `KEYEXT1` 0.5, `DATASEP` 0.5. Steps since the full
            suite: 2.
        - Done, 3b2 (2026-10-21; the user said go): the 6502DOS `R_FILE` does not write the
          name. It has 3 entries, `append`, `write`, `read` (that order; BIT skips), which set
          `ZP_TMP` bit 7 for read, else bit 6 for append. `T_OPEN` calls `R_FILE.write`, new
          `T_OPENA` (id 270) `R_FILE.append`, `R_FIN` jumps to `R_FILE.read`. The stock
          `R_FILE` labels `write` and `append` at its start. pyuxc: on 6502DOS `sg_open` passes
          the name as it is (no letter, no `sg_open_join`) and emits `T_FOPEN`, `T_OPEN` or
          `T_OPENA`. An appended file that was made new is not sought.
          - Sizes against 3b1: `R_FILE` 24 bytes fewer (6502DOS table 6701 to 6685, `T_OPENA`
            8 of it). 6 programs smaller, 306 bytes: `FILEW` 114 (variable names lose the
            copy and the joins), `SHOW` 61, `FILEB`/`FILER` 39, `FILEERR` 27, `FILEINCLOSED`
            26. Cycles: an OPEN for reading about 60 fewer.
          - Build 4668 ms (24 programs recompiled), the new baseline. Tests: `FILEW` ok 0.7 s,
            `FILER` 0.5, `FILEB` 0.5, `FILEERR` 0.5, `FILEINCLOSED` 0.5. No test appends to a
            missing file (checked by reading). Steps since the full suite: 3.
          - Docs owed: PLAN line 1251 and UXCBASIC PLAN line 1493 still say `OPEN` passes the
            mode letter.
        - Done, 3b3 (2026-10-21; the user said go, asm ok): `R_FILE` drops `bra handle`, so a
          made file is sought to its end too (offset 0, one more API call per `O.WRITE`).
          `R_FILE` 2 bytes fewer (table 6683), the 6 programs with `OPEN` 2 bytes each. Build
          5136 ms, the new baseline. Tests: `FILEW` ok 0.7 s, `FILEB` 0.5, `FILEERR` 0.5.
          Steps since the full suite: 4.
        - Done, 3b4 (2026-10-21; the user said go): audit, no code changed. No template in
          `tpl/` or `tpl/UXDOS/` writes to a source string. Every store through a pointer goes
          to a destination block (`ZP_DST`, the temp `S0`, a READ buffer), an array element,
          a record field or POKE's address. `S_CHROUT` and `S_CHRIN` write data records only.
          3b is done. Steps since the full suite: 4.
        - Done, the doc batch (2026-10-21; the user said go). UXC-HELP: new topic Placing the
          code and the variables (`#ORG`, `#DATA`); `MKHELP.PY` 0.24 s, 40 topics. UXCBASIC
          PLAN: the ROM-able entry is done; the 6502DOS `OPEN` passes the name as it is. PLAN
          section 3: `BANK_KEPT`, `keep is not written` gone; section 7: the `keep` bullet;
          section 11 step 6d: `OPEN`; section 12 item 6. No docs are owed. No build, no test.
          Steps since the full suite: 5.
        - Done, 3c (2026-10-21; the user said "go on asm"): a UXCBASIC program in ROM bank 3.
          - `src/bank3/` holds one `NAME.UXB` (now `ROM3TEST.UXB`, with `#ORG $C000` and
            `#DATA $0801`), `bank3.s` (`.incbin` of the program at `$C000`, the `$FFA0` IRQ
            entry, the `$FFFA` vectors), `bank3.cfg`, and `stub.s` (7 bytes: `lda #3`,
            `sta ROM_BANK`, `jmp ROM`). `build.py` `build_bank3` compiles it to
            `build/bank3/BANK3.BIN`, links bank 3, appends it after MSBASIC's bank 2 (the ROM
            is 65536 bytes), and writes the stub to `build/bas/NAME.COM`. `make_templates` now
            runs before it. ld65 stops the link when the code reaches `$FFA0`.
          - Found: the kernel runs in bank 0 or 1, so a pointer it gets into `$C000-$FFFF`
            reads bank 0. A literal handed to `write` (PRINT), `open`/`create` or `exec`
            failed. The user chose: literals to RAM.
          - pyuxc: with `#DATA`, the strings lie at its address, then the variables, then the
            array space. New template `T_LITCOPY` (id 271, 50 bytes, inline) copies the
            literals there at startup from the label `%STRS` in the file (`lk_strs_copy`).
            Strings that join after it stop the link: `STRINGS ADDED LATE`. The overlap check
            starts at `lk_data`. Cost: RAM = the literals (CMDSHELL 1096 bytes), about 16
            cycles a byte at start (CMDSHELL about 18000). Table 6683 to 6755 bytes.
          - Without `#DATA` the output is byte for byte the same: 125 programs compiled by
            HEAD and by the new pyuxc; only `DATASEP` (its source changed) differs.
          - `DATASEP` now peeks the literal `"HI"` at `$6001` (2, 72) and W at `$6004`.
          - New test `ROM3` (`.IN` local): INPUT, a FUNCTION's string, an array, LONG, a file
            written and read back, `DOS.EXEC` of `ARGS.COM`, then `PEEK($01)` reads 3.
          - Build 4699 ms (all recompiled), the new baseline; bank 3 alone 1810 ms. Tests:
            `ROM3` ok 0.4 s, `DATASEP` 0.5, `SHBOOT` 0.5, `ASK` 0.4.
          - Full suite (step 7): 63 tests, 4 failed, 47.0 s. `FILES`, `HDIR`, `HDIRARG`,
            `TREE`: the root gains `ROM3TEST.COM` (9 bytes), and the compiled `.COM` sizes
            follow 3a and 3b (most smaller, `ENDCHILD.COM` 126 to 130). Goldens regenerated,
            each diff only that; each 2.0 s. Re-runs: `FILES` ok 0.4 s, `HDIR` 1.4, `HDIRARG`
            1.2, `TREE` 1.5. Steps since the full suite: 0.
          - Left for 3d: `CMDSHELL.COM` is 22048 bytes, more than one bank; the user chose a
            split across banks 3 and 4 (3d below).
        - Done, the doc batch (2026-10-21; the user said go). UXC-HELP Placing the code and
          the variables: the literals at `#DATA`, the kernel trap; `MKHELP.PY` 0.26 s, 40
          topics. UXCBASIC PLAN: the ROM-able entry. PLAN section 3: the ROM map (banks 2 and
          3), the trap on a pointer into `$C000-$FFFF` and the IRQ hook; section 10: the
          65536-byte ROM and `src/bank3`; section 12 item 6. No docs are owed. No build, no
          test. Steps since the full suite: 1.
        - 3d, `CMDSHELL` split across ROM banks 3 and 4 (the user, 2026-10-21; asm ok).
          `CMDSHELL` is 22046 bytes of code: 390 main, 18967 in 122 SUBs, 1523 startup and
          runtime, 1096 strings. A bank holds 16288 bytes below `$FFA0`. Parts, one a step:
          - 3d1 (done): ON CASE tables as fixups.
          - 3d2 (done): pyuxc `#ROMBANKS 3, 4` with `#ORG`. The SUBs at the tail, in code order, go
            to the second bank, as many as the first bank needs. Main code, the startup and
            the strings stay in the first. Each bank holds its own copy of the runtime records
            (CMDSHELL about 1.5 KB more). A call to a SUB in the other bank goes to a veneer
            in the caller's bank, 7 bytes a target: `lda #<S`, `ldy #>S`, `jmp far`. `far`, 23
            bytes at the same address in both banks just below `$FFA0`: `sta`/`sty` a RAM
            vector (a 2-byte data record), `lda #other`, `sta ROM_BANK`; in the other bank
            `jsr` to `jmp (vector)`; then `pha`, `lda #other`, `sta ROM_BANK`; back home `pla`,
            `rts`. It keeps X (the expression stack) and returns A/Y. About 50 cycles a call
            more than a JSR. A GOTO, a label or a jump into the other bank is an error. The
            JMP around each moved SUB is dropped (3 bytes). pyuxc writes two images.
          - 3d3 (done): `build.py` bank 4 (`bank4.s`, the `$FFA0` IRQ entry and vectors); the ROM
            becomes 81920 bytes. `ROM3TEST` splits across banks 3 and 4 and tests the calls
            both ways, X kept, BYTE, WORD, LONG and STRING results.
          - 3d4 (done): `CMDSHELL` in banks 3 and 4, started by `ROMSHELL.COM`.
          - 3d5 (done): the boot shell runs `C:\ROMSHELL.COM`, the shell in ROM.
        - Done, 3d1 (2026-10-21; the user said split across banks 3 and 4): ON CASE tables
          are fixups. Bug found: `cs_table` wrote each target as `g.lk_org + offset` with no
          fixup, so when dead-code stripping cut a SUB before an ON CASE, every target pointed
          past its body by the bytes cut (14 in a scratch test). Each table byte is now a
          `K_F_LO` or `K_F_HI` `K_SEC_CODE` fixup (`uxc_case.py`), so the split can move the
          table with its code too. No byte or cycle change; 2 fixups an entry at compile time.
          - 211 sources (tests, `src`, `src/utils`) compiled by HEAD and by the new pyuxc: only
            `ONCASE` differs, the same size, the table bytes fixed.
          - `tests/ONCASE.UXB` gains `SUB NEVER_CALLED` before the first ON CASE; the golden
            is unchanged.
          - Tests: `ONCASE` ok 0.7 s, `JUMPOUT` 0.5. No ROM build. Docs owed: none. Steps since
            the full suite: 2.
        - Done, aside before 3d2 (2026-10-21; the user asked for the free low RAM in `MEM`):
          `MEM` prints `38655 bytes low RAM free` first, then the banks line, and sets `P2$`
          to `38655`. The value is a constant: `exec` saves the parent, so every program gets
          all of `$0801–$9EFF`, and `keep` holds banks only. `HELP.TXT`'s `MEM` topic and PLAN
          section 8's `MEM` entry name the line and `P2$`, in that order.
          - `MEM.SCOM` 1582 bytes, 79 more. ROM: none. No asm.
          - `tests/MEMCMD.IN` (local) prints `P2$` too; golden updated (local).
          - Build 1922 ms, the new baseline. Test: `MEMCMD` ok 0.6 s. Docs owed: none.
            Steps since the full suite: 4.
        - Done, 3d2 (2026-10-21): pyuxc `#ROMBANKS first, second`, with `#ORG` and `#DATA`
          (else an error). New `uxc_rombank.py`; its docstring has the layout.
          - The link cuts the SUBs at the tail, in code order, into the second bank, the
            fewest that let the first bank fit. Each bank's file runs from `#ORG` to `$FFA0`,
            filled with `$FF`, and ends with `T_FAR` at `K_FAR` (`$FF89`). The second file is
            `NAME.PR2`; the result line adds `,SECOND NAME.PR2 <bytes>`, and the screen says
            each bank's bytes used.
          - New templates, ids at the end: `R_FARVEC` (2 bytes of RAM), `T_FAR` (23 bytes,
            S0 the other bank), `T_FARCALL` (the 7-byte veneer). New macro `#recind`
            (`jmp (record)`) in `MACROS.ASM`.
          - Each bank places only the runtime records its code names; the data records are
            placed once, for both. A GOTO or jump between the banks stops the link (`JUMP
            ACROSS ROM BANKS`, `GOTO ACROSS ROM BANKS`).
          - Bug found: `dd_strip` moved each live SUB's start but not its `K_SY_END`, so the
            ends were stale once a dead SUB was cut. `dd_records` moves it too. No output
            change.
          - Cost: 7 bytes a SUB called across, 23 a bank, 2 of RAM; 3 bytes saved a SUB moved.
            About 50 cycles a call across. No change without `#ROMBANKS`: the 211 sources
            compile byte-identical to HEAD.
          - Checked with a scratch checker (`T_FAR` in both, every veneer, every SUB call):
            a generated 28-FUNCTION program, one with STRING and LONG FUNCTIONs, one small
            program, and `CMDSHELL` with `#ORG $C000`, `#DATA $0801`: bank 3 16008 bytes,
            bank 4 7120; SUBs 104 to 121 moved; 114 calls across, 10 veneers in bank 3 and 56
            in bank 4. Not yet run: that is 3d3.
          - Build 4423 ms (every program recompiled, the template table changed), the new
            baseline. Test: `ROM3` ok 0.6 s. Docs owed: `UXC-HELP.md` (`#ROMBANKS`),
            `pyuxc/README.md` (the result line). Steps since the full suite: 5.
        - Done, 3d3 (2026-10-21; the user said go): `ROM3TEST` runs from ROM banks 3 and 4.
          - pyuxc: `#ROMBANKS first, second, NAME` takes an optional SUB or FUNCTION name: it
            and every SUB after it in code order go to the second bank, and more before it
            when the first bank needs (`g.rb_name`, `g.rb_start`). A name that is not a live
            SUB stops the link: `#ROMBANKS SUB NOT FOUND`. Compile time only. `ROM3TEST` (2 KB)
            needs it to split at all.
          - `src/bank3/bank3.s` and `bank3.cfg` are now `bank.s` and `bank.cfg`, assembled
            once a bank with `-D BANK=3` and `-D BANK=4`; `.incbin .sprintf("BANK%d.BIN",
            BANK)`. Segment `FARIRQ` (was `FARIRQ3`); `nmi` (an `rti`) moved there from CODE,
            since the file now fills CODE to `$FFA0`.
          - `build.py` `build_bank3` compiles to `BANK3.BIN` and `BANK4.BIN` (empty when the
            program fits bank 3) and appends banks 3 and 4: the ROM is 81920 bytes.
            `uxb.compile(source, program, second)` copies the `,SECOND` file to `second`, or
            removes it; a `#ROMBANKS` source counts as up to date only when both exist.
          - `ROM3TEST`: `#ROMBANKS 3, 4, FAR_BYTE`. Bank 3 2365 bytes, bank 4 698; 6 veneers
            in bank 3, 2 in bank 4; 11 of 14 SUB calls cross. It prints `42 2000 1000000`
            (BYTE, WORD, LONG), `217` (`5 + FAR_WORD(3) * 2 + FAR_BYTE(1) * 100`: X kept),
            `HELLO, ADA! BANK 4` (a STRING; bank 4 calls `GREETING` in bank 3), `115` (bank 4
            to 3 to 4) and `SUB IN BANK 4`. `ROM3.OUT` updated (local).
          - Cost: ROM 16 KB more (bank 4). The scratch checker: bad 0. The 211 sources: only
            `ROM3TEST` differs from HEAD.
          - Build 4582 ms (every program recompiled, pyuxc changed), the new baseline. Tests:
            `ROM3` ok 0.4 s, `SHBOOT` 0.4. Docs owed: `UXC-HELP.md` (`#ROMBANKS` with the
            name), `pyuxc/README.md` (the result line), PLAN line 1183 (`bank.s`, bank 4, the
            81920-byte ROM). Steps since the full suite: 6; the next step runs it.
        - Full suite (step 7, 2026-10-21): 63 tests, 0 failed, 50.3 s; slowest `HELPBAS` and
          `GREP` 1.9 s. Steps since the full suite: 0. Next: 3d4.
        - Done, 3d4 (2026-10-21; the user said go): `CMDSHELL` runs from ROM banks 3 and 4.
          - An included file cannot include another, so the shell's code moved from
            `src/bas/CMDSHELL.UXB` to `src/bas/CMDSHELL.UXI`, which includes nothing.
            `CMDSHELL.UXB` is the header comment and 3 lines: `#INCLUDE` `DOS.UXI`,
            `HEAP.UXI`, `CMDSHELL.UXI`. `CMDSHELL.COM` is byte for byte the same.
          - `src/bank3/ROMSHELL.UXB`: `#ORG $C000`, `#DATA $0801`, `#ROMBANKS 3, 4`, then the
            same 3 includes (`../bas/CMDSHELL.UXI`). `build.py` writes `build/bas/ROMSHELL.COM`
            (the 9-byte stub). `ROM3TEST.UXB` moved to `attic/`; it runs again when it is the
            one `.UXB` in `src/bank3`.
          - Bug found: `T_LITCOPY` ran `ldy #0` after `#hi ldx, S2`, so `page beq part` saw Z
            from the `ldy` and copied no whole page: only the literals' first `count AND 255`
            bytes reached RAM. `ROM3TEST`'s literals were under 256 bytes. The two lines are
            swapped. No byte or cycle change.
          - Bank 3 16008 bytes, bank 4 7120; SUBs 104 to 121 in bank 4; 10 veneers in bank 3,
            56 in bank 4; 114 of 434 SUB calls cross (about 50 cycles each). `R_FARVEC` at
            `$2D74`. The scratch checker: bad 0. ROM: no change in size (81920).
          - Test `ROM3` (`.IN` and golden local) now runs `ROMSHELL.COM`: `VER`, `PRINT 6 * 7`,
            a string variable, `ARGS ONE TWO` (a child), `IF`, the script `SCRIPTS\HELLO`,
            `END`.
          - Builds: 4773 ms (every program recompiled, the template table changed), then 2398
            ms, the new baseline. Tests: `ROM3` ok 0.4 s, `DATASEP` (UXCBASIC) 0.6, `SHELL`
            0.6. `FILES`, `HDIR`, `HDIRARG`, `TREE`: the root has `ROMSHELL.COM` in place of
            `ROM3TEST.COM`; goldens regenerated (local), each diff only the name; then ok 0.4,
            1.4, 1.1, 1.5 s.
          - Docs owed: `UXC-HELP.md` (`#ROMBANKS` with the name), `pyuxc/README.md` (the
            result line), PLAN line 1183 (`bank.s`, bank 4, the 81920-byte ROM, `ROMSHELL.UXB`,
            `CMDSHELL.UXI`). Steps since the full suite: 1.
        - Done, 3d5 (2026-10-21; the user said go): `boot.s` `SHELL_PATH` is
          `C:\ROMSHELL.COM`, so the ROM boots to the shell in banks 3 and 4. The 9-byte stub on
          the card starts it. The path has the length of `C:\CMDSHELL.COM`: ROM 0 bytes. With no
          `C:\ROMSHELL.COM` the ROM goes to the monitor, as before. `CMDSHELL.COM` is still
          built and on the card.
          - Build 1992 ms, the new baseline. Tests: `SHBOOT` ok 0.6 s, `BASBOOT` 0.5, `BASRUN`
            0.5, `HELPBAS` 1.9, `BASHELP` 0.7, `BASLOAD` 0.8, `BASEDIT` 0.5. No golden changed.
          - Docs owed, added: PLAN lines 565 to 568, 1334 and 1397 name `C:\CMDSHELL.COM` as the
            boot shell. Steps since the full suite: 2.
        - Fix, 3d5 (2026-10-21; the user: `RUN.BAT` boots the old shell): `build.py` put
          `ROMSHELL.COM` in the card's folder `TEST`, so `build/SD.IMG` had no
          `C:\ROMSHELL.COM`. The tests missed it: their card holds each program in the root.
          `build.py` now puts `ROMSHELL.COM` in the root with `CMDSHELL.COM`.
          - Build 2004 ms, the new baseline. The ROM did not change. A scratch boot of
            `build/6502DOS.ROM` on a copy of `build/SD.IMG` reaches the shell prompt; `VER`
            and `DIR` run, and `DIR` lists `ROMSHELL.COM` in the root. No test card changed, so
            no test ran. Steps since the full suite: 3.
        - `CMDSHELL.COM` stays on the card as the RAM build of the shell (the user's choice).
          `sd/CMDSHELL.TXT` says what it is. Build 1677 ms, the new baseline. A scratch boot
          types the file. No test ran. Steps since the full suite: 4.
        - TED Shift+F1, DOS help (2026-10-21; the user picked a prompt filled with the word at
          the cursor): `SHOW_DOS_HELP` takes the letters and digits around the cursor, at most
          19, and asks `DOS help on:` on the status row through `DOS.CON_EDIT`. Enter clears the
          screen, sets P1$ to the topic, since `HELP.COM` reads P1$ and not the tail, runs
          `C:\DOS\HELP.COM` with `DOS.EXEC`, and waits for a key. An empty topic lists the
          topics. Tab or an extended key goes back; Esc does not end a `CON_EDIT` line, so Esc
          is not a cancel. TED sets `PSP_TOP` to `$9E` at start-up, so exec saves the text and
          the clipboard (5 banks). TED.HLP gains a Shift+F1 row.
          - `TED.COM` 11953 bytes, 1140 more: P1$ set 335, word scan 139, exec 144, CON_EDIT
            58, topic build 71, prompt 36, error 33, the rest 296; the `PSP_TOP` store and the `CASE` 25. The text
            pool loses the same.
          - Build 2109 ms, the new baseline. `tests/TED.IN` gains a run: `mem.`, Left,
            Shift+F1 shows MEM; Shift+F1 with the word erased lists the topics; Shift+F1, Tab
            goes back. Golden regenerated, diffed: only the TED.HLP row and the new run. TED ok
            2.5 s. Steps since the full suite: 5.
        - TED Shift+F1 without exec (2026-10-21; the user asked TED to read the help itself):
          F1's `SHOW_HELP` became `SHOW_TEXT(DOS_HELP)`. With 0 it shows `C:\DOS\TED.HLP` as
          before. With 1 it reads `C:\DOS\HELP.TXT`: a line `:HEADING` starts a topic; the
          heading is compared in place with the global `TOPIC`, through `@TOPIC + 2`, each
          letter made a capital, so no `UCASE$` or string compare is linked. The topic's lines
          show until the next heading; no topic shows the headings. A topic not found sets
          MESSAGE to `No help for TOPIC` and skips the key wait. The exec, P1$ set and the
          `PSP_TOP` store are gone.
          - `TED.COM` 11862 bytes, 91 less than the exec version, 1049 more than before
            Shift+F1: the Shift+F1 routine 563 (word scan and topic build 422), heading parse
            176, message 83, topic end 33, the rest of `SHOW_TEXT` about 194. A first form
            with string parameters, `UCASE$` and a heading string was 12070.
          - Build 2079 ms, the new baseline. `tests/TED.IN` gains Shift+F1, the word erased,
            `zz`, Enter. The page is drawn only when no key waits, so the message does not
            show in the transcript; the next prompt follows the clear at once, so no key wait
            ran. Golden regenerated, diffed: the topic list loses its trailing CR LF, one
            more `ESC[0m`, the new run. TED ok 1.6 s. Steps since the full suite: 6.
        - Shell language help (2026-10-21; the user chose topics in `HELP.TXT`, no code):
          `src/dos/HELP.TXT` gains 32 topics from `CMDSHELL.UXI`: SHELL (the overview and the
          statement list), SCRIPTS, VARIABLES, EXPRESSIONS, PRINT, INPUT, IF, REPEAT, GOTO,
          GOSUB, ONERROR, END, REM, RUN, FILES, LIST, COPY, BIND, CLS, BEEP, LOCATE, WAIT,
          PAUSE, REDIRECT, and one-line pointers ENDIF, ENDREP, RETURN, DIR, TYPE, TO, APPEND,
          FROM. PROMPT gains the `PROMPT$` codes; HELP points to HELP SHELL, and its 81-character
          line is rewrapped. 66 topics, 16424 bytes, from 9031; every line 80 characters at most.
          - PLAN §13 gains the option of one `docs/SHELL.md` that `build.py` makes the shell
            topics from.
          - Build 1910 ms, the new baseline. `HELP NOSUCH` scans the whole file, so `CMDLETS`
            takes 2.4 s, from about 1.5; `--update`'s 2 s cut its golden short, and the tail
            was put back by hand. Goldens `CMDLETS` and `TED` regenerated, diffed: only the
            topic list. `CMDLETS` ok 2.4 s, `TED` ok 1.8 s.
          - Full suite: 63 tests, 0 failed, 64.2 s; the slowest `CMDLETS` 2.7 s. Steps since
            the full suite: 0.
        - Help examples (2026-10-21; the user saw HELP BIND's examples read as prose): every
          topic's examples sit at its end under `Example:` or `Examples:`, indented 4. The
          seven `SILENT` topics keep `At the prompt:` and `In a script:` as labels on their own
          lines. HELP's and PROMPT's examples moved to the end; BIND says "After BIND H = HELP,
          typing H IF runs HELP IF."; EXIST's header lines up. 17049 bytes, from 16424.
          - Build 1804 ms, the new baseline. Goldens `CMDLETS` (tail put back by hand again)
            and `TED` regenerated, diffed: only the DISKFREE and MEM layout. `CMDLETS` ok
            2.3 s, `TED` ok 1.7 s. Steps since the full suite: 1.
        - `CALL` (2026-10-21; the user chose one level): `CALL name [arguments]` runs name
          as typing it does. Called from a script, a script runs to its end or `END`, then the
          caller goes on at the line after the `CALL` with its `ONERROR`, GOSUBs and loops.
          `DO_CALL` keeps the caller in `CALLER_PATH`, `CALLER_LOW`, `CALLER_HIGH`,
          `CALLER_LINE`, `CALLER_RESUMING`, and sets `FLOW_BASE` to `FLOW_COUNT` and `CALLED`
          to 1. `START_SCRIPT` sets `FLOW_COUNT` to `FLOW_BASE`; `RETURN` and `ENDREP` stop at
          `FLOW_BASE`. A script started sets `SCRIPT_LINE` to 0, so `DO_CALL` clears `CALLED`
          and `FLOW_BASE` when `SCRIPT_LINE` is not 0 after `RUN_PROGRAM` (a program, or an
          error). The main loop resumes the caller when `SCRIPT_ACTIVE` is 0 and `CALLED` is
          set. An error not resumed, a read error and Ctrl+C's Y clear `CALLED`, so they end
          both scripts; the prompt clears `FLOW_BASE`. A `RUN` or a script name in the called
          script chains, and the caller still resumes. A `CALL` in a called script gives
          Insufficient memory. P1$ to P9$ are not restored.
          - Cost: `CMDSHELL.COM` 22376 bytes, +328. RAM about 140 bytes (`CALLER_PATH` 128,
            3 words, 3 bytes). Banks after: bank 3 16152 bytes used, 113 free; bank 4 7316,
            8949 free. The main loop's check costs a few cycles a line.
          - `HELP.TXT`: topic CALL after RUN; SHELL's statement list and SCRIPTS name it. 67
            topics, 17666 bytes. `BUILTIN_NAMES$` gains `CALL` for Tab.
          - New scripts `tests/sd/SCRIPTS/CALLS.CMD`, `CALLED.CMD`, `CALLERR.CMD`; new test
            `SHCALL` (`.IN` and golden local): CALL within REPEAT and after GOSUB, the called
            script's RETURN, ENDREP and nested CALL refused, the caller's loop going on, a
            chain inside a called script, CALL of a missing name, an error in a called script
            under the caller's `ONERROR 1`, CALL at the prompt, `DEEP` still 17 deep.
          - Build 2881 ms (the shell recompiled), the new baseline. `SHCALL` ok 1.0 s,
            `SHGOTO` 0.7, `SHREPEAT` 0.6, `SHSCRIPT` 0.9, `SHBREAK` 0.5, `SHTAB` 0.8.
            `CMDLETS` and `TED` failed on the SD's free space (689 to 686 KB) and the topic
            list; their goldens are the previous ones with those changes, as `--update` cut
            both short. `TREE` gains the 3 scripts. `CMDLETS` ok 2.5 s, `TED` 1.9 s, `TREE`
            1.7 s. Steps since the full suite: 2.
        - GUI Forms V1 (2026-10-21): the user's roadmap is planned in
          `UXCBASIC/docs/GUI.PLAN.md`, not committed, under review with the user. It holds
          decisions D1 to D10, each with a recommendation, and steps 0a to 4a. Nothing is
          built. The next step is the review.
          - Revised (2026-10-21; the user: all GUI code in a bank, minimal low RAM): D0 adds
            pyuxc `#RAMBANK n` regions. Bank 1: INPUT2, the engine, the controls but the
            memo, the tables (about 6.4 KB). Bank 2: the memo, the menus, about 4.5 KB of memo
            text (`GUI.MEMO_LOAD`, `GUI.MEMO_SAVE`). New steps 0b (check the bank traps), 0c,
            0d, 0e.
          - Revised again from GPC's `GP.BANKED` (attic/gpc/tools/gpc/GPC-BASIC/GP-BASIC.md
            §3.12, BANKED-OR-NOT.md): no home bank. Every call into a region, and out of one
            to a program SUB in low RAM, saves the bank, selects, and restores on return
            (6-byte veneer a SUB, ~55 cycles). The compiler puts in low RAM what code outside
            a region reaches (`GUI.FIELD`, cross-call parameters, addresses passed across).
            Region code may not write `$00`; GOTO/ON across an edge refused; errors print the
            bank. Trap: images in the program file must fit low RAM at load with the code
            (program code about 29 KB); `NAME.OVL` later. Low RAM about 350 bytes.
          - Order (the user, 2026-10-22): bank code first, then the GUI. The user chose both
            an OS far call and a bank library. Step 0c: kernel API call `bank_call` (number 51,
            `$03D9`), through the gate: A the bank, r0 the address, X in; keeps `$00`, selects,
            calls, restores; A, X, Y, C out. Body in ROM bank 0 (writing `$00` is safe there),
            about 25 bytes, about 125 cycles a call. Chosen over a stub in page 3 RAM (fast,
            but eats the API's room) and a stub in each program. Step 0d: `lib/BANK.UXI`
            (ALLOC, FREE, FREE_COUNT, SELECT, CURRENT, PEEK, POKE, CALL). Regions move to 0e
            to 0g, with a 7-byte veneer (`lda #<SUB`, `ldy #>SUB`, `jmp REGION_CALL`) and a
            12-byte `REGION_CALL` a region. The user agreed the asm of 0c (2026-10-22): the
            `api_bank_call` body shown in the reply, 19 bytes, `ldy RAM_BANK`, `phy`, `sta
            RAM_BANK`, `jsr @call`, `sta gate_a`, `pla`, `sta RAM_BANK`, `lda gate_a`, `rts`,
            `@call: jmp (r0)`.
          - Done, 0b (2026-10-22): no trap. New test `BANKTRAP` (`tests/BANKTRAP.S`, child
            `tests/com/BANKCHK.S`; `.IN` and golden local) takes bank 1, puts the paths, the
            text and the buffers at `$A000` in it, and makes 47 calls with it selected: write
            to the console and to a file, create, filetime, seek, read, close, rename, attrib,
            delete, findfirst, findnext, mkdir, chdir, getcwd, rmdir, getdrive, setdrive,
            diskfree, con_status, con_cursor, con_colour, con_break, con_out, bank_alloc,
            getdate, gettime, version, ticks, errmsg, getvect, ioctl, dup, str_alloc, str_gc,
            str_free, exec, exitcode, bank_free. `$00` is 1 after each. The console shows the
            text read back through the bank, the name findfirst found and getcwd's path.
            BANKCHK starts in bank 1, selects bank 7 and exits with the bank it started in: 1,
            and the parent has bank 1 after. Traps for test writers: a call does not keep X,
            so load the handle before each call; `con_getkey` in a test eats the keys typed
            ahead; the program typed in runs from `$1000` to about `$1283`, so the results go
            at `$1400`. Build 2861 ms, the new baseline. `BANKTRAP` ok 0.5 s. Steps since the
            full suite: 3. Next: step 0c, the asm agreed above.
          - Done, 0c (2026-10-22): call 51 `bank_call`, `$03D9`, in `src/asm/banks.s` (19 bytes
            of ROM bank 0, 3 of `api_table`, 3 of page 3; 12 calls left in the page). Added
            through `tools/api.py`; the build wrote `API.md` and `API_BANK_CALL` in
            `lib/DOS.UXI`. New test `BANKCALL` (`tests/BANKCALL.S`; `.IN` and golden local)
            takes banks 1 and 2, selects 1, and calls: a routine at `$A000` in bank 2 (A 02,
            X $41 + 1, Y $5A, carry set); a routine in bank 2 that makes a `bank_call` to low
            RAM with bank 1 (inner A 01, X 02 after it); the low RAM routine with bank 0 (A 0,
            Z set). `$00` is 1 after each. The test's image uses `.org $A000` and `.reloc`.
            Build 4849 ms, the new baseline: `DOS.UXI` changed, so every UXCBASIC program
            recompiled. `BANKCALL` ok 2.1 s, `BANKTRAP` ok 0.6 s. Steps since the full suite:
            4. Next: step 0d, `lib/BANK.UXI`.
          - Done, 0d (2026-10-22): `lib/BANK.UXI`, namespace BANK, after DOS.UXI: `ALLOC`,
            `FREE`, `FREE_COUNT`, `USE`, `CURRENT`, `GET_BYTE`, `PUT_BYTE`, `FAR_CALL`. PEEK,
            POKE, SELECT and CALL are reserved words in pyuxc, so the plan's names became
            `GET_BYTE`, `PUT_BYTE`, `USE` and `FAR_CALL`. `FAR_CALL(bank, address, x)` returns
            the routine's A; X, Y and carry are in `DOS.REG_X`, `REG_Y`, `REG_P`. Bytes each
            adds when first called, in a program with nothing else: ALLOC 128, FREE 109,
            FREE_COUNT 68, USE 18, CURRENT 13, GET_BYTE 61, PUT_BYTE 64, FAR_CALL 107 (the
            first SYS brings the runtime's 43-byte routine). New test `BANKLIB`
            (`tests/BANKLIB.UXB`, golden local): 2 banks, a byte in each, USE, a routine put
            at `$A000` and called, FREE twice (error 9), ALLOC(255) (error 8). Build 1830 ms,
            the new baseline. `BANKLIB` ok 0.4 s. Steps since the full suite: 5. Next: step
            0e, the `#RAMBANK` regions in pyuxc; agree the design first.
          - The user (2026-10-22): no doc batch and no full suite until the regions (0e to 0g)
            are done; the code may change as it is tested. HANDOFF is still updated each step.
          - Done, 0e1 (2026-10-22): `#REGION_SLOT n`, n 0 or 1 (the user's name; it may be
            renamed later). Each SUB or FUNCT after `#REGION_SLOT 1` runs from a RAM bank the
            kernel hands out at startup, at `$A000`; its variables and literals stay in low RAM.
            An include file starts in its includer's slot, which holds again after it. New
            module `pyuxc/uxc_ramreg.py`, hooked in `dd_keep_line`, `sb_sub`, `sm_store`,
            `as_instruction`, the include start and end, `lk_link`, `lk_fix` and `finish`. One
            link: the region's code is cut out like `#ROMBANKS` does, placed in the file after
            the variables, where the array space starts, and resolved at `$A000`.
            `T_RGLOAD`, first in `%INIT`, takes the bank, copies the image, then sets
            `R_RGBANK`; the array space, the temps and the data records cover the image after.
            A call across the edge goes to a 7-byte `T_FARCALL` veneer on the caller's side,
            then `T_RGCALL`, then `bank_call`. Calls out of the region use the same `T_RGCALL`
            (no `T_RGOUT`: `$00` is always the region's bank inside the region). `R_ERRORB`
            (the `error_body` segment of `R-ERROR.ASM` with bank 1) replaces `R_ERROR`: a site
            in the region prints `$06:A018`. Refused: a write to `$00` in a region SUB (store,
            `DIM AT 0`, ASM `sta`/`stz`/... `$00`), `#REGION_SLOT 2`, a region with `#ORG`,
            `#DATA` or `#ROMBANKS`, a jump other than a SUB call across the edge, over 8192
            bytes. pyuxc prints `REGION 1: n BYTES, m FREE` and adds `,REGION 1 n BYTES` to
            the result line. Costs in low RAM: `T_RGLOAD` 71, `T_RGCALL` 10, `R_EMEM` 17,
            `R_ERRORB` +16, `R_RGBANK` 1 byte of data; 7 per SUB called across. A call across
            is about 145 cycles. New tests: `RGCALL`, `RGERR` (`tests/`), `ERRRGBANK`,
            `ERRRGASM`, `ERRRGSLOT`, `ERRRGORG`, `ERRRGDIMAT` (`UXCBASIC/tests/`); goldens
            local. Build 5062 ms (every program recompiled), the new baseline. RGCALL ok
            0.4 s, RGERR ok 0.4 s, the five ERRRG ok 0.0 s; FILEERR, DEADSUB, ASMOPS and
            INCLUDE ok. Steps since the full suite: 6. Next: 0e2, a region's variables and
            literals in the bank. Idea to propose: put `T_RGLOAD`, or all of `%INIT`, in the
            space the array space covers after startup (saves up to 71 bytes resident).
          - Done, 0e2 (2026-10-22): a string literal or a global variable that only the
            region's code names moves into the region, after its code and veneers; section
            `K_SEC_RGDATA` (8), at `$A000 + g.rg_data_at + value`. No asm. `rg_data` runs
            between `rg_ranges` and `rg_split`: `rg_strings` closes the pool up with
            `ds_cuts`/`ds_fixups`/`ds_pool`; `rg_vars` uses the dv log, which `dv_strip` now
            leaves in the new offsets (`dv_log_cut`), and `dv_cuts`/`dv_fixups`;
            `dv_records`' test is now `dv_kind`. A moved variable's bytes are 0 in the image;
            `sg_maxes` and `rd_string_max` write its string maxes into the image (`rg_image_of`,
            `rg_max`), so it costs no startup code. Kept in low RAM: what low code names, the
            DIM AT variables, the locals and temps, all variables when the dv log is full, and
            what a fixup names in a pin: the load of a STRING FUNCT's RETURN value or its
            empty fall-out value in a region SUB (`rg_pin_from`/`rg_pin_to` in `sb_return`
            and `sb_fall_out`), as a low caller reads it with its own bank. Trap (for 0f): a
            low SUB that selects another bank, then reads an address passed from the region.
            The REGION line is now `REGION 1: n BYTES, d OF DATA, m FREE`. Low RAM saved: every
            byte moved, plus 5 to 7 bytes of startup code a moved string. New test `RGDATA`
            (`tests/`, golden local): a UWORD, a LONG, a string, an array, a record and an
            array of records moved, the maxes cut the text, `@` of each `>= $A000`, a shared
            variable and a returned one `< $A000`, both STRING FUNCT results right. Build 7134
            ms (every program recompiled), the new baseline. RGDATA ok 0.4 s, RGCALL 0.4 s,
            RGERR 0.5 s; DEADVAR, RECORD3, RECSTR, DEADSTR, STRRET, FUNC1 ok 0.5 to 0.6 s.
            Steps since the full suite: 7; the full suite waits for the regions to be done
            (the user's rule). Next: 0f, more regions (`#REGION_SLOT 2` up) and addresses
            passed across.
          - 0f split (the user, 2026-10-22): 0f1 the regions 1 to 63, 0f2 the pins for STRING
            arguments passed out of a region. The user agreed the asm of 0f1.
          - Done, 0f1 (2026-10-22): `#REGION_SLOT n`, n 0 to 63; each slot used is a region
            with a RAM bank of its own, numbered k = 1 up in slot order (`g.rg_slots`). Images
            one after the other after the variables; `g.rg_code`, `g.rg_fix`, `g.rg_data`,
            `g.rg_moved`, `g.rg_veneers`, `g.rg_base`, `g.rg_size`, `g.rg_data_at` are lists by
            k. Templates: `R_RGBANK` and `T_RGCALL` gone; `T_RGGATE` (9 bytes, one a region,
            in low RAM after the low code: `sta r0`, `sty r0+1`, `lda #bank`, `jmp
            bank_call`; the bank at byte 5 is written at startup); `T_RGFROM` (8, `ZP_PTR` =
            the images); `T_RGLOAD` (10 a region: `lda`/`ldy` size, `jsr R_RGLOAD`, `sta`
            gate+5); `R_RGLOAD` (71: A/Y bytes from `ZP_PTR` into a new bank, A the bank out,
            `ZP_PTR` past). A veneer goes through the gate of the SUB's region, or of the
            caller's region for a low SUB; one veneer a SUB and side. A literal or global
            named by one region only moves there (`rg_mark` -1 low or two regions, k the
            region). A K_SEC_RGDATA value is resolved in the region of its fixup's own code
            (`rg_data_address`); `rg_max` writes into `g.rg_data[g.rg_image]`. One REGION line
            a region, `REGION <slot>: ...`; `REGION <slot> FULL`. Costs: one region +16 bytes
            resident (file +17: RGDATA 1400 to 1417); each further region 19 (gate 9, load
            10), plus 7 a SUB and side called across. A call is 2 cycles faster (`lda #`). New
            test `RGMULTI` (`tests/`, golden local): slots 1 and 3, low to 1 and 3, 1 to 3, 1
            to low to 3, a FUNCT in 3 from 1 and low, `$00` in each, the moved and shared
            globals' `@`. `ERRRGSLOT` now `#REGION_SLOT 64`. Build 4929 ms, the new baseline.
            RGMULTI ok 0.4 s, RGCALL 0.6 s, RGDATA 0.4 s, RGERR 0.4 s; ERRRGSLOT, ERRRGASM,
            ERRRGBANK, ERRRGDIMAT, ERRRGORG ok 0.0 s. Steps since the full suite: 8; the full
            suite waits for the regions to be done. Next: 0f2, pins for STRING arguments
            passed out of a region.
          - Done, 0f2 (2026-10-22): in a SUB of a region, the code of a STRING argument is a
            pin (`sb_call`, `g.sb_call_pin[d]` from before `ex_expr` to after `sg_pass`), so
            what it names stays in low RAM. A pin is now `(sub, from, to, callee)`;
            `rg_pin_to(callee)`, 0 for the RETURN pins. `rg_data` drops a pin whose callee is
            in the same slot as its SUB (`rg_slot_of`), so an argument to a SUB of the same
            region still moves. This closes the old trap of a low SUB that calls into another
            region with a string from the region. Left trap: a WORD that holds an `@` address
            moved into a region, passed out of it. No asm. Programs without regions compile
            byte for byte the same (STRRET, FUNC1, RECSTR checked). New test `RGPASS`
            (`tests/`, golden local): region 1 passes a literal and a global to region 2 and
            to a low SUB, which passes it on to region 2; a global passed within region 1
            moves (`@ >= $A000`). Before the fix 30 bytes of RGPASS's data went into region 1
            and were read in the wrong bank; now they are low (file 1000 to 1041 bytes, region
            1 data 80 to 50). Build 5199 ms, the new baseline. RGPASS ok 0.4 s, RGMULTI 0.4 s,
            RGDATA 0.4 s, RGCALL 0.4 s, RGERR 0.4 s. Steps since the full suite: 9; the full
            suite waits for the regions to be done. Next: 0g, runtime records in a region.
          - Done, 0g (2026-10-22): a runtime record that only one region's code, or records
            moved into that region, name moves into it, after its data (`rg_runtime` after the
            startup work, `rg_name`, `rg_writes_bank`; `rg_place` emits them and sets their
            address at `$A000`). Kept in low RAM: data records, a record named by low code
            (the startup too) or by two regions, a record whose code holds a store to `$00`
            (a byte scan; fixup operands skipped), `R_RGLOAD`, `R_EMEM`, `R_ERRORB`; `R_ERROR`
            counts as `R_ERRORB`. The image grows, so `rg_runtime` writes the new size into
            bytes 1 and 3 of each `T_RGLOAD` (`g.rg_load_at`). The REGION line adds `r OF
            RUNTIME`. No asm. Low RAM saved, the file the same size: RGCALL 108 bytes, RGDATA
            122, RGMULTI 46 (region 3), RGPASS 63, RGERR 160. Programs without regions compile
            byte for byte the same (STRRET, FUNC1, BANKLIB checked). The kernel's file calls
            read a caller's buffer in the caller's bank (`saved_bank`), so a region's address
            passed to them is safe. New test `RGRUN` (`tests/`, golden local): the LONG
            routines move into region 1 (414 bytes), VAL and the WORD divide into region 2
            (186); INSTR (both regions), MID$ (low code) and R_EDIVZ (both) stay low; a
            division by zero in region 2 prints `$07:A06E`. File 1920 bytes before and after.
            Build 4871 ms, the new baseline. RGRUN ok 0.4 s, RGDATA 0.6 s, RGERR 0.4 s,
            RGCALL 0.5 s, RGMULTI 0.4 s, RGPASS 0.4 s. Steps since the full suite: 10. The
            regions (0e to 0g) are done. Next: the doc batch (UXC-HELP, the pyuxc README,
            PLAN), then the full suite.
          - Done, the doc batch (2026-10-22; the user said go), with the `#ROMBANKS` docs owed
            from 3d2 to 3d5. UXC-HELP: new topics Two ROM banks (`#ROMBANKS`) and Code in RAM
            banks (`#REGION_SLOT`), each with sections; Compiling gains `BANK.UXI` and the
            `ROM BANK`, `SECOND`, `REGION` output; `MKHELP.PY` 0.24 s, 42 topics. pyuxc
            README: the result line, `uxc_rombank`, `uxc_ramreg`, and `#ORG`/`#DATA`,
            `#ROMBANKS`, `#REGION_SLOT` under pyuxc only. UXCBASIC PLAN: banked code done, the
            bank manager as `BANK.UXI`, `#ROMBANKS` under ROM-able output. PLAN section 3: ROM
            banks 3 and 4, the kernel's calls with a caller's bank, `bank_call`, `BANK.UXI`;
            section 8: `ROMSHELL` boots, `CMDSHELL.COM` the RAM build; section 10: the card
            root, banks 3 and 4, 81920 bytes, `src/bank3`; section 11 step 8; section 12:
            `#ROMBANKS`, `#REGION_SLOT`; section 13: past bank 4, the ROM shell question gone.
            `lib/BANK.UXI`'s head comment: `USE` from a region is undone on return. No docs are
            owed. Steps since the full suite: 10. Next: the full suite.
          - Done, the full suite (2026-10-22). Build 2586 ms, the new baseline. `tools/tests.py`:
            73 tests, 6 failed, 61.0 s; the slowest `CMDLETS` 2.9 s. `DIRS`, `FILES`, `HDIR`,
            `HDIRARG`, `HDIRRED`, `TREE` failed on the card's listing only: the new
            `BANKCHK`, `BANKLIB` and `RG*` programs, and `CMDSHELL.COM` at 22376 bytes (CALL).
            Goldens rewritten and diffed; re-run ok: `DIRS` 1.3 s, `FILES` 0.5, `HDIR` 1.5,
            `HDIRARG` 1.2, `HDIRRED` 0.8, `TREE` 1.7. UXCBASIC `tests.py`: 191 tests, 0
            failed, 48 s; the slowest 0.6 s. Steps since the full suite: 0. Next: GUI step 0a
            (`UXCBASIC/docs/GUI.PLAN.md`).
          - Done, GUI step 0a (2026-10-22): default parameter values in pyuxc.
            `name AS type = default` or `name$ = "text"` in a `SUB` or `FUNCT` header. After a
            parameter with a default, each parameter needs one (`NO DEFAULT: name`). A default
            holds no `(`; a STRING default is one literal; a number must fold to a constant
            (`BAD DEFAULT: name`). `K_SB_DEFAULTS` 255 texts in `g.sb_default_text`; a
            parameter's record keeps its default's number in byte 27, the SUB's parameter count
            byte. `sb_call_default` reads the text in place of the line, names looked for from
            the called SUB's namespace, through the same `sb_call_argument` as a written
            argument. A call with defaults left out compiles to the same bytes as one with them
            written: 0 bytes, 0 cycles. Tests ok: `SUBDEF` 0.5 s, `ERRDEFORDER`, `ERRDEFFEW`,
            `ERRDEFCONST` 0.0 s, `ERRSUBARGS` 0.0, `ENUMAS` 0.5, `LOCALPOOL` 0.5. Docs owed:
            `help/UXC-HELP.md` SUB section, pyuxc README. Steps since the full suite: 1.
          - Checked (2026-10-22): GUI steps 0b to 0g are done (0b is `BANKTRAP`, above; 0c to
            0g the bank and region steps). `BANKTRAP` ok 0.6 s. Gap: `BANKTRAP` runs its
            child with the asm `exec` call; no test runs `DOS.EXEC` from UXCBASIC with a bank
            selected. `GUI.PLAN.md` still says `#RAMBANK`, `PEEK`, `POKE`, `SELECT`, `CALL`;
            the built names are `#REGION_SLOT`, `GET_BYTE`, `PUT_BYTE`, `USE`, `FAR_CALL`.
            Steps since the full suite: 1.
          - Done (2026-10-22): test `BANKEXEC` (`tests/BANKEXEC.UXB`, child `BANKCHK.COM`).
            The main code takes a bank, selects it and runs `DOS.EXEC`; a SUB of region 1 runs
            `DOS.EXEC` with a literal pinned to low RAM. The child starts in the caller's bank
            (the region's bank from the SUB), the caller has that bank after, and the main code
            has its own bank after the SUB. `BANKEXEC` ok 0.4 s. Steps since the full suite: 2.
          - Done (2026-10-22): GUI step 1a, `lib/GUI.UXI` with `GUI.INPUT2(ROW, COLUMN,
            TARGET$, WIDTH) AS UWORD` in region 1, UXCBASIC only. `MASK$` and `FLAGS` come with
            1b and 1c as defaulted parameters. Left, Right, Home, End, Backspace, Delete, Insert
            (mode in `GUI.OVERWRITE_MODE`, kept across calls); the text scrolls in the field;
            `ContentsAt(@TARGET$)` gives the caller's string size (D3's check holds). Enter,
            Tab, Esc and any other extended key end it; Esc puts back `GUI.ORIGINAL$`; other
            control characters are dropped. Shift+Tab is Tab with `KEYMODS()` Shift. Size: region
            1 1539 bytes (1037 code and literals, 258 data, 244 runtime), 6653 free; low RAM
            +289 bytes against a program without it (loader, region, veneer, runtime). The plan
            said about 600 bytes. Measured: a string splice `LEFT$ + CHR$ + RIGHT$` about 100
            bytes; `AND`/`OR` in an `IF` about 17 bytes a term, `ADDED <= OVERWRITE_MODE` in
            place of `(ADDED = 0 OR OVERWRITE_MODE <> 0)` saved 36. Test `tests/GUIEDIT.UXB`
            and `.IN` (6502DOS runner; the UXCBASIC runner sees no `lib/`), ok 0.5 s. Steps
            since the full suite: 3. Next: step 1b, flags. The `GUI.PLAN.md` names are still to
            fix, and its tests line says `UXCBASIC/tests`.
          - Done (2026-10-22): GUI step 1b. `INPUT2(..., WIDTH, MASK$ = "", FLAGS AS UBYTE = 0)`;
            `MASK$` is taken and not used until 1c. CONSTs `GUI.PASSWORD` 1 (shows `*`),
            `READ_ONLY` 2 (editing keys do nothing; Backspace still moves left), `UPPER` 4,
            `LOWER` 8, `PROPER` 16 (upper at the start or after a space, lower elsewhere). Case
            works on typed ASCII letters only. PROPER reads the byte before the cursor with
            `ContentsAt(@TARGET$ + CURSOR + 1)`. Size, a program with one call: region 1 1593 to
            1809 bytes (+216; plan said 200), 6383 free; low RAM +99, of which +31 a call (34 to
            65 bytes a call). Passing `MASK$ = ""` costs 26 bytes a call and pulls string runtime
            into low RAM; a pyuxc fix to pass a literal `""` as one shared block would save it.
            Measured: PROPER by `RIGHT$(LEFT$(...)) <= " "` cost 94 more than `ContentsAt`;
            case on the UWORD `PRESSED` cost 42 more than on a UBYTE. Test `tests/GUIFLAGS.UXB`
            and `.IN`, ok 0.5 s; GUIEDIT ok 0.4 s. The user paused the full suite and the doc
            batches until the GUI work is done. Next: step 1c, masks.
          - Done (2026-10-22): pyuxc `sg_pass` passes the literal `""` to a STRING parameter
            as the shared block, with no copy into a temp; its max is 0, so a write into it
            stores no character. INPUT2's `MASK$ = ""` now costs 10 bytes a call (was 26), and
            no string runtime comes into low RAM for it. With strings already in the main code,
            the runtime was low anyway: the cost was 26 a call plus 2. `UXCBASIC/tests/STRSUB`
            gains `FILL("")`, `SHOUT("")`, `SHOW("")`, ok 0.7 s; GUIFLAGS ok 0.7 s; BANKEXEC
            ok 0.5 s. Next: step 1c, masks.
          - Done (2026-10-22): GUI step 1c, masks. `#` a digit, `A` a letter, `X` any
            character. The field's length `FIXED` is `LEN(MASK$)`, at most TARGET$'s size;
            TARGET$ is cut or padded to it. The padding is the mask's other characters, and a
            space where the mask takes one; text already there is not reformatted. The cursor
            starts after the caller's text and skips the mask's other characters: back after
            Left or Backspace (`BACKWARD` 1 or 2) while a typeable position is before it, else
            forward. Backspace now moves left and `CONTINUE`s, and the Delete runs on the next
            pass (one more field draw: GUIEDIT and GUIFLAGS goldens updated, local). A masked
            field types over; Delete and Backspace put a space. Esc puts back the caller's text;
            the last draw sets `FIXED = 0` so the cursor stays at 0. GPC (attic) has no picture
            mask, only a password `*` and `ALLOW$`/`DENY$` by `INSTR`. Size, one call: region 1
            1872 to 2457 bytes (+585; the plan said 300), 5735 free. Measured: a `ContentsAt`
            at a computed address costs 37 bytes to read and 41 to write (hand code about 15);
            `INSTR("#AX", CHR$(...))` +161 over three compares; a pad by `TARGET$ + MID$(MASK$,
            ...)` +27 over the pad loop; `UWORD` pointers `MASK_AT`, `TEXT_AT` saved 6. Test
            `tests/GUIMASK.UXB` and `.IN` (6 cases), ok 0.4 s; GUIFLAGS ok 0.4 s; GUIEDIT ok
            0.5 s. The user's own edit to GUI.UXI (`AddrOf` in place of `@`, blank lines) went
            in with this step.
          - Done (2026-10-22): pyuxc `ContentsAt(P + B)`, P a WORD variable and B an unsigned
            BYTE variable, in either order. New templates `T_PEEK_VB` and `T_POKE_VB` (ids 281,
            282), 15 bytes each: P into `ZP_PTR`, `ldy B`, `lda`/`sta (ZP_PTR),y`. `ex_close`
            matches a `+` with `(` under it (`uxc_index.ex_vb_test`); under the `(` a `PEEK` is
            the read (`ex_peek_vb`). For the write, `sm_contents` now starts the expression at
            its `(` and sets `g.ex_poke_at` to the operator base; `ex_close` stops at that `(`
            and, for `ContentsAt` (not `ContentsAtW`), leaves P and B on the stack. The write
            reads P and B after the value (trap noted in `sm_contents`). Other forms take the
            old path: `(P + B)`, `P + B + 1`, a signed BYTE, `ContentsAtW`. GUI region 1, one
            call: 2457 to 2370 bytes (-87), 5822 free. Test `UXCBASIC/tests/POINTERVB.UXB` (new),
            ok 0.7 s; POINTERS ok 0.5 s; ERRCONTENTS ok 0.0 s; GUIMASK ok 0.4 s; GUIEDIT ok 0.4 s;
            GUIFLAGS ok 0.5 s. Build 5.8 s, the templates changed so every program compiled, the
            new baseline. TED (uses the form) ok 2.0 s. HDIR fails on the card's root listing
            only: `GUIEDIT.COM`, `GUIFLAGS.COM`, `GUIMASK.COM` are new in the root, and the
            listing runs past one page; its sort passes on `C:\MANY`. HDIR, HDIRARG, HDIRRED and
            the other listing goldens wait for the full suite after the GUI work.
          - Done (2026-10-22): GUI step 2a, themes, in `lib/GUI.UXI`. `ENUM ROLE` (13 roles:
            PAGE, FRAME, TITLE, TEXT, FIELD, FIELD_FOCUS, BUTTON, BUTTON_FOCUS, HOT_KEY,
            DISABLED, MENU, MENU_SELECTED, STATUS), `ENUM THEMES` (DARK, LIGHT, GRAY, FILE).
            The current theme is `COLORS$ * 13`, one byte a role; the built-ins are the string
            CONSTs `DARK_COLORS$`, `LIGHT_COLORS$`, `GRAY_COLORS$`, from GPC's
            `THEME.INC.BL` palettes (FIELD and BUTTON = GPC HILITE, the FOCUSes and
            MENU_SELECTED = FOCUS, MENU and STATUS = BAR, DISABLED = DIMMED, HOT_KEY red on the
            page). `GUI.THEME(KIND, FILE_NAME$ = "")`: FILE preloads DARK, then `READ`s up to 13
            bytes over it; a missing file gives DARK. `GUI.USE_COLOR(WHICH AS ENUM.ROLE)` sets
            the console color by `SYS $03CA` (CON_COLOUR), through `CALL_A`/`CALL_P` `DIM ... AT
            $030C/$030F`, because GUI.UXI cannot include DOS.UXI; a checklist comment ties the
            address to genapi's `API_CON_COLOUR`. Before any THEME, USE_COLOR loads DARK.
            `READ` is a function only, so THEME keeps the count in a dummy local `COUNT`.
            Size on top of one INPUT2 call: region 1 2370 to 3031 bytes (+661: about 226 of
            code, 60 of data, 375 of runtime, mostly OPEN/READ/CLOSE and SYS), 5161 free; low
            RAM +40. The plan said 150. INPUT2 is not themed yet; the form engine sets colors.
            Test `tests/GUITHEME.UXB` (new; default color, the three themes, a 13-byte file, a
            3-byte file, a missing file, USE_COLOR(TITLE)), wrote golden 2.0 s, checked by
            hand; GUIEDIT ok 0.9 s; GUIFLAGS ok 0.4 s; GUIMASK ok 0.4 s. Build 1.33 s.
            Proposed, not done: (1) `GUI.THEME_FILE(file$)` split from `GUI.THEME`, so a program
            that loads no file drops OPEN/READ/CLOSE from region 1 (measured: 3031 to 2616
            bytes, -415: 332 of runtime, 83 of code); (2) a
            template for `ContentsAt(@X + B)`, B a BYTE variable: `ldy B`, `lda X,y`, in place of
            the 16-bit add and pointer (about 20 bytes a use; asm, ask first).
          - Done (2026-10-22): GUI step 2b, drawing, in `lib/GUI.UXI`. `ENUM LINES` (SINGLE,
            DOUBLE, CP437 lines). `GUI.BOX(ROW, COLUMN, WIDTH, HEIGHT, STYLE = SINGLE)` draws the
            frame and clears the inside to spaces; `GUI.HLINE(ROW, COLUMN, LENGTH, STYLE)`,
            `GUI.VLINE(ROW, COLUMN, LENGTH, STYLE)`. All take the current console color; the
            caller sets it with USE_COLOR. WIDTH, HEIGHT and HLINE's LENGTH are at least 2.
            `PICK_LINES(STYLE)` sets six globals `LINE_ACROSS`, `LINE_DOWN`, `LINE_TOP_LEFT`,
            `LINE_TOP_RIGHT`, `LINE_LOW_LEFT`, `LINE_LOW_RIGHT` (a name part is at most 16
            characters, so BOTTOM became LOW). `SPAN(OPENING, FILLER, CLOSING)` prints one row
            at `SPAN_ROW`/`SPAN_COLUMN`, `SPAN_LENGTH` long, and moves SPAN_ROW down; keeping
            row, column and length in globals in place of 6 parameters saved 36 bytes. `@` of a
            string CONST is refused ("NOT A VARIABLE"), so the characters are numbers, not a
            table. Trap, in the contract: a draw ending in column 79 wraps the cursor, and on
            the last row scrolls. Name clash ahead: the plan's form flag `GUI.BOX` (2c) needs
            another name, as BOX is now the SUB.
            Size on top of one INPUT2 call: region 1 2370 to 2726 bytes with all three (+356:
            BOX alone +252, HLINE alone +190, VLINE alone +132), 5466 free; low RAM: the 3
            veneers and the parameters of the SUBs called in. The plan said 250.
            Test `tests/GUIBOX.UXB` (new; a single box 6 by 4, a double box 2 by 2, both HLINE
            and VLINE styles, VLINE in column 79; prints the cursor after each), wrote golden
            2.0 s, checked by hand; then GUIBOX ok 0.4 s, GUITHEME ok 0.5 s, GUIEDIT ok 0.5 s,
            GUIFLAGS ok 0.4 s, GUIMASK ok 0.4 s. Build 1.66 s.
          - Done (2026-10-22): 2a's proposal (1), `GUI.THEME_FILE(FILE_NAME$)` split from
            `GUI.THEME(KIND)`. `ENUM THEMES` is DARK, LIGHT, GRAY; FILE is gone. THEME_FILE
            preloads DARK, then `READ`s up to 13 bytes, as before. Size on top of one INPUT2
            call, THEME and USE_COLOR: region 1 3031 to 2616 bytes (-415), 5576 free; with
            THEME_FILE too, 2858 less USE_COLOR's share. `GUI.PLAN.md` still says
            `GUI.THEME(FILE, ...)`: fix at the doc batch. Test `tests/GUITHEME.UXB` calls
            THEME_FILE; golden unchanged, ok 0.6 s. Build 1.40 s.
          - Done (2026-10-22): 2a's proposal (2), pyuxc templates `T_PEEK_AB` and `T_POKE_AB`
            (ids 283, 284), 6 bytes each: `ldy B` then `lda`/`sta X,y`, for `ContentsAt(@X +
            B)` read or assigned, X any fixed address (K_EK_ADDR entry, folded `@X + 2` too),
            B an unsigned BYTE variable. `ex_vb_test` sets `g.ex_vb_a` for an address;
            `ex_peek_vb` and `sm_contents` pick AB or VB. USE_COLOR 2517 to 2491 (-26), region
            1 with THEME and USE_COLOR 2590, 5602 free. Also hits DOS.UXI (FOUND_NAME,
            CALL_TEXT loops) and HEAP.UXI (STR_READ). POINTERVB gained an `@X + I` section
            (array, page carry at $9DFE + 3, `@S$ + 2 + I`), golden rewritten and checked.
            Build 5.02 s (templates rebuilt). POINTERVB ok 0.5 s, POINTERS ok 0.5 s,
            ERRCONTENTS ok 0.0 s, GUITHEME ok 0.4 s, GUIBOX ok 0.4 s, GUIEDIT ok 0.5 s,
            GUIFLAGS ok 0.4 s, GUIMASK ok 0.4 s, DOSAPI ok 0.8 s, SHRUN ok 0.9 s.
            Owed to the doc batch: UXC-HELP's ContentsAt cost rule names both forms.
          - Done (2026-10-22): GUI step 2c, forms, in `lib/GUI.UXI`. `GUI.CREATEFORM(TITLE$,
            ROW, COLUMN, WIDTH, HEIGHT, FLAGS = 0) AS UBYTE` returns a handle, 1 to
            `MOST_FORMS` (4), counting down from 4; 0 when all are in use. `GUI.CENTER` (255)
            as ROW or COLUMN centers on `POS(2)`/`POS(3)`. The flag `GUI.FRAMED` (1) replaces
            the plan's form flag `GUI.BOX` (now the SUB): a box of double lines. The tables are
            parallel arrays, not records: `FORM_ROW`, `FORM_COLUMN`, `FORM_WIDTH`,
            `FORM_HEIGHT`, `FORM_FLAGS` (UBYTE) and `FORM_TITLE_AT` (UWORD), 5 elements each,
            element 0 unused; FORM_WIDTH 0 is a free form and stops the search at 0. A UBYTE
            array with a UBYTE index reads in `ldy`/`lda abs,y`; a record field with a
            variable index computes an address. The form keeps the title's address (D4).
            `GUI.FREE(HANDLE)`. `GUI.DRAW_FORM(HANDLE)`: FRAMED draws the box in FRAME's color,
            else clears the area in PAGE's color; the title, between spaces, centered on the
            top row in TITLE's color, cut to WIDTH - 4; SHOW (2e) will call it.
            `HALF_GAP(SPACE, SIZE)` gives the gap that centers SIZE in SPACE. The form code is under `ERRORS OFF` (the
            handles are not checked), `ERRORS ON` after it. Not in 2c: the control table (with
            the controls, phase 3) and sections (2d).
            Size on top of INPUT2, THEME, USE_COLOR and BOX: region 1 2842 to 3510 bytes (+668:
            CREATEFORM 283, FREE 19, DRAW_FORM 366), 4682 free; PRG 3353 to 4187 (+834; a
            runtime record moves to low RAM, 3 veneers, the parameters); arrays 35 bytes. The
            first form was 3786 (+944): ERRORS OFF saved 7 bytes an array access, BOX called
            with globals, HALF_GAP shared by 3 sites, a REPEAT in place of the FOR.
            Template costs found (pyuxc work, asm, not done): `(A - B) / 2` is PUSHB, SUBB,
            PUSHB, LDB_C, SHRB, 34 bytes, for `sec`/`sbc`/`lsr` 5; an array store
            `X(I) = V` is LDB_V, PUSHB, LDB_V, STB_SY, 19 bytes, for `lda`/`ldy`/`sta abs,y` 9.
            Test `tests/GUIFORM.UXB` (new; framed at 2,5; CENTER with a cut title; no frame and
            an empty title; a global title changed before the draw; a fifth form gets 0; FREE
            and reuse; FREE(0)), wrote golden 2.0 s, checked by hand; then GUIFORM ok 0.5 s,
            GUIBOX ok 0.4 s, GUITHEME ok 0.4 s. No build: the ROM and templates did not change.
            Owed to the doc batch: GUI.PLAN.md 2c (FRAMED, DRAW_FORM, the arrays).
          - Done (2026-10-22): GUI step 2d, sections and automatic layout, with two pyuxc
            changes it needed.
            - Bug found in 2c: pyuxc copied a literal STRING argument into a temp, so the form
              kept the temp's address and every title read as the last literal passed. GUIFORM
              missed it (each form drawn right after its CREATEFORM). The user chose a new
              parameter form (asked, option 1 of 3).
            - pyuxc `T$ AS CONST` (uxc_sub `sb_parameter`; flag `K_SY_READ_ONLY` = 1 on a
              STRING parameter, bit 0 is free on a variable): a literal argument is passed by
              its own address, no copy. `sg_writable` stops `T$ = ...`, INPUT and LINPUT into it
              with `CONST PARAMETER: T$`. An AS CONST parameter passed on to a plain STRING
              parameter is copied first (`sg_is_read_only` in `sg_pass`), as a literal is.
              `CREATEFORM`, `STARTSECTION` take `TITLE$ AS CONST`; `INPUT2` takes
              `MASK$ AS CONST = ""` (GUIMASK's PRG -99 bytes, 6 calls).
            - pyuxc `sb_look_ahead`: a call's arguments are pushed and popped only when they
              call a SUB or FUNCTION (a name before `(` that resolves to `K_SK_SUB`), not for
              any `(`. Array reads, AddrOf, POS, ContentsAt and the other built-ins now store
              straight into the parameters. GUI region -134 bytes; CMDSHELL -64, VIEW -46,
              DATE -32, TIME -20, XCOPY -12, the other programs in src/ unchanged.
            - `lib/GUI.UXI`: forms and sections share one table of panels, `MOST_PANELS` 12,
              parallel arrays `PANEL_OWNER`, `_ROW`, `_COLUMN`, `_WIDTH`, `_HEIGHT`, `_FLAGS`,
              `_LAYOUT` (a form's next automatic line, a section's longest caption), 13
              elements, and `PANEL_TITLE_AT` (UWORD). A form's handle is its panel, counting
              down from 12; PANEL_OWNER is the form's handle for the form and its sections, 0
              free. `MOST_FORMS` and the `FORM_` arrays are gone. `NEW_PANEL` fills a panel
              for CREATEFORM and STARTSECTION. `GUI.STARTSECTION(HANDLE, TITLE$ AS CONST,
              FLAGS = 0)`: on the form's next line, 1 column in from each side, its top row
              the title row (always, even with no frame and no title); ends an open section
              first. `GUI.ENDSECTION()`: height to the form's next line, + 1 when FRAMED
              (FRAMED is 1, added straight in), + 1 after a half-used TWO_COL line.
              CREATEFORM ends an open section too and makes the new form current.
              `GUI.AUTO` (254). Flags `GUI.ONE_COL` 0, `GUI.TWO_COL` 2. `GUI.PLACE(ROW, COLUMN,
              CAPTION_LENGTH)` is the hook phase 3's controls call: puts `PLACED_ROW`,
              `PLACED_COLUMN`, `PLACED_SECTION`; ROW and COLUMN count from the form's corner;
              AUTO column is form column + 3, or the form's middle (WIDTH / 2) for TWO_COL's
              right side; only an AUTO column joins the section and counts toward its longest
              caption (`PANEL_LAYOUT` of the section). Phase 3 puts a field at PLACED_COLUMN +
              that longest + 1. `DRAW_PANEL` draws a form (double lines) or a section (single
              lines), or clears its area when not FRAMED, then the title; `DRAW_FORM` draws the
              form, then each panel it owns. FREE frees every panel the form owns.
            - Size on the same probe as 2c: region 1 3510 to 4423 bytes (+913) with
              STARTSECTION, PLACE and ENDSECTION, 3769 free; forms alone are now 4047 (+537
              over 2c: ENDSECTION comes with CREATEFORM, the section loop with DRAW_FORM,
              NEW_PANEL, 12 panels). PRG 4187 to 5090 (+903). Arrays 117 bytes. The first 2d was
              4678; one panel table -117, the look-ahead -134, `WIDTH / 2` -4.
            - Done after 2d: `B(I) = v`, a BYTE array at an unsigned or signed BYTE variable
              index, with ERRORS OFF or an array of 256 or more, is T_POKE_AB (`ldy I`,
              `sta B,y`): 9 bytes for 19 with a variable value. No new asm; `sm_let_element` in
              `uxc_stmt.py`. Trap, as T_POKE_AB's: the index is read after the value. Region 1
              on the probe 4423 to 4283 (-140), 3909 free; PRG 5090 to 4950. GREP -80 bytes,
              GUIFORM -110, GUISECT -140. New `UXCBASIC/tests/ARRAYVB.UXB` ok 0.5 s; RUNSUB's
              error address moved (golden rewritten) ok 0.5 s; GUISECT, GUIFORM, GUIBOX,
              GUIEDIT, GUIFLAGS, GUIMASK, GUITHEME ok 0.4 to 0.5 s.
            - Done after 2d: two new templates at the end of `UXC.TPL.ASM`, ids 285 and 286.
              T_LDW_AY (`asl`, `tay`, `lda W+1,y`, `pha`, `lda W,y`, `ply`, 10 bytes) reads a
              WORD array of 128 elements or fewer at a BYTE index; T_STW_SY (`dex`, `dex`,
              `phy`, `asl ESTK,x`, `ldy ESTK,x`, `sta W,y`, `pla`, `sta W+1,y`, 14 bytes) stores
              to one after T_PUSHB. They replace T_CHKW, T_IDXW and T_PEEKW or T_POKEW; the
              check is T_CHKB. `B(I)` read, a BYTE array at a BYTE variable with no check, is
              T_PEEK_AB (`ldy I`, `lda B,y`, 1 byte less). `ex_index` in `uxc_index.py`,
              `sm_let_element` in `uxc_stmt.py`. Region 1 on the probe 4283 to 4228 (-55), 3964
              free; PRG 4950 to 4895. CMDSHELL 21899 to 21534 (-365), DATE and TIME -68 each,
              GREP -8, GUIFORM -46, GUISECT -55. Build 7150 ms (MKTPL, all programs, the ROM),
              the new baseline. New `UXCBASIC/tests/ARRAYW.UXB` (UWORD and WORD arrays read and
              stored at BYTE indexes, ERRORS OFF and ON, an array of 200 on the old path, BAD
              SUBSCRIPT at 128) ok 0.6 s; ARRAY1 0.6, ARRAYVB 0.7, SUBCONST 0.6, DUP 0.8, GUIFORM
              0.4, GUISECT 0.4, CMDLETS 2.3, SHELL 0.6, GREP 2.1, all ok.
            - Tests: new `UXCBASIC/tests/SUBCONST.UXB` (two literals, a global, pass-on to a
              plain parameter, AS CONST to AS CONST, a default) ok 0.6 s; `ERRCONSTLET` and
              `ERRCONSTIN` ok 0.2 s each; new `tests/GUISECT.UXB` (two forms, sections with and
              without frames, TWO_COL ending on a half line, explicit places, panels used up,
              FREE and reuse), golden 2.1 s, every number and draw checked by hand; GUIFORM's
              case 5 now uses up 12 panels, golden rewritten (handles 12 11 10 9 0 11, draws
              unchanged). The 61 UXCBASIC tests with a SUB or a region all ok, slowest 0.8 s;
              GUIBOX, GUITHEME, GUIEDIT, GUIMASK, GUIFLAGS, GUIFORM, GUISECT ok, 0.4 to 0.5 s.
              No build: the ROM and the templates did not change.
            - Owed to the doc batch: UXC-HELP `T$ AS CONST` (Subroutines, with an example, and
              the CONST PARAMETER error); GUI.PLAN.md 2d (panels, PLACE, the title row, the
              limits D8 now 12 panels in all); the pyuxc README if it names sb_look_ahead.
              The HDIR goldens pending: CMDSHELL, VIEW, DATE, TIME, XCOPY and GREP shrank.
          - 2e, the user's choices (2026-10-22): GET moves from 3a into 2e, so the focus loop has
            a control to move through (3a keeps SAY and SAYGET); GET keeps TARGET$'s and
            MASK$'s addresses, and SHOW passes them to INPUT2 with a new built-in StringAt.
          - Done (2026-10-22), 2e part 1: pyuxc `StringAt(a)`, the string block at the WORD
            address a, anywhere a string is read; passed to a STRING parameter, the parameter is
            the block at a (a write changes it); to an AS CONST parameter, as it is. Operator
            `K_EO_STRINGAT` 23 (LOR 24, LAND 25: they stay last) in `ex_operand`/`ex_close`,
            `sg_string_at` in `uxc_str.py`: the address goes in the statement's next `%S`
            hidden word (the `sg_pointers` count, as `%P` and `%E`; `sg_is_result` matches
            `%P` only, so no copy), and the entry reads through it. A WORD variable or an
            element at a constant index (K_EK_MEM) is read through as it is, no `%S` word.
            Reserved word STRINGAT. Not done: `StringAt(a) = x`. Cost a pass to a STRING
            parameter, against passing the string by name: +2 bytes through a WORD variable,
            +16 through any other expression (+2 bytes of RAM). Every test's PRG is unchanged
            but the two new ones (difft against HEAD). New `UXCBASIC/tests/STRINGAT.UXB` (read,
            LEN, ASC, compare, +, MID$, passed to a STRING and an AS CONST parameter, two in
            one call, a global and a SUB's local WORD, an array element at a variable index)
            ok 0.5 s, golden checked by hand; new `ERRSTRAT.UXB` (`StringAt("X")`, TYPE
            MISMATCH) ok 0.0 s; SUBCONST ok 0.5 s. No build: the templates and the ROM did not
            change. The to-do item "A WORD array store at a BYTE variable index, unchecked"
            (the 15-byte template, about 6 bytes a store) is in UXCBASIC.PLAN.md section 5.
            Owed to the doc batch: UXC-HELP StringAt (Pointers, with an example).
          - Done (2026-10-22), 2e part 2, in `lib/GUI.UXI`: the control table, MOST_CONTROLS 48
            (arrays of 49: CONTROL_OWNER, _ROW, _COLUMN, _WIDTH, _FLAGS, CONTROL_TEXT_AT,
            CONTROL_MASK_AT; a name part is at most 16 characters, so not CONTROL_TARGET_AT).
            `GUI.GET(ROW, COLUMN, TARGET$, WIDTH, MASK$ = "", FLAGS = 0) AS UBYTE` returns the
            control number, 0 when full; it takes the lowest free control, so the focus order is
            the order of the GETs. `NEXT_CONTROL(HANDLE, FROM, DIRECTION)` finds the next control
            of a form, wrapping (HANDLE 0 finds a free one). `EDIT_FIELD` runs INPUT2 through
            `StringAt`. INPUT2's new flag DRAW_ONLY 64 draws and returns; VALIDATE 32.
            `GUI.SHOW(HANDLE) AS UBYTE`: a form new to SHOW is drawn with its fields; Tab, Down
            and Enter go to the next control, Shift+Tab and Up to the one before, wrapping;
            Enter on the last control returns EV_DONE 253 (also a form with no controls), Esc
            EV_CANCEL 255, leaving a VALIDATE field EV_LEAVE 254 with `GUI.LEFT_FIELD`; the next
            SHOW resumes. `GUI.REFUSE(MESSAGE$)` puts the focus back and shows the message on
            the screen's last row in the STATUS color until the field is left. SHOW(0) returns
            EV_CANCEL. FREE frees the controls too. My choices, not in GUI.PLAN.md: EV_DONE,
            the event values (button ids go below 253), `LEFT_FIELD` for D2's `GUI.FIELD`
            (ROLE.FIELD has the name), the status line for REFUSE. Region 1 bytes: GET and
            NEXT_CONTROL about 241, SHOW, EDIT_FIELD and STATUS_LINE about 694, REFUSE 27,
            INPUT2 DRAW_ONLY and the FREE loop about 91, tables 441 and 4 bytes of variables. A
            program with the whole GUI: about 6.2 KB of region 1, about 1.9 KB free. Saving
            applied: `ENDING = FLAGS AND DRAW_ONLY`, 2 bytes. `tools/tests.py` reserve 256 to
            384 clusters: the test programs outgrew the block; the goldens that print free
            space (DIRS, CMDLETS, TED, TREE, the BAS ones) are owed at the next full suite with
            the HDIR ones. New `tests/GUISHOW.UXB` and `.IN` (refuse, resume, wrap both ways,
            EV_DONE, Esc, 48 controls, an empty form, SHOW(0)) ok 0.5 s, golden traced by hand;
            GUIMASK ok 0.4 s, GUIFORM ok 0.4 s. No build. Untested: Shift+Tab (tests cannot
            type it). Owed to the doc batch: GUI.PLAN.md 2e (GET moved, the events, LEFT_FIELD,
            REFUSE's status line).
          - Done (2026-10-22), 3a, in `lib/GUI.UXI`: `GUI.SAYGET(ROW, COLUMN, CAPTION$ AS CONST,
            TARGET$, WIDTH, MASK$ = "", FLAGS = 0) AS UBYTE`, a caption and a field; GET is
            SAYGET with the caption ""; `GUI.SAY(ROW, COLUMN, CAPTION$) AS UBYTE` is SAYGET with
            WIDTH 0 (ORIGINAL$ stands in for the target), a control that takes no focus
            (NEXT_CONTROL skips WIDTH 0 unless HANDLE is 0). New arrays CONTROL_SECTION and
            CONTROL_LABEL_AT (UWORD); CONTROL_ROW and CONTROL_COLUMN are the caption's place.
            `FIELD_COLUMN(CONTROL)`: the field starts a space after the caption, or in a section
            (AUTO column) a space after the section's longest caption, so a GET in a section
            lines up with the SAYGETs; no caption, no space. A SAY's caption does not count
            toward the longest. SHOW's first draw prints each caption in the TEXT color, then
            the field. My choices, not in GUI.PLAN.md: WIDTH is required (the plan's example
            leaves it out), one space between caption and field, captions left-aligned, SAY
            returns its control number. Region 1 on GUISHOW 5454 to 5932 (+478): tables +147,
            caption draw 67, FIELD_COLUMN and its call about 108, NEXT_CONTROL 23, SAYGET's
            new stores and the GET wrapper about 133. Saving applied: FIELD_COLUMN into a local
            before INPUT2's call, not among its arguments, 48 bytes (a trap comment marks it).
            Inlining FIELD_COLUMN saves 10 more but the test calls it; not done. A program with
            the whole GUI: about 6.7 KB of region 1, about 1.4 KB free. New `tests/GUISAY.UXB`
            and `.IN` (a SAY, a section of two SAYGETs and a GET, an explicit SAYGET, the field
            columns, Up and Tab wrapping past the SAY, a form of one SAY) ok 0.6 s, golden
            traced by hand; GUISHOW ok 0.5 s, GUISECT ok 0.4 s. No build. Owed to the doc
            batch: GUI.PLAN.md 3a (GET in SAYGET, WIDTH required, the field column rule).
          - The user (2026-10-22): a second region for the GUI is ok.
          - Done (2026-10-22), 3b, in `lib/GUI.UXI`: `GUI.CHECK(ROW, COLUMN, CAPTION$ AS CONST,
            VALUE_AT AS UWORD, FLAGS = 0) AS UBYTE` draws `[X] Caption`; the UBYTE at VALUE_AT
            (`@NAME`) is 0 or 1. `GUI.RADIO(ROW, COLUMN, CAPTION$ AS CONST, CHOICES$ AS CONST,
            VALUE_AT AS UWORD, FLAGS = 0) AS UBYTE` is one control for a whole set: CHOICES$
            is `"Red|Green|Blue"`, drawn `(*) Red ( ) Green ( ) Blue`, the UBYTE the chosen
            one from 0. Both are SAYGET (CHECK with the caption "" and its caption in the mask
            slot, RADIO with the choices in the mask slot), then `MAKE_CHOICE` puts VALUE_AT in
            CONTROL_TEXT_AT and the kind in the new array CONTROL_KIND (CONSTs KIND_FIELD 0,
            KIND_CHECK 1, KIND_RADIO 2). So a CHECK's box lines up with a section's fields, and
            a RADIO's choices start where SAYGET's field would. EDIT_FIELD runs the new
            `PICK_CHOICE(CONTROL, COLUMN, MORE_FLAGS)` for a CHECK or a RADIO: Space and Right
            choose the next, wrapping, Left the one before; a CHECK is one choice numbered 1, so
            the same code toggles it. PICK_CHOICE returns every other key; SHOW redraws and
            re-enters on a key it does not know. The cursor sits on the chosen mark. VALIDATE
            works on both. My choices, not in GUI.PLAN.md: RADIO is one control with `|`
            choices (as the CBO's items), not one control a button; Left and Right also toggle
            a CHECK; Esc does not put back a choice (it cost 51 bytes; INPUT2 still puts back
            its text); the whole control takes the field color, the caption of a CHECK too.
            Region 1 on GUISHOW 5932 to 6556 (+624): CONTROL_KIND 49, PICK_CHOICE and its
            dispatch about 560, SAYGET's kind store about 15. CHECK, RADIO and MAKE_CHOICE
            about 124 more when called. Savings applied: plain IFs for the keys in place of a
            SELECT CASE that returned only Enter, Tab, Esc and extended keys (-72 with the
            Esc change). Tried and worse: the marks from MID$ of one string (+75, pulls in
            runtime), walking the choices by pointer (+4). Region 1 left: GUICHECK 1512 free,
            GUISAY 1612. BUTTON and CBO will not both fit; they or PICK_CHOICE move to
            region 2 then. New `tests/GUICHECK.UXB` and `.IN` (a section of a SAYGET, a CHECK
            and a RADIO, an explicit VALIDATE CHECK; the columns; Space, Left, Right and their
            wraps; a stray key; Esc; EV_LEAVE on the CHECK) ok 0.4 s, golden traced by hand;
            GUISAY ok 0.4 s, GUISHOW ok 0.5 s, GUISECT ok 0.4 s. No build. Owed to the doc
            batch: GUI.PLAN.md 3b (RADIO's form, the keys, Esc).
          - Done (2026-10-22), 3c, in `lib/GUI.UXI`: `GUI.BUTTON(ROW, COLUMN, CAPTION$ AS
            CONST, ID AS UBYTE) AS UBYTE` draws `< Save >` for `"&Save"`. It is SAYGET with the
            caption "" and its caption in the mask slot, then MAKE_CHOICE with ID in
            CONTROL_TEXT_AT and KIND_BUTTON 3. EDIT_FIELD runs the new `PUSH_BUTTON(CONTROL,
            COLUMN, MORE_FLAGS)`: colors BUTTON_FOCUS, or BUTTON with DRAW_ONLY; the & is not
            drawn, the letter after it takes the button's background and HOT_KEY's foreground;
            it returns WAITKEY(), the cursor on the caption. As it draws, PUSH_BUTTON keeps the
            hot letter in the button's CONTROL_WIDTH, lower case OR $80 (a field is never that
            wide). SHOW, before its SELECT: Enter on a button, or `HOT_BUTTON(HANDLE, PRESSED)`
            (Alt+letter's scan code to a letter through the default CONST parameter
            `"qwertyuiop----asdfghjkl-----zxcvbnm"`, from scan $10, then the form's control of
            that CONTROL_WIDTH), sets NEXT_FOCUS to the button and returns its ID. My choices,
            not in GUI.PLAN.md: the next SHOW keeps the form drawn and the focus on the
            button; a hot key presses from a VALIDATE field without EV_LEAVE; hot keys are
            letters only; Space does not press. Region 1 on GUISHOW 6556 to 7165 (+609):
            PUSH_BUTTON and its dispatch about 325 (the hot letter's color 56 of it), HOT_BUTTON
            and its 37-byte table about 220, SHOW's test about 40. Savings applied: the hot
            letter kept at draw time in place of a caption scan in HOT_BUTTON (-111),
            `ContentsAt(@PRESSED + 1)` for `PRESSED >> 8` (-33), RETURN of the array element
            (-6). Not applied: the hot letter in HOT_KEY's own color (-56; DARK's is black on a
            white button). Region 1 left: GUICHECK 903 free, GUIBTN 995. CBO (about 700) goes
            to region 2. New `tests/GUIBTN.UXB` and `.IN` (a SAYGET; a section of "&Save" id 1
            and "E&xit" id 7; "&Help" id 9 at column 20; Alt+X from the field, a stray key and
            Alt+Z do nothing, Alt+S, Tab to Help and Enter, Down wraps, Enter through the field
            to Save, Esc, a redraw and Alt+H) ok 0.4 s, golden traced by hand; GUICHECK,
            GUISHOW, GUISAY, GUISECT ok 0.4 s. No build. Owed to the doc batch: GUI.PLAN.md 3c
            (the next SHOW, the hot key's color, letters only).
          - Done (2026-10-22), 3d, in `lib/GUI.UXI`; the split agreed with the user: the
            constructor and dispatch in region 1, the list in region 2, reached through
            parameters only, so no form table leaves region 1. `GUI.CBO(ROW, COLUMN, CAPTION$
            AS CONST, CHOICES$ AS CONST, VALUE_AT AS UWORD, WIDTH AS UBYTE, FLAGS AS UBYTE = 0)
            AS UBYTE`: SAYGET with CHOICES$ in the mask slot, then MAKE_CHOICE with KIND_CBO 4.
            EDIT_FIELD calls `DROP_LIST(ROW, COLUMN, WIDTH, CHOICES_AT, VALUE_AT, MORE_FLAGS)`
            in region 2 (`#REGION_SLOT 2` ... `#REGION_SLOT 1` before EDIT_FIELD), with
            `PRINT_ITEM(CHOICES_AT, NUMBER, WIDTH)` (prints choice NUMBER cut or padded,
            returns the last choice's number). The field is the choice, WIDTH - 1 wide, then
            CP437 31 (a down arrow). Space opens the list: a BOX in MENU from ROW + 1, COLUMN - 1,
            WIDTH + 2 by choices + 2, the choice in MENU_SELECTED; Up and Down wrap, Enter
            chooses, Esc keeps the choice. On close: BOX again in PAGE (each theme's PAGE has
            the foreground of its background, so it clears), SHOWN_FORM = 0, return 0. SHOW now
            draws the form inside its loop when SHOWN_FORM is 0, so the form is drawn again
            with the focus kept on the CBO; key 0 falls to CASE ELSE. My choices, not in
            GUI.PLAN.md: Space only opens (no Alt+Down, no F4; KEYS has no F4); no Left/Right
            in the closed field; the list does not scroll and drops below the field only
            (trap noted on DROP_LIST); the list is cleared to PAGE (52 bytes), so a list past
            the form's edge leaves no marks. Sizes on GUISHOW: region 1 7165 to 7258 (+93: the
            dispatch 79, SHOW's restructure 15), region 2 733, low RAM +36 (the veneers, the
            parameters, the region record, SHOWN_FORM). Every GUI program now takes 2 banks.
            Region 1 left: GUICHECK 810 free, GUIBTN 902, GUICBO 987. Saving applied:
            DROP_LIST sets SHOWN_FORM in place of a test of key 0 in SHOW (region 1 -23,
            region 2 +5, low RAM +1). Measured, no gain: one USE_COLOR call per item (+3), the
            two BOX calls through a SUB (+11), ROW through POS(1) (+4), a literal for CHR$(31)
            (0). New `tests/GUICBO.UXB` and `.IN` (a SAYGET; CBO "Color" of
            "Red|Green|Blue" 8 wide; CBO "Size" of "S|M|L" 4 wide at row 8, column 2; Space,
            Down, Down wraps, Up wraps, Enter picks Blue, a redraw, "q", Tab, Space, Down, Esc
            keeps M, Enter EV_DONE; round 2 Tab, Space, Esc, Esc EV_CANCEL) ok 0.6 s, golden
            traced by hand; GUIBTN, GUICHECK, GUISHOW, GUISAY, GUISECT ok 0.4 to 0.5 s. No
            build. Owed to the doc batch: GUI.PLAN.md 3d (the split, Space, no scroll, the
            clear), D9 (CBO's list in region 2).
          - Done (2026-10-23), 3e, in `lib/GUI.UXI`; the user's choices: a flat buffer of 2 KB
            (not TED's gap buffer, and TED stays as it is), scroll sideways, Tab, Shift+Tab and
            Esc leave, CR dropped on load and LF saved. `GUI.MEMO(ROW, COLUMN, CAPTION$ AS
            CONST, WIDTH, HEIGHT, FLAGS = 0) AS UBYTE` in region 1: SAYGET with WIDTH, then
            MAKE_CHOICE with HEIGHT in CONTROL_TEXT_AT and KIND_MEMO 5; AUTO as ROW moves the
            form's next line HEIGHT - 1 more. EDIT_FIELD calls `MEMO_EDIT(ROW, COLUMN, WIDTH,
            HEIGHT, MORE_FLAGS)` in region 2. Region 2 also holds `LINE_START`, `LINE_END`,
            `CURSOR_TO`, `MEMO_CLEAR()`, `MEMO_LOAD(FILE_NAME$)` (0, MEMO_MISSING 1, MEMO_CUT 2)
            and `MEMO_SAVE(FILE_NAME$)` (0 or MEMO_MISSING). One text a program: CONST
            MEMO_TEXT $B800, MEMO_SIZE 2047, in region 2's bank past the image (a DIM array
            would put its zeros in the file); MEMO_END, MEMO_CURSOR, MEMO_TOP are addresses,
            MEMO_LEFT a column; MEMO_END is 0 until the first MEMO_CLEAR, so MEMO_EDIT and
            MEMO_SAVE clear first. Keys: characters and Enter insert, Backspace, Delete, Left,
            Right (across line ends), Up, Down (column kept, cut to the line), Home, End, PgUp,
            PgDn (HEIGHT lines); any other key returns to SHOW. The whole memo is drawn at each
            key; a character below 32 shows as a space. Esc does not put the text back. Traps
            in the code: region 2's code and data must stay below $B800 (6144 bytes); a
            kernel `read` that fills $BFFF returns with the next RAM bank selected
            (`x16_banked_copy` in `src/asm/fat32.s` carries `bank_save` on), so region code
            reading into its own bank must stop at $BFFE; a 2048-byte read hung the program.
            A kernel fix is asm, not done; to propose. Sizes on GUISHOW: region 1 7258 to 7328
            (+70, the dispatch), region 2 733 to 2587 (+1854: every GUI program carries the
            editor, as SHOW reaches it), low RAM +0. GUI.MEMO's call: region 1 +127, low RAM
            +57. MEMO_LOAD, MEMO_SAVE: region 2 +372 (GUIMEMO 2959). Region 1 left: GUICHECK
            740 free, GUIBTN 832, GUICBO 917, GUIMEMO 858. Region 2 has 3557 bytes below $B800
            on GUISHOW. Savings applied: keys switched on the scan code, a UBYTE, PgUp and PgDn
            as Up and Down by scan - 1 (-108); the draw's two tests in one (-5); addresses in
            place of offsets (-110 GUISHOW, -148 GUIMEMO). Measured, no gain: CURSOR_TO inline
            (+42), DO WHILE with AND in LINE_START and LINE_END (0). Not applied: CURSOR_COLUMN
            as a UBYTE (-36) breaks lines past 255. Profile before the savings: moves 523,
            insert 299, draw 281, scroll 279, delete 274. New `tests/GUIMEMO.UXB` and `.IN`
            (MEMO_LOAD of a missing file, of 2048 bytes, of "ab" CR LF "cdefghijklmn" LF "x"; a
            SAYGET, a MEMO 8 by 3, a BUTTON; Down, End, Z scrolls across, Home, Down, PgDn,
            End, Enter, y scrolls down, Up 3, Backspace, Delete 2 joins, Left, PgDn, Tab, Enter
            returns 7; MEMO_SAVE; MEMO_CLEAR, Esc; saves to M3.TXT and Q:) ok 0.7 s, golden
            traced by hand; GUICBO 0.6 s, GUIBTN, GUICHECK, GUISHOW, GUISAY, GUISECT ok 0.5 s.
            No build. Owed to the doc batch: GUI.PLAN.md D10 and 3e (flat 2 KB at $B800 in
            place of the gap buffer, TED not moved to lib/, the keys, the read trap), D9.
            Next: the end of phase 3, a sample utility measured for low RAM and each bank.
          - Done (2026-10-23), the end of phase 3: the sample utility `HELPED`,
            `src/utils/helped/HELPED.UXB`, built to the card's `UTILS\HELPED.COM` (the user's
            choices: the plan's help editor with every kind of control, in the card's UTILS).
            `HELPED [name]` loads the name, or README.TXT, into a form 76 by 21, centered:
            section "Page", TWO_COL, with SAYGET "File" (12, UPPER), CBO "Folder"
            (Current|C:\UTILS|C:\DOS), CHECK "Backup", RADIO "Theme" (Dark|Light|Gray); section
            "Contents" with MEMO "Text" 64 by 12; buttons &Load, &Save, &Quit at the form's row
            19. Each pass of the main loop makes the form, shows MESSAGE with STATUS_LINE, runs
            SHOW, then FREEs the form, so a Load shows its text and a theme change takes effect
            (the screen is cleared in the PAGE color first). Save with Backup renames the old
            file to NAME.BAK; a file MEMO_LOAD cut is not saved; Quit and Esc end without saving
            and put the starting console color back. Sizes: HELPED.COM 14384 bytes; region 1
            7746 (1135 of data), 446 free; region 2 3325, 2819 free below $B800 (MEMO_TEXT);
            low RAM 3313 bytes of the file (the program, DOS, HEAP and the veneers). Against
            the plan's estimates: region 1 6.4 KB, region 2 2.7 KB. Saving applied: the GUI
            FUNCTIONs called as statements, not stored to a dummy (-25 bytes, low RAM). New
            repo test `HELPED` (`tests/HELPED.IN`: the shell, `HELPED note.txt`, Backup
            checked, Light, "Hi" Enter "there", Save; "!" and Save again makes NOTE.BAK; the
            name edited to NOTE.BAK and Load; Esc; TYPE both files) ok 1.1 s; golden read
            screen by screen, not traced byte by byte. Build 5898 ms (all programs, the
            lib changed), the new baseline. Churn owed: the card's UTILS now holds HELPED.COM
            and SRC\HELPED, so the listing goldens (HDIR, DIRS, TREE, CMDLETS) move at the
            next full suite. Owed to the doc batch: a HELP.TXT topic for HELPED, PLAN's UTILS
            list, GUI.PLAN.md phase 3's end and the V1 example's real signatures (MEMO takes
            WIDTH and HEIGHT; FRAMED, not BOX). Region 1 has 446 bytes left: phase 4 must
            go in region 2 as planned. Next: phase 4, step 4a, menus.
          - Done (2026-10-23), the user's ask out of order: the theme builder `THEMED`,
            `src/utils/themed/THEMED.UXB`, built to the card's `UTILS\THEMED.COM`, after GPC's
            `UXCEDIT-THEME.BL` box. `THEMED [name]` edits the 13 role colors in place in
            `GUI.COLORS$` (at `@GUI.COLORS$ + 2`); the name is the parameter or CUSTOM, and
            takes .GTH when it has no extension (GUI.PLAN.md D6's extension). It loads the file
            with `GUI.THEME_FILE` when the file exists, else starts from DARK. The screen: a
            sample at the left drawn by hand in the roles (a menu bar in MENU and
            MENU_SELECTED, a double box in FRAME with TITLE, captions in TEXT, a FIELD and a
            FIELD_FOCUS field, DISABLED text, buttons in BUTTON and BUTTON_FOCUS with the first
            letter in HOT_KEY's foreground), the role list at the right (box at column 44, 34
            by 24: name, " Abc " in the color, the background and foreground as one hex digit
            each; the chosen name and the chosen side in FIELD_FOCUS), and the status line.
            Keys: Up/Down role, Left/Right step the side, Tab switch side, 1/2/3 DARK, LIGHT,
            GRAY, L/S edit the name with `GUI.INPUT2` (UPPER) then load or save on Enter, Esc
            quits without saving and puts back the starting color. The file is the 13 bytes
            written with `WRITE`, as `THEME_FILE` reads them. The whole screen is drawn again
            after every key. Sizes: THEMED.COM 7735 bytes; region 1 2967 (312 of data), 5225
            free; no region 2; low RAM 4768 bytes of the file (the program's own drawing code
            is in low RAM). Trap found: pyuxc's name table holds 1008 names (`K_SY_MAX`,
            `uxc_defs.py`), and DOS, HEAP, KEYS, CONS and GUI.UXI take about 950 of them.
            HELPED needs 983, THEMED 1001 after trimming 10 (ROLE_COLOR inlined, DRAW_SAMPLE
            folded into DRAW_ALL, the list box's size as literals); it stopped at 1011 with
            TOO MANY NAMES. Phase 4's menus add names to GUI.UXI and will push HELPED and
            THEMED over: decide first between more symbol banks in pyuxc (`K_SYM_BANKS` 4)
            and splitting GUI.UXI. New repo test `THEMED` (`tests/THEMED.IN`: the shell,
            `THEMED blue`, Right (Page background 0 to 1), Tab, Down, Left (Frame foreground B
            to A), S Enter saves BLUE.GTH; 2 shows LIGHT, L Enter loads BLUE.GTH back; Esc;
            `THEMED blue.gth` loads it; Esc) ok 0.9 s; golden checked screen by screen by the
            hex digits of Page and Frame and the messages. Build 2171 ms, the new baseline.
            Churn owed: the card's UTILS now holds THEMED.COM and SRC\THEMED too. Owed to
            the doc batch: a HELP.TXT topic for THEMED, PLAN's UTILS list. Next: the name
            limit's decision, then phase 4, step 4a, menus.
          - Planned (2026-10-23): GUI.PLAN step 4b, `GUI.MSGBOX` and `GUI.INPUTBOX` as
            wrappers over CREATEFORM, SAY, GET, BUTTON, SHOW and FREE; YESNO is MSGBOX with two
            buttons. About 400 bytes of region 1 and 35 names. Name count of THEMED's 1001:
            461 belong to SUBs (parameters, locals, call records, temps), 295 are library
            CONSTs; GUI owns 419, DOS 290, KEYS 123. Options put to the user: `K_SYM_BANKS` 4
            to 8 (2032 names, 0 program bytes, 32 KB more banked RAM while compiling), split
            GUI.UXI (not enough alone: a program with every control, menus and dialogs still
            passes 1008), or free a SUB's names at END SUB (fixups and the dead-code pass
            name records by number; a large change).
          - Done (2026-10-23), the user's choice: `K_SYM_BANKS` 8 and `K_SY_MAX` 2032 in
            `UXCBASIC/pyuxc/uxc_defs.py`, with a checklist comment on how the two relate. 0
            program bytes; 32 KB more banked RAM while compiling. A scratch source of 2000
            CONSTs compiles; one of 2100 stops at 2032 with TOO MANY NAMES. Tests: `NAMES` ok
            0.7 s, `THEMED` ok 1.0 s, `HELPED` ok 1.1 s. Build 6648 ms (all 27 programs, the
            compiler changed; THEMED 0.3 s as before), the new baseline.
          - Planned (2026-10-23), the user's asks: GUI.PLAN step 4b now holds `GUI.YESNO`
            (MSGBOX with &Yes and &No; 1 for Yes, 0 for No or Esc, as GPC's ASKYN) and
            `GUI.INPUTBOX2` (two captioned fields, as GPC's ASKTEXT2 for UXCEDIT's Replace;
            the only GPC trace is its call in `attic/gpc/src/UXCEDIT/bench/FIX2000.TXT`).
            4b moves to region 2: region 1 has 446 bytes left in HELPED. About 550 bytes and
            55 names. New step 4c: every form drops a shadow by default, as GPC's boxes, black
            on black; `GUI.NO_SHADOW` (4) in CREATEFORM's FLAGS leaves it out; DRAW_FORM draws
            it; about 80 bytes of region 1. Next: phase 4, step 4a, menus.
          - Order changed by the user (2026-10-23): 4b before 4a, then THEMED uses the
            dialogs: Load and Save errors in a MSGBOX, YESNO on Esc with changes unsaved,
            INPUTBOX for the file name, YESNO before a Save writes over a file. Steps: 4b part 1
            MSGBOX and YESNO; part 2 INPUTBOX and INPUTBOX2; then THEMED; then 4a.
          - Done (2026-10-23), 4b part 1: `GUI.MSGBOX` in region 2, with `WIDEN` and
            `DIALOG_WIDTH`; `GUI.YESNO` in slot 0, as its literals &Yes and &No must be in low
            RAM (a region's literal is in its bank, and region 1's SHOW reads the caption by
            address; trap comment in GUI.UXI). SHOW keeps NEXT_FOCUS when it is a control of
            the form shown, and FREE and Esc set it to 0, so a form under a dialog keeps its
            focus. Bytes: MSGBOX 536 of region 2 (696 before WIDEN, LEN once per button and
            HALF_GAP), about 94 of low RAM for the calls across; YESNO about 130 of low RAM;
            the focus keep 24 of region 1 (HELPED 422 free). A program that used no SAY pays
            SAY's 160 of region 1. Test `GUIDLG` new (MSGBOX of 1 and 3 lines, Tab, Alt+R, Esc;
            YESNO Alt+Y, Alt+N, Esc; a form's focus kept after a MSGBOX): ok 2.0 s at
            --update, golden checked (`1 2 1 255 1 0 0 5 1 5`, box widths 10 and 25). Tests:
            `GUISHOW` ok 0.4 s, `GUIBTN` 0.4, `GUICBO` 0.5, `HELPED` 1.3, `THEMED` 1.4. Build
            2253 ms, the new baseline. Owed to the doc batch: GUI.PLAN 4b's sizes and the
            YESNO slot. Next: 4b part 2, INPUTBOX and INPUTBOX2.
          - Done (2026-10-23), pyuxc leak pins (the user's choice of three, after asking why
            GPC had no such limit: GPC's GP.SUB copies a literal into a low-RAM variable, and
            pyuxc's AS CONST passes the address). `rg_forward` in `sb_call_argument` notes a
            region SUB that passes a STRING parameter on as an address; `rg_leaky` takes the
            fixpoint (passes one to a SUB of another slot, or to a leaky SUB); `rg_data` keeps
            the pin of a same-slot argument when the callee is leaky. YESNO moves to region 2
            and the trap comment goes. GUIDLG: low RAM 1374 to 1294 (-80), region 2 3123 to
            3207 (+84); HELPED and THEMED unchanged; leaky SUBs MSGBOX and YESNO. Pin-all was
            measured and dropped: it kept HOT_BUTTON's 37-byte letters and a 257-byte global
            out of region 1. Build 6017 ms (all utilities recompiled, as the compiler
            changed), the new baseline. Tests: `GUIDLG` ok 0.6 s, `RGCALL` 0.4, `RGDATA` 0.5,
            `BANKEXEC` 0.4, `HELPED` 1.1, `THEMED` 1.0, `GUISHOW` 0.4, `GUIBTN` 0.4. Owed to
            the doc batch: UXC-HELP's #REGION_SLOT text on the pins. INPUTBOX's OK and Cancel
            literals can now sit in region 2. Next: 4b part 2, INPUTBOX and INPUTBOX2.
          - Measured (2026-10-23), no code changed: AS CONST stays. Without it `sg_pass` copies
            each literal argument into a temp. With every ` AS CONST` stripped from GUI.UXI and
            THEMED: GUIDLG 12004 to 12333 (+329), HELPED 14408 to 14635 (+227), THEMED 7735 to
            7767 (+32). Offered, not yet agreed, after the GUI work: pyuxc infers read-only at
            END SUB (no assignment, no pass to a writable parameter, no `AddrOf`) for calls
            compiled after the body; AS CONST stays as the contract.
          - Done (2026-10-23), 4b part 2, in `lib/GUI.UXI` region 2: `GUI.INPUTBOX(TITLE$,
            PROMPT$, TARGET$, WIDTH, MASK$, FLAGS)`, the prompt over the field, and
            `GUI.INPUTBOX2(TITLE$, PROMPT1$, TARGET1$, PROMPT2$, TARGET2$, WIDTH, MASK$,
            FLAGS)`, each prompt the caption of its field, the prompts right-aligned so the
            fields line up. Both make &OK and &Cancel first and the fields last, start the focus
            in the first field, and return 1 for OK or Enter in the last field, 2 for Cancel,
            EV_CANCEL for Esc. MSGBOX is split into `OPEN_DIALOG` (the form, its width and its
            buttons, the handle in `DIALOG_FORM`) and `RUN_DIALOG(FOCUS)` (keep the focus,
            SHOW, FREE, EV_DONE as 1), which all three share; MSGBOX now makes its buttons
            before its lines, so GUIDLG's golden draws them in another order (same bytes, same
            results). Fix in `INPUT2`: a full masked field, as SHOW's first draw leaves one,
            started its cursor at the end, where nothing types; it now starts at 0, and so does
            text longer than the mask. GUISHOW's `.IN` presses Right in place of Left there
            (golden unchanged). Bytes: INPUT2 fix +16 region 1 (HELPED 406 free); the MSGBOX
            split +90 region 2 for a program with MSGBOX alone (GUIDLG 3207 to 3297), the shared
            part paid once; on top of MSGBOX, INPUTBOX +62 region 1 (GET and SAYGET), +149
            region 2; INPUTBOX2 +302 region 2; both +451 region 2. `tools/tests.py` reserve
            384 to 512 clusters (the block was full). New `tests/GUIINP.UXB` and `.IN` (Enter,
            Tab Tab Enter on Cancel, Esc, Alt+C, the mask ## with Alt+O, INPUTBOX2 with Enter
            twice): ok 0.5 s, golden checked (`1 2 255 2 1 1`, `ABC|42|X|Y`). Tests: `GUIDLG`
            ok 0.6 s, `GUIMASK` 0.4, `GUISHOW` 0.4, `HELPED` 1.1, `THEMED` 0.9. Build 2478 ms,
            the new baseline. Owed to
            the doc batch: GUI.PLAN 4b (the split, the right-aligned prompts, the sizes),
            UXC-HELP for INPUTBOX and INPUTBOX2. Next: the THEMED refactor.
          - Done (2026-10-23), the THEMED refactor: L and S ask the name with `GUI.INPUTBOX`
            (titled Load or Save, into `TYPED_NAME`, copied to `FILE_NAME` on OK only, so
            Cancel and Esc keep the name); Load's "Not found:" and Save's "Cannot write" are
            MSGBOXes; Save asks `GUI.YESNO` "NAME exists. Replace it?" when the file exists;
            Esc asks YESNO "The theme is not saved. Quit anyway?" when `GUI.COLORS$` differs
            from `SAVED_COLORS`, the 13 bytes as last loaded or saved (set at the start, by
            Load and by Save). The snapshot compare replaces a CHANGED flag: fewer sites, and a
            change put back counts as saved; `R_SCMP` compares by length, so the zero bytes of
            DARK are safe. The status line keeps New theme, Loaded and Saved. Bytes: THEMED.COM
            7751 to 16418 (+8667), as the dialogs pull in the form engine (CREATEFORM, SHOW,
            BUTTON, GET); region 1 2983 to 7690 (502 free), region 2 0 to 3446, low RAM 4768 to
            5282 (+514). `tests/THEMED.IN` (local) now also: 3 then S, Alt+N keeps BLUE.GTH; L
            Esc; L Enter loads; L with BLUE.X, Not found, Enter; Right, Esc, Alt+N stays; Esc,
            Alt+Y quits; the second run shows Frame foreground A, so the refused save kept the
            file. Golden checked screen by screen. `THEMED` ok 1.3 s. Build 2373 ms, the new
            baseline. Owed to the doc batch: HELP.TXT's THEMED topic covers the dialogs.
            Next: phase 4, step 4a, menus.
          - Done (2026-10-23), DARK from the user's theme: `GUI.DARK_COLORS$` takes the 13 bytes
            of `Utils/CUSTOM-DARK.GTH` the user saved on the card (kept in build/card):
            0,0 0,12 0,2 0,15 15,0 1,0 12,0 1,0 0,2 0,12 11,1 12,0 11,1. 0 bytes. Goldens
            updated (local): GUITHEME (DARK, the 3-byte file, the missing file, TITLE now 2) and
            THEMED (DARK's values in each role table, the rest the same). `GUITHEME` ok 0.5 s,
            `THEMED` ok 1.2 s, `HELPED` ok 1.1 s. Build 2646 ms, the new baseline. No other doc
            lists DARK's colors. Next: phase 4, step 4a, menus.
          - Done (2026-10-23), the cursor off and on (asm agreed): `con_hide` (KERNELRAM);
            bit 6 set makes `cursor_flip` do nothing, so `con_in` waits with no cursor.
            `api_con_cursor` with carry clear and X = $80 or above stores X in `con_hide` and
            does not move the cursor. `con_init` and `exec_quit` clear it, so the shell always
            has its cursor. UXCBASIC: `POS(1) = $C0` hides, `POS(1) = $80` shows (`R_POSSETROW`
            passes the value in X). `CONS.CURSOR_ON`/`CURSOR_OFF` and `GUI.CURSOR_ON`/`CURSOR_OFF`
            name them. GUI: INPUT2 and the memo show it; PICK_CHOICE, PUSH_BUTTON and DROP_LIST
            hide it. Bytes: ROM 18 of code, 1 of RAM (bank 0: 6738 free below $FFA0); region 1
            +15 (HELPED 391 free), region 2 +10. `api.py` documents it (API.md regenerated).
            Owed to the doc batch: UXC-HELP's POS. Tests: ANSI ok 0.8 s, BREAK 0.4, GUIINP 0.5,
            GUIBTN 0.5, GUICBO 0.5, GUIMEMO 0.6, GUICHECK 0.5, GUIDLG 0.5. No test sees the
            cursor (colors are not echoed); the user checks it by eye. Build 3994 ms, the new baseline.
          - Done (2026-10-23), the list and file dialog plan, in GUI.PLAN "After V1" (the file
            is still untracked): L1 `GUI.LIST` (kind 6, records in a bank, `LIST_MULTI` marks),
            L2 `GUI.LISTBOX`, L3 `GUI.PICKFILE` (EDIT's Open layout; `PICK_MANAGE` deletes,
            renames, copies, makes folders). User's calls: after V1 (after 4a and 4c);
            multi-select as a flag; the file manager mode as a flag; region 3 if needed.
            Next: 4a, menus.
          - Done (2026-10-23), 4a part 1, in `lib/GUI.UXI` region 2: the menu tables (8 menus,
            40 items; caption address and id an item, 3 bytes), `GUI.MENUBAR(HANDLE)` (0 takes
            the bar away), `GUI.BEGINMENU(TITLE$)`, `GUI.MENUITEM(CAPTION$, ID)`,
            `GUI.ENDMENU()`, and `DRAW_BAR`, which SHOW calls after DRAW_FORM: the top row in
            the MENU color, titles from column 2 between spaces, each title's column and hot
            letter kept for part 2. `PRINT_HOT` (the & caption printer) split out of
            PUSH_BUTTON and moved to region 2, shared by buttons and menus; COLORS$ moves to
            low RAM. Bytes, a SHOW program with no menu (HELPED): region 1 -154 (391 to 545
            free), region 2 +396, low RAM +5; THEMED region 1 +139 free, low RAM 0. The four
            builders: region 2 +291 (134 of data). Test `GUIMENU` new (bar of File and Help
            over a form, Enter on Go returns 5; golden local). Tests: GUIMENU ok 0.6 s, GUIBTN
            0.6, GUIDLG 0.5. Build 3584 ms, the new baseline. Next: 4a part 2, F10 and
            Alt+letter open a menu; Left, Right, Up, Down, Enter, Esc, hot letters; the item's
            id returns from SHOW; the form drawn again on close.
          - Done (2026-10-23), `CURSOR ON` / `CURSOR OFF` in pyuxc (`sm_cursor` in
            `uxc_stmt.py`): the same code as `POS(1) = $80` / `$C0` (the .PRG matches byte for
            byte). CURSOR is not reserved: it is the statement only when ON or OFF follows it,
            so TED's, CMDSHELL's and GUI's CURSOR variables still work. The CONSTs
            `CONS.CURSOR_ON`/`CURSOR_OFF` and `GUI.CURSOR_ON`/`CURSOR_OFF` are gone; GUI's 5
            sites use the statement. `api.py` names it (API.md regenerated). 0 bytes: HELPED
            545 free, THEMED 626, as before. Test `CURSORONOFF` new (UXCBASIC; golden local).
            Tests: CURSORONOFF ok 0.7 s, GUIEDIT 0.4, GUICBO 0.5, GUIMEMO 0.6. Build 6707 ms
            (all programs recompiled for the new pyuxc), the new baseline. Owed to the doc
            batch: UXC-HELP's CURSOR ON / CURSOR OFF, in place of POS(1) = $80/$C0.
          - Done (2026-10-23), 4a part 2, `lib/GUI.UXI`. Region 2: `ALT_LETTER(PRESSED)` (the
            Alt+letter table and decode, moved out of HOT_BUTTON; returns the letter OR $A0, as
            PRINT_HOT); `DRAW_TITLE(NUMBER, WHICH)` (shared by DRAW_BAR and the open title);
            `PULL_MENU(HANDLE, PRESSED)`: F10 opens menu 1, Alt+hot letter its menu (buttons
            win, as HOT_BUTTON runs first); title in MENU_SELECTED, a box under it 3 columns
            wider than the longest caption, kept off the last column; Up/Down wrap, Left/Right
            switch menus (wrapping), Enter or an item's plain hot letter chooses, Esc closes;
            on leaving a menu the box is cleared in PAGE and the form drawn whole. Region 1:
            `DRAW_WHOLE(HANDLE)` split out of SHOW (form, bar, every control DRAW_ONLY, sets
            SHOWN_FORM); SHOW calls PULL_MENU after the button check and returns the item's id,
            the focus kept. Item ids 1 to 252. Bytes, HELPED against 4a part 1: region 1 +24
            free (569), region 2 +1322 (5053, 3139 free; PULL_MENU alone 1213 with the 133
            bytes of item tables it pulls in), low RAM +37 (call stubs); THEMED region 1 650
            free, region 2 3018 free. Every SHOW program pays it (D9). Applied: COUNT, LENGTH
            and the typed letter kept in locals, -78. `GUIMENU` extended: F10, Down, Right,
            Left, Esc, Enter 5; Alt+H Enter 3; F10 x 2; Alt+G 5; Esc 255 (golden local).
            Tests: GUIMENU ok 0.6 s, GUIBTN 0.5, GUIDLG 0.5, GUISHOW 0.4, GUICBO 0.5, HELPED
            1.2. Build 2562 ms, the new baseline. Next: 4c, shadows (open: a SHADOW role or
            black), then L1 to L3. Maybe later: "-" separators and disabled items.
          - Done (2026-10-23), 4c, shadows, `lib/GUI.UXI`, black on black as GUI.PLAN says.
            `GUI.NO_SHADOW` (4) in CREATEFORM's FLAGS. DRAW_FORM calls `DRAW_SHADOW(HANDLE)`
            first unless NO_SHADOW: blanks in color 0, 2 columns down the right side from the
            form's second row, and the row under it from its third column; trimmed at the
            screen's right and bottom edges, the screen's last cell left out (its print
            scrolls). Sections have none; CENTER unchanged. In DARK the shadow does not show,
            as PAGE is black on black too. DRAW_SHADOW is in region 2: in region 1 it cost 309
            bytes (the trim alone 97). Bytes, HELPED against 4a part 2: region 1 569 to 580
            free (+11: the call +35, and PANEL_ROW, _COLUMN, _WIDTH and _HEIGHT, 52 bytes, move
            to low RAM, as region 2 names them), region 2 3139 to 2868 free (-271), low RAM
            unchanged; THEMED region 1 661 free, region 2 2747 free. A dialog's shadow outside
            the form under it stays on screen after the dialog, as the dialog itself would.
            New `tests/GUISHADOW.UXB` reads the VERA map back (forms with shadow, NO_SHADOW,
            trimmed right, trimmed bottom; no scroll); golden local. Goldens updated, spaces
            only: GUIFORM, GUISECT, GUISAY, GUISHOW, GUIINP, GUICHECK, GUIBTN, GUICBO, GUIMEMO,
            GUIDLG, GUIMENU, HELPED, THEMED. Tests: GUISHADOW ok 0.4 s, and those 13 ok, 0.4
            to 1.5 s; GUIEDIT, GUIFLAGS, GUIMASK, GUITHEME, GUIBOX ok unchanged; after the
            last build HELPED 1.2, THEMED 1.2. Build 3069 ms, the new baseline. Next: L1 to L3 (GUI.LIST, LISTBOX, PICKFILE). Maybe later: "-" separators
            and disabled items in menus.
          - Done (2026-10-23), screen save part 1, new `lib/VERA.UXI`, namespace VERA, region
            3 (the user's choice: its own bank, not GUI's region 2), every body ASM. MAP_TOP(),
            GET_CELL(ROW, COLUMN) (character low byte, color high), PUT_CELL(ROW, COLUMN,
            CHARACTER, COLOR), FILL(ROW, COLUMN, WIDTH, HEIGHT, CHARACTER, COLOR), SAVE_RECT(ROW,
            COLUMN, WIDTH, HEIGHT) (1, or 0: WIDTH 0 or over 127, HEIGHT 0, stack full) and
            RESTORE_RECT() (pops, empty does nothing). A LIFO stack in VRAM $00000-$0FFFF: a
            box is its cells then 6 bytes (its cells' address, row, column, width, height), so
            no multiply. Copy: port 0 reads, port 1 writes, 13 cycles a byte; every routine
            leaves VERA_CTRL 0. Taken from vtuilib: gotoxy, plot_char/scan_char, fill_box
            (hline, vline), save_rect/rest_rect; left out its PETSCII, border, input and mode
            calls. Bytes in region 3, each alone: MAP_TOP 17, GET_CELL 50, PUT_CELL 44, FILL 84,
            SAVE_RECT 209, RESTORE_RECT 150, both 357; all six 552 (7640 free). A first
            version with shared BASIC POINT and COPY SUBs cost 808. A program that includes
            VERA.UXI takes one more RAM bank and 19 bytes of low RAM, and 7 for each VERA
            routine called. New `tests/VERABOX.UXB` (golden local): ok 0.6 s. No build: no ROM
            or utility includes VERA.UXI yet. Next, part 2: GUI dialogs, menus and CBO lists
            SAVE_RECT their box and shadow and RESTORE_RECT on close; decide whether menus and
            lists drop their whole-form redraw; the cursor is a swapped cell, so hide it
            before the save. Then L1 to L3.
          - Done (2026-10-23), `VERA.PRINTAT(ROW, COLUMN, TEXT$, COLOR)`: TEXT$ is AS CONST,
            so a literal is not copied. It writes each byte as a character code in COLOR, no
            control codes, cut at column 127; the cursor does not move. ASM, with ZP_TMP $24
            as the (zp),Y pointer (`DIM POINTER AS UWORD AT $24`). Trap: `@TEXT$` of a STRING
            parameter in an ASM block stops the compile with ASM TAKES A CONSTANT OR @NAME, so
            `POINTER = @TEXT$` runs in BASIC before the block. 101 bytes in region 3 alone;
            all seven 653 (7539 free). VERABOX has a line 4 (string variable, literal, cut at
            127, empty text): ok 0.5 s, golden local. No build.
          - To do (the user, 2026-10-23): sprite commands in namespace VERA. Not complete
            (2026-10-26): the plan below waits on the open questions at the top of this file.
            - Proposed (2026-10-26), awaiting the user's yes, modelled on XC=BASIC 3's X16
              target:
              - Namespace VERA, region 3: a SUB for each SPRITE subcommand: SPRITE_ON and
                SPRITE_OFF (ZDEPTH 3 and 0), SPRITE_AT, SPRITE_SHAPE (the VRAM address over
                32), SPRITE_COLOR (the palette offset), SPRITE_LOWCOL and SPRITE_HICOL,
                SPRITE_XYSIZE, SPRITE_ZDEPTH, SPRITE_XYFLIP.
              - Collision: SPRITE_MASK, SPRITE_HIT() for the 4 groups in ISR bits 7 to 4, and
                SPRITE_CLEAR_HIT.
              - VRAM, from X16.BAS: VPOKE, VPEEK, VMEMSET, MEMCPYMV, MEMCPYVM, with a LONG
                VRAM address.
              - Shapes go in VRAM $14000 to $1EFFF, which is free; the SAVE_RECT stack keeps
                $00000 to $0FFFF.
              - Open: whether attribute RAM is 0 at boot; whether the ROM turns sprites off
                when a program exits.
            - Revised (2026-10-26), awaiting the user's yes: the asm goes in ROM as one API
              call, so UXCBASIC, MSBASIC and later languages share it.
              - Call 53 `vera`, entry `$03DF`, in ROM bank 1 (6143 bytes free), with a
                subfunction in A, as `ioctl` does. The table has room for 64 calls; 53 are used.
              - Subfunctions: VPEEK, VPOKE, fill, copy RAM to VRAM, copy VRAM to RAM, load an
                open file into VRAM, set one sprite field (read-modify-write), move a sprite,
                collision get and clear, palette entry set.
              - VERA.UXI SUBs become thin wrappers. `K_VPEEK` and `K_VPOKE` use the call.
              - MSBASIC follows XC=BASIC, not X16 BASIC (the user, 2026-10-26). Proposed,
                awaiting the user's yes:
                - `SPRITE n` with clauses ON, OFF, AT x,y, SHAPE s (VRAM address / 32),
                  COLOR c, LOWCOL, HICOL, XYSIZE x,y, ZDEPTH z, XYFLIP x,y, MASK m, in any
                  order; `SPRITE CLEAR HIT`; the function `SPRITEHIT(g)`.
                - `VPOKE addr,n` and `VPEEK(addr)` take a 17-bit address, as XC=BASIC's do;
                  `tests/vera.bas` changes with them. New `VMEMSET addr,n,len`,
                  `MEMCPYMV ram,vram,len`, `MEMCPYVM vram,ram,len`, and `VLOAD "file",addr`
                  (the user, 2026-10-26), which loads the whole file raw, with no header.
                - Trap: a token crunches inside names (AT in CAT, OFF in OFFSET). The clause
                  words crunch only after the SPRITE token, up to the next `:`.
                - ON, COLOR and CLEAR are tokens already. New tokens: SPRITE, VMEMSET,
                  MEMCPYMV, MEMCPYVM, SPRITEHIT, VLOAD, and 9 clause words.
              - Graphics, proposed (2026-10-26), awaiting the user's yes:
                - Trap: DC_HSCALE and DC_VSCALE are global, so a bitmap on layer 0 has the
                  text layer's scale. The console is 640 by 240 (8 by 8 font, 2 to 1 down).
                - SCREEN 0: 80x30 text, no bitmap, as now. SCREEN 1: 80x30 text over a 640 by
                  240 bitmap at 2 bpp, 4 colors, pixels 1 by 2. SCREEN 2: 40x30 text over a
                  320 by 240 bitmap at 4 bpp, 16 colors, square pixels. MSBASIC's `SCREEN` and
                  its stub `K_SCREEN` exist.
                - Both bitmaps are 160 bytes a row and 38400 bytes, so one address routine
                  serves both. The bitmap goes at $00000-$095FF; the SAVE_RECT stack keeps
                  $09600-$0FFFF while a bitmap shows. Sprite shapes keep $14000-$1EFFF.
                - 320 by 240 at 8 bpp needs 76800 bytes in one run; $00000 to $12BFF
                  overruns the text map at $10000. Not offered; 640 by 480 is not offered
                  either (the console has 30 rows).
                - 256 colors, offered as SCREEN 3, awaiting the user's yes: 40x25 text over
                  a 320 by 200 bitmap at 8 bpp, 64000 bytes at $00000-$0F9FF, as MS-DOS mode
                  13h. DC_VSTART and DC_VSTOP letterbox both layers to 200 lines. The GUI's
                  save stack has $0FA00-$0FFFF only. The console's ROWS (8 uses) becomes a
                  variable too.
                - The other 256-color route: move the text map to $1B000-$1EFFF for good,
                  which leaves $00000-$1AFFF; 320 by 240 at 8 bpp then fits, and shapes and
                  the save stack share $12C00-$1AFFF.
                - SCREEN 2 needs the console's COLUMNS (console.s 17 uses, monitor.s 6) to
                  become a variable.
                - Subfunctions, in call 53 or a call 54 `gfx`: mode, clear, PSET, POINT,
                  LINE, FRAME, RECT (filled), CIRCLE, CHAR (the CP437 font at $1F000). Names
                  from X16 BASIC.
                - Estimate: bank 1 about 900 bytes; bank 0 about 80 (COLUMNS); MSBASIC bank 2
                  about 180; kernel RAM about 16.
              - Against the stock X16: added VLOAD and the palette entry. Not planned:
                `GRAPH_*` and `FB_*` as KERNAL calls, the text-only modes,
                `sprite_set_image`, LZSA2.
          - Done (2026-10-23), part 2, `lib/GUI.UXI`: a CBO's list (DROP_LIST), a menu
            (PULL_MENU) and a dialog (RUN_DIALOG) VERA.SAVE_RECT the screen under them before
            they draw, and VERA.RESTORE_RECT it when they close. A menu then draws its title
            again in MENU; the list and the menu no longer draw the form whole. RUN_DIALOG saves
            the form and its shadow (width + 2, height + 1), and after the restore puts back
            SHOWN_FORM, so the form shown before is not drawn again. When SAVE_RECT returns 0
            (stack full), each falls back to the old clear and whole draw. A program now
            includes KEYS.UXI, VERA.UXI, then GUI.UXI (an included file may not include
            another): the 17 GUI tests, HELPED and THEMED changed. No CURSOR OFF before a
            save: the console swaps the cursor cell only while con_in waits, and con_in swaps
            it back before it returns; VERA.UXI's trap on that removed. Bytes in region 2: list
            +70, menu +74 (both in every SHOW program), dialogs +71; region 3 +357 (SAVE_RECT
            and RESTORE_RECT); low RAM +19. HELPED region 2 2724 free, THEMED 2532 free.
            Possible saving, not taken: drop the three fallbacks (about 20 bytes each) and make
            a full stack a trap. Tests, goldens local: the echo shows no VERA write, so the
            goldens lose the box clear and form redraw; results unchanged. New checks read
            cells back: GUIDLG (a cell under the MSGBOX and one under its shadow, 1 1), GUIMENU
            (a cell under File's menu matches the form, 1), GUICBO (cells under both lists, 1
            1). GUICBO ok 0.5 s, GUIMENU 0.4, GUIDLG 0.5, GUISHADOW 0.4, GUISHOW 0.4, GUIBTN
            0.5, VERABOX 0.4, HELPED 1.2, THEMED 1.2. Build 2949 ms, the new baseline. Owed to
            the doc batch: GUI.PLAN and UXC-HELP on the include order and the restore. Next: L1
            to L3 (GUI.LIST, LISTBOX, PICKFILE).
          - Correction: HELPED uses the memo, so its region 2 must end below MEMO_TEXT, 6144
            bytes: 676 free there, not 2724.
          - Done (2026-10-23), L1 in BASIC, in `lib/GUI.UXI`: `GUI.LIST`, KIND_LIST 6,
            LIST_MULTI 128 (no clash with VALIDATE 32), `GUI.MARKED`. Region 3, beside VERA, not
            region 2 (HELPED's memo leaves 676 there). LIST lays the control out by calling
            MEMO, then MAKE_CHOICE(control, slot, KIND_LIST): CONTROL_TEXT_AT holds the slot.
            Slots 1 to MOST_LISTS 4 in region 3 hold the other arguments and LIST_TOP; a slot is
            free when LIST_SLOT_OF (region 1) says its control is no longer a LIST holding it,
            so FREE needs no change. EDIT_FIELD calls LIST_EDIT(slot, row, column, MORE_FLAGS).
            PRINT_RECORD is in low RAM (slot 0): region code may not write $00, and the items
            sit in another bank at $A000. Marks: 32 bytes, bit mask from a CONST default
            string (AddrOf of a CONST is refused). Keys: Up, Down, PgUp, PgDn, Home, End by scan
            code; a plain key above Space searches by first letter, wrapping; Space marks with
            LIST_MULTI, else goes back to SHOW; any other key goes back to SHOW. Bytes, far
            over the plan's 480: in every SHOW program region 3 +1485 (LIST_EDIT and its
            helpers, as EDIT_FIELD names it), region 1 +61, low RAM about +85; a program that
            calls LIST adds about 356 more in region 3 (LIST) and the MEMO creator in region 1.
            pyuxc's code runs 15 to 25 bytes a statement (POS(1) = A is 22, a variable shift
            118). HELPED region 1 519 free, region 3 1971 used. Asked the user: keep it, or
            LIST_EDIT in asm (about 450 bytes). New test GUILIST (DOS, BANK, KEYS, VERA, GUI
            includes; a banked list; screen cells read back; slot reuse after FREE). GUILIST
            ok 0.5 s, GUICBO 0.4, GUIMEMO 0.6, GUIDLG 0.5, HELPED 1.2, THEMED 1.2. Build 2939
            ms, the new baseline. Owed to the doc batch: UXC-HELP and GUI.PLAN on LIST.
          - Measured (2026-10-23), code bytes a routine before the dead-code cut (scratchpad
            `subsz.py` hooks `uxc_dead.dd_strip`): PULL_MENU 1150, LIST_EDIT 999, DROP_LIST 625
            + PRINT_ITEM 161, LIST 333, PRINT_ITEM_OF 148, PRINT_RECORD 135, MEMO_EDIT 1578,
            INPUT2 1878, SHOW 538, EDIT_FIELD 428. A list costs what a menu costs; the GUI has
            three list engines (CBO drop-down, menu pull-down, LIST). The real leak: EDIT_FIELD
            names every control's edit routine, so every SHOW program links MEMO_EDIT,
            DROP_LIST and LIST_EDIT, about 3.8 KB, used or not. The asm LIST_EDIT was dropped.
          - Decided (the user, 2026-10-23): function pointers in pyuxc first, L2 and L3 parked.
            Proposed syntax, to settle in step FP1:
            `DECLARE FUNCTION EDITOR(CONTROL AS UBYTE, MORE_FLAGS AS UBYTE) AS UWORD` (a
            signature), `DIM CONTROL_EDITOR(49) AS EDITOR`, `CONTROL_EDITOR(C) = @LIST_EDIT`
            (the compile checks LIST_EDIT matches), `PRESSED = CALL CONTROL_EDITOR(C) WITH (C,
            0)`. Compiler parts: (1) each FUNCTION or SUB that matches a signature and has its
            @ taken gets its parameters at one fixed block for that signature, out of the
            level-pooled frames; the caller stores the arguments there and jumps through the
            pointer; (2) the call graph counts a call through a signature as a call to every
            target taken with it, so the pooled frames and temps stay right (PLAN "Shared temps
            and locals" names the pointer call as what breaks the sharing); (3) dead code: @SUB
            in live code keeps the SUB live, as dd_follow does for a K_SEC_LABEL fixup; (4) a
            region SUB's @ is its low-RAM veneer, so a pointer call from anywhere goes through
            bank_call, about 145 cycles; ROM banks likewise through the T_FARCALL veneer; (5)
            errors (signature mismatch, @ of a non-SUB), tests, UXC-HELP, UXCBASIC.PLAN.
            Steps: FP1 signature, @SUB and the call in low RAM; FP2 call graph and frames; FP3
            regions and ROM banks; FP4 the GUI: each control's handler set by its constructor,
            SHOW calls it, so LIST, MEMO and CBO link only when called. Then one list engine
            for the pull-down, the CBO list and LIST, its item fetch passed as a pointer; asm
            only if still needed. Then L2, L3.
          - Done, FP1 with FP2 (2026-10-23, commit b42e3d8). Syntax: `DECLARE SUB name(params)`
            or `DECLARE FUNCTION name(params) AS type` makes a signature (K_SK_SIG, read by
            sb_scan, skipped by the second pass; DECLARE is a reserved word). `DIM P AS name`
            or `DIM T(n) AS name`, and a parameter `H AS name`, is a pointer: a WORD whose
            record holds the signature at K_SY_SIGNATURE (30). `@SUB` is allowed only where a
            pointer is wanted (an assignment to a pointer variable or element, an argument to
            a pointer parameter; g.sb_call_sig per call depth, as g.sb_call_enum), and must
            match: result type, parameter count, types, signs, AS CONST, ENUM or signature.
            `CALL p WITH (args)` as a statement or in an expression: the arguments go into the
            signature's parameters, then the pointer is read again from its text
            (sb_pointer_load) into A/Y, then `T_ICALL` (JSR `R_ICALL`: sta/sty ZP_PTR, jmp
            (ZP_PTR), 7 bytes once, the asm agreed). The pointer may hold no call (A CALL IN
            A POINTER). Frames: no fixed block. A K_SK_TARGET record (owned by the signature,
            its value the SUB) makes SB.POOLS put the SUB at its signature's level, so their
            parameters share offsets in one pool; a pointer call is a K_SK_CALL edge to the
            signature; a SUB that calls through its own signature stops the link (SUBS CALL
            EACH OTHER). Dead code needed nothing: @SUB is a K_SEC_LABEL fixup. Regions and
            ROM banks refuse @ of a SUB there (@ OF A SUB IN A REGION, IN A ROM BANK): FP3.
            Not yet: a FUNCTION result or a TYPE field of a pointer type, DIM ... AT. Costs: a
            program without pointers is unchanged (GUILIST 16856); a pointer call is the
            argument stores, the pointer load and a 3-byte JSR; the template table +21. New
            tests FPTR (array, namespace, parameter, nested, direct and pointer calls of one
            SUB) ok 0.7 s, ERRPTRMATCH, ERRPTRCYCLE ok 0.0 s; SUBNEST 0.7, SUBDEF, LOCALPOOL,
            ENUMAS, DEADSUB 0.5, GUILIST 0.5 ok. Next: FP3 (a region SUB's @ is its low-RAM
            veneer), then FP4. Owed to the doc batch: UXC-HELP and UXCBASIC.PLAN on pointers.
          - Done, FP3 (2026-10-23): pointers with regions and ROM banks; no asm, the two guards
            gone. Regions: @ of a SUB in a region is its T_FARCALL veneer in low RAM (through
            the SUB's gate; shared with low calls to it), wherever the @ is; from a region's
            code the fixup is K_SEC_LOW (9, only in g.rg_fix; rg_place makes it CODE without
            the region's base). A T_ICALL in a region's code calls its own T_RGGATE instead of
            R_ICALL, so a pointer to a low SUB that selects another bank returns to the region
            (bank_call). New rg_veneer_at. ROM banks: a pointer holds a first-bank address; @
            of a second-bank SUB is its veneer in the first bank, from either bank (rb_uses
            counts @ as a call from the main code, so rb_choose counts the veneer); a T_ICALL
            in the second bank is `jsr K_FAR` (T_FAR runs it in the first bank), and R_ICALL is
            not placed there. New rb_veneer_to. Fix: sg_scan (PRINT's look-ahead) took WITH as
            an array name; CALL now marks a call. Costs: 7 bytes a veneer (none when the SUB
            already has one); a pointer call is still 3 bytes; R_ICALL stays linked (7) when
            only a region calls through a pointer. Checked: new test `RGPTR` (`tests/`, golden
            local: low to regions 1 and 3, @ in region 3 equals @ in low RAM and is below
            $A000, a low SUB that writes $00 called by pointer from region 3) ok 0.4 s; ROM
            banks by bytes only (a scratch #ROMBANKS 3, 4 program: both banks load the same
            @ values, bank 4 calls $FF89). Build 6650 ms (every program recompiled), the new
            baseline. RGMULTI 0.4, RGCALL 0.5, ROM3 0.5, FPTR 0.6, PRINTS, FUNC1, STRRET 0.5
            ok. Next: FP4, the GUI handlers.
          - Done, FP4 (2026-10-23): GUI editors through pointers. `GUI.EDITOR(CONTROL, COLUMN,
            MORE_FLAGS) AS UWORD` is the signature; `KIND_EDITOR(7) AS EDITOR`, one a kind, 14
            bytes in region 1. SAYGET sets KIND_FIELD's to EDIT_TEXT, and MAKE_CHOICE takes the
            kind's editor as a new 4th parameter: PICK_CHOICE (CHECK, RADIO), PUSH_BUTTON,
            EDIT_CBO, EDIT_MEMO, EDIT_LIST. EDIT_TEXT, EDIT_CBO, EDIT_MEMO and EDIT_LIST are new
            region 1 wrappers that read the control's arrays, which stay in region 1. EDIT_FIELD
            is now the color, FIELD_COLUMN and one `CALL KIND_EDITOR(...) WITH`. New TALL_FIELD
            (region 1) holds MEMO's layout, so LIST no longer calls MEMO. PRG bytes before,
            after: GUIBTN 15130, 10213; GUISHOW 15546, 10425; GUICBO 15216, 11003; GUIDLG 16413,
            11496; GUIMEMO 16551, 13619; GUILIST 16856, 13555; THEMED 20471, 15600; HELPED 18396,
            16953 (region 1 7673 to 7709, region 3 1746 to 357). A call of an editor goes through
            region 1's gate and bank_call, about 145 cycles, twice a key. Left: every program
            that makes a control links INPUT2, as SAYGET names EDIT_TEXT. Tests one at a time:
            GUIBTN 0.6, GUICBO 0.4, GUIMEMO 0.6, GUILIST 0.5, GUICHECK 0.6, GUIDLG 0.5, GUIINP
            0.5, GUIMENU 0.5, GUISAY 0.5, GUISHOW 0.5, HELPED 1.2, THEMED 1.2 ok. Build 2997 ms,
            the new baseline. Next: one list engine for the pull-down, the CBO list and LIST,
            its item fetch passed as a pointer; then L2, L3. Owed to the doc batch: GUI.PLAN D9
            (the editors now link by kind).
          - Found (2026-10-23): SHOW called PULL_MENU and DRAW_WHOLE called DRAW_BAR by name, so
            every SHOW program linked the menu. After FP4 a merged list engine saves bytes only in
            a program with two of menu, CBO and LIST; none has two yet (EDIT with PICKFILE will).
            Decided (the user): FP5 first, then the merge.
          - Done, FP5 (2026-10-23): the menu through a pointer. `GUI.MENU_HANDLER(HANDLE,
            PRESSED) AS UBYTE` is the signature, `RUN_MENU` the pointer (low RAM when a program
            calls MENUBAR, else region 1; 0 at start, as every variable). MENUBAR sets RUN_MENU
            to PULL_MENU. SHOW and DRAW_WHOLE call it when it is not 0; DRAW_WHOLE passes
            `DRAW_MENU_BAR` ($FFFF), and PULL_MENU then calls DRAW_BAR, which lost its HANDLE.
            PULL_MENU no longer calls DRAW_WHOLE (that made a cycle through the pointer, SUBS
            CALL EACH OTHER): with no VERA room it clears the menu and sets SHOWN_FORM to 0, as
            DROP_LIST does, so SHOW draws the form again; when an item is chosen that waits for
            the next SHOW. The title is drawn back in both cases. PRG bytes before, after:
            GUIBTN 10213, 8345; GUISHOW 10425, 8361; GUISAY 10242, 8178; GUICHECK 10804, 8740;
            GUICBO 11003, 9343; GUIDLG 11496, 10018; GUIINP 11257, 9779; GUILIST 13555, 11706;
            GUIMEMO 13619, 11751; GUIMENU 10177, 10238; HELPED 16953, 15482; THEMED 15600, 14122.
            Region 1 +44 to +72 (SHOW +23, DRAW_WHOLE +33: the null tests and pointer calls);
            HELPED region 1 7753. Tests one at a time: GUIMENU 0.6, GUISHOW 0.5, GUICBO 0.4,
            GUIDLG 0.5, HELPED 1.3, THEMED 1.4 ok. Build 3140 ms, the new baseline. Next: the
            merged list engine (pull-down, CBO list, LIST; item print through a pointer), then
            L2, L3. Owed to the doc batch: GUI.PLAN on RUN_MENU.
          - Measured (2026-10-23): no program has two engines (HELPED: CBO; THEMED: none).
            Engines: PULL_MENU 1169, DROP_LIST + PRINT_ITEM 786, LIST_EDIT + PRINT_ITEM_OF +
            PRINT_RECORD + MARK_BIT + MARKED 1424. Estimate after the merge: CBO-only +~700,
            menu-only +~600, LIST-only +~50, two engines -~500. Decided (the user): merge anyway,
            in parts M1 (engine, LIST on it), M2 (DROP_LIST on it), M3 (PULL_MENU on it).
          - Reverted, M1 and M2 (2026-10-23; the user asked): `lib/GUI.UXI` is back at FP5
            (2d3bbcc). M1 put LIST on `RUN_LIST`, an engine in region 3 that takes an item
            printer through a `GUI.ITEM_PRINTER` pointer; M2 put DROP_LIST on it, with a
            `LIST_WRAP` bit in MORE_FLAGS. Measured: `RUN_LIST` 1031 bytes with the wrap; GUILIST
            11706 to 11941; GUICBO 9343 to 10458 and HELPED 15482 to 16597 (+1115 each, region 3
            gains `RUN_LIST`, `MARK_BIT`, `MARKED` and `LIST_MARKS`). After the revert: GUILIST
            ok 0.6 s, GUICBO 0.4, HELPED 1.1. Build 2844 ms, the new baseline. Next: L2, L3.
          - Done, L2 (2026-10-23): `GUI.LISTBOX(TITLE$, ITEMS_AT, ITEMS_BANK, ITEM_LENGTH, COUNT,
            ROWS, FLAGS = 0)` in region 2, after INPUTBOX2. OPEN_DIALOG with &OK and &Cancel, a
            LIST at row 1, column 2, no caption, ITEM_LENGTH + 1 columns (+1 more with
            LIST_MULTI); the value is a local, so its @ is in low RAM. Returns the item for OK or
            Enter in the list, 0 for Cancel, Esc or a COUNT of 0. Bytes: LISTBOX 206 (211 before
            `CHOSEN = COUNT <> 0`); only a program that calls it links it. New test GUILBOX
            (golden local). Tests: GUILBOX ok 0.6 s, GUILIST 0.5, GUIDLG 0.5. Build 3021 ms, the
            new baseline. Owed to the doc batch: UXC-HELP and GUI.PLAN on LISTBOX. Next: L3,
            PICKFILE.
          - Decided (the user, 2026-10-23): L3 in three steps. L3a the dialog, the read, the
            sort, and OK or Enter on a file; L3b Enter on a folder or drive, a typed mask, the
            drive and folder put back; L3c PICK_MANAGE. Layout: the two lists side by side, 33
            columns each (32 of name, 1 of ^ and v), so the form is 72 wide, 80-column screens
            only, with no `~` cut.
          - Done, L3a (2026-10-23): new include `lib/PICKFILE.UXI` (after DOS, BANK, VERA and
            GUI.UXI; reopens NAMESPACE GUI, so a GUI program without it pays nothing).
            `GUI.PICKFILE(TITLE$, MASK$, TARGET$, FLAGS = 0)`: the field File name edits TARGET$
            (starts as MASK$), the path from `DOS.CALL_TEXT` ("C:\PICKT\"), Files and Folders
            lists of 10 rows; the list of files is the last control, so Enter in it is OK. OK
            takes the field's name when it holds no * or ?, prefixed with the path, or the drive
            for a leading \, or kept with a drive; else the file chosen. Region code runs at
            $A000, so the names' bank is reached from low RAM: `SORTS_BEFORE` and `COPY_RECORD`
            (region 0). The read pads `DOS.FOUND_NAME` to 32 bytes, copies it to the next
            record, and binary-inserts its number into `PICK_ORDER` (region 3, 255 bytes);
            `PLACE_RECORDS` then moves the records into order cycle by cycle through record 255
            ($BFE0). Folders: `*.*` with ATTR_DIRECTORY, less "."; files: MASK$ with 0. FLAGS is
            not read yet. Bytes: PICKFILE 1220, READ_NAMES 441, PLACE_RECORDS 275, RECORD_AT 55
            (region 3, 1991, plus PICK_ORDER 255); SORTS_BEFORE 144, COPY_RECORD 57 (low RAM,
            201). Savings applied, GUIPICK 15181 to 14603 (-578): PUT_RECORD dropped for the
            padded name (-211), ERRORS OFF (-55 READ_NAMES, -41 PLACE_RECORDS), FOR loops with an
            index in COPY_RECORD and SORTS_BEFORE (-33, -22), `* 32` in RECORD_AT (-11), $BFE0
            for record 255 (-8), the "." test as one ContentsAtW (-9), byte tests for the typed
            path in place of MID$/LEFT$ (-124) and a loop for * and ? in place of INSTR (-74).
            New test GUIPICK (golden and .IN local): it makes C:\PICKT with zed.TXT, Alpha.TXT,
            beta.TXT, C.DAT, Sub and aFold; the lists show .., aFold, Sub and Alpha, beta, zed.
            Results `1 C:\PICKT\beta.TXT; 1 C:\PICKT\NEW.TXT; 1 C:\X.TXT; 1 D:\Z.TXT; 0; 0;`.
            Trap: x16emu's -bas takes \ as its escape, so a .IN types \ as \X5C. Tests: GUIPICK
            ok 1.0 s. No build: no ROM or utility source changed. Owed to the doc batch:
            UXC-HELP and GUI.PLAN on PICKFILE.UXI. Next: L3b.
          - Done, L3b (2026-10-23): PICKFILE browses without CHDIR or SETDRIVE. `DOS.CALL_TEXT`
            holds the path shown ("C:\PICKT\"), and the reads search `CALL_TEXT + "*.*"` and
            `CALL_TEXT + mask`, so the current drive and folder never change and nothing is put
            back. The field and the list of folders take VALIDATE; PICKFILE runs its own SHOW
            loop, going on after EV_LEAVE unless the key was Enter. Enter in the field: a name
            is OK; a mask (* or ?) rereads the files with it; empty gets MASK$ back. Enter in
            the list of folders: `..` cuts the path to the \ before its closing \; a folder
            appends `name\`; a drive record `[-A-]` sets the path to that drive's GETCWD
            (`SET_PATH`). Drives: GETCWD(1 to 8) at the start, one bit each in `PICK_DRIVES`;
            their records follow the folders. Each reread frees the form and makes it again,
            the focus back on the field or the list of folders; the first pass saves the
            screen. A typed name with a leading \ takes the shown path's drive. GUI.UXI:
            `LEFT_KEY` (UWORD), the key of the last EV_LEAVE; RUN_DIALOG split into
            `PUT_DIALOG(FOCUS)` and `SHUT_DIALOG(RESULT)`, its locals now `KEPT_FOCUS`,
            `KEPT_FORM`, `KEPT_SCREEN` in region 2. Trap: one dialog at a time between PUT and
            SHUT. Bytes, region 3: PICKFILE 1348, ADD_NAME 324 (split from READ_NAMES),
            PLACE_RECORDS 275, READ_ALL 235, READ_NAMES 128, WILD 111, NAME_OF 105, SET_PATH
            101, RECORD_AT 55; 2682 in all (+691), plus PICK_ORDER 255 and 4 bytes of globals.
            Low RAM unchanged, 201. GUI.UXI cost to a RUN_DIALOG program, GUIDLG 10018 to
            10049 (+31: region 1 +14, region 2 +17). GUIPICK 15455, regions 6768, 1037, 5280.
            Savings applied: the drive record as "[-A-]" and one byte poked (-60), WILD's
            address once (-7), the drive probe as a FOR STEP -1 (-7). Tried and not taken: INSTR
            in WILD (+92), SET_PATH on GETCWD's result (+8), others +0 to +12. GUIPICK now runs
            10 dialogs: list, NEW.TXT, \X.TXT, D:\Z.TXT, mask *.DAT, into Sub, aFold then ..,
            Sub then [-C-], Esc, Cancel; then it prints the current folder, still PICKT.
            Tests: GUIPICK ok 2.1 s, GUIDLG 0.5, GUILBOX 0.5, GUIFLAGS 0.4, GUICHECK 0.5,
            GUISHOW 0.4. No build. Open: a path past 68 columns overruns the frame; a typed
            folder name or a mask with a path is taken as a file name. Owed to the doc batch:
            UXC-HELP and GUI.PLAN on LEFT_KEY, PUT_DIALOG, SHUT_DIALOG and PICKFILE's keys.
            Next: L3c, PICK_MANAGE.
          - Done, L3c (2026-10-23): `GUI.PICK_MANAGE` (1) in PICKFILE's FLAGS. In a list, Del
            deletes the item after a YESNO (DOS.DELETE, or DOS.RMDIR for a folder); F2 renames
            it and F5 copies a file, to a name asked with an INPUTBOX (a name or path from the
            folder shown, or a path with a drive, 32 characters, edited in DOS.FOUND_NAME); F7,
            in a list or the field, makes a folder. .. is not deleted or renamed; F5 on a folder
            and the keys on a drive do nothing. Each that calls DOS reads the names again, the
            focus back on the control it left; a DOS error shows on the status line by REFUSE.
            `MANAGE(SCAN, ITEM)` takes LEFT_KEY's high byte, the scan code. `MOVE_FILE` runs
            rename, MKDIR or copy; a copy onto the same path (UCASE$ compare) is refused with
            ERR_ACCESS. Trap: DOS.COPY takes DOS.CALL_TEXT, the path shown, as its buffer, so
            `KEEP_PATH` keeps its 256 bytes at $A000 in the names' bank over the records, which
            are read again after. Trap: the dialogs MANAGE runs overwrite DIALOG_FORM,
            KEPT_FOCUS, KEPT_FORM and KEPT_SCREEN, so MANAGE keeps and puts back all four (the
            KEPT_ bytes go to low RAM in a PICKFILE program). The list of files takes VALIDATE
            now, so Enter in it is EV_LEAVE, taken as OK. Each pass after the first puts the
            focus on LEFT_FIELD: the form made again takes the same control numbers. GUI.UXI:
            SHOW's CASE ELSE sets DIRECTION 0 in place of CONTINUE, so a key that a VALIDATE
            field passes on (F2, Del in a list) returns EV_LEAVE with the focus kept;
            NEXT_CONTROL with DIRECTION 0 returns FOCUS. Bytes: SHOW +2 (GUIDLG 10049 to 10051).
            Region 3: PICKFILE 1475 (+127), MANAGE 720, MOVE_FILE 206, KEEP_PATH 89. A program
            with PICKFILE alone (scratch PONLY): 14770 to 17477 (+2707: region 1 -10, region 2 +474 for YESNO,
            INPUTBOX and MSGBOX, region 3 +1325, the rest +918), with or without the flag, as
            FLAGS is read at run time.
            Measured, not applied, as it reverses the user's "flag" call: `GUI.PICKMANAGE(TITLE$,
            MASK$, TARGET$)`, which sets a `PICK_HANDLER` pointer to MANAGE as MENUBAR sets
            RUN_MENU; PICKFILE alone is then 14902 (+132 over L3b), and with the file manager
            17553. Savings applied: MANAGE builds the item's path once, one INPUTBOX branch per
            key into one MOVE_FILE, and UBYTE scan compares in place of UWORD keys: GUIPICK
            18245 to 18105 (-140). GUIPICK has 12 dialogs now: 11 and 12 take PICK_MANAGE (F7
            NewF, F2 beta to gamma, F5 onto itself shows DOS error 5, F5 to Sub\Al2.TXT, Del
            Alpha, Esc; Del aFold, Del on .. nothing, F2 NewF to Fold2, gamma chosen), then it
            lists PICKT and PICKT\Sub. x16emu -bas types F2 as \XE0\X3C, F5 \XE0\X3F, F7
            \XE0\X41, Del \XE0\X53. tests.py: --update runs a test for 4.5 s, not 2 (GUIPICK
            takes about 3.5). build.py: `SHOWN_TESTS` (GUIPICK) compile to build/UTILS too, so
            the card's UTILS has GUIPICK.COM, kept up to date by each build. Tests: GUIPICK ok
            3.5 s, GUISHOW 0.4, GUICHECK 0.4, GUIDLG 0.5, GUILBOX 0.5, GUIFLAGS 0.4, GUIINP 0.5.
            Build 3.95 s, the new baseline. Owed to the doc batch: UXC-HELP and GUI.PLAN on
            PICK_MANAGE and SHOW's other keys. Next: the user's call on PICKMANAGE, then V1's
            remaining items or the paused doc batch.
          - Done, L3d (2026-10-23), the user's call: the flag became a function.
            `GUI.PICKFILE(TITLE$, MASK$, TARGET$)` has no FLAGS, and CONST PICK_MANAGE is gone.
            `GUI.PICKMANAGE(TITLE$, MASK$, TARGET$)` sets `PICK_HANDLER` (DIM AS the DECLAREd
            `PICK_KEY_HANDLER(SCAN, ITEM) AS UBYTE`) to `@MANAGE`, calls PICKFILE, and sets it
            back to 0, as MENUBAR sets RUN_MENU. PICKFILE calls PICK_HANDLER when it is not 0;
            its result goes through ITEM. Dead-code stripping drops MANAGE, MOVE_FILE,
            KEEP_PATH, YESNO, INPUTBOX and MSGBOX from a program with no PICKMANAGE. Scratch
            compiles: PICKFILE alone 14903 bytes (17477 with the flag, -2574), PICKMANAGE alone
            17554 (+77). GUIPICK's TRY takes MANAGED, 1 for PICKMANAGE: 18105 to 18235 (+130).
            Test: GUIPICK ok 3.1 s, golden unchanged. Build 2469 ms, the new baseline. Owed to
            the doc batch: UXC-HELP and GUI.PLAN (lines 379 to 392 name FLAGS and PICK_MANAGE)
            on PICKMANAGE. Next: V1's remaining items or the paused doc batch.
          - Done, L3e (2026-10-23), L3b's two open faults. V1's steps (0a to 4c) and L1 to L3
            are all done. OK and Enter in the field run `TAKE_TYPED(TYPED$, MASK$)`: a mask
            with no \ and no : returns 2 (OK then takes the file chosen in the list, Enter reads
            the names with the mask). Else the text joins the folder shown (from the drive's
            root after a first \, from drive X:'s current folder after X:, its root after X:\),
            `TIDY_PATH` takes out empty names, . and .. with the name before, and the last name
            decides: a mask becomes the mask and its folder is shown; a folder (FINDFIRST with
            ATTR_DIRECTORY, or the root) is shown, the field back to MASK$; else a file, the
            full path in TARGET$. Enter on .. in the list of folders goes through TIDY_PATH
            too. `WILD` returns 1 for * or ?, plus 2 for \ or :. SET_PATH gives a drive GETCWD
            does not know its root. The path line is `PICK_PATH` (STRING * 68, low RAM): a
            path past 68 characters shows as `C:\...` and its last 62. Bytes: PICKFILE alone
            (scratch PONLY) 14903 to 15684 (+781: region 3 +773, region 1 -139, low RAM +147);
            PICKMANAGE alone 17554 to 18414 (+860), region 3 7532 of 8192. Measured per
            statement: INSTR for the mask check cost 218 (folded into WILD instead), and a
            `ContentsAt(AT)` through a UWORD variable about 19 against a constant address
            (TIDY_PATH -54). GUIPICK has 16 dialogs: 13 Sub opens Sub; 14 Sub\i*.TXT; 15 the
            two long folders (made after 12) then ..\..\..\zED.TXT; 16 zed.TXT and OK. 18235
            to 19303 bytes. Test: GUIPICK ok 3.9 s (golden local, updated); --update's 4.5 s
            window is near. Build 2421 ms, the new baseline. Owed to the doc batch: UXC-HELP
            and GUI.PLAN on PICKFILE's typed paths. Next: the user's call: the paused doc
            batch (V1 done), a full suite, or After V1's PICKMENU, GRID, BROWSE.
          - Done, D1 (2026-10-23), GUIDEMO's shell and Forms demo. GUIPICK left the card:
            `SHOWN_TESTS` in tools/build.py is empty, and card/Utils/PICKT, which GUIPICK made
            on the card, is deleted. New utility `src/utils/guidemo/GUIDEMO.UXB`, to
            build/UTILS/GUIDEMO.COM: a main form (80 by 28 at row 1, framed, no shadow) under
            a menu bar, Program (Exit, id 1) and Demos (Forms, id 10), with a button for each
            id (Alt+F Forms, Alt+X Exit); Esc ends; the status line reports each demo's end.
            Forms: a centered form 56 by 17, a SAY, the framed section Fields (Name PROPER,
            Password PASSWORD, Phone mask "(###)-###-####", Age "##" VALIDATE refused while it
            holds a space, Read only READ_ONLY), the framed TWO_COL section Case (UPPER, LOWER,
            PROPER, plain), then &OK (1) and &Cancel (2). Plan, one demo menu a step: Controls
            (CHECK, RADIO, BUTTON, CBO), Memo (MEMO, MEMO_LOAD, MEMO_SAVE), Lists (LIST with
            LIST_MULTI, LISTBOX), Dialogs (MSGBOX, YESNO, INPUTBOX, INPUTBOX2), Files
            (PICKFILE, PICKMANAGE), Look (THEME, THEME_FILE). Hot letters must not clash:
            a main-form button's Alt+letter wins over a menu's. GUIDEMO 12362 bytes: region 1
            6791 (1401 free), region 2 2259, region 3 357. No test: a scratch smoke run
            (RUN UTILS\GUIDEMO.COM, Alt+F, a refused Age, OK, Esc) showed each screen and the
            report; keys typed on the RUN line's heels were lost once, so Alt+F goes on its
            own line. Build 2308 ms, the new baseline. Next: D2, the Controls demo.
          - Done, D1b (2026-10-23), GUIDEMO's Memory popup: Program, Memory (id 2) and the
            main-form button &Memory (Alt+M, column 56). MEMORY_INFO shows low RAM ($0801 to
            the end of the page in PSP_TOP, $0702, and the free rest to $9EFF), the machine's
            banks (64, 128 or 256: a bank past 63 or 127 not owned $FF), the system, free,
            GUIDEMO, caller and kept banks with counts, GUIDEMO's bank numbers and runs, the
            string heap's free bytes (HEAP.STR_GC, bank from PSP_HEAP $0701), and a bank map,
            64 marks a row: S system, . free, G GUIDEMO, C callers, K kept. It reads the
            kernel's BANK_OWNER table at $AC00 in bank 0 with BANK.GET_BYTE; GUIDEMO's CONSTs
            copy mem.inc's address and owner codes, with a trap comment. GUIDEMO's banks are
            the deepest owner (exec depth + 1, bit 7 the first bank of a run). Includes
            BANK.UXI and HEAP.UXI. GUIDEMO 16484 bytes, 4051 more, all low RAM: the seven
            joined lines cost 1263, the low RAM lines 714, the form 536, the map 332. Region 1
            1485 free. Smoke run on x16emu's 64 banks: low RAM $0801-$34FF 11519 bytes, 27136
            free; system 0 11; callers 5; GUIDEMO 6 7 8 in 3 runs (the GUI regions); 54 free;
            8116 heap bytes free. Build 2497 ms, the new baseline.
          - Done, D1c (2026-10-23): the user's LIGHT and GRAY themes (THEMED's saves
            `Utils/CUSTOM-LIGHT.GTH`, `CUSTOM-GRAY.GTH`, kept in `card`) replace GUI.UXI's
            `LIGHT_COLORS$` and `GRAY_COLORS$`. LIGHT 1,1 1,11 1,6 1,0 15,0 12,1 6,12 6,1 1,14
            1,12 15,0 6,1 6,1; GRAY 11,0 14,0 14,0 14,1 15,0 1,0 11,1 1,0 0,2 14,12 12,1 14,1
            12,0. GUIDEMO starts in GRAY. `DRAW_BAR` fills the top row's last column too: the
            wrap goes to row 1, which does not scroll, then `POS(1) = 0` again. `STATUS_LINE`
            still skips the last row's last column, since printing there scrolls; a
            `VERA.PUT_CELL` would fill it. The user's GUIDEMO edits kept: the Forms demo sets
            its fields each time it opens, and the end prints "End GUI Demo... Bye!" and ENDs.
            Their `cls` line did not compile (UXCBASIC has no CLS statement, only the `{CLS}`
            string escape); `PRINT CONS.CLEAR_SCREEN$;` is back. GUIDEMO 16531 bytes; region 1
            1485 free. Goldens rewritten and diffed: GUIMENU (one more bar space), GUITHEME
            (the new bytes). Tests: GUIMENU ok 0.6 s, GUITHEME 0.7, GUISHADOW 0.6. Build 6664
            ms with GUIDEMO, HELPED and THEMED recompiled, the new baseline.
          - Done, D1d (2026-10-23): `STATUS_LINE` fills the last row's last column with
            `VERA.PUT_CELL` in the STATUS color; the cursor does not move, so nothing scrolls.
            It costs 80 bytes a program (GUIDEMO, HELPED, THEMED). CONS.UXI has `BIND CLS$
            CLEAR_SCREEN$`; GUIDEMO prints `CONS.CLS$`. The user moved the Forms fields' first
            values to `SEED_DEMO`, called once at the start, so the Forms demo keeps what was
            typed. GUIDEMO 16618 bytes. Tests: GUISHOW ok 0.7 s, CONSLIB 0.6. Build 6319 ms,
            the new baseline.
          - Done, D1e (2026-10-23): the user renamed `CONS.PRINT_AT` to `CONS.PRINTAT`, with
            `TEXT$ AS CONST`. It takes an optional `COLOR AS UBYTE = 0` last, as VERA.PRINTAT
            does: a color other than 0 prints the text in it through the console color call
            ($03CA, `CON_COLOR_CALL` in CONS, as in GUI) and then puts the old color back. CONS
            has `SUB CLS()`, which prints `CLEAR_SCREEN$`; the user's `BIND CLS PRINT
            CLEAR_SCREEN$;` did not compile, because a BIND cannot name a statement. `CLS$`
            stays. GUIDEMO calls `CONS.CLS()`, 16621 bytes (+3). CONSLIB calls CLS and PRINTAT
            with a color, and prints `DOS.GET_COLOR()` before and after (5 both); its golden
            is rewritten. Tests: CONSLIB ok 0.6 s. Build 6869 ms, the new baseline. Owed to
            the doc batch: PLAN.md's CONS row and UXC-HELP name `PRINT_AT`. Next: D2, the
            Controls demo.
          - Done, D2 (2026-10-23), GUIDEMO's Controls demo: Demos, Controls (id 11) and the
            main-form button &Controls (Alt+C, column 14). A centered form 56 by 15: two SAY
            lines, the framed TWO_COL section Style (CHECK Bold, Italic, Underline, Blink), the
            framed section Choices (RADIO Size "Small|Medium|Large", RADIO Align
            "Left|Center|Right", CBO Ink of the 8 ANSI colors, 10 wide), then &OK (1), &Show
            (`ID_SHOW` 3) and &Cancel (2). Show puts the choices on the status line and SHOW
            runs again; OK reports them; Cancel reports the event and keeps the changes, as
            Forms does. `CHOICE_NAME(CHOICES$, NUMBER)` picks a choice from a | list with
            INSTR; `CONTROLS_TEXT()` joins the checked boxes (or Plain), size, alignment and
            ink. SEED_demo checks Bold and picks Medium. GUIDEMO 20123 bytes, 3502 more: region
            1 +915 (6743 to 7658, 534 free; CHECK, RADIO, CBO), region 2 +780 (2261 to 3041,
            the CBO's list), low RAM +1807. Region 1 is near full for Memo, Lists, Dialogs and
            Files. Smoke run (a scratch test, deleted: Alt+C, Space, Tabs, Right, Left, the
            Ink list to Green, Alt+S, Alt+O, Esc): "Controls: Bold Italic Large, Right, Green
            ink" on Show and OK, then the end. A -gif frame showed the layout; the hint lines
            and the main-form button were moved off the frame and off Forms. Build 3804 ms,
            the new baseline (7494 ms before the layout fix). Next: D3, the Memo demo.
          - Done, D3 (2026-10-23), GUIDEMO's Memo demo: Demos, Memo (id 12) and the main-form
            button M&emo (Alt+E, column 28). A centered form 60 by 17: a SAY, SAYGET File
            (`MEMO_FILE`, 12, UPPER, seeded MEMO.TXT), MEMO Text 50 by 11, then &Load (4),
            &Save (5), &New (6) and &Close (1) at row 15. Load reports not found, cut or the
            bytes loaded; Save the bytes saved or "cannot write"; New empties the memo. After
            Load and New the demo calls `GUI.EDIT_FIELD(TEXT_FIELD, GUI.DRAW_ONLY)`, since a
            memo shows new text only when it next takes the focus. `MEMO_BYTES()` gives
            MEMO_END - MEMO_TEXT in decimal. GUIDEMO 24425 bytes, 4302 more: region 1 +246
            (7904, 288 free), region 2 +2595 (5636: MEMO_EDIT and the memo routines link
            now; 508 bytes left below MEMO_TEXT $B800), region 3 401 (+0), low RAM +1461.
            Region 2 is near its $B800 limit for Dialogs and Files. Smoke run (a scratch test,
            deleted: Alt+E, Alt+L on a missing file, Esc; Alt+E, "Hello" Enter "World", Alt+S,
            Alt+N, Alt+L, Alt+C, Esc) 4.6 s: not found, cancelled 255, saved 11, empty, loaded
            11 and drawn, closed 11, the end. A -gif frame showed the layout; the buttons were
            centered and the form cut by 2 rows. Build 4283 ms, the new baseline (4661 ms
            before the layout fix). Next: D4, the Lists demo.
          - Done (2026-10-23), a fix: Enter opens a CBO's list, as Space does. DROP_LIST
            returns neither key; SHOW's comment says Enter on a CBO opens its list, so a form
            whose last control is a CBO cannot end on Enter. Region 2 +17 bytes (GUIDEMO
            24442, region 2 5653, 491 left below $B800). GUICBO's round 1 opens Size with
            Enter and ends on Esc (event 255, was 253); golden rewritten, 4.5 s. HELPED ok,
            1.9 s. Next: D4, the Lists demo.
          - Done, D4 (2026-10-24), GUIDEMO's Lists demo: Demos, Lists (id 13) and the main-form
            button &Lists (Alt+L, column 38). A centered form 56 by 12: two SAY lines, LIST
            Planet (8 items of 8 bytes, 4 rows, 9 wide, at 4, 8), LIST Toppings with LIST_MULTI
            (10 items of 9 bytes, 5 rows, 11 wide, at 4, 28), then &OK (1), &Pick (`ID_PICK` 7)
            and &Cancel (2) at row 10. Pick runs LISTBOX "Planets" on the planet items, sets
            the planet when one is chosen, and draws the list again with EDIT_FIELD DRAW_ONLY;
            the form stays. OK reports the planet and the marked toppings (`LISTS_TEXT`). The
            items are `PLANET_ITEMS` and `TOPPING_ITEMS` (STRING * 64 and * 90, passed as @ + 2),
            built once in SEED_demo by `PADDED_ITEMS` from the | lists PLANETS$ and TOPPINGS$,
            padded with spaces, through CHOICE_NAME. The marks clear each time the demo opens.
            Region 2 would have been 6365 bytes, past MEMO_TEXT ($B800, 6144): LISTBOX and the
            dialog code cost 712. By the user's choice the memo moved to region 4 in GUI.UXI
            (`#REGION_SLOT 4` from the memo's text comment through MEMO_SAVE, then back to 2 for
            the menus); the trap comment now names region 4. A memo program (GUIDEMO, HELPED,
            GUIMEMO) takes one more bank. GUIDEMO 28869 bytes, 4427 more: region 1 7977 (+73,
            215 free), region 2 3770, region 3 2156 (+1755, the lists), region 4 2595 (the memo,
            3549 left below $B800), low RAM about +1890. HELPED 15614, region 4 2597. Region 1
            is near full for Dialogs and Files. Smoke run (a scratch test, deleted: Alt+L, Down,
            "j", Tab, Space, "o", Space, "o", End, Space, Alt+P, Down 3 times, Enter, Alt+O,
            Esc) 4.5 s: "picked Mars", then "Lists: OK. Mars, toppings: Cheese Olives Garlic",
            then the end. A -gif frame showed the layout; the form was widened from 50 to 56 for
            the first hint line. Trap for smoke keys: a line's end is Enter, and a last line
            without one is not typed. Tests: GUIMEMO ok 0.6 s, HELPED 1.3 s. Build 2468 ms, the
            new baseline (6290 ms with HELPED and THEMED recompiled). Next: D5, the Dialogs demo.
          - Done, D5 (2026-10-24), GUIDEMO's Dialogs demo: Demos, Dialogs (id 14) and the
            main-form button D&ialogs (Alt+I, as Alt+D opens the Demos menu; row 5, column 49).
            Row 5 had no room, so &Memory and E&xit moved to row 7, columns 3 and 15. A centered
            form 54 by 10: two SAY lines, then &Message (8), &Yes or no (9), &Input (10) at row
            4 and &Two fields (11), &Close (1) at row 6. Each button runs its dialog and reports
            the result on the status line; the form stays. Message: MSGBOX of three lines with
            &First and &Second. Yes or no: YESNO. Input: INPUTBOX on `CITY` (STRING * 20, PROPER).
            Two fields: INPUTBOX2 on `FIRST_NAME` and `LAST_NAME` (STRING * 16, PROPER). SEED_demo
            sets Springfield, Grace and Hopper. GUIDEMO 31460 bytes, 2591 more: region 1 8039
            (+62, 153 free), region 2 4517 (+747, MSGBOX, YESNO, INPUTBOX, INPUTBOX2), regions 3
            and 4 the same, low RAM about +1782. Smoke run (a scratch test, deleted: Alt+I,
            Alt+M, Alt+S, Alt+Y, Alt+N, Alt+I, Enter, Alt+T, Enter, Enter, Alt+C, Esc) 4.5 s:
            MSGBOX 2, YESNO 0, INPUTBOX 1 Springfield, INPUTBOX2 1 Grace Hopper, closed. A -gif
            frame showed the layout; the form was widened from 50 to 54 for the second hint
            line. Build 2677 ms, the new baseline. Next: D6, the Files demo.
          - Done (2026-10-24), dialog padding, the user's ask: OPEN_DIALOG's form is 6 columns
            wider than DIALOG_WIDTH and 6 rows taller than its lines, with a blank row above the
            lines and below the buttons and 2 blank columns each side. The lines start at row 2,
            column 3, and the buttons sit at row ROWS + 3. MSGBOX, INPUTBOX, INPUTBOX2, LISTBOX
            and PICKFILE (74 columns wide now) moved their controls by one row and one column.
            Region sizes the same. Goldens of GUIDLG, GUIINP, GUILBOX and GUIPICK regenerated;
            the result numbers at their ends are the same. GUIDLG ok 0.5 s, GUIINP 0.6, GUILBOX
            0.5, GUIPICK 3.9 (as before). A -gif frame of
            GUIDEMO's Message box showed the padding. Build 3898 ms, the new baseline (GUIDEMO,
            HELPED and THEMED recompiled). Next: D6, the Files demo.
          - Done (2026-10-24), the user's call after D6 overflowed: a program file may pass
            $9EFF. GUIDEMO with PICKFILE was 39178 bytes, 523 past low RAM, and needed 8214
            fixups of pyuxc's 8192. ROM: `exec` loads at most $0801-$9EFF; a file that fills it
            stays open (`exec_open`, KERNELZP, bit 7). New call 52 `exec_rest` ($03DC, tools/api.py):
            r1 bytes to r0 from the open file, r1 = 0 closes it, error 6 when none is open. The
            file also closes in `exec_unwind` and at the next `exec`. The old size check (error
            8 for a big file) is gone. exec.s +37 bytes of CODE, 1 of zero page, 3 in the call
            table. Template: `R_RGLOAD` copies an image's part below `LOW_END` ($9F00) and
            reads the rest with exec_rest, LOAD ERROR on a fault; new record `T_RGEND` (id 289)
            closes the file after the last T_RGLOAD. R_RGLOAD 71 to 147 bytes, +83 a region
            program with T_RGEND. pyuxc: `rg_place` no longer checks the images against K_TOP;
            `K_FIX_BANKS` 8 to 10, `K_FX_MAX` 10240. Owed to the doc batch: UXCBASIC.PLAN.md
            line 405 (8 fixup banks, 8192 fixups); PLAN section 7 on exec and the file size.
            Tests: RGRUN ok 0.6 s, RGMULTI 0.4, BANKEXEC 0.4, RGERR 0.4, RGDATA 0.4, GUIPICK
            3.9, EXEC 0.7, RGCALL 0.5, RGPASS 0.4, RGPTR 0.4, HELPED 1.2. No test reads a file
            past $9EFF but GUIDEMO's smoke runs; an asm test of exec_rest is open.
          - Done, D6 (2026-10-24), GUIDEMO's Files demo: Demos, Files (id 15) and the main-form
            button File&s (Alt+S, row 5, column 62). Includes PICKFILE.UXI. A centered form 58
            by 10: two SAY lines (Manage's keys), SAYGET Mask (`FILE_MASK`, 12, UPPER, seeded
            *.*), then &Open (12), &Manage (13) and &Close (1) at row 6. Open runs PICKFILE and
            Manage PICKMANAGE on the mask into `PICKED_FILE` (STRING * 80); the status line
            gets the result and, for 1, the path; the form stays. GUIDEMO 39263 bytes: region 1
            7999 (193 free), region 2 4512, region 3 7443 (749 free), region 4 2595, low part
            16714. Smoke runs (scratch keys, -gif): Alt+S, Alt+O, Tab, Tab, Enter gave
            "PICKFILE returned 1, C:\ARGS.COM"; Alt+M, Esc gave "PICKMANAGE returned 0"; Alt+S,
            Alt+C, Alt+X ended, and a second GUIDEMO ran and ended. Build 6905 ms, the new
            baseline (DOS.UXI and the template changed: every program recompiled). Next: D7,
            the Look demo; region 3 has 749 bytes free.
          - Done (2026-10-24), the user's plan C: pyuxc's code buffer and fixups take a bank
            each time they fill one (`cb_put`, `fx_add`, `fx_put`). `K_CODE_BANKS`,
            `K_FIX_BANKS` and `K_FX_MAX` are gone. `uxc_bank` counts its banks and stops with
            OUT OF RAM BANKS past `K_RAM_BANKS` = 254, a 2 MB X16 less bank 0 and VARBANK.
            `K_CODE_MAX` = 65536: a fixup keeps a code offset in 2 bytes, so `cb_add`,
            `fx_add` and `fx_put` stop with PROGRAM TOO BIG at 64 KB of code. The symbol table
            keeps its 8 banks (2032 symbols). Every built program and BANK3.BIN are
            byte-identical to the old compiler's (85 files). Scratch check (bigtest.py): 8
            regions, 49396 bytes of code and 13679 fixups compiled; 11 regions stopped with
            PROGRAM TOO BIG. Past 64 KB needs 3-byte code offsets in fixups and symbols. Owed
            to the doc batch: UXCBASIC.PLAN.md line 405 (the limits), UXC-HELP's PROGRAM TOO
            BIG and OUT OF RAM BANKS. Tests: RGMULTI ok 0.5 s, RGRUN 0.4, RGDATA 0.5. Build
            7039 ms, the new baseline (every program recompiled). Next: D7, the Look demo.
          - Done (2026-10-24), the user's ruling that the compiler's limit is the machine's:
            pyuxc's code passes 64 KB, Python only. The runtime needs no change: `R_RGLOAD`
            reads each region with exec_rest from a file read in order. Changes:
            - A fixup is 10 bytes, `K_FX_BANK` = 819 a bank: a 3-byte code offset and a 3-byte
              value. `K_CODE_MAX` and its stops in `cb_add`, `fx_add`, `fx_put` are gone.
            - The symbol table claims a 9th bank, `g.sy_xbank`: the third byte of record r's
              value at r * 2, of a SUB's end at r * 2 + 1. `sy_end_get`/`sy_end_set` replace
              the raw K_SY_END reads in uxc_dead, uxc_ramreg, uxc_rombank and uxc_sub.
            - A jump list in the code keeps each link as its offset from `g.jp_base` + 1 (0
              ends the list), `jp_encode` in uxc_cond. `g.jp_base` is the start of the current
              SUB's body, or of the main code since the last END SUB; SUB INSIDE A BLOCK keeps
              every list in one of them.
            - ON CASE keeps each target as its offset from `g.ns_fl[]`, the jump to the
              dispatch.
            - lk_link checks `lk_org` + the low part's size against 64 KB, not the whole file.
            - The machine limit is enforced by the checks already there: the low part by
              `K_TOP`, each region by REGION n FULL, 63 slots by #REGION_SLOT IS 0 TO 63. A
              link or CASE offset past 64 KB inside one SUB stops with PROGRAM TOO BIG.
            Every built program byte-identical to the old compiler's. Scratch check
            (bigtest.py, runbig.py): 20 regions, 142264-byte file, 27024 fixups, compiled and
            run on TEST.ROM from a scratch 4 MB card: printed 6600 and 15932 as expected, 0.9
            s. It does not fit the test card's 512-cluster extra block, so it is not a test.
            Tests: RGMULTI ok 0.4 s, RGRUN 0.5, RGDATA 0.5, ONCASE 0.5, JUMPOUT 0.5. Build 7764
            ms, the new baseline. Owed to the doc batch: UXCBASIC.PLAN.md line 405 and
            UXC-HELP's PROGRAM TOO BIG (now: low part past 64 KB, a SUB past 64 KB). Next: D7,
            the Look demo; region 3 has 749 bytes free.
          - Done, D7 (2026-10-24), GUIDEMO's Look demo: Demos, Look (id 16) and the main-form
            button L&ook (Alt+O). Row 5's demo buttons now sit 1 column apart, from column 3:
            Forms 3, Controls 13, Memo 26, Lists 35, Dialogs 45, Files 57, Look 67. A centered
            form 54 by 10: two SAY lines, SAYGET Theme file (`THEME_PATH`, STRING * 24, UPPER,
            seeded UTILS\CUSTOM-LIGHT.GTH), then &Dark (14), &Light (15), &Gray (16), L&oad
            (ID_LOAD, 4) and &Close (1) at row 6. Dark, Light and Gray call `GUI.THEME`, Load
            `GUI.THEME_FILE`; then `GUI.DRAW_WHOLE(MAIN_FORM)` and the status line redraw the
            screen in the new theme, and the next SHOW draws the Look form whole, as another
            form was drawn last. GUIDEMO 40391 bytes, 1128 more: region 1 8089 (+90,
            THEME_FILE; 103 free), region 2 4512, region 3 7443 (749 free), region 4 2263
            (-332: the file runtime, once only the memo's, moved to low RAM with THEME_FILE),
            low part 18084 (+1370). Smoke runs on build/SD.IMG (its Utils has the .GTH files;
            the test card has none): Alt+O, Alt+L showed LIGHT; Alt+O, Alt+D, Alt+O loaded
            CUSTOM-LIGHT.GTH; Alt+O, Alt+G, Alt+C, Alt+X ended at the prompt. The keys go on
            one line after GUIDEMO's: an Enter between them presses the focused button.
            build/tests/SD.IMG is stale until tests.py runs. Build 2831 ms (GUIDEMO only recompiled), the new baseline. GUIDEMO's demo plan is
            done. Next: the user's call: the paused doc batch, the full suite, or more GUI work.
          - Decided (the user, 2026-10-24): After V1 goes on with `GUI.PICKMENU`; GRID and
            BROWSE are planned when reached. PICKMENU's box closes itself, as DROP_LIST's list.
          - Done (2026-10-24), `GUI.PICKMENU(ROW, COLUMN, TITLE$ AS CONST, CHOICES$ AS CONST,
            START AS UBYTE = 1) AS UBYTE`, region 2 of `lib/GUI.UXI`: a box in the MENU color of
            the |-separated choices, TITLE$ centered in its top edge; & marks hot letters. Box
            width: the longest choice + 3, or TITLE$ + 4; it stays off the last column. Up and
            Down wrap, Enter or a hot letter chooses, Esc returns 0; VERA.SAVE_RECT puts the
            screen back (no room: cleared, SHOWN_FORM 0). `PRINT_HOT` takes `NUMBER AS UBYTE =
            1`, the |-item to print (+41 bytes, +5 a call site). A first cut shared a `POPUP`
            routine with PULL_MENU: every menu program +395 bytes, so PICKMENU is standalone
            (about 880 bytes, only in programs that call it; menu programs +56). New test
            GUIPMENU (5 rounds, then the cell under the box): ok 0.5 s; GUIMENU 0.4, GUIBTN 0.5,
            GUIDLG 0.6. The test card did not hold GUIPMENU (512-cluster program block full);
            by the user's call it is now 256 MB: `tools/tests.py` CLUSTERS 259079 (2 sectors a
            cluster), RESERVE 4096. Goldens rewritten for the figures (local): CMDLETS, DIRS,
            HDIR, HDIRRED; FILES, HDIRARG and TREE were stale (program sizes, new files) and
            rewritten too. SHTAB fails since VERABOX.COM (2026-10-23): Tab completes VER to
            VERABOX.COM; its golden kept, not fixed. Build 4236 ms, the new baseline (GUIDEMO,
            HELPED, THEMED recompiled). Next: the user's call: PICKMENU in GUIDEMO, SHTAB, or
            GRID's plan.
          - Done (2026-10-24), GUIDEMO's Look form 56 columns wide, was 54: the Close button
            touched the right edge; now 2 columns clear each side. 0 bytes. No test covers
            GUIDEMO. Build 3078 ms, the new baseline. Next: the user's call, as above.
          - Done (2026-10-24), PICKMENU in GUIDEMO: the Dialogs demo's Popup button, at (6,20),
            opens GUI.PICKMENU at screen row 17, column 33, under the button, titled "Fruit",
            with FRUITS$ = "&Apple|&Banana|&Cherry|&Grape|&Lemon". FRUIT keeps the last choice
            and is START next time. The status line shows the number returned and the fruit,
            or "Esc" for 0. ID_POPUP = 17. GUIDEMO.COM 41743 bytes, was 40447: +1296, most of
            it PICKMENU itself, linked for the first time. No test covers GUIDEMO; the user
            checked it on screen, and it works. Build 3101 ms, the new baseline. Next: the user's call, SHTAB
            or GRID's plan.
          - Done (2026-10-24), `REGION_BYTES(n)` in pyuxc and GUIDEMO's Memory form revised.
            `REGION_BYTES(n)`, n a number 0 to 63, gives a UWORD: the bytes of the region of
            slot n, the same figure as pyuxc's REGION line, or of all regions for 0, or 0 for a
            slot no region uses. Other n: REGION_BYTES NEEDS 0 TO 63. It compiles to a
            `T_LDW_C` (4 bytes, `lda #`/`ldy #`) whose operand is a fixup of the new section
            `K_SEC_RGSIZE` (10), value n; `lk_fix` calls `rg_bytes` (`uxc_ramreg.py`) after
            the regions' sizes are final. The result is in A/Y, not a constant, so it is not
            folded. Also in `sg_scan_known`'s list. No asm. New tests: RGBYTES (`tests/`,
            slots 1 and 3, read from low RAM and from a region: 5, 60, 65) ok 0.4 s;
            ERRRGBYTES (`UXCBASIC/tests/`) ok 0.0 s; RGCALL ok 0.4 s; goldens local.
            The Memory form, 74x24 (was 23): row 1 `Low RAM ... 38655 bytes: N used, M free`;
            new row 9 `Loaded N bytes of GUIDEMO's code and data, in its banks`, from
            `REGION_BYTES(0)` (23240 now: regions 8094, 5440, 7443, 2263); the rows after it
            move down 1. GUIDEMO.COM 42133 bytes, +390. Not yet checked on screen. Owed to the
            doc batch: UXC-HELP's regions section gets `REGION_BYTES`. Build 7695 ms with every
            program recompiled for the pyuxc change, then 3096 ms, the new baseline.
          - Done (2026-10-24), the user's report: `cd hhh` (a missing directory) in ROMSHELL
            printed garbage. `errmsg_table` is in ROM bank 0 at $C000+, and `DOS.ERRMSG` read
            the message with `ContentsAt(R0)`; ROMSHELL runs in ROM bank 3, so it read its own
            code. Every error message of ROMSHELL was broken; CMDSHELL.COM in RAM was not.
            Fix: `api_errmsg` (call 39) takes a buffer in r0, 128 bytes, and copies the length
            byte and the message into it; it walks the table with r1 and changes r1. Kernel +10
            bytes. `monitor.s` `api_error` puts the message over `MONITOR_LINE`, +5 bytes, with
            an `.assert` that `inc r0` reaches the text. `DOS.ERRMSG` passes `@CALL_TEXT + 1`
            and lost its copy loop: 64 bytes less in each program that uses it (CMDSHELL.COM
            21470, DOSAPI.COM 8352). `tests/HANDLES.S` and `tests/BANKTRAP.S` pass a buffer.
            `tests/ROM3.IN` adds `CD HHH`, which gives `Path not found`. Build 7540 ms with
            every program recompiled, the new baseline. Tests: ROM3 ok 0.5 s, HANDLES 0.4,
            BANKTRAP 0.6, SHFILES 1.0, FILES 0.5, DOSAPI 0.9. Goldens regenerated: ROM3,
            HANDLES and BANKTRAP for the new bytes, FILES for `RGBYTES.COM` on the card.
            HANDLES' A after errmsg is now the length; A is not in the contract.
          - Done (2026-10-24), the user's ask: after `CD`, `CHDIR`, `RD` and `RMDIR`, Tab
            offers directories only. `COMPLETE_WORD` reads the first word with `READ_NAME`
            and sets `COMPLETE_FOLDERS`; `TAKE_FILES` leaves a file out when it is set. The
            user's report that `CD g<Tab>` gave GOSUB and GOTO did not reproduce, on the test
            card or on `build/SD.IMG` with `startup.cmd`; the user was asked for the keys.
            CMDSHELL.COM 21616 bytes, +146 (the SELECT CASE of 4 names is most of it).
            `tests/SHTAB.IN` adds `CD G` (no match: the GUI*.COM files are left out),
            `CHDIR UTILS/` (gives `SRC\` only) and `RD UT`. Found: `RD UTILS\`, as Tab leaves
            it, gives `Path not found`; rmdir does not take a trailing `\`, chdir does. Asm,
            the user's call. Build 3232 ms, the new baseline. Tests: SHTAB regenerated (still
            has the VERABOX line, the open SHTAB item), ROM3 ok 0.5 s.
          - Done (2026-10-24), the user's ask: the keys were `G` and Tab as the first word,
            at the prompt; Tab gave GOSUB and GOTO. `BUILTIN_NAMES$` leaves out the statements
            that do nothing at the prompt: ENDIF, ENDREP, GOSUB, GOTO, ONERROR, REM, REPEAT,
            RETURN. CMDSHELL.COM 21566 bytes, -50. Kernel, the user's go: `api_rmdir` leaves
            out a `\` at the end of the path (`path_trim`), so `RD UTILS\` as Tab leaves it
            works. `lib_enter` is split in `lib_take` (bank and `path_start`) and `lib_split`
            (the context and the directory part); rmdir calls `path_trim` between them. Bank 1
            about +42 bytes; each `lib_enter` call +6 cycles. `tests/SHTAB.IN` adds `MD ZD`,
            `RD ZD\`, `CD ZD` (Path not found: removed) and `GO` Tab (no match). Build 3278 ms,
            the new baseline. Tests: SHTAB regenerated 4.9 s (--update), ROM3 ok 0.5 s,
            SHFILES 1.0, SHREDIR 2.2.
          - Done (2026-10-24), the user's ask: `BUILTIN_NAMES$` also leaves out IF, INPUT,
            PAUSE and WAIT, the script statements; END stays (the user's call: at the prompt it
            ends the shell, and `boot.s` runs it again). CMDSHELL.COM 21545 bytes, -21. Build
            2761 ms, the new baseline. Tests: SHTAB ok 1.3 s (golden unchanged).
          - Closed (2026-10-24, the user's call): the SHTAB VERABOX item. Tab offering
            `VERABOX.COM` after `VERSION` is right; the golden has it.
          - Closed (2026-10-24, the user's call): the GUI work. GRID and BROWSE are not
            planned. The full suite and the doc batches run again. Next: the doc batch of
            everything owed since 2026-10-22 (the "Owed to the doc batch" lines from GUI step
            1b on), then the full suite.
          - Done (2026-10-24), the doc batch of the GUI work. UXC-HELP: ContentsAt's cost,
            StringAt, Pointers to SUBs, AS CONST and default parameters, POS and CURSOR ON/OFF,
            the include order, `#REGION_SLOT` pins, a file past $9EFF, Limits (PROGRAM TOO BIG,
            OUT OF RAM BANKS, TOO MANY NAMES), REGION_BYTES; HELP-TXT rebuilt (MKHELP).
            UXC-HELP has no section for GUI.UXI, CONS.UXI or VERA.UXI; the GUI library is
            documented only in GUI.PLAN.md (untracked), rewritten as built. UXCBASIC.PLAN:
            defaults, AS CONST, the shared `""`, StringAt, pointers (done), the limits, exec_rest,
            REGION_BYTES. pyuxc README: SUB defaults, pyuxc-only features, the bank layout.
            PLAN: the CONS row, call 39's buffer, call 52, rmdir's trailing `\`, section 7's
            exec, the shell's Tab, HELPED, THEMED, GUIDEMO, the test card. HELP.TXT: Tab rules
            in PROMPT, topics HELPED and THEMED. api.py: rmdir, exec, errmsg. GUI.UXI: the CBO
            and STATUS_LINE comments. Bug found and fixed: commit 396e872 dropped the space in
            `BUILTIN_NAMES$`'s `FILES LIST`, so Tab gave `FILESLIST`; CMDSHELL.COM 21546, +1.
            `tests/SHTAB.IN` adds `FIL` Tab `HEL*` and `LIS` Tab `HELLO.TXT`. Build 5159 ms
            (GUIDEMO, HELPED, THEMED recompiled), the new baseline. Tests: SHTAB ok 1.4 s,
            CMDLETS 2.5, TED 1.8 (goldens rewritten for the two new HELP topics, diffed).
            Left stale, found by the batch: PLAN's lib tables lack GUI, VERA, BANK and PICKFILE;
            PLAN's call table lacks call 51 `bank_call`; PLAN's statement table lacks DIR, TYPE
            and CALL; PLAN section 10's `\X` trap is stale; UXC-HELP's "79 bytes for the
            loader" (R_RGLOAD now 147). Next: the full suite.
          - Done (2026-10-24): UXC-HELP gains `# Libraries` with the topic "The GUI library"
            (GUI.UXI's public routines, keys, colors, the size, an example that compiles:
            9383 bytes). PICKFILE.UXI, VERA.UXI and CONS.UXI have no topic yet. pyuxc: a
            statement that starts with `StringAt` stops with STRINGAT CANNOT BE ASSIGNED, not
            UNDECLARED NAME STRINGAT; new test `ERRSTRAS` ok 0.0 s; ERRSTRAT ok, STRINGAT ok
            0.9 s. GUI.UXI contracts to fix at the next touch: MARKED's INDEX counts from 1,
            the comment says item 0; REFUSE and LEFT_FIELD/LEFT_KEY are used by GUIDEMO but
            have no public contract; BUTTON does not say what ID 0 does; CBO's and MENUITEM's
            keys and traps sit on the internal DROP_LIST and PULL_MENU; THEME_FILE's
            parameter lacks AS CONST; INPUTBOX2 does not give its results. Steps since the
            full suite: 1. Next: the full suite.
          - Working tree at the hand-off (2026-10-24): `src/utils/guidemo/GUIDEMO.UXB` holds
            the user's uncommitted edits, and `UXCBASIC/docs/GUI.PLAN.md` stays untracked;
            leave both. Open, the user's call: UXC-HELP topics for PICKFILE.UXI, VERA.UXI and
            CONS.UXI; the GUI.UXI contract fixes above; the stale items left by the doc batch.
          - Build (2026-10-24): 1700 ms, the ROM only (1.53 s), the new baseline. The card
            step deleted `startup.cmd` and `Utils` from the card. They were restored to `card/`
            from a 05:31 copy of `build/`. The next build, 1950 ms, the new baseline, put
            `startup.cmd` and `Utils/CUSTOM-DARK.GTH`, `CUSTOM-GRAY.GTH` and `CUSTOM-LIGHT.GTH`
            on `build/SD.IMG` and in `build/SD.SUM`. Open: why the old image lacked the
            mixed-case root names. `mksd.read` lists them in the new image.
          - EDIT, the user's ask (2026-10-24): a copy of TED with a GUI, after MS-DOS EDIT:
            pull-down menus, Find and Change dialogs. TED stays as it is. Steps: E1 the copy,
            the screen and the menus; E2 Find (Match case, Whole word), F3 repeat, Change
            (Change All only, the user's call); E3 New, Open, Save As through PICKFILE, the
            save question before them; E4 a theme item in the Help menu (the user's call), docs
            (HELP.TXT topic, PLAN).
          - Done, E1 (2026-10-24): `src/dos/EDIT.UXB` and `EDIT.HLP`, copied from TED, built to
            `C:\DOS\EDIT.COM`. GRAY theme; a form `EDIT_FORM` 80 by 28 at row 1, FRAMED and
            NO_SHADOW, its title `FILE_NAME`, holds the box and the menu bar; text rows 2 to 27,
            columns 1 to 78 (`TEXT_TOP`, `TEXT_ROWS` 26, `LEFT_EDGE`, `COLUMNS` 78); the status
            row by `GUI.STATUS_LINE`, its right part (`*`, Ln, Col) at column 58. SHOW_ROW
            blanks with spaces, not CLEAR_EOL$, which would take the box's right edge. The
            hardware scroll is gone (it moved the bar): a move below the page draws the page.
            DRAW draws the form whole when `NEED_SCREEN` is set or `GUI.SHOWN_FORM` is not
            EDIT_FORM (a menu or dialog with no VERA room), then CURSOR ON. Menus: File (Save,
            Exit), Edit (Cut, Copy, Paste, Clear), Help (Keys, DOS Help, About). F10 or
            `GUI.ALT_LETTER(KEY) <> 0` calls `GUI.PULL_MENU(EDIT_FORM, KEY)`; an item's id is
            the control key it does, and `MENU_KEY` turns ID_CLEAR into Del, ID_DOS_HELP into
            Shift+F1, and shows About's MSGBOX. Ctrl+Q with changes asks in a MSGBOX (Yes, No,
            Esc back). Shift+F1 asks the topic in an INPUTBOX. A save writes `EDIT.$$$`. The
            console color at the start is put back. Bytes: EDIT.COM 23021 (TED 11648): region 1
            6676 (1516 free), region 2 3175, region 3 401, low part of the file 12769. New test
            `EDIT` (`tests/EDIT.IN`, local `.OUT`): TED's runs, plus the dialog's Esc and Alt+Y,
            Alt+N, the menus by F10, Right, Left, Esc and the hot letters of Edit and File, Help
            Keys and About, Shift+F1 with MEM and with zz. Golden read run by run. EDIT ok
            2.7 s, TED ok 1.8 s. Build 2585 ms, the new baseline. Steps since the full suite:
            2. Seen, not fixed: a topic not in HELP.TXT clears the screen before No help for
            shows, as in TED. Next: E2.
          - Done, E2 (2026-10-24): Search menu (Find Ctrl+F, Repeat Last Find F3, Change
            Ctrl+R). `ASK_FIND(CHANGING)` builds the dialog with `GUI.OPEN_DIALOG`, two
            `GUI.CHECK`s (Match Upper/Lowercase, Whole Word) and the fields last, so Enter in
            the last field is OK; Find has OK and Cancel, Change has Change All and Cancel.
            `FIND_AGAIN` searches from the cursor to the end, then from the start
            (`SEARCH`, `MATCH_AT`, `CAPITAL`), moves there by `GO_TO`, and selects the match
            (ANCHOR, SELECTING 1), the cursor after it; else Match not found. `CHANGE_ALL`
            walks the text once, the gap following the matches, and keeps the cursor's line
            and the page's top line (`LINE_AT`), as the fields hold no line end; the count
            shows on the status row. ASK_FIND, ASK_QUIT, MENU_KEY and the new MAKE_MENUS sit
            in `#REGION_SLOT 2` beside GUI's dialogs, so their strings leave low RAM (1213
            bytes saved there). EDIT.HLP: one line for Alt+F E S H, one for ^F F3 ^R, ^S and
            ^Q on one line; 26 lines. Bytes: EDIT.COM 25835: region 1 7311 (881 free; CHECK
            and PICK_CHOICE linked), region 2 4361, region 3 401, low part 13762 (E1 12769).
            Test `EDIT` adds a run on DOCS\FIND.TXT: finds cut by Ctrl+X to show what each
            selected, Whole Word and Match case by Tab and Space, F3's wrap, Change All twice,
            Repeat with no match, Esc on Change; TYPE gives ` dog dog ster` and `dog.`. EDIT ok
            3.4 s, TED ok 1.9 s. Builds 2409 ms, then 1665 ms, the new baseline. Steps since
            the full suite: 3. Next: E3.
          - Done, E2b (2026-10-24, the user's ask): `SEARCH` sends a position to `MATCH_AT`
            only when its byte OR 32 equals FIND_TEXT's first byte OR 32, so most positions
            cost one BYTE_AT and a compare, not MATCH_AT's call and two CAPITALs. +53 bytes
            (EDIT.COM 25888). A prefilter walking the pool by address, past the gap, cost +216
            and was dropped. EDIT ok 3.6 s. Build 2788 ms, the new baseline. Steps since the
            full suite: 4. Next: E3.
          - Done, E3 (2026-10-24): File menu New, Open..., Save, Save As..., Exit. Includes
            BANK.UXI and PICKFILE.UXI. In `#REGION_SLOT 2`: `START_TEXT` (gap after the text,
            cursor and page at its start, MODIFIED 0, NEED_SCREEN 1), `MAKE_UNTITLED` (FILE_NAME
            UNTITLED, `NAMED` 0, empty, CR_ENDS 1), `SAVE_AS` (PICKFILE "Save As", mask *.TXT;
            `GUI.YESNO` Replace it? for a file that exists; `KEPT` restores FILE_NAME on a
            failed save), `SAVE_FILE` (SAVE, or SAVE_AS when NAMED is 0; Ctrl+S and the menu's
            Save), `ASK_SAVE` (was ASK_QUIT; before New, Open, Exit), `OPEN_TEXT` (errors in a
            MSGBOX; a file that does not open keeps the text, as LOAD leaves EDITED_FILE NOFILE;
            one that fails after it opened gives UNTITLED). MENU_KEY does New, Open, Save As
            and About and returns 0. `LOAD` returns 0, an error number, or `TOO_LARGE` (254),
            and prints nothing; the start prints the error and ends with 2, ERR_NOT_FOUND gives
            New file. Bytes: EDIT.COM 33825: region 1 7466 (726 free), region 2 5543 (2649
            free), region 3 6187 (2005 free), low part 14629 (+814; E3's own code +4, PICKFILE's
            low-RAM part +810). Test `EDIT` adds a run on DOCS\E3.TXT: Save As DOCS\SAVED.TXT,
            New, Ctrl+S on UNTITLED with No to Replace, Open with No to the save question and
            File not found for NOPE.TXT, Open SAVED.TXT, X, Ctrl+S; TYPE gives `Xabc`. Golden
            read. EDIT ok 3.9 s. Build 3345 ms, the new baseline. Steps since the full suite:
            5.
          - Done, E3b (2026-10-24): EDIT with no file name starts an empty UNTITLED through
            MAKE_UNTITLED, as MS-DOS EDIT does; Required parameter missing is gone. EDIT.COM
            33795 bytes, 30 fewer. Test `EDIT`'s bare `EDIT` run now quits with Ctrl+Q; the
            golden shows the UNTITLED screen, read. EDIT ok 4.3 s. Build 3027 ms, the new
            baseline. Steps since the full suite: 6; the next step runs it. Next: E4.
          - Done (2026-10-24), the full suite: 101 tests, 7 failed, 137.9 s. All 7 were stale
            goldens from work committed before E1, and were updated, diffed and re-run ok:
            CLOCKCMD (uptime 6 s to 7 s, the 256 MB card's longer boot; ok 1.9 s), DISK (one
            byte of f33.txt's entry, the new card layout; 0.5 s), FILES (CMDSHELL.COM 21546;
            0.5 s), HDIR and HDIRARG (GUIMENU and GUIPMENU sizes, RGBYTES.COM; 1.5 s, 1.3 s),
            TREE (RGBYTES.COM, DOS\EDIT.COM and EDIT.HLP; 2.1 s), THEMED (dialogs 2 columns
            wider, commit cf664fb; 1.3 s). Near the 5 s limit in the suite: EDIT 4.7 s,
            GUIPICK 5.0 s. Steps since the full suite: 0.
          - The user's choice (2026-10-24): a text INI, `C:\6502DOS.INI` (the name is Claude's
            default; the user may change it); all eight EDIT options: theme, tab width 2/4/8,
            Find defaults (last text, Match case, Whole word), line ends for new files, a .BAK on
            save, the help path, recent files 1 to 4 in the File menu; and E4 becomes an Options
            menu (Display..., Help Path...) as MS-DOS EDIT has, in place of a theme item in Help.
          - Done, I1 (2026-10-24): `lib/INI.UXI`, NAMESPACE INI. `INI.READ_KEY$(SECTION$, KEY$,
            FALLBACK$)` gives a key's value or FALLBACK$. `INI.WRITE_KEY(SECTION$, KEY$,
            VALUE$)` copies the file to `C:\6502DOS.$$$` with the line changed, or added at the
            end of its section (a missing section is added at the end), then deletes the file and
            renames the $$$ file over it. Names match in any case (UCASE$); other lines are kept.
            `IS_KEY` is the shared line test; `IN_SECTION` its state. All parameters are AS CONST.
            Needs DOS.UXI. Test `INILIB` (new, `tests/INILIB.UXB`, no .IN): fallback with no
            file; writes that make the file and section, add a key, add a second section, change
            a key; reads, a missing key and section, TAB not matching TABS=; a hand-written
            `[Misc]` `Name=Ada` read as MISC NAME; a value `A=B`; a comment and blank line kept;
            no $$$ left (E 2). Golden read. INILIB ok 1.0 s. Cost in EDIT (scratch compiles):
            READ_KEY$ alone +943 B and both +1472 B in the low part; included under `#REGION_SLOT
            2` instead, region 2 +1343 B (402 of it runtime) and the low part +148 B. Plan: include
            it in region 3 (2005 free) or 2 (2649 free). Steps since the full suite: 1.
          - Done, I2 (2026-10-24): EDIT's `READ_SETTINGS`, under `#REGION_SLOT 3` with
            `#INCLUDE "INI.UXI"`, runs before the file loads. Keys of `[EDIT]`, default in
            brackets: THEME DARK, LIGHT or [GRAY] (any case); TABS 2, 4 or [8]; MATCHCASE and
            WHOLEWORD 1 or [0]; FIND [none]; LINEENDS [CRLF] or LF (any case); HELP
            [C:\DOS\EDIT.HLP]. New: `TAB_MASK` (tab stop - 1) in NEXT_COLUMN and SHOW_ROW's tab
            loop; `NEW_ENDS` for a new file, UNTITLED, or a file with no line end; `HELP_NAME`
            STRING * 80 in place of CONST HELP_NAME$; the `GUI.THEME(GRAY)` at the start went.
            BAK waits for I4. EDIT.COM 35381 B, 1586 more; region 3 7792 B, 400 free (402 of it
            runtime); region 2 2648 free; the low part 20 B less. Build 4119 ms, the new
            baseline. Test `EDITSET` (new, `tests/EDITSET.UXB` writes the INI, `.IN` runs EDIT):
            Up from the end of TAB Z puts X after abcde (tabs 4); F3 with FIND=Two and Match
            case finds Two, not two; F1 shows `C:\HELLO.TXT`; the save gives 21 bytes, LF ends.
            EDIT reads no INI on the test card, so `tests/EDIT.OUT` is unchanged. Tests: `EDIT`
            ok 4.7 s, `EDITSET` ok 1.4 s. The EDIT.UXB header comment lists the keys. Steps
            since the full suite: 2.
          - Done, I3 (2026-10-24): EDIT's Options menu, between Search and Help: Display...
            (ID_DISPLAY 207) and Help Path... (ID_HELP_PATH 208), done in MENU_KEY. Region 2:
            `ASK_DISPLAY`, radios "Colors:" Gray|Dark|Light on `THEME_CHOICE` and "Tab Stops:"
            8|4|2 on `TAB_CHOICE` (globals, 0 to 2); OK calls USE_DISPLAY and WRITE_DISPLAY and
            sets NEED_SCREEN; Cancel and Esc put the choices back. `ASK_HELP_PATH`, INPUTBOX of
            HELP_NAME 40 wide, KEPT holds it for Cancel; OK calls WRITE_HELP. The INI code moved
            to a new region 5 (`#REGION_SLOT 5` before `#INCLUDE "INI.UXI"`): READ_SETTINGS sets
            the choices, `USE_DISPLAY` sets the theme and `TAB_MASK = 7 >> TAB_CHOICE`,
            `WRITE_DISPLAY` writes THEME and TABS, `WRITE_HELP` HELP. Region 3 and region 2
            were each too full for it (REGION n FULL). Sizes: EDIT.COM 36857 B (1476 more);
            region 1 7566 B (626 free; GUI.RADIO's code), region 2 5990 B (2202 free), region 3
            6187 B (2005 free), region 5 2388 B (5804 free); the low part 147 B more. Build 3102
            ms, the new baseline. EDITSET.IN runs EDIT a second time: Alt+O D, Right, Esc; Alt+O
            D, Right, Tab, Right, Enter; Alt+O H, 4 Backspaces, .BAD, Enter; then TYPE of the INI
            shows THEME=GRAY, TABS=2, HELP=C:\HELLO.BAD. Golden read and correct. EDIT.OUT:
            "Options" in each menu bar, and the menu walk (F10, Right x3, Left) passes Options;
            `--update` stops at 4.5 s, before EDIT ends, so the golden is the new output to the
            walk's resync spliced with the old tail, checked by a normal run. Tests: `EDITSET` ok
            1.9 s, `EDIT` ok 4.5 s. The EDIT.UXB header comment lists the Options menu. Steps
            since the full suite: 3.
          - Done, I4 and the user's ask "add 3 to tabs" (2026-10-25): Tab Stops 8|4|3|2,
            TAB_CHOICE 0 to 3. `TAB_SIZE` replaces TAB_MASK: USE_DISPLAY sets `8 >> TAB_CHOICE`,
            or `5 - TAB_CHOICE` from 2 up; NEXT_COLUMN gives `COLUMN + TAB_SIZE - COLUMN MOD
            TAB_SIZE`; SHOW_ROW's tab loop runs to `TAB_END` from NEXT_COLUMN, one MOD a tab.
            TABS=3 reads as choice 2; WRITE_DISPLAY writes `CHR$(48 + TAB_SIZE)`. BAK: `[EDIT]
            BAK=1` (default 0) sets the global `BACKUP`. SAVE calls `CLEAR_OLD` (region 5): with
            BACKUP = 1 it deletes NAME.BAK (the extension after the last \, / or : replaced, or
            added) and renames the file to it; else, or when the file is a .BAK, it deletes the
            file; not found is no error. INI-only, no dialog item (MS-DOS EDIT has none). Sizes:
            EDIT.COM 37438 B (581 more); region 5 2860 B (5332 free); regions 1 to 3 unchanged;
            the low part 109 B more. Build 5556 ms (the ROM rebuilt too), the new baseline.
            EDITSET: the UXB writes BAK=1; the second EDIT picks tabs 3 (Display Right on tabs
            from 4), then Down Down End Up Y Ctrl+S; TYPE NEW.TXT shows abcdYeXfgh, TYPE NEW.BAK
            the first save, the INI TABS=3 and BAK=1. Golden read and correct. Tests: `EDITSET`
            ok 2.1 s, `EDIT` ok 4.6 s (unchanged golden). Steps since the full suite: 4.
          - Done, the user's ask "a menu separator" (2026-10-25): `GUI.MENUITEM("-", 0)` is a
            separator, as GPC's MENU.INC had. MENUITEM gives it id 0 (a test of the length byte
            and the "-", not a string compare, which put the runtime's compare in EDIT's low
            part). PULL_MENU draws it as SPAN(195, LINE_ACROSS, 180) across the box, and Up and
            Down step past it. Trap in the contract: a menu's first item is not a separator.
            Region 2 of EDIT 150 B more (2052 free), EDIT.COM 37588 B, the low part unchanged.
            Build 5131 ms, the new baseline. GUIMENU: Open, -, Exit; a new IN line F10 Up Up
            Enter gives 1; golden read (the ├──┤ row shows). Tests: `GUIMENU` ok 0.6 s, `EDIT`
            ok 4.9 s (unchanged golden; near the limit). At the next full suite HDIR, HDIRARG and
            TREE may show GUIMENU.COM's new size. Steps since the full suite: 5.
          - Done, I5 (2026-10-25): recent files. Globals RECENT_1 to RECENT_4, STRING * 63 (260
            B of RAM), hold the captions "&N C:\FULL\PATH", in capitals. File menu: New, Open,
            Save, Save As, -, the recent files that are not "", -, Exit; the - before Exit is
            always there. Ids ID_RECENT 209 to 212. MAKE_MENUS is CREATEFORM plus MAKE_BAR
            (region 2), which ADD_RECENT calls again once EDIT_FORM is not 0 (main sets it 0
            first). Region 5: ADD_RECENT makes FILE_NAME full by GUI.SET_PATH (PICKFILE's, region
            3) for a name with no drive, skips a name over 60 characters or already first,
            drops the same name or else the fourth, pokes the digits, and writes one key
            `RECENT=a|b|c|d` to [EDIT]; NEXT_RECENT splits it in READ_SETTINGS; RECENT_NAME gives
            a slot's path. ADD_RECENT runs after a load that worked (start, Open) and after each
            save that worked. OPEN_TEXT(RECENT) takes 0 for the file dialog or 1 to 4; it reads
            the recent name into its local CHOSEN before ASK_SAVE, whose save may reorder the
            list. Sizes: EDIT.COM 39718 B (2130 more); region 2 6404 B (1788 free); region 5
            4676 B (1816 more, 525 of it runtime; 3516 free); regions 1 and 3 unchanged; the
            low part about 50 B more, plus the locals CHOSEN 82, TEXT 252, LIST 257 (their
            levels may share). Build 3281 ms (EDIT only), the new baseline. The EDIT test ran
            past 5 s (an INI write on each new file opened or saved), so EDIT.IN is split:
            lines 24 on are the new EDIT2.IN (local, fresh disk, so NOSUCH.TXT is a new file
            there), which ends with EDIT, Alt+F 2 (opens FIND.TXT, now first) and TYPE of the
            INI. Goldens rewritten and read: only the File menu, the picker's list, New file and
            the RECENT line differ. Tests: `EDIT` ok 2.6 s, `EDIT2` ok 3.6 s, `EDITSET` ok 2.3
            s. Steps since the full suite: 6; the next step runs it.
          - Next steps: the full suite; then the docs batch (HELP.TXT topic, PLAN, UXC-HELP's
            library list, the GUI separator in UXC-HELP's GUI topic). Open: write FIND and the
            recent files at exit only, not on each Find and save, to spare the disk. Saving to
            try: region 5's 1816 B.
          - `docs/EDIT.PLAN.md` (2026-10-25): steps E1 to E10, EDIT brought up to UXCEDIT, the
            GPC editor in `attic/gpc/src/UXCEDIT`: the text in RAM banks, three documents, the
            missing menu items and keys, undo. The user's answers (2026-10-25): E1 keeps the gap
            buffer and moves it to banks; Ctrl+G is Go to Line; Delete Line Ctrl+L, Undo Ctrl+Z,
            Redo Ctrl+Y as UXCEDIT; F7 the next document (F6 Find, as UXCEDIT); the keys help is
            TED's and goes, EDIT's own help to come. The plan carries them.
          - Done, the user's ask "remove our help" (2026-10-25): F1 and Ctrl+G do nothing; Help
            Keys, Options Help Path, ASK_HELP_PATH, WRITE_HELP, HELP_NAME, CTRL_G, ID_HELP_PATH
            and `[EDIT] HELP=` are gone (ID_RECENT is 208); `src/dos/EDIT.HLP` deleted. SHOW_TEXT
            shows DOS help only, no parameter. The status row is ` F10=Menu  ` + MESSAGE. Help
            menu: DOS Help, About; About's third line went. EDIT.COM 39245 B (473 less). Build
            5654 ms, the new baseline. Tests: EDIT2.IN line 7 lost its raw Ctrl+G and the space
            after it, so the run still quits by Ctrl+Q with no changes (the .IN files hold raw
            control bytes; read them with od -c); EDITSET.IN lost F1 Space and Alt+O H .BAD;
            EDITSET.UXB no longer writes HELP. Goldens diffed: EDIT (status row, Options menu
            narrower), EDIT2 (the two keys-help screens), EDITSET (HELP= line). `EDIT` ok 2.9 s,
            `EDIT2` ok 3.6 s, `EDITSET` ok 2.3 s.
          - The full suite (2026-10-25): 104 tests, 5 failed, 128.7 s: FILES, HDIR, HDIRARG,
            TREE, GUIPICK. The goldens of FILES (ok 0.8 s), HDIR (2.1 s) and HDIRARG (1.9 s) were
            updated: EDITSET.COM and INILIB.COM new, GUIMENU.COM larger. TREE (also DOS\EDIT.HLP
            gone) and GUIPICK fail and stay so. The user (2026-10-25): while EDIT is the work, run
            only EDIT's tests (EDIT, EDIT2, EDITSET), no full suite and no other goldens; TREE and
            GUIPICK run only when code they rely on changes. Steps since the full suite: 0.
          - Done, E1 (2026-10-25): EDIT's gap buffer is in RAM banks. ROOM bytes in
            BANK_COUNT banks from BANK.ALLOC(1), up to 8 (65535 bytes); PAGE_BANK(256) maps
            the high byte of a buffer place to its bank. SELECT_PLACE selects a place's bank
            and gives its address; BYTE_AT does the same inline. TEXT_COPY copies between the
            buffer and low RAM a bank at a time; MOVE_GAP goes through RUN_BUFFER (255 B).
            GROW takes a bank (gap moved to the end first); MAKE_ROOM grows until the gap
            holds n. INSERT, PASTE and CHANGE_ALL call MAKE_ROOM. LOAD reads 255 B runs into
            RUN_BUFFER, turns CR LF and CR into LF there (AFTER_CR carries a CR across runs),
            and copies them in; no bank gives DOS.ERR_NO_MEMORY, past 65535 TOO_LARGE.
            WRITE_PART writes a bank's run at a time. A new text takes no bank. POOL_START,
            POOL_END, PSP_TOP and COPY_CLIP are gone; the clipboard stays at $9700 (E2).
            The kernel's read and write take a buffer at $A000 in the caller's bank
            (fat32.s x16_banked_copy). EDIT.COM 40081 B (+836); regions 1 7562, 2 6185, 3
            6187, 5 4562; low part about 15.6 KB. Build 3421 ms, the new baseline. New test
            EDITBIG (EDITBIG.UXB writes C:\BIG.TXT, 850 lines, 40800 B; .IN types TOP at the
            start and END after 34 PgDn, saves; HEAD, TAIL, FILES 40806). Tests: `EDIT` ok
            2.8 s, `EDIT2` 3.4, `EDITSET` 1.9, `EDITBIG` 3.5. Not measured: the time of a
            40 KB gap move at 8 MHz. Owed to the doc batch: EDIT.PLAN (E1 sizes), PLAN's
            EDIT entry if it names the pool. Steps since the full suite: 1. Next: E2, the
            clipboard in a bank.
          - Done, E1b (2026-10-25, the user's ask): TEXT_COPY's byte loops are one ASM loop
            (whole pages, then the rest) through $22 and $24, the runtime's ZP_PTR and
            ZP_TMP; about 16 cycles a byte. After an arrow, Home, End, PgUp or PgDn
            (NAVIGATING 1) the main loop drops the waiting repeats of that key, so a held key
            stops where it is let go; the first other key is kept in PENDING and handled next.
            The page is drawn when no key waits and PENDING is 0. A forced draw after each
            navigation key was tried and dropped: each draw echoes the page, and EDITBIG ran
            past 5 s. Trap: a test that types the same navigation key twice in a row loses the
            second; put F1 (a no-op) between them. EDITBIG.IN types F1 after each PgDn;
            EDITSET.IN types Down F1 Down. EDIT.COM 40144 B (+63). Build 3556 ms; it ends in
            PermissionError, as the user's x16emu holds build/SD.IMG, after EDIT.COM is
            compiled. With x16emu closed: build 2140 ms (the baseline); `EDITBIG` ok 3.1 s,
            `EDIT` 2.6, `EDIT2` 3.6, `EDITSET` 1.9. `card/BIG.TXT` (git-ignored) is the 40800
            bytes EDITBIG.COM writes, so build/SD.IMG has C:\BIG.TXT for trying EDIT by hand.
            Steps since the full suite: 2. Next: E2.
          EDIT is paused after E1b (2026-10-25); the user moved to other work. On return:
          E2, then the owed doc batch (EDIT.PLAN's E1 sizes, PLAN's EDIT entry, the HELP.TXT
          topic, UXC-HELP's library list, the GUI separator, the recent-files docs).
     4. Relocation (section 12 item 7) is optional after 3.
     5. Any time: `HELP NAME` with no topic in `HELP.TXT` reads `NAME.TXT` beside the command.
     PLAN sections 3, 7, 11 and 13 take items 2 to 5 at the doc batch after each is agreed.
   - To do: find what the 492 bytes of 7i2b cost in `DISKFREE.CBI` (1861 to 2353 bytes), with
     pyuxc's link map, and cut them. Ideas: read `P2$` once, drop `FREE_TEXT` and pass the
     `MID$` straight to `SYS_STRINGS_SET`, reuse `DRIVE_NAME` for the text (11 bytes of RAM).
   Before the buffer: about 9 ms a line at the start of a file, 15 ms at 3000 bytes.
   Relocatable output (UXCBASIC plan, "Relocatable output") is the later step: the child loads
   above the parent with no copy. Measured on the shell: 2518 fixups, 2178 bytes to patch (1838
   addresses, 340 high bytes), the runtime templates not counted; a table of 2.2 to 4.4 KB.
   To do, after 7e2, taken from MS-DOS 2.0's `COMMAND` (agreed 2026-10-15):
   - Break, in 3 steps (the user, 2026-10-18): B1 the kernel, B2 the shell, B3 UXCBASIC.
     The STOP key is Ctrl+C (the user's choice over Ctrl+Break and Esc). The asm was agreed.
     - Done, B1 (2026-10-18): call 47 `con_break` (MS-DOS 33h). Carry set gets the mode in A
       and the flag in X and clears the flag; carry clear sets the mode from A, 0 to 2, else
       error 13. `api.py` `BREAK_MODES`: `BREAK_OFF` 0 (Ctrl+C is $03), `BREAK_END` 1 (prints
       `^C` CR LF and ends the program with code 0; `exitcode` gives X = 1), `BREAK_CATCH` 2
       (drops the key, sets the flag). `genapi.py` writes them to `api.inc` and a table in
       `API.md`.
       - The mode is `PSP_BREAK` (`$0703`). `tail_copy` sets a child's to `BREAK_END`; the
         parent's comes back with its PSP. Boot sets 0 for the monitor. The flag is
         `con_broke` (KERNELRAM), cleared by `con_init`.
       - `con_status` checks at `@key`, so the key queue and the SMC both count, and so do
         `con_in`, `con_line` and `GETKEY`. Ctrl+C is seen only while a program asks for a
         key. `exec_break` (`exec.s`) unwinds to `PSP_STACK` from inside any call;
         `exit_how` (KERNELRAM) holds X for `exitcode`. `api_exit` and the RTS path go through
         `exit_normal` and `exec_quit`.
       - Trap: the store of `PSP_BREAK` in `api_exec` put `bcs @no_memory` out of range; it
         went into `tail_copy`.
       - ROM: CODE +84, RODATA +4 (`^C` CR LF), KERNELRAM +2. RODATA ends at `$EC9A`; 4916
         bytes free below `$FFCF`. Byte saving not applied: `con_broke` in zero page saves 6
         bytes (no `stz` in `con_init`, 1 byte shorter each use) and takes 1 of the 2 zp
         bytes left.
       - New test `BREAK` (`tests/BREAK.UXB`, child `tests/com/BRKKID.UXB`): the start mode 1,
         set 2, Ctrl+C then A reads 65 with flag 1, a second get flag 0, set 0 reads 3, set 3
         gives carry and 13, the child ends at `^C` with exit 0 how 1, the parent's mode 0
         back. `BREAK.IN` holds raw $03 bytes: x16emu `-bas` pastes them. `BREAK` ok 0.4 s.
       - Build 1508 ms with every program recompiled, then 603 ms for the ROM alone, the new
         baseline. Tests: `EXEC` ok 0.7 s, `ENDCODE` 0.5, `SHBOOT` 0.5, `SHELL` 0.5, `ASK`
         0.4, `DUP` 0.4. Golden churn of the 2 new files, rewritten and diffed: `FILES` ok 0.4,
         `DIRS` 0.9, `DISK` 0.4, `CMDLETS` 1.5.
       - Docs owed: PLAN section 4 (call 47), section 7 (lines on the break handler: the PSP
         byte, the modes; `getvect`/`setvect` vector 1 is not used).
     - Done, B2 (2026-10-18): `CMDSHELL` sets `BREAK_CATCH` at start. `STOPPED` is set by `POLL_BREAK` (`con_status`, then `BREAK_FLAG`,
       the get) or by `RUN_PROGRAM` when `exitcode` gives X = 1. After each line while
       `SCRIPT_ACTIVE`, the main loop polls, and `STOPPED` runs `ASK_TERMINATE`: `Terminate
       CMD job (Y/N)?` until y, Y, n or N (`AND 223`), echoed in capitals; Ctrl+C counts as
       Y; Y clears `SCRIPT_ACTIVE`. The main loop clears `STOPPED` after each line. At the
       prompt the flag is read and dropped after `CON_LINE`, so a Ctrl+C in the line does
       nothing. `PAUSE` and `WAIT` (once a second) poll too and end at Ctrl+C.
       - Trap: the poll reads only the key at the head of the queue. A Ctrl+C typed ahead is
         seen after the line before the program that would read it; one behind another key
         is seen only when a program reads up to it.
       - `BRKKID` now prints `KEY` and the code of each key until Ctrl+C. `BREAK.OUT` holds.
       - `CMDSHELL.COM` 18864 to 19163 bytes (+299; `AND 223` saved 11).
       - New test `SHBREAK` (`SHBREAK.IN` written by Python, raw $03 bytes; scripts
         `tests/sd/SCRIPTS/BRKRUN.CMD`, `BRKPOLL.CMD`): Ctrl+C in a prompt line, `PAUSE` at
         the prompt after it, a child ended twice (N, then x and Y), the poll path (n, then
         Ctrl+C as Y). Not tested: Ctrl+C inside `PAUSE` or `WAIT` in a script, since the
         poll before them takes a typed-ahead one.
       - Build 1578 ms, then 1077 ms (shell only). Tests: `SHBREAK` ok 0.5 s, `BREAK` 0.4,
         `SHELL` 0.5, `SHSCRIPT` 0.8, `SHSCREEN` 0.6, `SHBOOT` 0.5, `SHRUN` 0.7, `DISK` 0.4,
         `SHFILES` 0.6, `SHGOTO` 0.6, `SHIF` 0.5, `SHREPEAT` 0.6, `SHREDIR` 0.9, `SHVARS` 0.5,
         `SHBIND` 0.4. Churn, rewritten and diffed: `FILES` ok 0.4, `DIRS` 0.8, `CMDLETS` 1.4.
       - Docs owed: PLAN section 8 (Ctrl+C in scripts, the question, `PAUSE` and `WAIT`).
     - Done, B3 (2026-10-18): `lib/DOS.UXI` has `ENUM STOP` (`OFF` 0, `ENDS` 1, `CATCH` 2),
       `SUB STOP_KEY(MODE)` (sets the mode, then `READ_ERR_STATUS`: a bad mode gives error 13)
       and `FUNCT STOP_PRESSED()` (the get; returns the flag, leaves `ERROR`). `CMDSHELL` calls
       `DOS.STOP_KEY(DOS.STOP.CATCH)` and `DOS.STOP_PRESSED()`; its `BREAK_FLAG` is gone.
       - Trap: `ON` is a reserved name in UXCBASIC (`?RESERVED NAME ON`), so the mode that
         ends the program is `ENDS`.
       - `CMDSHELL.COM` 19163 to 19179 bytes (+16: the call of `STOP_KEY` with its parameter
         and `READ_ERR_STATUS` is longer than the 3 stores and `SYS` inline). Programs that do
         not call them keep their sizes. PLAN section 2 (`DOS.UXI`) has the names. No compiler work, so
         nothing goes in `UXCBASIC.PLAN.md` or PLAN section 12.
       - Build 1624 ms (every program), the new baseline. Tests: `SHBREAK` ok 0.6 s, `BREAK`
         0.4, `FILES` ok 0.4 (golden rewritten: `CMDSHELL.COM` 19179, diffed), `DIRS` 0.8,
         `CMDLETS` 1.5, `SHELL` 0.5, `SHSCRIPT` 0.7.
       - Docs owed for break, a batch: PLAN section 4 (call 47), section 7 (the PSP byte, the
         modes), section 8 (Ctrl+C in scripts); `UXC-HELP.md` has no topic on the STOP key.
     - Done, B4 (2026-10-18), in pyuxc: `AS ENUM.name` types a parameter, a FUNCTION result,
       a variable or a field (the user chose the `ENUM.` prefix). A constant passed to such a
       parameter must be a member of that ENUM (`NOT A MEMBER OF STOP`). `STOP_KEY` takes
       `MODE AS ENUM.STOP`. UXCBASIC's `docs/HANDOFF.md` and `UXCBASIC.PLAN.md` have the
       design; UXC-HELP "ENUM" has the reference.
       - 0 bytes: `CMDSHELL.COM` stays 19179. Build 1548 ms, the new baseline.
       - Tests: UXCBASIC `ENUMAS` ok 0.7 s (new), `ERRENUMMEMBER` ok 0.0 (new), `ENUM` 0.5,
         `ERRENUMOPEN` 0.0, `SUB1` 0.5, `FUNC1` 0.6, `NAMES` 0.5, `ERRSUBTYPE` 0.0, `TYPEDEF`
         0.5; repo `SHBREAK` 0.5, `BREAK` 0.4.
     - Done, B5 (2026-10-18), in pyuxc: a bare member in an argument to a parameter of an
       ENUM's type, `DOS.STOP_KEY(CATCH)`. The member hides a variable of the same name in
       that argument. UXC-HELP "ENUM" and `UXCBASIC.PLAN.md` have it.
       - 0 bytes: `CMDSHELL.COM` stays 19179. Build 1615 ms, the new baseline.
       - Tests: UXCBASIC `ENUMBARE` ok 0.6 s (new), `ENUMAS` 0.5, `ERRENUMMEMBER` 0.0,
         `ENUM` 0.5, `SUB1` 0.5, `FUNC1` 0.5, `NAMES` 0.5, `TYPEDEF` 0.5, `STRSUB` 0.5,
         `STRNS` 0.6, `RECSTR` 0.5, `RECORD4` 0.5; repo `SHBREAK` 0.5, `BREAK` 0.4.
     - Docs step after break (2026-10-18); the break docs owed above are written. PLAN
       section 2: the IRQ row drops "the break check". Section 4: the `con_break` row. Section
       7: `PSP_BREAK` in the PSP table, the STOP key modes table and its rules, vector 1 not
       used. Section 8: the prompt in column 0, the shell in `BREAK_CATCH`, `PAUSE` and `WAIT`
       end at Ctrl+C, the `Terminate CMD job (Y/N)?` rules and the type-ahead trap.
       UXC-HELP: topic "The STOP key" (its example compiles, 419 bytes); GETKEY gives the
       character code and the extended-key 0, no PETSCII. `MKHELP.PY` ok, 37 topics. No build,
       no test.
       - Byte saving seen, not applied: none. `CMDSHELL.UXB` line 1660 could read
         `DOS.STOP_KEY(CATCH)`; 0 bytes.
       - Next: the VIEW.COM key bug.
     - TED, the Tiny Editor, a full-screen editor (2026-10-18), `src/dos/TED.UXB`, built to `C:\DOS\TED.COM`.
       The user's choices: Shift+arrows select (no mark key), Ctrl+X cuts, insert mode only.
       Its steps:
       - E1 load, show, the cursor keys, PgUp/PgDn, Home/End, the status row, Ctrl+Q. Done.
       - E2 typing, Enter, Tab, Backspace, Delete (joins lines), the `*` modified mark. Done.
       - E3 Ctrl+S save through `TED.$$$`, delete, rename; `Save changes (Y/N)?` at Ctrl+Q.
         Done.
       - E4 Shift+arrow select, Ctrl+C copy, Ctrl+X cut, Ctrl+V paste; Ctrl+C or Ctrl+X with
         no selection takes the line. A 2 KB clipboard. Done.
       - E5 docs: PLAN section 8, a `HELP.TXT` topic.
       - Design: a gap buffer in the pool from the page after `PSP_TOP` to `$9EFF`. The gap stays at
         the end in E1; E2 moves it. Load turns CR LF and CR into LF; `CR_ENDS` keeps the first
         line end's style for save. `STOP_KEY(OFF)`, so Ctrl+C reads as 3. Keys come from
         `API_CON_IN`, which blinks the cursor. The page is drawn only when no key waits, the
         first page always. A move one line below the page scrolls in hardware (a CR on the status
         row, as VIEW), else the page is drawn again; the console has no insert or delete line.
       - Shift: `kbd_get` reads the SMC keycodes in order when asked, so `kbd_mods` is right for
         each key. After the 0 of an extended key, `API_CON_STATUS` returns at once with
         `kbd_mods` in X. Shift+arrows need no asm.
       - Test trap: `-bas` cannot type an extended key; a queued 0 reads as no key. The arrows,
         Home, End, PgUp and PgDn are untested by `tests/TED`. A hook in `con_status` (a queued
         0 takes the next queued byte as the scan code, about 10 bytes) would let a test type them;
         it is asm, so the user decides.
       - E1: `TED.COM` 5399 bytes; its variables end at `$227A`, so the pool is `$2300–$9EFF`,
         31744 bytes. Build 770 ms, the new baseline.
       - Test `TED` (new): no name, a new file, path not found, the `LONG.TXT` page, Ctrl+Q. ok
         0.6 s. Full suite: 37 tests, 3 failed, 20.4 s: `CMDLETS`, `DIRS`, `DISK`, disk layout
         only from the new file. Their goldens regenerated; re-run ok: `CMDLETS` 1.5 s, `DIRS`
         0.8, `DISK` 0.5.
       - Test card layout (2026-10-18): `tools/tests.py` gives the programs (`build/bas`,
         `build/tests`, `build/DOS`) a block of 256 clusters after the files of `tests/sd`, and
         the root directory 2 clusters. `mksd.make(reserve=, root_clusters=)` does it; the FAT
         marks the unused clusters of the block bad ($0FFFFFF7), and `api_diskfree` and
         `cluster_free` count only zero entries. A new or resized program no longer changes
         `CMDLETS`, `DIRS` or `DISK`. mksd exits with an error when the programs outgrow the
         block. Their goldens regenerated once. Proof: a 20 KB dummy in `build/DOS`, then
         `DISK` ok 0.5 s, `CMDLETS` 1.7, `DIRS` 0.9.
       - E2 (2026-10-18): `MOVE_GAP` moves the gap a byte at a time (the language has no block
         copy). `INSERT` puts a byte at the cursor, `REMOVE` takes one out. A character from 32
         up goes in; Enter puts in LF, Tab a tab. Backspace and Delete take out LF too, so they
         join lines. A full pool shows `Insufficient memory` on the status row. A change on one
         line draws only that row (`NEED_ROW`, `ROW_LINE`, `ROW_START`); a second line changed
         before a draw, or LF in or out, draws the page. `MODIFIED` puts `*` in column 0 of the
         status row.
       - E2 cost: `TED.COM` 6583 bytes, 1184 more; the pool starts later by as much. Build
         816 ms, the new baseline.
       - Test trap: the keys of a test all wait in the queue, so TED draws nothing after the
         first page and the golden does not show an edit. `tests/TED.IN` types
         `ab`, Tab, `c`, Backspace, Enter, `xy`, Backspace three times, `Z`; the golden is
         unchanged. A build that drew after each key showed each step right, the tab to column
         9 and both joins included. E3's save, then `TYPE`, will test the text.
       - Test `TED` ok 0.7 s.
       - E3 (2026-10-18): `SAVE` writes `TED.$$$` in the file's directory (the part up to the
         last `\`, `/` or `:`), deletes the file (not found is no error), then renames
         `TED.$$$` to it. A failed create, write or delete deletes `TED.$$$`; a failed
         rename keeps it, since the file is gone. `WRITE_PART` writes the gap buffer's two parts,
         each LF as CR LF from `CR_LF` when `CR_ENDS` is 1, so a new file gets CR LF. A short
         write gives `DOS.DISK_FULL`, shown as `Insufficient disk space`; another error shows
         `DOS.ERRMSG`. Success clears `MODIFIED` and shows `Saved`. `ASK_QUIT` at Ctrl+Q:
         no changes quits; else `Save changes (Y/N)?`, N quits, Y quits when the save worked,
         another key (an extended key's scan code read too) goes back.
       - Wildcards: `name_check` in `fat.s` rejects a `?`, so open, create and delete refuse a
         wildcard name; a save of one fails with its error.
       - E3 cost: `TED.COM` 8011 bytes, 1428 more; the pool starts later by as much. Build
         766 ms, the new baseline.
       - Test `TED`: saves the E2 edits and `TYPE`s them (`ab`, tab, `Z`); `DOCS\NEW.TXT`
         typed, Ctrl+Q, `x` goes back, Ctrl+Q, `y` saves; `TYPE` shows two lines; edited
         again, Ctrl+Q, `n`: `TYPE` shows it unchanged; `FILES DOCS\*.$$$` finds none. Golden
         regenerated, read, ok 0.8 s.
       - E4 (2026-10-18): after the 0 of an extended key, `API_CON_STATUS` gives `MODIFIERS`.
         Shift with Home, Up, PgUp, Left, Right, End, Down or PgDn sets `ANCHOR` at the cursor
         when no selection runs and sets `SELECTING`; another key but Ctrl+C clears it.
         `SELECTION_BEGIN` and `SELECTION_END` (both 0 for none) are set after each key, after
         the key's action, so Ctrl+X still sees an ended selection. `SHOW_ROW` writes the row in
         three runs, the marked one in reverse video (`CSI 7m`, `sgr` in `console.s`); a marked
         LF shows as one space. A changed selection draws the cursor's row when the cursor
         stayed on its line, else the page.
       - Clipboard: a fixed 2048 bytes at `CLIPBOARD` $9700–$9EFF; `POOL_END` is now $9700.
         `TAKE` (Ctrl+C 0, Ctrl+X 1) takes the selection, or the cursor's line with its LF;
         over 2048 bytes shows `Selection too large`. It moves the gap to the part's end, so a
         cut is a gap grow. `PASTE` (Ctrl+V) inserts at the cursor; no room shows
         `Insufficient memory`. `COPY_CLIP` is the copy loop of both and counts LFs. Typing
         does not replace a selection.
       - E4 cost: `TED.COM` 9846 bytes, 1835 more, and the clipboard takes 2048 bytes of the
         pool. Sharing `COPY_CLIP` saved 97 bytes. Build 903 ms, the new baseline.
       - Test `TED`: `DOCS\NEW.TXT` edited: Ctrl+X, Ctrl+V twice, Ctrl+C on the last line
         (no LF), Ctrl+V, Ctrl+S, Ctrl+Q; `TYPE` shows `one`, `one`, `twotwo`. Golden gained
         only those lines, read, ok 0.9 s. Shift selection and its reverse video are untested
         (the extended-key trap above); try them by hand.
       - Keys row (2026-10-18): 28 text rows, the status row on row 28, `KEYS_ROW` 29 with
         `KEYS_TEXT$` (^S Save, ^Q Quit, Shift+Arrows Select, ^C Copy, ^X Cut, ^V Paste) in
         the status colors. The status row lost `^Q Quit`. `SHOW_KEYS` draws it at the start
         and after a scroll; the scroll's CR now goes on `KEYS_ROW`. PgUp and PgDn move 28
         lines. `TED.COM` 9923 bytes, 77 more. Build 996 ms, the new baseline. Golden
         regenerated, read, ok 1.0 s.
       - Rename (2026-10-18): EDLIN is TED, the Tiny Editor: `src/dos/TED.UXB`, `C:\DOS\TED.COM`,
         test `TED`, the save file `TED.$$$`. Ctrl+Q prints `TED - The Tiny Editor... Bye!`
         after it clears the screen. `TED.COM` 9962 bytes, 39 more. Build 784 ms, the new
         baseline. Golden regenerated, read, ok 1.3 s.
       - Help (2026-10-18): Ctrl+G or F1 runs `SHOW_HELP`: it clears the screen, prints
         `C:\DOS\TED.HLP` raw through `API_CON_OUT` 80 bytes at a time, waits for a key, then
         draws the keys row and the page again. No TED.HLP puts its error on the status row.
         `src/dos/TED.HLP` stays under 30 rows, so the screen does not scroll. `tools/build.py`
         copies each `src/dos/*.HLP` to build/DOS, as it does `*.TXT`. `^G Help` leads the keys
         row, 76 characters. `TED.COM` 10341 bytes, 379 more; TED.HLP 802 bytes on disk. Build
         815 ms, the new baseline. Golden: the new keys row, and a new run `^G`, a space, `^Q`.
         Ok 0.9 s. F1 is untested: the tests cannot type extended keys.
         Trap: a test stops reading at the first line that departs from the golden, so a
         changed early line looks like a crash. Run `--update` and diff instead.
       - Footer (2026-10-18): the keys row is gone. 29 text rows, the status row on row 29 with
         `F1 Help` after the column; a scroll's CR goes on the status row. PgUp and PgDn move 29
         lines. `SHOW_HELP` puts out a CR before each LF of TED.HLP, since the console's LF
         keeps the column. TED.HLP lists F1 first. `TED.COM` 10279 bytes, 62 less. Build 868 ms,
         the new baseline. Golden regenerated, diffed, ok 1.0 s. The help page's layout on
         screen is not in the golden (it holds the byte stream); check it by hand.
         Trap: Python's text-mode write on Windows makes CR LF; the sources are LF. Write bytes.
       - `SHOW_STATUS`, from the user's hand edit: the status text cut to `COLUMNS - 9`, then
         `CONS.LOCATE` to column `COLUMNS - 9` and `F1 Help`. Fixed in the edit: a missing `;`
         after `CLEAR_EOL$` (a newline on the last row scrolls), no `"  "` before `MESSAGE`, the
         column 71 written as a number, a second `STATUS_COLORS$` before `F1 Help`.
       - The console names, in three steps, then E5. The user chose all three:
         1. A, done 2026-10-18: plain names in `lib/CONS.UXI`. `CURSOR_UP$` `CURSOR_DOWN$`
            `CURSOR_RIGHT$` `CURSOR_LEFT$` `CURSOR_HOME$`, `CLEAR_SCREEN$` `CLEAR_EOL$`,
            `NORMAL$` `BOLD$` `REVERSE$`, `BLACK$` to `WHITE$` (SGR 30 to 37), `ON_BLACK$` to
            `ON_WHITE$` (40 to 47); `CSI$` stays. TED's `STATUS_COLORS$` and VIEW's
            `FOOTER_COLORS$` were `CSI$ + "30;47m"`, 3 bytes under `BLACK$ + ON_WHITE$`.
            TED's `SELECTION_SGR$` is gone; it uses `CONS.REVERSE$`. The CONS row of PLAN's
            `DOS.UXI` table updated. `TED.COM` 10302 bytes, 23 more (the second `LOCATE`). `VIEW.COM` 6419.
            Build 1044 ms. VIEW ok 1.1 s. TED golden regenerated, diffed (only `F1 Help` moved
            after `CLEAR_EOL$`), ok 0.9 s. Goldens not committed.
         2. B, done 2026-10-18: tags in every UXCBASIC string literal, `"..."` and `!"..."`.
            `{NAME}` is Esc [ and the sequence, expanded by `lx_tag` in `pyuxc/uxc_lex.py` from
            the table `LX_TAGS`: `{CURSOR HOME}` `{CLS}` `{CLEAR EOL}` `{NORMAL}`
            `{REVERSE}`, `{BLACK}` to `{WHITE}`, `{ON BLACK}` to `{ON WHITE}`. No tags for the
            moves or bold, which the trim drops. Case is free; one space between words.
            Adjacent m tags join, up to 4 parameters: `{BLACK}{ON WHITE}` is `Esc[30;47m`.
            An escape does not join a tag. `{{` is `{`; a lone `}` stays; any other `{`, an
            unknown name or no `}` is `BAD TAG`. No source had a `{` in a string before.
            TED's `STATUS_COLORS$` and VIEW's `FOOTER_COLORS$` are now `"{BLACK}{ON WHITE}"`;
            `TED.COM` and `VIEW.COM` byte-identical. UXC-HELP: section Tags, and a bullet in
            String CONSTs. New tests `TAGS` (ok 0.6 s), `ERRTAG`, `ERRTAGOPEN` (ok 0.0 s).
            ESCAPES ok 0.5, ENUM 0.5, TED 0.9, VIEW 1.0, SHELL 0.5. Build 1570 ms, the new
            baseline. Before it, the user's rule: color, not colour. Renamed outside asm:
            `STATUS_COLORS$`, `FOOTER_COLORS$`, `DOS.SET_COLOR`, `DOS.GET_COLOR`, the comments,
            PLAN, API.md, api.py's prose, HELP.TXT, the ENUM test. Left for the trim step (asm):
            `con_colour`, `api_con_colour`, `API_CON_COLOUR` (api.inc and DOS.UXI),
            `CON_COLOUR`, `ansi_colours`, console.s comments, tests/ANSI.S. The user: no
            rename in the asm. Then `{CLEAR SCREEN}` became `{CLS}`; `CONS.CLEAR_SCREEN$`
            keeps its name. TAGS ok 0.6 s.
         3. Trim, done 2026-10-18: `ansi` in `src/asm/console.s` drops the moves `Esc[nA` to
            `D`, the `f` alias of `H`, and bold (`1m`, `ansi_bold`, `ansi_bright`); they do
            nothing now. `sgr` is inlined in the `m` loop; the locate loop holds the clamp,
            from the table `ansi_last` (`ROWS - 1`, `COLUMNS - 1`). Saved: CODE 86 bytes,
            RODATA 16, RAM 1, so 102 bytes of ROM. The erase handlers sit before `@digit`, or
            the branches from the dispatch run out of range. `CONS.UXI` drops `CURSOR_UP$`
            `CURSOR_DOWN$` `CURSOR_RIGHT$` `CURSOR_LEFT$` `BOLD$`; its checklist names
            `LX_TAGS`. console.s's header has a checklist. API.md (`con_out`, from api.py) and
            PLAN section 6 updated. `tests/ANSI.S`: A, C, `f` and `1m` checked as ignored;
            golden regenerated, each of the 14 results checked by hand, ok 0.4 s. TED ok 1.0,
            VIEW 0.9, SHELL 0.4. Build 1802 ms, the new baseline.
       - Del with a selection (2026-10-18): Delete takes out the selection and leaves the
         clipboard as it was. `REMOVE_PART(BEGIN, FINISH)` holds the take-out that Ctrl+X used;
         it counts the LFs itself when the cursor is at `FINISH`. TED.HLP's Del row says so.
         `TED.COM` 10519 bytes, 217 more. Build 931 ms, the new baseline. `tests/TED` cannot
         type Shift or Del; golden regenerated for the TED.HLP row only, ok 1.1 s.
       - Backspace with a selection (2026-10-18): Backspace takes out the selection through
         `REMOVE_PART`, the same as Delete. TED.HLP's Backspace row says so. `TED.COM` 10567
         bytes, 48 more. Build 885 ms, the new baseline. Golden regenerated for the TED.HLP
         row, ok 1.0 s.
       - One-call key read, the user's plan (2026-10-18), in steps:
         1. Done 2026-10-18: API 48 `con_getkey` (`api_con_getkey`, console.s, 19 bytes of
            CODE). Carry clear waits through `CHRIN`, so x16emu -bas still types; carry set
            returns at once. A = the character, 0 for an extended key or none; X = the scan
            code, 0 for a plain key or none; Y = `kbd_mods`. After `con_in`, X holds the old
            `con_scan` and `con_key` the scan code; `stz con_key` drops it. TED's 3 reads (the
            help screen, `ASK_QUIT`, the main loop) use it, with `DOS.REG_P = 0` first.
            `TED.COM` 10519 bytes, 48 less. Build 1771 ms, the new baseline (DOS.UXI changed,
            so every program recompiled). TED ok 1.1 s.
         2. Done 2026-10-18: built-ins `GETEXTKEY()` (at once) and `WAITKEY()` (waits, the
            cursor blinking), UWORD in A/Y: a plain key its character, an extended key
            scan * 256, no key 0; `KEYMODS()`, UBYTE, the Y of the last of the two. pyuxc
            `ex_key(template, type)` in `uxc_expr.py` serves all four key functions; the names
            are in `nm_q` (`uxc_name.py`) and `sg_scan_known` (`uxc_str.py`). Templates:
            `R_KEY` (14 B with its `mods` byte, once; `tpl/T-ARRAY.ASM`) took `T_GETKEY`'s id
            192, since a `#rec` target needs an id below 256 and 0-255 were full; `T_GETKEY`
            moved to 259, and `T_GETEXTKEY` 260 (4 B a call), `T_WAITKEY` 261 (4 B),
            `T_KEYMODS` 262 (3 B, `lda R_KEY.mods`) follow it in `UXC.TPL.ASM`. The stock
            table's `R_KEY` gives 0. `API_GETKEY = $03d0` in `tpl/UXDOS/API.ASM`. KEYS.UXI:
            new header, BINDs for the three, `KEY_name = SCAN_name * 256` for every SCAN_.
            UXC-HELP topic `GETEXTKEY, WAITKEY and KEYMODS`; the STOP key topic lists them.
            New tests `KEYEXT1` (no keys: 0, 0, 1) ok 0.8 s, `KEYEXT2` (types `aB`: 97, 0, 66,
            0, 13; the paste gives no Shift) ok 0.5 s; `GETKEY1` ok 0.5 s. Build 2319 ms, the
            new baseline.
         3. Done 2026-10-18, TED and VIEW in one step (the user's choice). TED: `KEY AS UWORD`
            from `WAITKEY()`, `MODIFIERS` from `KEYMODS()`; one `SELECT CASE KEY` with
            `KEYS.KEY_` names and the characters, Ctrl+Q a CASE of it, `CASE KEYS.SPACE TO 255`
            inserts; `ASK_QUIT` reads `ANSWER`, `SHOW_HELP` `KEY`, both with `WAITKEY()`.
            `CHARACTER` and `SCAN` are gone. VIEW: `DO KEY = GETEXTKEY() LOOP UNTIL KEY <> 0`
            (no blinking cursor, as before), Space becomes `KEYS.KEY_PGDN`, one `SELECT CASE
            KEY`. Cost: a CASE on a UWORD costs 7 B more than on a UBYTE (probe: 28 B against
            21). `TED.COM` 10748 bytes, 229 more; `VIEW.COM` 6544, 125 more. Build 2735 ms, the
            new baseline. Tests: `TED` ok 1.1 s, `VIEW` 0.9 s; neither types an extended key.
         4. Done 2026-10-18, KEYTEST. The loop polls `KEY = GETEXTKEY()` and
            `MODIFIERS = KEYMODS()`; `con_getkey` gives the modifiers with no key too, so the
            modifier lines still show as they change. `SCAN = KEY >> 8` for a key over 255;
            `KEY / 256` links the divide, 180 bytes more. `KEYTEST.COM` 2700 bytes, 3 more.
            `tests/FILES.OUT` holds the new size. Test: `FILES` ok 0.4 s. Build 718 ms, after
            the KEYTEST compile only.
         5. Done 2026-10-18, the compiler. `ex_power` in `uxc_expr.py`, called from
            `ex_binary`: an unsigned `/` by a constant power of 2 from 2 up becomes `>>`, and
            `MOD` becomes `AND` by the constant less 1. A signed side keeps the divide. Probe:
            `A = N / 256` 223 bytes against 403, `A = N MOD 256` 219 against 407. No program
            in `src/` divides by a power of 2, so the ROM is the same. New test `POW2`: UBYTE,
            UWORD and ULONG by 2 to 65536, the signed sides, and by 1 and 3. The help example
            of `GETEXTKEY` uses `K >> 8`; the costs list in UXC-HELP has the rule. Build 1835
            ms, all programs compiled, the new baseline. Tests: `FILES` ok 0.5 s, `POW2` 0.5,
            `FUNC1` 0.5, `SIGNSUB` 0.5, `TYPEDEF` 0.5, `SIGNED1` 0.5, `EXPR1` 0.5.
         ANSI stays: the goldens hold the byte stream, so the escapes are what the tests see of
         color, position and clear to end of line; no other API clears to end of line. The
         ANSI code costs about 335 bytes of ROM (ansi 211, sgr 90, tables 26, the hook in
         write) and 9 of RAM before the trim, 102 less after it.
   - `ERRORLEVEL`: a read-only number variable, the code from `exitcode` (API 27) after each
     child ends.
   - `EXIST(file)` in `IF`: 1 when the file opens.
   - `TRACE(n)`: 1 prints each script line before it runs, 0 stops.
   - `JUMP_FLOW` keeps the read-ahead when the target is in it, so a loop body under 255 bytes
     reads no file. Cost: 4 bytes of RAM (the buffer's file position) and a guess of 40 bytes
     of code. Measure the time a loop line takes first, to see whether it is worth it.
   - Open, the user to decide: a loop over file names. `REPEAT n` does not serve, since the
     count is not known first. Proposal: `FIND$(pattern)` gives the first name, `FIND$("")`
     the next, `""` at the end, in a loop of `IF` and `GOTO`.
- Idea, not yet in PLAN: tools in ROM banks 1 and up (an editor, the monitor, `DEBUG`,
  `FORMAT`, `CHKDSK`, the commandlets, `CMDSHELL`). It needs a ROM exec in bank 0 (a table of
  ROM program names; set up the PSP, select the bank, jump; a guess of 100 to 200 bytes) and
  IRQ and NMI vectors with a trampoline to bank 0 in every tool bank. A ROM tool uses
  `$0801–$9EFF` as a COM does. A tool in UXCBASIC waits for ROM-able output (PLAN section 12
  item 6). X16Edit calls the stock KERNAL and CBDOS, and is GPL v3.
- Shell memory, measured 2026-10-15 from pyuxc's link: code `$0801–$2BC2` (9154 bytes), the
  runtime `$2BC3–$3931` (3439), the strings `$3932–$3AA2` (369), the variables (47), then
  6953 bytes of arrays, strings and SUB locals outside the file. The shell ends at `$55FB`:
  19963 bytes of the 38655 in `$0801–$9EFF`, 18693 free (5 bytes more since `PSP_TOP`).
  `exec` saves the shell's pages to bank RAM, so a child gets all of `$0801–$9EFF` whatever
  the shell's size. The largest buffers: `COPY_BUFFER`
  1024, eleven `STRING * 128` of 129 bytes each, `STRING_RESULT` and `DOS.CALL_TEXT` 256 each.
3. The GPC compiler is frozen. pyuxc, a Python port in `UXCBASIC/pyuxc`, replaces it:
   its `README.md` has the plan, the port steps and the status. pyuxc matches the GPC output
   byte for byte on the corpus in `attic/gpc/pyuxc/golden/`. UXCBASIC's `tests.py` and `tools/uxb.py`
   here compile with it. The features below go into pyuxc next, and the compiler is rewritten
   in UXCBASIC (UXCBASIC PLAN §4 step 6). The UXC source uses these features that UXCBASIC
   lacks:
   - code in banked RAM, and calls from one bank to another;
   - data in banked RAM: `BANK n` with `PEEK` and `POKE` for the symbol table, the code buffer,
     the fixups and the templates;
   - string arrays: `NM.ALIAS.NAME$()`, `NM.ALIAS.TARGET$()`, `SG.CALLED$()`, `NS.L$()`,
     `AS.REFERENCE.NAME$()` and `AS.LABEL.NAME$()`.
