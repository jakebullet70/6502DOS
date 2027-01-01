r"""Build the 6502DOS ROM image.

    python tools/build.py [--release] [--card] [--force]
    python tools/build.py --list
    python tools/build.py --only NAME... [--force]

--force rebuilds the template tables and compiles every program, stale or not. --list prints each program the build makes, its group and whether it is stale; --only compiles
the named programs when they are stale, without the ROM. With --only, --force compiles the named
programs, stale or not, and leaves the template tables. The programs in ROM banks need a full
build.

Runs tools/genapi.py, assembles every src/asm/*.s and build/gen/*.s with ca65, links them
with src/asm/rom.cfg into build/6502DOS.ROM, ROM banks 0, 1 and 5, and copies LICENSE and NOTICE
beside it. MSBASIC's 6502dos target, MSBASIC/src/msbasic.s with MSBASIC/src/6502dos.cfg, is
ROM bank 2, appended to the image; its labels are build/MSBASIC.LBL. MSBASIC/src/6502dos_com.s
assembles to build/bas/DOSBASIC.COM, which starts it. ROM banks 3 and 4, appended next, are the
one src/bank3/NAME.SYB, which sets #ORG $C000 and #ROMBANKS 3, 4, compiled and linked with
src/bank3/bank.s and bank.cfg; src/bank3/stub.s assembles to build/bas/NAME.COM, which starts
it. Bank 5, the table library, follows bank 4. ROM banks 6, 7 and 8 are src/bank6/XBASE.SYB, with
#ROMBANKS 6, 7, 8, built the same way to build/bas/XBASE.COM. ca65 and ld65 come from tools/cc65/bin only. Includes are found in src/asm and build/gen. The map is
build/6502DOS.MAP, the label file build/6502DOS.LBL, and each listing build/obj/NAME.LST.
MSBASIC's map is build/MSBASIC.MAP. tools/romspace.py prints the free bytes of each bank and RAM
area once the banks are built, and the change since the last build.
build/TEST.ROM is the same image with boot_shell cleared: it boots to the monitor, not the shell.

SYSBAS/tpl/MKTPL.PY rebuilds the template tables when a SYSBAS/tpl or SYSBAS/tpl/UXDOS
.ASM file is newer than SYSBAS/tpl/UXDOS/SYB.TPL.BIN. Each src/bas/NAME.SYB compiles to
build/bas/NAME.COM with tools/syb.py when the COM file is older than the source, than a file it
includes, than the template table or than pysyb. Each src/scom/NAME.SYB, a
commandlet, compiles the same way to card/sys/NAME.SCOM, a long name on the card. Each
src/dos/NAME.SYB, a DOS utility, compiles to
card/sys/NAME.COM, and each src/dos/NAME.TXT and NAME.HLP is copied to card/sys, with
card/sys/HELP.IDX, the index of HELP.HLP that HELP -R writes. card/sys/xbase/HELPXBASE.HLP gets
card/sys/xbase/HELPXBASE.IDX, the index that HELPXBASE -R writes, and
card/sys/basic/HELPBAS.HLP gets card/sys/basic/HELPBAS.IDX, the index that HELPBAS -R writes.
tools/sybhelp.py writes card/sys/sysbas/HELPSYSBAS.HLP from SYSBAS/help/SYSBAS-HELP.md, and it gets
card/sys/sysbas/HELPSYSBAS.IDX, the index that HELPSYSBAS -R writes. Each
src/utils/FOLDER/NAME.SYB, a utility, compiles to card/sys/NAME.COM, one of GAME_PROGRAMS to
card/games/NAME/NAME.COM, GAMEKIT to card/games/GAMEKIT.COM, and the files of
src/utils/FOLDER are copied to card/source/sysbas/FOLDER. Each test named in SHOWN_TESTS, tests/NAME.SYB,
compiles to card/sys/NAME.COM as well. CMDSHELL.COM, ROMSHELL.COM and DOSBASIC.COM are copied to card/sys.

The folder card is the whole card, and git tracks all of it but its empty folders and card/sys/temp.
The build makes the folders of CARD_FOLDERS in it and fills card/TEST with the other COM files in
build/bas and the files and folders of the test card's folder tests/sd.

With --card, tools/mksd.py then makes the SD card image build/6502DOS.IMG from the folder card less
GAME_SAVES. Files saved on that image stay in it, and the next --card overwrites them.

With --release, it then empties build/release and fills it with a 4 MB 6502DOS.IMG, 6502DOS.ROM,
LICENSE, NOTICE, SYSBAS/help/SYSBAS-HELP.md, the files of tools/release (RUN.BAT and the folder
x16emu with the licences), and x16emu with its DLLs from EMU, in the folder x16emu. It zips build/release to
release/6502DOS-VERSION-win.zip, under the folder 6502DOS, with VERSION from api.py, such as
0.1.0-beta1. That 6502DOS.IMG, staged in
build/release-card, holds the folder card less RELEASE_SKIP, sys, source and the folders of
CARD_FOLDERS. Exit status 1 when a tool or a
compile failed, api.py is inconsistent, or build/6502DOS.IMG or build/release is open in x16emu.
"""

import glob
import os
import re
import shutil
import subprocess
import sys
import time
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import api  # noqa: E402
import genapi  # noqa: E402
import mksd  # noqa: E402
import romspace  # noqa: E402
import syb  # noqa: E402
import sybhelp  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CC65 = os.path.join(ROOT, "tools", "cc65", "bin")
CA65 = os.path.join(CC65, "ca65.exe")
LD65 = os.path.join(CC65, "ld65.exe")
ASM = os.path.join(ROOT, "src", "asm")
BUILD = os.path.join(ROOT, "build")
OBJ = os.path.join(BUILD, "obj")
GEN = os.path.join(BUILD, "gen")
ROM = os.path.join(BUILD, "6502DOS.ROM")
TEST_ROM = os.path.join(BUILD, "TEST.ROM")
LABELS = os.path.join(BUILD, "6502DOS.LBL")
BANK0_START = 0xC000
TEST_SD_FOLDER = os.path.join(ROOT, "tests", "sd")
SD_IMAGE = os.path.join(BUILD, "6502DOS.IMG")
CARD = os.path.join(ROOT, "card")
RELEASE = os.path.join(BUILD, "release")
RELEASE_STAGE = os.path.join(BUILD, "release-card")
RELEASE_FILES = os.path.join(ROOT, "tools", "release")
RELEASE_ZIPS = os.path.join(ROOT, "release")
# The files beside 6502DOS.IMG in the release.
RELEASE_TEXTS = (os.path.join(ROOT, "LICENSE"), os.path.join(ROOT, "NOTICE"), sybhelp.SOURCE)
# The scores and the chosen options of the games, left off every card image, so a new card starts with the
# first choices of the .DEF files. .gitignore has them too.
GAME_SAVES = ("*-HS.DAT", "*-OPT.DAT")
# The names in the folder card left off the release card, * as in a file pattern: *.HIS is what XT's
# prompts remember, and cmds.bin the lines typed in XBASE.
RELEASE_SKIP = ("WIDE.TXT", "BIG.TXT", "TEST", "ss111", "test.PAL", "test.SPR", "gobugs.cmd", "*.HIS", "cmds.bin") + GAME_SAVES
# x16emu and the DLLs it loads, copied to build/release/x16emu from the folder of x16emu.exe,
# whose path is the environment variable EMU. Their licences are in tools/release/x16emu.
EMU = os.path.dirname(os.environ.get("EMU", r"C:\8bitProgramming\x16emu\x16emu.exe"))
EMU_FILES = ("x16emu.exe", "SDL2.dll", "zlib1.dll", "libwinpthread-1.dll")
BAS = os.path.join(ROOT, "src", "bas")
BAS_OUT = os.path.join(BUILD, "bas")
SCOM = os.path.join(ROOT, "src", "scom")
SYS_OUT = os.path.join(CARD, "sys")
UTILITIES = os.path.join(ROOT, "src", "dos")
UTILS = os.path.join(ROOT, "src", "utils")
SOURCE_OUT = os.path.join(CARD, "source")
# The folders of the card that start empty.
CARD_FOLDERS = ("help", "sys/temp", "sys/themes", "sys/basic", "sys/xbase", "sys/edit", "sys/sysbas", "source/basic",
                "source/sysbas", "source/scripts", "source/xbase", "apps", "games")
# The utilities of src/utils that go to card/sys/themes, with the fonts and color themes.
THEME_PROGRAMS = ("THEMED", "FONTEDIT")
# The utilities of src/utils that go to card/sys/xbase, the cmdlets XBASE.COM looks up.
XBASE_PROGRAMS = ("MODSTRU", "APPFROM")
# The programs of src/utils that go to card/games: GAMEKIT, which the games share, and each game in a
# folder of its own name.
GAME_PROGRAMS = ("MOONBASE", "RATRACE", "GAMEKIT")
# The programs still in test: each goes to card/source/sysbas/NAME, beside its source, and not to card/sys.
# A name taken out goes back to card/sys, or to card/sys/themes for THEME_PROGRAMS.
TRIAL_PROGRAMS = ("EDIT", "FONTEDIT")
# The tests that also go to card/sys, for the user to run on the card.
SHOWN_TESTS = []
TEMPLATES = os.path.join(ROOT, "SYSBAS", "tpl")
MSBASIC_SRC = os.path.join(ROOT, "MSBASIC", "src")
# bank.s, bank.cfg and stub.s, which each SysBAS program in two ROM banks is built with.
BANK_TOOLS = os.path.join(ROOT, "src", "bank3")
BANK_SIZE = 0x4000
PROGRAM_START = 0x0801


def run(command):
    result = subprocess.run(command, capture_output=True, text=True)
    sys.stdout.write(result.stdout + result.stderr)
    if result.returncode != 0:
        sys.exit("build: %s failed" % os.path.basename(command[0]))


def make_templates():
    """Run MKTPL.PY when a template source is newer than the 6502DOS table. Print its last line,
    or all of its output when it failed."""
    sources = (glob.glob(os.path.join(TEMPLATES, "*.ASM"))
               + glob.glob(os.path.join(TEMPLATES, "UXDOS", "*.ASM")))
    if not syb.FORCE and os.path.exists(syb.TABLE) and all(os.path.getmtime(syb.TABLE) >= os.path.getmtime(s)
                                         for s in sources):
        return
    result = subprocess.run([sys.executable, os.path.join(TEMPLATES, "MKTPL.PY")],
                            capture_output=True, text=True)
    if result.returncode != 0:
        sys.stdout.write(result.stdout + result.stderr)
        sys.exit("build: MKTPL.PY failed")
    sys.stdout.write(result.stdout.strip().split("\n")[-1] + "\n")


def targets():
    """Each program the build makes, as (name, group, source, program), in build order. Groups:
    bas, src/bas/NAME.SYB to build/bas/NAME.COM; scom, src/scom/NAME.SYB to card/sys/NAME.SCOM;
    dos, src/dos/NAME.SYB to card/sys/NAME.COM; sys, themes, xbase and games, src/utils/FOLDER/NAME.SYB
    to card/sys, card/sys/themes, card/sys/xbase, card/games or card/games/NAME; trial, TRIAL_PROGRAMS of dos, sys and themes
    to card/source/sysbas/NAME; test, SHOWN_TESTS to card/sys; rom, the programs in ROM banks,
    made only by a full build, with their stubs in build/bas."""
    found = []

    def add(group, sources, folder, extension):
        for source in sources:
            name = os.path.splitext(os.path.basename(source))[0].upper()
            if name in TRIAL_PROGRAMS:
                found.append((name, "trial", source, os.path.join(SOURCE_OUT, "sysbas", name, name + extension)))
            else:
                found.append((name, group, source, os.path.join(folder, name + extension)))

    add("bas", sorted(glob.glob(os.path.join(BAS, "*.SYB"))), BAS_OUT, ".COM")
    add("scom", sorted(glob.glob(os.path.join(SCOM, "*.SYB"))), SYS_OUT, ".SCOM")
    add("dos", sorted(glob.glob(os.path.join(UTILITIES, "*.SYB"))), SYS_OUT, ".COM")
    for source in sorted(glob.glob(os.path.join(UTILS, "*", "*.SYB"))):
        name = os.path.splitext(os.path.basename(source))[0].upper()
        group = "themes" if name in THEME_PROGRAMS else "xbase" if name in XBASE_PROGRAMS else "sys"
        folder = os.path.join(SYS_OUT, group) if group != "sys" else SYS_OUT
        if name in GAME_PROGRAMS:
            group, folder = "games", os.path.join(CARD, "games")
            if name != "GAMEKIT":
                folder = os.path.join(folder, name.lower())
        add(group, [source], folder, ".COM")
    add("test", [os.path.join(ROOT, "tests", name + ".SYB") for name in SHOWN_TESTS], SYS_OUT, ".COM")
    found.append(("DOSBASIC", "rom", os.path.join(MSBASIC_SRC, "msbasic.s"), os.path.join(BAS_OUT, "DOSBASIC.COM")))
    for first in (3, 6):
        add("rom", sorted(glob.glob(os.path.join(ROOT, "src", "bank%d" % first, "*.SYB"))), BAS_OUT, ".COM")
    return found


def compile_group(*groups):
    """Compile each program of targets() in groups that syb.stale says is out of date. Return the
    program paths."""
    programs = []
    for name, group, source, program in targets():
        if group in groups:
            syb.compile(source, program)
            programs.append(program)
    return programs


def compile_bas():
    """Compile each src/bas/NAME.SYB whose COM file is missing or older. Return the COM paths."""
    os.makedirs(BAS_OUT, exist_ok=True)
    return compile_group("bas")


def compile_scom():
    """Compile each src/scom/NAME.SYB to card/sys/NAME.SCOM and each src/dos/NAME.SYB to
    card/sys/NAME.COM, and copy each src/dos/NAME.TXT and NAME.HLP to card/sys. Return the folder card/sys."""
    os.makedirs(SYS_OUT, exist_ok=True)
    compile_group("scom", "dos")
    for text in sorted(glob.glob(os.path.join(UTILITIES, "*.TXT")) + glob.glob(os.path.join(UTILITIES, "*.HLP"))):
        shutil.copyfile(text, os.path.join(SYS_OUT, os.path.basename(text).upper()))
    write_help_index(os.path.join(UTILITIES, "HELP.HLP"), os.path.join(SYS_OUT, "HELP.IDX"))
    for folder, name in (("xbase", "HELPXBASE"), ("basic", "HELPBAS")):
        card_folder = os.path.join(CARD, "sys", folder)
        write_help_index(os.path.join(card_folder, name + ".HLP"), os.path.join(card_folder, name + ".IDX"))
    write_sysbas_help()
    return SYS_OUT


def write_sysbas_help():
    """Write card/sys/sysbas/HELPSYSBAS.HLP from SYSBAS/help/SYSBAS-HELP.md, and its index."""
    os.makedirs(os.path.dirname(sybhelp.TARGET), exist_ok=True)
    sybhelp.write()
    write_help_index(sybhelp.TARGET, os.path.splitext(sybhelp.TARGET)[0] + ".IDX")


def write_help_index(source, target):
    """Write target, the index of the help file source, byte for byte as HELP -R writes it: the
    size of source after a space, then each topic name of a :NAME line, cut at 81 characters, a
    space and the byte position of the line. Lines end with CR LF."""
    with open(source, "rb") as help_file:
        data = help_file.read()
    lines = [b" %d" % len(data)]
    for heading in re.finditer(rb"^:([^\r\n]*)[\r\n]", data, re.M):
        lines.append(heading.group(1)[:81] + b" %d" % heading.start())
    with open(target, "wb") as index:
        index.write(b"".join(line + b"\r\n" for line in lines))


def compile_utils():
    """Compile each src/utils/FOLDER/NAME.SYB to card/sys/NAME.COM, card/sys/themes/NAME.COM
    for THEME_PROGRAMS, card/sys/xbase/NAME.COM for XBASE_PROGRAMS, or card/games/NAME/NAME.COM for
    GAME_PROGRAMS, with GAMEKIT in card/games, copy the files of
    src/utils/FOLDER to card/source/sysbas/FOLDER, compile each of TRIAL_PROGRAMS to
    card/source/sysbas/NAME and copy its source there, and compile each test of SHOWN_TESTS to
    card/sys/NAME.COM. Return the folder card/source."""
    os.makedirs(os.path.join(SYS_OUT, "themes"), exist_ok=True)
    os.makedirs(os.path.join(SYS_OUT, "xbase"), exist_ok=True)
    for name, group, source, program in targets():
        if group in ("trial", "games"):
            os.makedirs(os.path.dirname(program), exist_ok=True)
        if group == "trial":
            shutil.copy2(source, os.path.dirname(program))
    compile_group("sys", "themes", "xbase", "games", "trial", "test")
    for folder in sorted(glob.glob(os.path.join(UTILS, "*", ""))):
        copy_source(os.path.dirname(folder))
    return SOURCE_OUT


def copy_source(folder):
    """Copy the files of the folder src/utils/FOLDER to card/source/sysbas/FOLDER."""
    shutil.copytree(folder, os.path.join(SOURCE_OUT, "sysbas", os.path.basename(folder).upper()),
                    ignore=shutil.ignore_patterns(".*"), dirs_exist_ok=True)


def list_targets():
    """Print each program of targets(), one a line: the group, the name, stale, fresh or rom, the
    source and the program, paths from the repo root, split by tabs."""
    for name, group, source, program in targets():
        state = "rom" if group == "rom" else "stale" if syb.stale(source, program) else "fresh"
        print("\t".join((group, name, state, os.path.relpath(source, ROOT), os.path.relpath(program, ROOT))))


def build_only(names, force):
    """Compile the programs of targets() named in names that syb.stale says are out of date, or all
    of them when force is set, after genapi and the templates, and copy what the full build copies
    with each: the shell to card/sys, a dos program's TXT and HLP files, HELPSYSBAS's help
    file, a utility's folder to card/source/sysbas, a trial program's source beside it. Exit when a name is unknown or a rom
    program, which only a full build makes."""
    by_name = {name: (group, source, program) for name, group, source, program in targets()}
    for name in names:
        if name not in by_name:
            sys.exit("build: no program %s" % name)
        if by_name[name][0] == "rom":
            sys.exit("build: %s is in ROM; run a full build" % name)
    started = time.time()
    genapi.main()
    make_templates()
    # After make_templates: a new template table makes every other program stale.
    syb.FORCE = force
    for name in names:
        group, source, program = by_name[name]
        os.makedirs(os.path.dirname(program), exist_ok=True)
        syb.compile(source, program)
        if name in ("CMDSHELL", "ROMSHELL"):
            shutil.copy2(program, SYS_OUT)
        elif group == "dos":
            for text in glob.glob(os.path.join(UTILITIES, name + ".TXT")) + glob.glob(os.path.join(UTILITIES, name + ".HLP")):
                shutil.copyfile(text, os.path.join(SYS_OUT, os.path.basename(text).upper()))
            if name == "HELP":
                write_help_index(os.path.join(UTILITIES, "HELP.HLP"), os.path.join(SYS_OUT, "HELP.IDX"))
            elif name == "HELPSYSBAS":
                write_sysbas_help()
        elif group in ("sys", "themes", "xbase", "games"):
            copy_source(os.path.dirname(source))
        elif group == "trial":
            shutil.copy2(source, os.path.dirname(program))
    print("built %s, %.2f s" % (", ".join(names), time.time() - started))


def build_basic():
    """Append MSBASIC's 6502dos target to build/6502DOS.ROM as ROM bank 2, and assemble
    build/bas/DOSBASIC.COM. Return the COM path."""
    obj = os.path.join(OBJ, "msbasic.o")
    image = os.path.join(BUILD, "MSBASIC.BIN")
    run([CA65, "-D", "DOS6502", "-I", MSBASIC_SRC, "-I", ASM, "-I", GEN, "-o", obj,
         "-l", os.path.join(OBJ, "MSBASIC.LST"), os.path.join(MSBASIC_SRC, "msbasic.s")])
    run([LD65, "-C", os.path.join(MSBASIC_SRC, "6502dos.cfg"), "-o", image,
         "-m", os.path.join(BUILD, "MSBASIC.MAP"), "-Ln", os.path.join(BUILD, "MSBASIC.LBL"), obj])
    bank2 = open(image, "rb").read()
    if os.path.getsize(ROM) != 2 * BANK_SIZE or len(bank2) != BANK_SIZE:
        sys.exit("build: banks 0, 1 or 2 are not 16 KB each")
    with open(ROM, "ab") as out:
        out.write(bank2)
    obj = os.path.join(OBJ, "msbasic_com.o")
    stub = os.path.join(OBJ, "MSBASIC_COM.BIN")
    config = os.path.join(OBJ, "program.cfg")
    with open(config, "w", encoding="utf-8") as out:
        out.write("MEMORY { RAM: start = $%04X, size = $0F, file = %%O; }\n"
                  "SEGMENTS { CODE: load = RAM, type = rw; }\n" % PROGRAM_START)
    run([CA65, "-I", ASM, "-I", GEN, "-o", obj, os.path.join(MSBASIC_SRC, "6502dos_com.s")])
    run([LD65, "-C", config, "-o", stub, obj])
    os.makedirs(BAS_OUT, exist_ok=True)
    program = os.path.join(BAS_OUT, "DOSBASIC.COM")
    with open(program, "wb") as out:
        out.write(PROGRAM_START.to_bytes(2, "little") + open(stub, "rb").read())
    return program


def build_rom_program(first, count=2):
    """Append ROM banks first to first + count - 1, count 2 or 3, to build/6502DOS.ROM: the one
    src/bankF/NAME.SYB, F the first bank, which sets #ORG $C000 and #ROMBANKS with those banks,
    compiled to build/bankF/BANKn.BIN for each bank n, each assembled with src/bank3/bank.s,
    which holds it at $C000 and adds the IRQ entry and the vectors. A later bank's file is empty
    when the program fits the banks before it. Assemble src/bank3/stub.s to build/bas/NAME.COM,
    which starts it. Return the COM path."""
    folder = os.path.join(ROOT, "src", "bank%d" % first)
    out = os.path.join(BUILD, "bank%d" % first)
    sources = glob.glob(os.path.join(folder, "*.SYB"))
    if len(sources) != 1:
        sys.exit("build: src/bank%d must hold one .SYB file" % first)
    os.makedirs(out, exist_ok=True)
    banks = range(first, first + count)
    later = [os.path.join(out, "BANK%d.BIN" % bank) for bank in banks[1:]]
    syb.compile(sources[0], os.path.join(out, "BANK%d.BIN" % first), *later)
    for path in later:
        if not os.path.exists(path):
            open(path, "wb").close()
    for bank in banks:
        obj = os.path.join(OBJ, "bank%d.o" % bank)
        image = os.path.join(out, "BANK%d.ROM" % bank)
        run([CA65, "-D", "BANK=%d" % bank, "-I", ASM, "-I", GEN, "--bin-include-dir", out,
             "-o", obj, "-l", os.path.join(OBJ, "BANK%d.LST" % bank),
             os.path.join(BANK_TOOLS, "bank.s")])
        run([LD65, "-C", os.path.join(BANK_TOOLS, "bank.cfg"), "-o", image, obj])
        if os.path.getsize(ROM) != bank * BANK_SIZE or os.path.getsize(image) != BANK_SIZE:
            sys.exit("build: banks 0 to %d are not 16 KB each" % bank)
        with open(ROM, "ab") as out_file:
            out_file.write(open(image, "rb").read())
    obj = os.path.join(OBJ, "stub%d.o" % first)
    stub = os.path.join(OBJ, "STUB%d.BIN" % first)
    run([CA65, "-D", "BANK=%d" % first, "-I", ASM, "-I", GEN, "-o", obj,
         os.path.join(BANK_TOOLS, "stub.s")])
    run([LD65, "-C", os.path.join(OBJ, "program.cfg"), "-o", stub, obj])
    name = os.path.splitext(os.path.basename(sources[0]))[0].upper() + ".COM"
    program = os.path.join(BAS_OUT, name)
    with open(program, "wb") as out_file:
        out_file.write(PROGRAM_START.to_bytes(2, "little") + open(stub, "rb").read())
    return program


def make_test_rom():
    """Copy build/6502DOS.ROM to build/TEST.ROM with boot_shell cleared, so it boots to the monitor."""
    with open(LABELS, encoding="utf-8") as labels:
        address = next(int(line.split()[1], 16) for line in labels
                       if line.split()[2] == ".boot_shell")
    image = bytearray(open(ROM, "rb").read())
    offset = address - BANK0_START
    if image[offset] != 1:
        sys.exit("build: boot_shell at $%04X is not 1" % address)
    image[offset] = 0
    with open(TEST_ROM, "wb") as out:
        out.write(image)


def copy_into(folder, sources, skip=()):
    """Copy the files and folders in sources into the folder, without names that start with a dot
    and, inside a folder, the names in skip."""
    ignore = shutil.ignore_patterns(".*", *skip)
    os.makedirs(folder, exist_ok=True)
    for source in sources:
        target = os.path.join(folder, os.path.basename(source))
        if os.path.isdir(source):
            shutil.copytree(source, target, ignore=ignore, dirs_exist_ok=True)
        else:
            shutil.copy2(source, target)


def stage_card(stage, sources):
    """Empty the folder stage and fill it with CARD_FOLDERS and the files and folders in sources,
    without the names in RELEASE_SKIP."""
    shutil.rmtree(stage, ignore_errors=True)
    for folder in CARD_FOLDERS:
        os.makedirs(os.path.join(stage, *folder.split("/")), exist_ok=True)
    copy_into(stage, sources, RELEASE_SKIP)


def make_card(tests, image):
    """Make the folders of CARD_FOLDERS in the folder card and copy the files and folders in tests
    to card/TEST. With image, write build/6502DOS.IMG from card less GAME_SAVES."""
    for folder in CARD_FOLDERS:
        os.makedirs(os.path.join(CARD, *folder.split("/")), exist_ok=True)
    copy_into(os.path.join(CARD, "TEST"), tests)
    if image:
        try:
            mksd.make(CARD, SD_IMAGE, skip=GAME_SAVES)
        except PermissionError:
            sys.exit("build: cannot write %s; close x16emu" % os.path.relpath(SD_IMAGE, ROOT))


def make_release(sources):
    """Empty build/release and write its 6502DOS.IMG from the folder card less RELEASE_SKIP and the
    files and folders in sources. Copy the ROM, RELEASE_TEXTS, the files of tools/release and
    EMU_FILES beside it. Zip build/release into
RELEASE_ZIPS."""
    try:
        if os.path.isdir(RELEASE):
            shutil.rmtree(RELEASE)
    except PermissionError:
        sys.exit("build: cannot empty %s; close x16emu" % os.path.relpath(RELEASE, ROOT))
    stage_card(RELEASE_STAGE, sources)
    shutil.copytree(CARD, RELEASE_STAGE, ignore=shutil.ignore_patterns(".*", *RELEASE_SKIP), dirs_exist_ok=True)
    os.makedirs(RELEASE)
    mksd.make(RELEASE_STAGE, os.path.join(RELEASE, "6502DOS.IMG"))
    for path in (ROM,) + RELEASE_TEXTS:
        shutil.copyfile(path, os.path.join(RELEASE, os.path.basename(path)))
    shutil.copytree(RELEASE_FILES, RELEASE, dirs_exist_ok=True)
    for name in EMU_FILES:
        shutil.copyfile(os.path.join(EMU, name), os.path.join(RELEASE, "x16emu", name))
    version = "%d.%d.%d-%s" % (api.VERSION + (api.VERSION_LABEL.replace(" ", "").lower(),))
    os.makedirs(RELEASE_ZIPS, exist_ok=True)
    zip_path = os.path.join(RELEASE_ZIPS, "6502DOS-%s-win.zip" % version)
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as out:
        for folder, folders, names in os.walk(RELEASE):
            for name in names:
                path = os.path.join(folder, name)
                out.write(path, os.path.join("6502DOS", os.path.relpath(path, RELEASE)))


def main():
    arguments = sys.argv[1:]
    if arguments == ["--list"]:
        list_targets()
        return
    if arguments[:1] == ["--only"] and set(arguments[1:]) - {"--force"}:
        build_only([name.upper() for name in arguments[1:] if name != "--force"], "--force" in arguments)
        return
    release = "--release" in arguments
    card_image = "--card" in arguments
    syb.FORCE = "--force" in arguments
    if set(arguments) - {"--release", "--card", "--force"}:
        sys.exit("usage: build.py [--release] [--card] [--force] | --list | --only NAME... [--force]")
    started = time.time()
    genapi.main()
    os.makedirs(OBJ, exist_ok=True)
    objects = []
    sources = (sorted(glob.glob(os.path.join(ASM, "*.s")))
               + sorted(glob.glob(os.path.join(GEN, "*.s"))))
    for source in sources:
        name = os.path.splitext(os.path.basename(source))[0]
        obj = os.path.join(OBJ, name + ".o")
        run([CA65, "--cpu", "65C02", "-I", ASM, "-I", GEN, "-o", obj,
             "-l", os.path.join(OBJ, name + ".LST"), source])
        objects.append(obj)
    run([LD65, "-C", os.path.join(ASM, "rom.cfg"), "-o", ROM,
         "-m", os.path.join(BUILD, "6502DOS.MAP"), "-Ln", LABELS]
        + objects)
    image = open(ROM, "rb").read()
    if len(image) != 3 * BANK_SIZE:
        sys.exit("build: banks 0, 1 and 5 are not 16 KB each")
    with open(ROM, "wb") as out:
        out.write(image[:2 * BANK_SIZE])
    basic = build_basic()
    make_templates()
    bank3 = build_rom_program(3)
    with open(ROM, "ab") as out:
        out.write(image[2 * BANK_SIZE:])
    database = build_rom_program(6, 3)
    romspace.main()
    make_test_rom()
    for name in ("LICENSE", "NOTICE"):
        shutil.copyfile(os.path.join(ROOT, name), os.path.join(BUILD, name))
    test_files = [os.path.join(TEST_SD_FOLDER, entry) for entry in os.listdir(TEST_SD_FOLDER)
                  if not entry.startswith(".")]
    programs = compile_bas() + [bank3]
    shell = [p for p in programs if os.path.basename(p) in ("CMDSHELL.COM", "ROMSHELL.COM")]
    card_sources = [compile_scom(), compile_utils()]
    for program in shell + [basic, database]:
        shutil.copy2(program, SYS_OUT)
    make_card([p for p in programs if p not in shell] + test_files, card_image)
    if release:
        make_release(card_sources)
    print("built %s, %d bytes, %.2f s" % (os.path.relpath(ROM, ROOT), os.path.getsize(ROM),
                                          time.time() - started))


if __name__ == "__main__":
    main()
