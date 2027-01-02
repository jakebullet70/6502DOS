# 6502DOS

** See the release folder **  
6502DOS is a replacement ROM operating system for the Commander X16, on the 65C02. MS-DOS 2.0
is the model for its ideas: file handles, a device driver chain, a per-program header block, a
command shell, a start-up script and scripts. The base is asm, assembled with ca65. The shell
and the utilities are written in SysBAS, a compiled BASIC in this repository.

No code comes from MS-DOS. MS-DOS 2.0 is x86 code, so only its design carries over.

New here? The [User's Guide](docs/GUIDE.md) goes step by step through the DOS, BASIC, the database and your own
settings. The [Reference](docs/REFERENCE.md) has the help text of every command.

## Status

This is beta 7, version 0.1.7. The banner reads `6502DOS V0.1.7 Beta 7`. The API in
`docs/API.md` is frozen, save the parts that `docs/PLAN.md` section 13 marks unstable. `SYSINIT`
and `CONFIG.SYS` are not built yet. EDIT and XBASE are betas.

6502DOS runs on x16emu R49. It reads files from the SD card, or from a folder of the PC through
the emulator's host file system.

## New in beta 7

- `NETTIME` sets the clock from the network. It needs a Serial & ESP32 Network Card, or a Raspberry Pi with
  X16BareMetal newer than 0.1.0 Beta 2. No real network card is tested.
- The commands of the shell show their help for `-?`, as in `COPY -?`. `-H` is for the programs only.
- `MOUSE` in BASIC turns the mouse on, and gives its place, its buttons and its wheel. `HELPBAS MOUSE` has an
  example.
- The cursor of the prompt is a half block in overwrite mode.
- `mmenu.prg` in `C:\source\xbase\bugs`, a sample menu for `XBASE`, runs. In beta 6 it stopped with a syntax error.

The ROM and the folder `C:\sys` go together: take both from the release.

## New in beta 6

- The prompt has a line editor. Left, Right, Home and End move in the line, Del and Backspace delete, and
  Ins changes between insert and overwrite. The dot prompt of `XBASE` has the same keys.
- `>`, `>>` and `<` redirect the output and the input, as `TO`, `APPEND` and `FROM` do.
- Every program shows its help for `-?` or `-H`, but `BASIC` and `ROMSHELL`. `HELP` has topics for
  `CHKDSK`, `SI`, `FONT`, `FONTEDIT`, `SPRITEEDIT`, `SPRDEMO`, `GUIDEMO`, `CONCOLOR`, `BASIC` and
  `XBASE`, and `HELPXBASE` for `MODSTRU` and `APPFROM`. `HELPBAS` has the words for graphics, sprites
  and video memory.
- `NETSTAT` tells if the network is on, and the address of the computer. It needs a Serial & ESP32
  Network Card, or X16BareMetal on a Raspberry Pi.
- `JOY(n)` in BASIC reads a game pad.
- `CHKDSK` prints `Busy...` while it works.
- The space of a deleted file is free at once. In beta 5 a card could stay full until the next start.
- A program that writes a file can read and write sectors with `absread` and `abswrite`. In beta 5 that
  wrote over the program's memory, as in `CHKDSK TO FILE` on a card with a problem.

The ROM and the folder `C:\sys` go together: take both from the release.

## New in beta 5

- The files and folders that 6502DOS writes have the date and time of the clock.
- UXCBASIC programs read the mouse with `VERA.MOUSE` and `VERA.MOUSE_READ`, and up to four game pads
  with `VERA.JOY`. The API function is `joyget`, number 14 of call 61. `RUN.BAT` gives the X16 the PC's
  game pads. The game pads work on the Pi 4 with a USB joystick. No SNES pad is tested.
- `RUN.BAT` gives the Ctrl keys to 6502DOS, so Ctrl+S saves in `TED`. In beta 4 x16emu kept that key.
- `HELPUXC`, the help of UXCBASIC. The release holds the manual too, `UXC-HELP.md`.
- `HELP` has topics for `VOL`, `SHUTDOWN` and `RESTART`.
- `TED` with no file name asks for one. `XT` and `XBASE` edit with `TED`.
- `EDIT` and `FONTEDIT` are off the path, in `C:\source\xcbasic`, as both are still in test.
- The card image is `6502DOS.IMG`, `SD.IMG` before.

The ROM and the folder `C:\sys` go together: take both from the release.

## New in beta 4

- `SHUTDOWN` turns the computer off after a 30-second count, or at once with `-NOW`. `RESTART`
  restarts it. `VOL` sets the volume of the bell.
- Every command takes the 8.3 name of a long name: `LONGTA~1.DB` is `Longtablename.DB`.
- `XBASE` keeps its memory variables after a division. In beta 3 a division, or a number read with
  decimals, could lose them.
- `CREATE` and `COPY TO` in `XBASE` refuse a table that is open. In beta 3 they could empty it. `USE`
  refuses the table of the other work area.
- `COPY` does not copy a file onto itself.
- `EDIT`, `HELPED`, `FONTEDIT`, `SPRITEEDIT` and `THEMED` report a save that fails, as on a full card.
  `ZIP` keeps the old archive until the new one is complete, and `UNZIP` deletes a file that it
  could not write in full.
- The console gets its screen back when a program ends, whatever the program did to VERA.
- Keys typed while a program is busy wait in a longer queue, of 63 keycodes.
- For programs: the PS/2 mouse, a routine at each VSYNC and at a BRK, free RAM banks that follow
  each other from bank 1, and the memory `$A9` to `$FF` and `$0400` to `$07FF`.

The ROM and the folder `C:\sys` go together: take both from the release. Compile again each program of
yours that reads `P1$` to `P9$` or `PATH$`.

## New in beta 3

- `DELTREE`, which deletes a directory with all its files and directories.
- `SUBST`, which makes a drive letter a name for a directory, A:, B: and D: to H:. The API
  call is 60, `subst`.

## New in beta 2

- `XBASE`, an xBASE database language in ROM banks 6, 7 and 8, with a dot prompt and command
  files. It has tables and indexes, `BROWSE`, `@ ... SAY ... GET` and `READ`, boxes, menus and
  `POPUP`, `PROC` and `GOSUB`, `ON KEY`, `SET FILTER`, `SET FIELDS`, and `&name` macros.
  `HELPXBASE`, or `HELP` at the dot prompt, gives its help. `C:\source\xbase\bugs` holds a
  sample, the table `BUGS.DB` and its command files.
- `XT`, a file manager with a tree and a file window.
- `TED`, a text editor that keeps its text in RAM banks, up to 65535 bytes.
- `ZIP` and `UNZIP`, for ZIP archives, stored or deflated.
- `CHKDSK`, a read-only FAT32 check.
- `SI`, which prints the CPU, its speed, the ROM, VERA, RAM, the card and the clock.
- `FONT`, which loads an 8x8 font file, and `FONTEDIT`, an 8x8 font editor.
- `REG`, the settings store `C:\6502DOS.REG`. `THEMED`, `TED` and `VIEW` take their colors from
  its `THEME` key.
- `PUSHD` and `POPD`, a stack of 6 folders.
- A power-on screen with the memory count, VERA, the SD card and the boot keys.
- `-H` or `-?` after a program's name shows its help topic.
- 6502DOS runs from a folder of the PC as `C:`, through `-fsroot`.
- `MSBASIC.COM` is now `BASIC.COM`.

## Running it

The release is a zip for Windows, `6502DOS-0.1.7-beta7-win.zip`. It unzips to the folder
`6502DOS`, which holds `6502DOS.ROM`, `6502DOS.IMG` (a 4 MB FAT32 card),
`SYSBAS-HELP.md`, `LICENSE`, `NOTICE`, `RUN.BAT`, and x16emu R49 with its DLLs and licences in the folder
`x16emu`. `RUN.BAT` starts 6502DOS:

```
x16emu\x16emu.exe -rom 6502DOS.ROM -sdcard 6502DOS.IMG -rtc -nohostfs -noemucmdkeys -joy1 -joy2 -joy3 -joy4
```

`-noemucmdkeys` gives the Ctrl keys to 6502DOS. Without it x16emu keeps Ctrl+S, Ctrl+V and others.
`-joy1` to `-joy4` give the X16 the PC's game pads.
Arguments to `RUN.BAT` pass on to x16emu, as in `RUN -scale 2`. Files saved on the X16 stay
in `6502DOS.IMG`.

To run from a folder of the PC in place of the card, as `C:`:

```
x16emu\x16emu.exe -rom 6502DOS.ROM -fsroot FOLDER -rtc -noemucmdkeys
```

Files saved on the X16 are then files in the folder. A path holds at most 72 characters and no comma. A file has only the read-only and directory attributes. `DISKFREE` gives fixed numbers, and `CHKDSK` gives `Drive not ready`.

The ROM prints its banner and runs `C:\sys\ROMSHELL.COM`, the shell, from ROM banks 3 and 4. The
shell runs `C:\startup.cmd`, then shows the prompt `C:\>`. `HELP` lists the help topics, and
`HELP SHELL` tells about the shell's statements.

The shell's language is a small BASIC, not MS-DOS's command language. A line typed at the
prompt runs as a script of one line:

```
C:\>FILES DOS
C:\>COLOR WHITE, BLUE
C:\>N = 6 * 7
C:\>PRINT "N is "; N
C:\>LIST README.TXT | MORE
```

Each help program reads its topics from the card:

```
C:\>HELP
C:\>HELPBAS
C:\>HELPXBASE
C:\>HELPSYSBAS
```

`HELP` covers the shell and the programs, `HELPBAS` covers BASIC, `HELPXBASE` covers
XBASE, and `HELPSYSBAS` covers SysBAS.
`XBASE` starts the dot prompt, and `XBASE name` runs the command file `name`.

## The card

| Path | Holds |
|---|---|
| `C:\startup.cmd` | The start-up script |
| `C:\sys` | `ROMSHELL.COM`, which starts the shell in ROM; `CMDSHELL.COM`, the same shell built to run from RAM; `DOSBASIC.COM`, which starts Microsoft BASIC in ROM bank 2; `XBASE.COM`, which starts XBASE in ROM banks 6 to 8; `HDIR`, `HELPED`, `GUIDEMO`, `SPRITEEDIT`, `SPRDEMO`; `TED`, `VIEW`, `XT`, `MORE`, `HEAD`, `TAIL`, `GREP`, `TREE`, `XCOPY`, `DELTREE`, `SUBST`, `ZIP`, `UNZIP`, `CHKDSK`, `SI`, `FONT`, `PUSHD`, `POPD`, `HELP`, `HELPBAS`, `HELPXBASE`, `HELPSYSBAS`, `SHUTDOWN`, `RESTART`, and the commandlets `DATE`, `TIME`, `UPTIME`, `MEM`, `NETSTAT`, `NETTIME`, `DISKFREE`, `DISKINFO`, `WHERE`, `EXIST`, `REG`, `CONCOLOR`, `VOL` |
| `C:\sys\themes` | The fonts and color themes; `THEMED` |
| `C:\sys\basic` | `HELPBAS.HLP` and `HELPBAS.IDX`, the BASIC help that `HELPBAS` reads |
| `C:\sys\xbase` | `XBASE.STR`, the text of XBASE; `HELPXBASE.HLP` and `HELPXBASE.IDX`, the help that `HELPXBASE` reads; `MODSTRU.COM` and `APPFROM.COM` |
| `C:\sys\sysbas` | `HELPSYSBAS.HLP` and `HELPSYSBAS.IDX`, the SysBAS help that `HELPSYSBAS` reads |
| `C:\sys\temp`, `edit`, `xt` | Data of the system and its programs |
| `C:\source\basic` | DOSBASIC sample programs |
| `C:\source\sysbas` | The sources of the utilities; `EDIT\EDIT.COM` and `FONTEDIT\FONTEDIT.COM`, which are still in test |
| `C:\source\xbase` | XBASE programs; `bugs`, the sample |
| `C:\games` | `GAMEKIT.COM`, the title, the options, the high scores and the about text that all games share; a folder for each game |
| `C:\games\moonbase` | MOONBASE, a maze game in SysBAS |
| `C:\games\ratrace` | RATRACE, a maze game in SysBAS with levers that open and shut doors |
| `C:\games\chompjr` | CHOMP JR, a maze game in BASIC, and the demo of how a BASIC program calls `GAMEKIT`. See below |
| `C:\games\badsector` | BAD SECTOR, a game like Minesweeper in BASIC, with mouse or keys |
| `C:\games\defrag` | DEFRAG, a game like SameGame in BASIC, with mouse or keys |
| `C:\games\cable` | CABLE, a game like Net and Pipes in BASIC, with mouse or keys |
| `C:\apps` | Empty, for your programs |

### A BASIC game with GAMEKIT

CHOMP JR is a demo of calling `GAMEKIT` from BASIC. To play it, type `C:\games\chompjr\CHOMPJR`.

A BASIC program starts `GAMEKIT` with `CHAIN`. The second string is the path of the game without its ending, then
a score when there is one:

```
CHAIN "C:\games\GAMEKIT.COM","C:\games\chompjr\CHOMPJR"
CHAIN "C:\games\GAMEKIT.COM","C:\games\chompjr\CHOMPJR SCORE"+STR$(Q)
```

The first line shows the title, the second the high scores. `GAMEKIT` starts the game again with `PLAY`, which the
program finds in `COMMAND$`. The choices of the options are in `CHOMPJR-OPT.DAT`, a text file that the game reads.

`CHOMPJR.BAS` is the starter, and `C:\source\basic\CHOMPJR.bas` is the source of the game, with comments.
[Games](docs/GAMES.md) tells what files a game gives to `GAMEKIT`.

## Building

Building needs Windows, Python 3.13 and x16emu R49. ca65, ld65 and 64tass are in `tools`.

| Command | Does |
|---|---|
| `python tools/build.py` | Builds `build/6502DOS.ROM` and the programs in `card` |
| `python tools/build.py --card` | Builds as above, then writes `build/6502DOS.IMG` from the folder `card` |
| `python tools/build.py --release` | Builds as above, then fills `build/release` with the release files and zips them to `release/` |
| `python tools/build.py --force` | Builds as above, and compiles every program, stale or not |
| `python tools/build.py --only NAME... [--force]` | Compiles the named programs, when stale; all of them with `--force` |
| `python tools/tests.py` | Runs every test, headless, in x16emu |
| `python tools/tests.py NAME` | Runs the test `NAME` |
| `BUILD.BAT` | Runs `build.py` |
| `MKGUI.BAT` | Builds `BUILDGUI.EXE` with PyInstaller |
| `BUILDGUI.EXE` | A window to run builds and single tests, with a log pane and a Stop button |
| `RUNCARD.BAT` | Starts x16emu in a window on `build/6502DOS.ROM`, with the card `build/6502DOS.IMG` as `C:` |
| `RUNHOST.BAT` | Starts x16emu in a window on `build/6502DOS.ROM`, with the folder `card` as `C:`. Files saved on the X16 are files in `card` |
| `python tools/sybhelp.py` | Writes `HELPSYSBAS.HLP`, the SysBAS help on the card, from `SYSBAS/help/SYSBAS-HELP.md`. `build.py` runs it |
| `python tools/romspace.py` | Prints the free bytes of each ROM bank and RAM area, and the change since the last build. `build.py` runs it after the banks |

The environment variable `EMU` is the path of `x16emu.exe`, for `build.py`, the tests,
`RUNCARD.BAT` and `RUNHOST.BAT`. The default is
`C:\8bitProgramming\x16emu\x16emu.exe`. `PYTHON` is the path of `python.exe`, for `BUILD.BAT`,
`MKGUI.BAT`, `RUNSYBTESTS.BAT`, `BUILDGUI.EXE` and the MSBASIC `Makefile`.

The folder `card` is the whole card, with the test programs in `\TEST`. Git tracks all of it but
its empty folders and `card/sys/temp`. Files saved on `build/6502DOS.IMG` stay in it, and the next
`--card` overwrites them.

## The repository

| Folder | Holds |
|---|---|
| `src/asm` | The ROM's asm: the boot, the console, the drivers, FAT32, the API, the monitor |
| `src/bas`, `src/bank3` | The shell, and small programs the tests run |
| `src/dos`, `src/scom`, `src/utils` | The utilities, the commandlets, the programs in `C:\sys` |
| `lib` | The SysBAS library the programs include. `ARGS.SYI` reads a program's command line: the help switch, `P1$` to `P9$`, switches, the exit codes |
| `card` | The whole card, `C:` |
| `tests` | Test programs, their keys and their expected output |
| `tools` | The build, the tests, the card writer `mksd.py`, the checker `fatcheck.py` |
| `SYSBAS` | The SysBAS compiler, pysyb, its templates and its tests |
| `MSBASIC` | DOSBASIC, Microsoft BASIC for the 6502, a fork of `mist64/msbasic` |
| `docs` | The design, the API reference, the state of the work |

## Documents

- `docs/GUIDE.md`: the User's Guide.
- `docs/REFERENCE.md`: the help text of every command, made by `tools/mkref.py` from the help files.
- `docs/PLAN.md`: the design.
- `docs/API.md`: the API reference, generated by `tools/api.py`.
- `docs/HANDOFF.md`: the state of the work.
- `SYSBAS/help/SYSBAS-HELP.md`: the SysBAS language reference. It is in the release zip too.

## Licence

6502DOS is under the MIT licence, in `LICENSE`. `NOTICE` lists the third-party code and its
licences: parts of x16-rom, Microsoft BASIC for the 6502 and msbasic, and the build tools.
