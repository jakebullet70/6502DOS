"""Run the UXCBASIC tests: compile each tests/*.UXB with pyuxc, run it, and compare.

    python tests.py [NAME ...] [--update] [--target x16]

Each test is a source NAME.UXB and its expected output NAME.OUT, both in tests/. pyuxc
compiles the source into build/uxctests of the 6502DOS folder, with #INCLUDE looking in tests/. A source that
compiles runs on the 6502DOS ROM in x16emu, headless: the program is TEST.COM on a new SD card
image, and RUN TEST.COM is typed at the monitor's prompt. When tests/NAME.IN exists, its lines
are typed after it, each ended by CR; the line editor echoes them. What the program printed, up
to the monitor's prompt, is compared with NAME.OUT. Output to a file is not in it. A source that does not compile is compared by its result line, so an
error test's NAME.OUT is one line:

    ERROR,<line>,<message>

A run fails when the monitor's prompt is not back within 5 s. The ROM is build/6502DOS.ROM of
the 6502DOS folder, the folder above this one: build it first with tools/build.py.

--target x16 compiles for the stock X16 ROM and runs each program on it, four at a time.
TEST.PRG is in a folder of its own under build/uxctests/x16, which x16emu serves as the disk, and
LOAD and RUN are typed at BASIC's prompt. The region file of a program with regions, NAME.OVL, is
beside it. A run fails when BASIC's READY. is not back within 20 s.
A test whose output is not that of 6502DOS has it in NAME.X16.OUT. x16emu reports each byte sent
to the KERNAL's CHROUT. So the output holds the bytes a program writes to a file, and not the
lines typed.

The tests in tests/x16 are those of the libraries in lib/x16 and of the regions. They run with --target x16 only, after
the others. #INCLUDE looks in tests/x16, lib/x16 and lib. The disk is an SD card image with the files
of tests/x16/card, TEST.PRG and the region file, new for each test. tools/fatcheck.py reads it after the run, and a
fault it finds is a line of the output. When NAME.IN exists, its lines are typed after RUN and then
POWEROFF, and the output is what the program and BASIC print until then. A program that reads keys
takes some of the text: empty lines in front of a command are for it. The byte at $0400 is 0 at the first RUN.
A POKE1024 in NAME.IN chooses the case that the next RUN takes.

A line ' #PROGRAM NAME of a test stands for the text of src/dos/NAME, a program with #INCLUDE lines of its
own. The joined source is in build/uxctests/x16, and the line of a compile error counts in it. The tests of
TED are of this kind: tests/x16/SESSION.UXI types the keys for TED and prints its screens. So are eight
tests of the regions and four of VERA.UXI, whose sources are in tests/ of the 6502DOS folder.

NAMEs pick tests; with none, every test runs. --update writes NAME.OUT from what the test
gave, for a new test or a change made on purpose: read the .OUT it wrote before you keep
it. With --target x16 it writes NAME.X16.OUT, and only for an output that is not that of
NAME.OUT; it removes a NAME.X16.OUT that is no longer needed. Exit status 1 when a test failed.
"""

import concurrent.futures
import datetime
import glob
import os
import shutil
import subprocess
import sys
import threading
import time

HERE = os.path.dirname(os.path.abspath(__file__))
TESTS = os.path.join(HERE, "tests")
INCLUDE_FOLDERS = [TESTS]
DOS_REPO = os.path.dirname(HERE)
DRIVE = os.path.join(DOS_REPO, "build", "uxctests")
# The environment variable EMU is the path of x16emu.exe.
EMU = os.environ.get("EMU", r"C:\8bitProgramming\x16emu\x16emu.exe")
ROM = os.path.join(DOS_REPO, "build", "6502DOS.ROM")
SD_FOLDER = os.path.join(DRIVE, "sd")
PROGRAM = os.path.join(DRIVE, "TEST.COM")
IMAGE = os.path.join(DRIVE, "SD.IMG")
KEYS = os.path.join(DRIVE, "RUN.KEYS")
PROMPT = ">>"
RUN_LINE = PROMPT + "RUN TEST.COM"
LIMIT = 5.0
SETTLE = 0.1
# The stock ROM: the environment variable X16ROM is its path, rom.bin beside x16emu.exe if not set.
X16_ROM = os.environ.get("X16ROM", os.path.join(os.path.dirname(EMU), "rom.bin"))
X16_DRIVE = os.path.join(DRIVE, "x16")
X16_READY = "\nREADY.\n"
X16_OFF = "SMC Power Off."      # x16emu prints it at POWEROFF
X16_TESTS = os.path.join(TESTS, "x16")
X16_CARD = os.path.join(X16_TESTS, "card")
# The clusters of a test's card. The ROM's DOS leaves the last 2048 unused, and does not find the
# end of a card that has no more than that.
X16_CLUSTERS = 2560
X16_PROGRAMS = os.path.join(DOS_REPO, "src", "dos")
X16_FOLDERS = [X16_TESTS, os.path.join(DOS_REPO, "lib", "x16"), os.path.join(DOS_REPO, "lib"), X16_PROGRAMS]
PROGRAM_LINE = "' #PROGRAM "
X16_LIMIT = 20.0
X16_AT_ONCE = 4
# x16emu prints these itself: when the ROM has no stock KERNAL symbols, and at -sdcard.
EMULATOR_LINES = ("Unable to find KERNAL ", "SD card attached.")
sys.path.insert(0, os.path.join(HERE, "pyuxc"))
sys.path.insert(0, os.path.join(DOS_REPO, "tools"))

import mksd  # noqa: E402
import pyuxc  # noqa: E402


def clean(raw):
    # x16emu's stdout turns LF into CR LF, so the console's CR LF arrives as CR CR LF.
    text = raw.decode("latin-1").replace("\r\n", "\n").replace("\r\n", "\n").replace("\r", "\n")
    return "\n".join(l for l in text.split("\n") if not l.startswith(EMULATOR_LINES))


def program_output(text):
    """What the program printed, out of the echo of the boot, or None before RUN TEST.COM
    shows. The text is the lines after the RUN line, up to the prompt that ends the run."""
    lines = text.split("\n")
    if RUN_LINE not in lines:
        return None
    return "\n".join(lines[lines.index(RUN_LINE) + 1:])


def run(typed):
    """Boot 6502DOS with build/TEST.COM on the card, run it, and return what it printed, or
    None when the prompt did not come back within LIMIT seconds. typed is text typed after
    the RUN, one line per CR, or None."""
    os.makedirs(SD_FOLDER, exist_ok=True)
    mksd.make(SD_FOLDER, IMAGE, sectors_per_cluster=2, clusters=1024,
              date=datetime.date(2026, 10, 13), extra=[PROGRAM])
    with open(KEYS, "w", encoding="latin-1", newline="") as out:
        out.write(("RUN TEST.COM\n" + (typed or "")).replace("\n", "\r"))
    command = [EMU, "-rom", ROM, "-warp", "-sound", "none", "-nohostfs", "-echo", "raw",
               "-sdcard", IMAGE, "-bas", KEYS]
    return watch(command, LIMIT, monitor_output)


def monitor_output(text):
    """What the program printed once the monitor's prompt is back, or None before."""
    got = program_output(text)
    # The monitor prints CR LF after the program, then the prompt. main strips the line ends.
    return got[:-len(PROMPT)] if got is not None and got.endswith(PROMPT) else None


def basic_output(text, over=False):
    """What the program printed once BASIC's prompt is back, or None before. BASIC prints READY.
    at the start, after LOAD and after the program. The first thing a program prints is code 15,
    ISO mode on. With over, return all that came after the program's start."""
    parts = text.split(X16_READY)
    if over:
        return X16_READY.join(parts[2:]).partition("\x0f")[2]
    return parts[2].partition("\x0f")[2] if len(parts) > 3 else None


def session_output(text):
    """What the program and then BASIC printed, once the machine is off, or None before."""
    return basic_output(text.partition(X16_OFF)[0], True) if X16_OFF in text else None


def card_faults(image):
    """What tools/fatcheck.py has to say about the file system of image, "" when it is sound."""
    result = subprocess.run([sys.executable, os.path.join(DOS_REPO, "tools", "fatcheck.py"), image],
                            capture_output=True, text=True)
    sound = ("FATs equal: True", "lost clusters: [] 0", "problems: none")
    return "".join("CARD " + line + "\n" for line in (result.stdout + result.stderr).split("\n")
                   if line.strip() and not line.startswith(sound))


def program_files(name, folder):
    """Copy X16_DRIVE/NAME.PRG to folder as TEST.PRG, and its region file, NAME.OVL, when the compile
    wrote one. Return the paths of the copies."""
    files = [os.path.join(folder, "TEST.PRG")]
    shutil.copyfile(os.path.join(X16_DRIVE, name + ".PRG"), files[0])
    if os.path.exists(os.path.join(X16_DRIVE, name + ".OVL")):
        files.append(shutil.copy(os.path.join(X16_DRIVE, name + ".OVL"), folder))
    return files


def run_library(name, typed):
    """Run X16_DRIVE/NAME.PRG, a test of tests/x16, on the stock ROM from an SD card image. Return
    what it printed and the faults of the card, or None as run_x16."""
    folder = os.path.join(X16_DRIVE, name)
    shutil.rmtree(folder, ignore_errors=True)
    os.makedirs(folder)
    image = os.path.join(folder, "SD.IMG")
    mksd.make(X16_CARD, image, clusters=X16_CLUSTERS, date=datetime.date(2026, 10, 13),
              extra=program_files(name, folder))
    keys = os.path.join(folder, "KEYS")
    with open(keys, "w", encoding="latin-1", newline="") as out:
        out.write('POKE1024,0:LOAD"TEST.PRG"\nRUN\n' + (typed + "POWEROFF\n" if typed else ""))
    command = [EMU, "-rom", X16_ROM, "-warp", "-sound", "none", "-sdcard", image, "-echo", "raw",
               "-bas", keys]
    out = watch(command, X16_LIMIT, session_output if typed else basic_output)
    return None if out is None else out.rstrip("\n") + "\n" + card_faults(image)


def run_x16(name, typed):
    """Run X16_DRIVE/NAME.PRG on the stock ROM and return what it printed, or None when READY.
    did not come back within X16_LIMIT seconds. typed is as for run."""
    folder = os.path.join(X16_DRIVE, name)
    shutil.rmtree(folder, ignore_errors=True)
    os.makedirs(folder)
    program_files(name, folder)
    keys = os.path.join(X16_DRIVE, name + ".KEYS")
    with open(keys, "w", encoding="latin-1", newline="") as out:
        out.write('LOAD"TEST.PRG"\nRUN\n' + (typed or ""))
    command = [EMU, "-rom", X16_ROM, "-warp", "-sound", "none", "-fsroot", folder, "-echo", "raw",
               "-bas", keys]
    return watch(command, X16_LIMIT, basic_output)


def watch(command, limit, output_of):
    """Run the emulator until output_of, given the text so far, returns the program's output and
    nothing more comes. Return the output, or None after limit seconds."""
    env = dict(os.environ, SDL_VIDEODRIVER="dummy")
    emu = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env)
    chunks = []

    def reader():
        while True:
            chunk = emu.stdout.read1(4096)
            if not chunk:
                return
            chunks.append(chunk)

    thread = threading.Thread(target=reader, daemon=True)
    thread.start()
    deadline = time.time() + limit
    out = None
    while time.time() < deadline:
        time.sleep(0.02)
        raw = b"".join(chunks)
        got = output_of(clean(raw))
        if got is None:
            continue
        time.sleep(SETTLE)
        if len(b"".join(chunks)) == len(raw):
            out = got
            break
    # Kill by this handle only: never by image name, other emulators may be running.
    emu.kill()
    emu.wait(timeout=5)
    thread.join(timeout=5)
    return out


def of_library(source):
    """True for a test of tests/x16."""
    return os.path.dirname(source) == X16_TESTS


def typed_lines(source):
    """The text of the test's .IN file, or None without one."""
    keys = os.path.splitext(source)[0] + ".IN"
    if not os.path.exists(keys):
        return None
    return open(keys, encoding="latin-1").read().replace("\r\n", "\n")


def outcome(source):
    """What a test gave: the program's output, or its compile result line."""
    result, _ = pyuxc.compile_file(source, INCLUDE_FOLDERS, DRIVE)
    fields = result.split(",")
    if fields[0] != "OK":
        return result
    shutil.copyfile(os.path.join(DRIVE, fields[1]), PROGRAM)
    out = run(typed_lines(source))
    return "NO PROMPT WITHIN %d S" % LIMIT if out is None else out


def outcomes(sources):
    """Yield what each test gave on 6502DOS, and its seconds."""
    for source in sources:
        began = time.time()
        yield outcome(source), time.time() - began


def with_program(source):
    """The file to compile for the test source: source itself, or a copy in X16_DRIVE with the text
    of X16_PROGRAMS/NAME in place of the line ' #PROGRAM NAME."""
    lines = open(source, encoding="latin-1").read().split("\n")
    named = [n for n, line in enumerate(lines) if line.startswith(PROGRAM_LINE)]
    if not named:
        return source
    for n in named:
        program = os.path.join(X16_PROGRAMS, lines[n][len(PROGRAM_LINE):].strip())
        lines[n] = open(program, encoding="latin-1").read()
    joined = os.path.join(X16_DRIVE, os.path.basename(source))
    with open(joined, "w", encoding="latin-1", newline="\n") as out:
        out.write("\n".join(lines))
    return joined


def outcomes_x16(sources):
    """Yield what each test gave on the stock ROM, and its seconds. pyuxc compiles one source at
    a time, so all are compiled first."""
    os.makedirs(X16_DRIVE, exist_ok=True)
    compiled = []
    for source in sources:
        began = time.time()
        folders = X16_FOLDERS if of_library(source) else INCLUDE_FOLDERS
        for old in glob.glob(os.path.join(X16_DRIVE, os.path.splitext(os.path.basename(source))[0] + ".OVL")):
            os.remove(old)
        result, _ = pyuxc.compile_file(with_program(source), folders, X16_DRIVE, "x16")
        compiled.append((source, result, time.time() - began))

    def one(job):
        source, result, took = job
        fields = result.split(",")
        if fields[0] != "OK":
            return result, took
        began = time.time()
        run_one = run_library if of_library(source) else run_x16
        out = run_one(os.path.splitext(fields[1])[0], typed_lines(source))
        out = "NO READY. WITHIN %d S" % X16_LIMIT if out is None else out
        return out, took + time.time() - began

    pool = concurrent.futures.ThreadPoolExecutor(X16_AT_ONCE)
    try:
        yield from pool.map(one, compiled)
    finally:
        pool.shutdown(cancel_futures=True)


def expected(path):
    if not os.path.exists(path):
        return None
    text = open(path, encoding="latin-1").read()
    return text.replace("\r\n", "\n").replace("\r", "\n").rstrip("\n")


def show(text):
    """Print the lines of text indented, with a control character as \\xNN."""
    for line in text.split("\n"):
        print("      | " + "".join(c if c.isprintable() and ord(c) < 127 else "\\x%02x" % ord(c) for c in line))


def main():
    args = sys.argv[1:]
    x16 = False
    if "--target" in args:
        at = args.index("--target")
        if args[at + 1:at + 2] not in (["x16"], ["6502dos"]):
            sys.exit("tests: --target takes x16 or 6502dos")
        x16 = args[at + 1] == "x16"
        del args[at:at + 2]
    update = "--update" in args
    names = [a.upper() for a in args if not a.startswith("--")]
    if x16 and not os.path.exists(X16_ROM):
        sys.exit("tests: no %s; set X16ROM to the stock ROM" % X16_ROM)
    if not x16 and not os.path.exists(ROM):
        sys.exit("tests: no %s; run tools/build.py first" % ROM)
    os.makedirs(DRIVE, exist_ok=True)
    sources = sorted(glob.glob(os.path.join(TESTS, "*.UXB")))
    if x16:
        sources += sorted(glob.glob(os.path.join(X16_TESTS, "*.UXB")))
    if names:
        sources = [s for s in sources if os.path.splitext(os.path.basename(s))[0].upper() in names]
        if len(sources) != len(names):
            sys.exit("tests: no such test among %s" % " ".join(names))
    failed = []
    started = time.time()
    results = outcomes_x16(sources) if x16 else outcomes(sources)
    for source, (got, took) in zip(sources, results):
        name = os.path.splitext(os.path.basename(source))[0]
        out_path = os.path.splitext(source)[0] + ".OUT"
        got = got.rstrip("\n")
        want = expected(out_path)
        if x16 and not of_library(source):
            own_path = os.path.splitext(source)[0] + ".X16.OUT"
            if update and got == want:
                if os.path.exists(own_path):
                    os.remove(own_path)
                print("SAME  %-12s %4.1f s" % (name, took))
                continue
            out_path = own_path
            if os.path.exists(own_path):
                want = expected(own_path)
        if update:
            with open(out_path, "w", encoding="latin-1", newline="\n") as out:
                out.write(got + "\n")
            print("WROTE %-12s %4.1f s" % (name, took))
            continue
        if got == want:
            print("ok    %-12s %4.1f s" % (name, took))
            continue
        failed.append(name)
        print("FAIL  %-12s %4.1f s" % (name, took))
        if want is None:
            print("      no %s.OUT; it gave:" % name)
            show(got)
            continue
        print("      expected:")
        show(want)
        print("      got:")
        show(got)
    print("%d tests, %d failed, %d s" % (len(sources), len(failed), time.time() - started))
    if failed:
        print("failed: " + " ".join(failed))
        sys.exit(1)


main()
