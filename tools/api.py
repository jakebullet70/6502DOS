"""The 6502DOS API: every call and every error number. PLAN section 4.

tools/genapi.py reads this file and writes build/gen/api.inc, build/gen/api.s and
docs/API.md. Edit this file, never those.

Conventions for every call:
- A program makes a call with JSR to its entry in RAM: GATE_ENTRIES + 3 * the call number.
  The Entry column gives it; api.inc names it API_NAME.
- Arguments go in A, X, Y and r0-r15. A 32-bit value spans two registers: the low word in the
  first.
- On success carry is clear. On error carry is set and A holds the error number.
- A call changes A, X, Y and the flags. It keeps r0-r15, except the registers it lists as out.
- A path is a pointer to a length-prefixed string.
- A handle goes in X, in and out.
- A drive number is 0 for A:, 1 for B:, and so on, except where a call says 0 is the current
  drive.
- A call whose Written column says no gives error 1. Its number holds; its registers may
  change.
"""

VERSION = (0, 1, 7)
# The release label, printed after the version by the boot banner. The shell's VERSION in
# src/bas/CMDSHELL.SYI prints the same label.
VERSION_LABEL = "Beta 7"

# The entry of call 0, in RAM. The gate code runs below it; the page holds 64 entries.
GATE_ENTRIES = 0x0340

# Numbers that are never a call: {number: why}. Their entries run api_bad.
RESERVED = {}


def call(number, name, msdos, does, in_=(), out=(), errors=(), written=False):
    """number: the call number, fixed once released. msdos: the MS-DOS 2.0 function, or None.
    in_ and out: (register, meaning) pairs. errors: the error numbers the call can return.
    written: True when the kernel has the routine api_NAME."""
    return dict(number=number, name=name, msdos=msdos, does=does, in_=list(in_), out=list(out),
                errors=list(errors), written=written)


CALLS = [
    call(0, "create", 0x3C, ("Creates a file, or empties it if it exists, and opens it for reading "
          "and writing. The attributes take read only, hidden, system and archive. A directory, a "
          "read-only file, or a full drive gives error 5. A device name opens the device. The file's "
          "creation and write times are the time of the RTC, or none when no RTC answers."),
         in_=[("r0", "path"), ("A", "attributes")],
         out=[("X", "handle")],
         errors=[3, 4, 5, 15, 21, 29, 30],
         written=True),
    call(1, "open", 0x3D, "Opens a file or a device. Access 1 or 2 on a read-only file gives error 5.",
         in_=[("r0", "path"), ("A", "access: 0 read, 1 write, 2 read and write")],
         out=[("X", "handle")],
         errors=[2, 3, 4, 5, 12, 15, 21, 30],
         written=True),
    call(2, "close", 0x3E, ("Closes a handle. The directory entry of a file written through it "
          "takes the file's size, the archive bit, and the time of the RTC as its write time, or none "
          "when no RTC answers."),
         in_=[("X", "handle")],
         errors=[6, 21, 29, 30],
         written=True),
    call(3, "read", 0x3F, ("Reads bytes from a handle into memory. For a file, a buffer in the "
          "I/O page, $9F00-$9FFF, takes every byte at that one address."),
         in_=[("X", "handle"), ("r0", "buffer"), ("r1", "count")],
         out=[("r1", "bytes read, 0 at the end of the file")],
         errors=[1, 5, 6, 21, 30],
         written=True),
    call(4, "write", 0x40, ("Writes bytes from memory to a handle. A write past the end of a file "
          "makes it longer. On a full drive r1 is less than the count."),
         in_=[("X", "handle"), ("r0", "buffer"), ("r1", "count")],
         out=[("r1", "bytes written")],
         errors=[1, 5, 6, 21, 29, 30],
         written=True),
    call(5, "seek", 0x42, ("Moves the position of a handle. A position may pass the end of the file; a read there "
          "gives 0 bytes. A device stays at 0."),
         in_=[("X", "handle"), ("A", "from: 0 the start, 1 the position, 2 the end"),
              ("r0 r1", "offset, signed 32-bit")],
         out=[("r0 r1", "the new position")],
         errors=[1, 6],
         written=True),
    call(6, "delete", 0x41, ("Deletes a file. A read-only file gives error 5, a directory error 2. "
          "The kernel does not check for open handles: close the file first."),
         in_=[("r0", "path")],
         errors=[2, 3, 5, 15, 21, 29, 30],
         written=True),
    call(7, "rename", 0x56, ("Renames a file or a directory, or moves a file to another "
          "directory on the same drive. A new name that exists, or a directory moved to another "
          "directory, gives error 5. The kernel does not check for open handles: close the file "
          "first."),
         in_=[("r0", "old path"), ("r1", "new path")],
         errors=[2, 3, 5, 15, 17, 21, 29, 30],
         written=True),
    call(8, "attrib", 0x43, "Gets or sets the attributes of a file.",
         in_=[("r0", "path"), ("A", "0 get, 1 set"), ("X", "attributes, to set")],
         out=[("X", "attributes")],
         errors=[1, 2, 3, 5]),
    call(9, "filetime", 0x57, "Gets or sets the time and date of an open file.",
         in_=[("X", "handle"), ("A", "0 get, 1 set"), ("r0", "time, to set"),
              ("r1", "date, to set")],
         out=[("r0", "time"), ("r1", "date")],
         errors=[1, 6]),
    call(10, "ioctl", 0x44, ("The subfunctions are those of MS-DOS 2.0 function 44h. Three are "
          "written. Subfunction 0, device info: r0 = the driver's DEV_ bits for a device, 0 for a "
          "file. `CON` gives $83, `NUL` $84. Subfunction 5, write control data: sends the r1 "
          "bytes at r0 to the block driver of drive X, 0 for the current drive, 1 for A:, and "
          "gives r1 = the bytes the driver took. The SD card driver takes 1 byte: bit 0 set "
          "selects the fast read loop, clear the slow one. The slow loop is the default. "
          "Subfunction 6, input status: r0 = $FF when a read "
          "would give a byte, else 0. A file gives 0 at or past its end. A device asks its "
          "driver: `CON` gives $FF when a key waits, `NUL` gives 0. Any other subfunction gives "
          "error 1."),
         in_=[("A", "subfunction"), ("X", "handle, or for 5 the drive"),
              ("r0", "for 5, the control data"), ("r1", "for 5, its length")],
         out=[("r0", "data"), ("r1", "for 5, the bytes taken")],
         errors=[1, 6, 15],
         written=True),
    call(11, "dup", 0x45, ("Gives the first closed handle to the file of a handle. Both handles "
          "share the position."),
         in_=[("X", "handle")],
         out=[("X", "new handle")],
         errors=[4, 6],
         written=True),
    call(12, "dup2", 0x46, ("Makes a second handle refer to the file of the first, and closes "
          "the second first if it is open. Both handles share the position. A second handle equal "
          "to the first does nothing."),
         in_=[("X", "handle"), ("Y", "second handle")],
         errors=[6],
         written=True),
    call(13, "findfirst", 0x4E, "Finds the first name that matches a pattern with `*` and `?`. "
         "`*` matches any run of characters, dots too, and `?` matches one character. A "
         "pattern that ends in `.` or `.*` also matches a name with no dot. A pattern that "
         "ends in a separator matches every name in that directory. The pattern is up to 32 "
         "characters. Normal files always match; directories, hidden files and system files "
         "match only when their attribute bit is set in A. The volume label never matches.",
         in_=[("r0", "pattern"), ("A", "attributes to include: $02 hidden, $04 system, "
               "$10 directory"), ("r1", "find buffer, 83 bytes")],
         out=[("r1", "find buffer, filled")],
         errors=[2, 3, 15, 21, 30],
         written=True),
    call(14, "findnext", 0x4F, "Finds the next name that matches the pattern of a find buffer.",
         in_=[("r1", "find buffer from findfirst")],
         out=[("r1", "find buffer, filled")],
         errors=[18, 21, 30],
         written=True),
    call(15, "mkdir", 0x39, ("Makes a directory, with its times from the RTC as `create` does. A name that "
          "exists, or a full drive, gives error 5."),
         in_=[("r0", "path")],
         errors=[3, 5, 15, 21, 29, 30],
         written=True),
    call(16, "str_alloc", None, ("Takes a block of A bytes in the program's string heap and "
          "points the descriptor at r0 to its length byte. The text follows the length byte. A "
          "descriptor is 2 bytes in program RAM, or at $A000-$BFFF in the heap's bank. A full heap "
          "is compacted first. Compaction moves strings and rewrites their descriptors: read a "
          "descriptor again after any str_alloc or str_gc. The block of the descriptor's old "
          "string becomes free."),
         in_=[("A", "length"), ("r0", "descriptor address")],
         out=[("A", "the heap's RAM bank"), ("r1", "the length byte's address in that bank")],
         errors=[8, 9],
         written=True),
    call(17, "rmdir", 0x3A, ("Removes an empty directory. One \\ or / at the end of the path "
          "is left out. A directory that holds entries other than . and .. gives error 5, the "
          "current directory of its drive error 16."),
         in_=[("r0", "path")],
         errors=[3, 5, 15, 16, 21, 29, 30],
         written=True),
    call(18, "chdir", 0x3B, "Sets the current directory of a drive.",
         in_=[("r0", "path")],
         errors=[3, 15, 21],
         written=True),
    call(19, "getcwd", 0x47,
         "Gives the current directory of a drive, without the drive letter and the first \\.",
         in_=[("A", "drive: 0 the current drive, 1 A:, 2 B:"), ("r0", "buffer, 256 bytes")],
         out=[("r0", "buffer, filled with a length-prefixed path")],
         errors=[3, 15, 21],
         written=True),
    call(20, "getdrive", 0x19, "Gives the current drive.",
         out=[("A", "drive")],
         written=True),
    call(21, "setdrive", 0x0E, "Sets the current drive.",
         in_=[("A", "drive")],
         out=[("A", "number of drive letters")],
         errors=[15],
         written=True),
    call(22, "diskfree", 0x36, ("Gives the size and free space of a drive. The free clusters "
          "are the count in the FS info sector."),
         in_=[("A", "drive: 0 the current drive, 1 A:, 2 B:")],
         out=[("r0", "sectors per cluster"), ("r1 r2", "free clusters"),
              ("r3", "bytes per sector"), ("r4 r5", "total clusters")],
         errors=[15, 21, 30],
         written=True),
    call(23, "con_line", 0x0A, "Reads a line from the console with editing. Byte 0 of the "
         "buffer holds the most characters it takes, CR included, from 1 to 254. The call "
         "puts the length read, CR not included, in byte 1 and the text after it, ended by "
         "CR. Tab does nothing.",
         in_=[("r0", "buffer")],
         written=True),
    call(24, "con_status", 0x0B, "Tells whether a key is waiting, and which modifier keys "
         "are held. `lib/KEYS.SYI` names the modifier bits.",
         out=[("A", "$FF when a key is waiting, 0 when not"),
              ("X", "modifiers: $01 Shift, $04 Caps Lock on, $40 Alt, $80 Ctrl")],
         written=True),
    call(25, "exec", 0x4B, "Runs a program and returns when it ends. `exitcode` gives its "
         "code. The file starts with its load address, which must be $0801, and the rest loads "
         "at $0801, up to $9EFF. A file that fills $0801-$9EFF stays open for `exec_rest`. A "
         "program that starts with a BASIC line `SYS n` starts at n, any other at $0801. The "
         "program gets the command tail at $0780, in its own memory: cut to 126 characters, and "
         "followed by a CR that the length does not count. `exec` sets `P1$` to `P9$` to the "
         "first 9 words of the tail. A space ends a word. A `\"` turns quoting on and off and is "
         "not part of the word. A word `\"\"` leaves its slot empty, and so do the slots after "
         "the last word. A word with no room in VARBANK leaves its slot and the ones after it "
         "empty. Its handles are copies of the "
         "caller's. `exec` saves the caller's PSP, its zero page, r0 to $7F and $A9 to $FF, and its "
         "pages from $0400 to the page in `PSP_TOP`, $0202, in the highest run of free RAM banks, "
         "and frees the run when the program ends. No free run gives error 8, and so does a fifth "
         "program inside 4. With the byte at $020A, `PSP_CHAIN`, not 0, `exec` clears it and runs the "
         "program in place of the caller: it ends the caller as `exit` does, and the program gets "
         "the handles of the caller's parent and returns to that parent. It saves nothing and takes "
         "no level. It returns to the caller only when the file does not open or is too short. A "
         "later error goes to the parent, as the error of its own `exec`.",
         in_=[("r0", "path"), ("r1", "command tail, length-prefixed")],
         errors=[2, 3, 8, 11, 15, 21, 30],
         written=True),
    call(26, "exit", 0x4C, "Ends the program and returns to its parent. `RTS` from the "
         "program's start is `exit` with code 0. Does not return, except with error 1 when no "
         "program is running. The console gets its screen back: when the program changed VERA's "
         "layer 1, the scale or the window, the screen is as after a reset, with no text. Else "
         "the text, the font and the palette stay.",
         in_=[("A", "exit code")],
         errors=[1],
         written=True),
    call(27, "exitcode", 0x4D, "Gives the exit code of the last program that ended.",
         out=[("A", "exit code"), ("X", "how it ended: 0 exit, 1 break, 2 disk error, 3 keep")],
         written=True),
    call(28, "keep", 0x31, "Ends the program as `exit` does, but keeps its RAM banks and its "
         "IRQ hook. Nothing frees the banks. Does not return, except with error 1 when no "
         "program is running.",
         in_=[("A", "exit code")],
         errors=[1],
         written=True),
    call(29, "bank_alloc", 0x48, "Hands out a run of 8 KB RAM banks that follow each other: "
         "the lowest run that is free. A size of 0 gives the number of free banks and hands out "
         "nothing. The banks belong to the running program, and `exit` frees them. Error 8 "
         "when no run of the size is free.",
         in_=[("A", "size in banks, 0 to count")],
         out=[("A", "the first bank of the run, or the number of free banks")],
         errors=[8],
         written=True),
    call(30, "bank_free", 0x49, "Frees a run of banks from `bank_alloc`. Error 9 when A is not "
         "the first bank of a run of the running program.",
         in_=[("A", "the first bank of the run")],
         errors=[9],
         written=True),
    call(31, "getvect", 0x35, "Gives one of the program's hooks. A high byte of 0 is no hook. "
         "Vectors 1, the break handler, and 2, the disk error handler, give error 1.",
         in_=[("A", "vector: 0 the IRQ hook, 3 the BRK hook")],
         out=[("r0", "address"), ("X", "RAM bank")],
         errors=[1],
         written=True),
    call(32, "setvect", 0x25, "Sets one of the program's hooks. A high byte of 0 takes the hook "
         "away. A hook starts with interrupts masked and the RAM bank that was selected at "
         "`setvect`, and ends with RTS. It may change A, X, Y and the flags. It rests while a "
         "program started with `exec` runs, and ends with its program. Vectors 1 and 2 give "
         "error 1.<br>Vector 0, the IRQ hook: the kernel calls it once a frame, after it counts "
         "the tick. It keeps `r0` to `r15` and VERA's registers as they were, and calls no API "
         "but `ticks`. After `keep`, a hook in banked RAM runs while the running program has none "
         "of its own.<br>Vector 3, the BRK hook: the kernel calls it at a BRK in the program, in "
         "place of the monitor. The kernel takes the hook away first, so it serves one BRK, and a "
         "BRK in it goes to the monitor. It may set itself again. After `TSX` the stack holds, "
         "from `$0103,X` up: the RAM bank, Y, X, the ROM bank, A and P at the BRK, then the "
         "address of the BRK + 2, 2 bytes. RTS goes on at that address with the registers from "
         "those bytes. To go back to the program the hook keeps `r0` to `r15` and calls no API but "
         "`ticks` and `setvect`. A hook that does not go back may call any API, `exit` too, and "
         "clears the interrupt mask with CLI when the program runs on.",
         in_=[("A", "vector: 0 the IRQ hook, 3 the BRK hook"), ("r0", "address")],
         errors=[1],
         written=True),
    call(33, "getdate", 0x2A, "Gives the date from the RTC. The day of the week is worked out "
         "from the date. Error 21 when no RTC answers.",
         out=[("r0", "year, 2000 to 2099"), ("X", "month, 1 to 12"), ("Y", "day, 1 to 31"),
              ("A", "day of the week, 0 Sunday")],
         errors=[21],
         written=True),
    call(34, "setdate", 0x2B, "Sets the date of the RTC. A date that does not exist gives "
         "error 13. It also sets the RTC's weekday and its battery backup bit, VBATEN. "
         "Error 21 when no RTC answers.",
         in_=[("r0", "year, 2000 to 2099"), ("X", "month, 1 to 12"), ("Y", "day, 1 to 31")],
         errors=[13, 21],
         written=True),
    call(35, "gettime", 0x2C, "Gives the time from the RTC. Error 21 when no RTC answers.",
         out=[("X", "hours, 0 to 23"), ("Y", "minutes"), ("A", "seconds")],
         errors=[21],
         written=True),
    call(36, "settime", 0x2D, "Sets the time of the RTC, and starts its oscillator. Error 21 when no "
         "RTC answers.",
         in_=[("X", "hours, 0 to 23"), ("Y", "minutes"), ("A", "seconds")],
         errors=[13, 21],
         written=True),
    call(37, "version", 0x30, "Gives the system version.",
         out=[("A", "major"), ("X", "minor"), ("Y", "patch")],
         written=True),
    call(38, "ticks", None, "Gives the number of VSYNCs since boot.",
         out=[("r0 r1", "ticks")],
         written=True),
    call(39, "errmsg", None, ("Copies the message of an error number to the caller's buffer: "
          "the length byte, then the text. A program in any ROM bank "
          "can read it there. An unknown number gives error 1. Changes r1."),
         in_=[("A", "error number"), ("r0", "buffer, 128 bytes")],
         out=[("r0", "buffer, filled with a length-prefixed message")],
         errors=[1],
         written=True),
    call(40, "con_out", 0x02, "Writes a character to the screen. A handle redirected does not "
         "take it. It obeys CR, LF, BS, TAB, BEL and FF, skips $0F, and obeys these escape "
         "sequences of MS-DOS's ANSI.SYS: `Esc[r;cH` moves the cursor to row r, column c; "
         "`Esc[2J` clears the screen and puts the cursor home; `Esc[K` blanks from the cursor "
         "to the end of the line; `Esc[...m` takes 0 for the color `con_colour` last set, 7 "
         "to swap the foreground and the background, 30 to 37 for the foreground and 40 to 47 "
         "for the background. Rows and columns count from 1. A missing parameter is 0, and 0 "
         "means 1 in `Esc[r;cH`. A row or column past the edge means the last. A sequence "
         "takes up to 4 parameters, each modulo 256. Other sequences do nothing. Esc "
         "then a byte other than `[` shows that byte. `lib/CONS.SYI` names the sequences.",
         in_=[("A", "character")],
         written=True),
    call(41, "con_in", 0x08, "Waits for a key, without echo. An extended key gives two "
         "characters: 0, then its IBM PC BIOS scan code. The scan codes: Up $48, Down $50, Left "
         "$4B, Right $4D, Home $47, End $4F, PgUp $49, PgDn $51, Insert $52, Delete $53, F1 to "
         "F10 $3B to $44, with Shift $54 to $5D, with Ctrl $5E to $67, with Alt $68 to $71. "
         "Alt wins over Ctrl, and Ctrl over Shift. Ctrl+Left $73, Ctrl+Right $74, Ctrl+End $75, "
         "Ctrl+PgDn $76, Ctrl+Home $77, Ctrl+PgUp $84. Alt+1 to Alt+0, Alt+- and Alt+= $78 to "
         "$83. Alt with a letter gives the letter's scan code. Ctrl+2 gives 0, then 3. Ctrl with "
         "a letter, `[`, `\\` or `]` gives $01 to $1D, Ctrl+6 $1E, Ctrl+- $1F. Ctrl with Space "
         "or with a key that gives a control character gives that character. Ctrl with any "
         "other key gives nothing, and so does Alt with a key other than a letter, a digit, - "
         "or =. `lib/KEYS.SYI` names every code.",
         out=[("A", "character")],
         written=True),
    call(42, "con_cursor", None, ("Gets the cursor's row and column with carry set, moves the cursor "
          "with carry clear. The screen has 30 rows and 80 columns. With carry clear, X = $80 or "
          "above leaves the cursor where it is and sets whether it shows: bit 6 set hides it while "
          "a call waits for a key, clear shows it. A program's end shows it again. In SysBAS, "
          "`CURSOR OFF` hides it and `CURSOR ON` shows it."),
         in_=[("carry", "set: get, clear: set"), ("X", "row, to set; $80 or above: the cursor's state"),
              ("Y", "column, to set")],
         out=[("X", "row"), ("Y", "column"), ("r0L", "the screen's rows, on a get"),
              ("r0H", "the screen's columns, on a get")],
         written=True),
    call(43, "str_free", None, ("Frees the string of the descriptor at r0 and sets the "
          "descriptor to 0. A descriptor of 0 does nothing."),
         in_=[("r0", "descriptor address")],
         errors=[9],
         written=True),
    call(44, "str_gc", None, "Compacts the program's string heap.",
         out=[("r0", "free bytes")],
         written=True),
    call(45, "str_heap", None, ("Chooses the program's string heap. The byte at $030A holds the "
          "bank of the shared heap, the machine's last, every program's heap at its start. Any other bank must be one the program took from "
          "`bank_alloc`; it becomes a new, empty heap whose blocks start at r0, and the bytes "
          "from $A00C to r0 are the program's."),
         in_=[("A", "bank: the shared heap's, or one of the program's"), ("r0", "the first block, $A00C or higher; not for the shared heap")],
         errors=[9],
         written=True),
    call(46, "con_colour", None, ("Gets the console color with carry set, sets it with carry clear. "
          "The high nibble is the background and the low nibble the foreground, from VERA's "
          "palette. A new color takes effect for the characters written after the call."),
         in_=[("carry", "set: get, clear: set"), ("A", "color, to set")],
         out=[("A", "color")],
         written=True),
    call(47, "con_break", 0x33, ("Gets the break mode and the break flag with carry set, sets the "
          "mode with carry clear. The mode says what Ctrl+C from the console does: 0 nothing, "
          "it is the character $03; 1 prints ^C and ends the program with exit code 0, and "
          "`exitcode` then gives X = 1; 2 drops the key and sets the flag. A get clears the flag. `exec` "
          "starts each program in mode 1. The console sees Ctrl+C only while a program asks "
          "it for a key."),
         in_=[("carry", "set: get, clear: set"), ("A", "mode, to set: 0 to 2")],
         out=[("A", "mode"), ("X", "flag: 1 when Ctrl+C came in mode 2 since the last get, "
               "else 0")],
         errors=[13],
         written=True),
    call(48, "con_getkey", None, ("Reads a key in one call, extended or not, with carry clear "
          "waiting for it with the cursor blinking, with carry set returning at once. A plain "
          "key gives its character in A and 0 in X. An extended key gives 0 in A and its scan "
          "code in X, the codes of `con_in`. No key gives 0 in both. Y gives the modifiers, as "
          "`con_status` gives them in X."),
         in_=[("carry", "clear: wait, set: return at once")],
         out=[("A", "character, 0 for an extended key or none"),
              ("X", "scan code, 0 for a plain key or none"),
              ("Y", "modifiers: $01 Shift, $04 Caps Lock on, $40 Alt, $80 Ctrl")],
         written=True),
    call(49, "con_edit", None, ("Edits a line from the console, as `con_line` reads one, from "
          "the text in the buffer: byte 1 holds its length, 0 for none, and the text follows "
          "it. The call shows the text first. Enter, Tab or an extended key ends the line. Tab "
          "and the extended key are not echoed, and leave the cursor after the text. The "
          "registers come back as `con_getkey` gives them. With X nonzero, r1 holds the lines "
          "kept: X records of 128 bytes, oldest first, each a length byte, 0 for no line, then "
          "the text. Up shows the line before the one shown and Down the line after it, or an "
          "empty line after the newest. Left, Right, Home and End move the cursor in the text. "
          "Del deletes the character at the cursor. A typed character goes in at the cursor; "
          "Ins changes to overwrite mode, where it takes the place of the one there and the cursor "
          "is a half block, and back. "
          "None of these keys ends the line. Enter keeps the line as the "
          "newest, in place of the oldest, unless it is empty, over 127 characters or the same "
          "as the newest. With carry set, the line the last call returned is still on screen, "
          "the cursor after it: the call clears it and shows the buffer in its place, and Up "
          "goes on from the line shown then. With carry clear the call shows the buffer at the "
          "cursor, in insert mode."),
         in_=[("r0", "buffer"),
              ("r1", "the lines kept, when X is nonzero"),
              ("X", "the records at r1, 0 for none"),
              ("carry", "clear: show the buffer at the cursor, set: in place of the last line")],
         out=[("A", "the key that ended the line: $0D Enter, $09 Tab, 0 an extended key"),
              ("X", "scan code, 0 for Enter and Tab"),
              ("Y", "modifiers: $01 Shift, $04 Caps Lock on, $40 Alt, $80 Ctrl")],
         written=True),
    call(50, "con_screen", None, ("Reads a line from the console with the full-screen editor, "
          "into a buffer as `con_line` fills it. The cursor moves over the whole screen, and Enter "
          "returns the text of the cursor's row without the blanks at its end: from the column "
          "the call started at on the row it started at, from column 0 on any other row. A line "
          "is one row. The keys: the arrows; Ctrl+Left and Ctrl+Right a word; Home the top left "
          "corner; End after the row's text; Ctrl+Home clears the screen; Ctrl+End blanks to the "
          "end of the row; Esc blanks the row; Ins turns insert mode on or off, and a cursor move "
          "turns it off; Del and Backspace delete; Tab moves to the next column of 8, and in "
          "insert mode opens blanks. A Ctrl+C in break mode 2 ends the line with no text. When "
          "handle 0 is a file, the call is `con_line`."),
         in_=[("r0", "buffer")],
         written=True),
    call(51, "bank_call", None, ("Calls the routine at r0 with RAM bank A selected, then selects "
          "the caller's RAM bank again. The routine gets X, and its A, X, Y and carry come back. "
          "The routine may make calls, `bank_call` among them."),
         in_=[("A", "RAM bank"), ("r0", "routine"), ("X", "the routine's X")],
         out=[("A", "the routine's A"), ("X", "the routine's X"), ("Y", "the routine's Y"),
              ("carry", "the routine's carry")],
         written=True),
    call(52, "exec_rest", None, ("Reads the part of the running program's file past $9EFF, "
          "which `exec` leaves open: r1 bytes to r0, from where the last read ended. A buffer at "
          "$A000-$BFFF is in the selected RAM bank. A count of 0 closes the file. The file also "
          "closes when the program ends or calls `exec`. Error 6 when the file is not open."),
         in_=[("r0", "buffer"), ("r1", "count, 0 to close the file")],
         out=[("r1", "the count read, fewer at the end of the file")],
         errors=[6],
         written=True),
    call(53, "absread", None, ("Reads X sectors of a drive's card into memory, as MS-DOS's "
          "INT 25h. The sector numbers count from the card's first sector, the MBR, not from "
          "the volume's. The buffer is in the selected RAM bank and must not run into $9F00 or "
          "past $BFFF. A count of 0 reads nothing."),
         in_=[("A", "drive: 0 A:, 2 C:"), ("X", "count, 0 to 255"), ("r0", "buffer"),
              ("r1 r2", "first sector")],
         errors=[15, 21, 30],
         written=True),
    call(54, "abswrite", None, ("Writes X sectors from memory to a drive's card, as MS-DOS's "
          "INT 26h, with the sector numbers and the buffer of `absread`. The kernel's sector "
          "buffer is written first and read again after. The volume keeps the free count and "
          "the boot sector's fields it read at boot."),
         in_=[("A", "drive: 0 A:, 2 C:"), ("X", "count, 0 to 255"), ("r0", "buffer"),
              ("r1 r2", "first sector")],
         errors=[15, 21, 29, 30],
         written=True),
    call(55, "reg_get", None, ("Copies the value of a key in the settings store, C:\\6502DOS.REG, "
          "to the caller's buffer: the length byte, then up to 255 characters. A key is 1 to 32 "
          "characters with no = and matches in any case. A missing key or store gives error 2; "
          "a store that does not start with its header reads as empty. A key of 0 or more than "
          "32 characters, or with an =, gives error 13. Opens the store on a handle of the "
          "running program."),
         in_=[("r0", "key"), ("r1", "buffer, 256 bytes")],
         out=[("r1", "buffer, filled with the length-prefixed value")],
         errors=[2, 4, 13, 21, 30],
         written=True),
    call(56, "reg_set", None, ("Sets a key in the settings store, C:\\6502DOS.REG, to a value of "
          "up to 255 characters with no $00. An empty value removes the key. A changed key moves "
          "to the end of the store. The call writes the store to C:\\6502DOS.$$$, deletes "
          "C:\\6502DOS.REG and renames the copy; it writes nothing when the store holds the "
          "value already. A key as for `reg_get`; a key or a value that breaks the rules gives "
          "error 13. A full drive gives error 29, and the store is left as it was. Needs two "
          "free handles."),
         in_=[("r0", "key"), ("r1", "value")],
         errors=[4, 5, 13, 21, 29, 30],
         written=True),
    call(57, "db", None, ("The table and index library in ROM bank 5. Runs function Y of "
          "DB_FUNCTIONS with RAM bank A, the table's workspace, selected, then selects the "
          "caller's RAM bank again. A program takes one bank from `bank_alloc` for each open "
          "table. A function not written, or a Y past the last, gives error 1. A function "
          "that needs a table gives error 6 when the bank holds none. `open` gives error 11 "
          "for a file that is not a table. A field past the table's last, a record outside 1 "
          "to the number of records, `get`, `put`, `write` or `flag` with no record current, "
          "text longer than its field, a full table, and a `create` with no fields, a field "
          "of length 0 or a record past 1000 bytes give error 13. A short write gives error "
          "29. A failed `pack` leaves no table. `ix_open` gives error 11 for a file that is "
          "not an index on the table's fields, and error 4 for a fourth index. `ix_create` "
          "gives error 13 for bad key fields or flags, or a key not unique, and error 4 for a "
          "fourth index; a failed build deletes the file. `write` gives error 13 for a key "
          "already in a unique index, and writes nothing, and error 11 when an index lacks the "
          "record's old key. A failed build in `pack` leaves that index and those after it "
          "closed, and its file deleted. `ix_close` "
          "or `ix_order` of a slot with no index gives error 6. `ix_find` in the record "
          "order, or with a key longer than the index's, gives error 13. `close` closes the "
          "indexes. The file calls' errors pass through."),
         in_=[("Y", "function"), ("A", "the table's RAM bank"), ("X r0-r3", "by function")],
         out=[("X r0", "by function")],
         errors=[1, 2, 3, 4, 5, 6, 11, 13, 15, 17, 21, 29, 30],
         written=True),
    call(58, "fp", None, ("The float library in ROM bank 5, MSBASIC's arithmetic. Runs function "
          "Y of FP_FUNCTIONS. A value is MSBASIC's 5-byte float: the exponent, then the "
          "mantissa, high byte first, whose top bit is the sign. A Y past the last gives error "
          "1. An overflow gives error 13."),
         in_=[("Y", "function"), ("X r0-r2", "by function")],
         out=[("A X r0-r2", "by function")],
         errors=[1, 13],
         written=True),
    call(59, "progpath", None, ("Gives the path `exec` ran the program with, as the caller gave "
          "it, cut to 83 characters. It holds a folder only when the caller's path did: a program "
          "found in the current directory may have a bare name. A path that does not start at a "
          "root is relative to the current directory at the program's start."),
         in_=[("r0", "buffer, 84 bytes")],
         out=[("r0", "buffer, filled with a length-prefixed path")],
         written=True),
    call(60, "subst", None, ("Gets a drive's substitution with carry set, sets it with carry "
          "clear. The drive is A:, B: or a letter past the card's. A set with a path makes the "
          "drive a substituted drive whose \\ names that directory; with an empty path it makes "
          "the drive no drive. A set on the current drive gives error 16. A get copies the "
          "directory's path, as `getcwd` gives a path; a drive not substituted gives error 15. "
          "`getcwd` on a substituted drive gives the path below that directory. Host files give "
          "error 1. On a substituted drive, .. in its \\ directory goes above it, `ioctl` and "
          "`absread` are not supported, and `rename` to or from another drive gives error 17."),
         in_=[("carry", "set: get, clear: set"), ("A", "drive: 0 A:, 1 B:"),
              ("r0", "to set: path; to get: buffer, 256 bytes")],
         out=[("r0", "to get: buffer, filled with a length-prefixed path")],
         errors=[1, 3, 15, 16, 21],
         written=True),
    call(61, "vera", None, ("VRAM, the sprites, the palette, the mouse and the game pads, in ROM bank 5. "
          "Runs function Y of VERA_FUNCTIONS. A Y past the last gives error 1. `exit` turns the "
          "mouse off."),
         in_=[("Y", "function"), ("A X r0-r3", "by function")],
         out=[("A X r0 r1", "by function")],
         errors=[1, 5, 6, 21, 30],
         written=True),
    call(62, "gfx", None, ("The bitmap on VERA's layer 0, under the console's text, in ROM bank "
          "5. Runs function Y of GFX_FUNCTIONS. A Y past the last gives error 1. `exit` puts "
          "screen 0 back."),
         in_=[("Y", "function"), ("A r0-r3", "by function")],
         out=[("A r0 r1 r4-r7", "by function")],
         errors=[1],
         written=True),
    call(63, "con_keys", None, ("Tells which game keys are held down. The call reads every key "
          "press and release the keyboard holds. When no key was waiting, the first key read that "
          "gives a character waits for `con_in`, and Ctrl+C there obeys the break mode. The "
          "characters of the keys after it are lost. A key pressed and released between two "
          "calls does not show as held."),
         out=[("A", "keys held: $01 Right, $02 Left, $04 Down, $08 Up, $10 Space, $20 Enter, "
               "$40 Esc, $80 Ctrl"),
              ("X", "modifiers: $01 Shift, $04 Caps Lock on, $40 Alt, $80 Ctrl")],
         written=True),
]

# The functions of call 57, db: (Y, name, in, out, written). The name becomes DB_NAME in asm.
# DB_FUNCTIONS_NOTE heads their table in API.md.
DB_FUNCTIONS_NOTE = ("A buffer in `r0` or `r1` lies in `$0400-$9EFF`. An address given back "
                     "in `r0` is in the table's RAM bank. A function may change `r0` and `r1`.")
DB_FUNCTIONS = [
    (0, "create", "`r0` path<br>`r1` field table, 16 bytes a field<br>`X` fields",
     "none; the table is open, with no records", True),
    (1, "open", "`r0` path", "`r0` records<br>`X` fields", True),
    (2, "close", "none", "none", True),
    (3, "info", "`X` field, 0 for the table",
     "`r0` the field's 16-byte entry, or the table's 16-byte header", True),
    (4, "goto", "`r0` record", "`X` the delete flag", True),
    (5, "get", "`X` field<br>`r0` buffer", "the buffer, filled with the length-prefixed text",
     True),
    (6, "put", "`X` field<br>`r0` length-prefixed text",
     "none; the field takes the text padded with spaces, right-aligned in an `N` field", True),
    (7, "append", "none", ("`r0` the new record, blank and current, `?` in each `L` field; "
                         "the first `write` adds it"), True),
    (8, "write", "none", ("none; the open indexes take the record's keys, and the header the "
                          "records and the date"), True),
    (9, "flag", "`X` 0 recall, 1 delete", "none; `write` writes it", True),
    (10, "pack", "none", ("`r0` records<br>`X` fields; no record is current; the open indexes "
                          "are built again, in their slots, and the order stays"), True),
    (11, "ix_create", "`r0` path<br>`r1` key fields, 4 bytes<br>`X` flags, $01 unique",
     ("`X` the index's slot, 0 to 2; the index is built from every record, opened, and the "
      "order, with no record of it current"), True),
    (12, "ix_open", "`r0` path", "`X` the index's slot, 0 to 2; the order stays", True),
    (13, "ix_close", "`X` slot", "none; the record order follows when it was the order", True),
    (14, "ix_order", "`X` slot, $FF for record order",
     "none; no record of the order is current", True),
    (15, "ix_find", "`r0` length-prefixed key",
     ("`r0` the first record whose key starts with it, or is above it, now current, 0 for "
      "none<br>`X` the delete flag; carry clear when its key starts with it, else error 2"),
     True),
    (16, "ix_first", "none",
     "`r0` the first record of the order, 0 when it has none<br>`X` the delete flag", True),
    (17, "ix_last", "none",
     "`r0` the last record of the order, 0 when it has none<br>`X` the delete flag", True),
    (18, "ix_next", "none",
     ("`r0` the record after the current one, the first when none is current, 0 past the "
      "last<br>`X` the delete flag"), True),
    (19, "ix_prev", "none",
     ("`r0` the record before the current one, the last when none is current, 0 before the "
      "first<br>`X` the delete flag"), True),
    (20, "ix_place", "none",
     "none; the place in the order's index is at the current record, as `ix_next` and "
     "`ix_prev` take it", True),
]

# The functions of call 58, fp: (Y, name, in, out, written). The name becomes FP_NAME in asm.
# FP_FUNCTIONS_NOTE heads their table in API.md.
FP_FUNCTIONS_NOTE = ("`r0` and `r1` point at a value or a length-prefixed text, in low RAM or "
                     "in the RAM bank selected. A function changes `r4` to `r9`.")
FP_FUNCTIONS = [
    (0, "fin", "`r0` text<br>`r1` value",
     ("`r1`'s value: the number that starts the text<br>`X` the characters read, the spaces "
      "before the number included; error 13 when no number starts the text"), True),
    (1, "fout", "`r0` value<br>`r1` buffer, 17 bytes",
     ("the buffer, filled with the value as length-prefixed text, as MSBASIC's `PRINT` gives "
      "it without the space before a value of 0 or more"), True),
    (2, "add", "`r0` value<br>`r1` value", "`r0`'s value: `r0` + `r1`", True),
    (3, "sub", "`r0` value<br>`r1` value", "`r0`'s value: `r0` - `r1`", True),
    (4, "mul", "`r0` value<br>`r1` value", "`r0`'s value: `r0` * `r1`", True),
    (5, "div", "`r0` value<br>`r1` value",
     "`r0`'s value: `r0` / `r1`; error 13 when `r1` is 0", True),
    (6, "cmp", "`r0` value<br>`r1` value",
     "`A` $FF when `r0` is below `r1`, 0 when they are equal, 1 when `r0` is above", True),
    (7, "int", "`r0` value", "`r0`'s value rounded down to a whole number", True),
    (8, "from_long", "`r0` value<br>`r1 r2` signed 32-bit number", "`r0`'s value: the number",
     True),
    (9, "to_long", "`r0` value",
     ("`r1 r2` the value rounded down, as a signed 32-bit number; error 13 at 2^31 or more in "
      "size"), True),
    (10, "fix", "`r0` value<br>`r1` buffer, 13 bytes<br>`X` decimals, 0 to 9",
     ("the buffer, filled with the value rounded to `X` decimals as length-prefixed text: `-` "
      "when it is below 0, the digits, and a point before the decimals; error 13 when the "
      "size times 10^`X` rounds to 2^31 or more"), True),
]

# The functions of call 61, vera: (Y, name, in, out, written). The name becomes VERA_NAME in asm.
VERA_FUNCTIONS_NOTE = ("A VRAM address is 17 bits: bits 0 to 15 in `r0`, bit 16 in `X`, 0 or 1, "
                       "or in `A` where a function says so. A sprite is 0 to 127. "
                       "A function changes VERA's data port 0 address.")
VERA_FUNCTIONS = [
    (0, "vpeek", "`r0` `X` VRAM address", "`A` the byte", True),
    (1, "vpoke", "`r0` `X` VRAM address<br>`A` byte", "none", True),
    (2, "vfill", "`r0` `X` VRAM address<br>`A` byte<br>`r1` count, 0 for none",
     "VRAM: `r1` bytes of `A` from the address", True),
    (3, "vwrite", "`r0` `X` VRAM address<br>`r1` RAM address<br>`r2` count, 0 for none",
     "VRAM: the `r2` bytes of RAM at `r1`, from the address", True),
    (4, "vread", "`r0` `X` VRAM address<br>`r1` RAM address<br>`r2` count, 0 for none",
     "RAM at `r1`: the `r2` bytes of VRAM from the address", True),
    (5, "vload", "`r0` VRAM address, bit 16 in `A`<br>`X` a file's handle<br>`r1` count",
     "`r1` bytes read, 0 at the end of the file; VRAM: the bytes from the address", True),
    (6, "sprset", ("`X` sprite<br>`A` field: 0 depth 0-3, 1 flip (bit 0 across, bit 1 down), "
                   "2 collision mask 0-15, 3 palette offset 0-15, 4 width and 5 height (0 8, "
                   "1 16, 2 32, 3 64 pixels), 6 mode (0 4 bpp, 1 8 bpp)<br>`r0` value"),
     "none; the sprite's other fields stay", True),
    (7, "sprmove", "`X` sprite<br>`r0` x<br>`r1` y", "none", True),
    (8, "sprshape", "`X` sprite<br>`r0` the shape's VRAM address / 32",
     "none; the mode stays", True),
    (9, "sprhits", "none",
     "`A` bits 0 to 3: the collision mask bits of the sprites that collided since the last "
     "`sprclear`", True),
    (10, "sprclear", "none", "none; `sprhits` gives 0", True),
    (11, "palette", "`X` entry<br>`r0` color, $0RGB", "none", True),
    (12, "mouse", ("`A` 0 off, 1 on with the arrow in sprite 0, 2 on with the picture that sprite 0 "
                   "has<br>`r0` width and `r1` height the pointer moves over, 1 to 1024 pixels, 0 "
                   "for the screen's"),
     ("none; the pointer is in the middle, and sprite 0 follows it at each frame; off hides sprite "
      "0; error 21 when there is no mouse. The arrow lies in VRAM at $1F800-$1F87F. The range and "
      "the arrow stay when `gfx` changes the screen, so call it again after that. While the mouse "
      "is on, the keys past 63 presses and releases that no program read are lost"), True),
    (13, "mouseget", "none",
     ("`r0` x<br>`r1` y<br>`A` the buttons held: $01 left, $02 right, $04 middle<br>`X` the "
      "wheel's steps since the last `mouseget`, signed, below 0 away from the user"), True),
    (14, "joyget", "`X` game pad, 1 to 4",
     ("`r0` the buttons held: $0001 Right, $0002 Left, $0004 Down, $0008 Up, $0010 Start, $0020 "
      "Select, $0040 Y, $0080 B, $1000 R, $2000 L, $4000 X, $8000 A; error 21 and `r0` 0 when "
      "there is no such pad. An NES pad has the first 8 only"), True),
]

# The functions of call 62, gfx: (Y, name, in, out, written). The name becomes GFX_NAME in asm.
GFX_FUNCTIONS_NOTE = ("Screen 1 is the console's 80 by 30 text over a 640 by 240 bitmap of 4 "
                      "colors, 2 bits a pixel, at VRAM $00000-$095FF. Screen 2 is 40 by 30 text "
                      "over a 320 by 240 bitmap of 16 colors, 4 bits a pixel, at $00000-$095FF. "
                      "Screen 3 is 40 by 25 text over a 320 by 200 bitmap of 256 colors, a byte a "
                      "pixel, at $00000-$0F9FF, with borders above and below. "
                      "A function changes VERA's data port 0 address.")
GFX_FUNCTIONS = [
    (0, "mode", "`A` screen: 0 the 80 by 30 text alone, 1 to 3 the text over a bitmap",
     "none; the text cleared, the cursor home; screens 1 to 3 clear the bitmap to color 0", True),
    (1, "clear", "`A` color: 0 to 3 on screen 1, 0 to 15 on screen 2, 0 to 255 on screen 3",
     "none; the whole bitmap is the color", True),
    (2, "pset", "`A` color, in the ranges of `clear`<br>`r0` x<br>`r1` y",
     "none; the pixel is the color", True),
    (3, "point", "`r0` x<br>`r1` y", "`A` the pixel's color", True),
    (4, "line", "`A` color, in the ranges of `clear`<br>`r0` x<br>`r1` y<br>`r2` x<br>`r3` y",
     ("none; the pixels from `r0` `r1` to `r2` `r3`, both ends included, are the color; `r0` "
      "`r1` = `r2` `r3`; `r4` to `r7` changed"), True),
    (5, "frame", ("`A` color, in the ranges of `clear`<br>`r0` x<br>`r1` y<br>`r2` x, not below "
                  "`r0`<br>`r3` y, not below `r1`"),
     "none; the edge of the box from `r0` `r1` to `r2` `r3` is the color; `r4` to `r7` changed",
     True),
    (6, "rect", "as `frame`",
     "none; the box from `r0` `r1` to `r2` `r3` is the color; `r4` to `r7` changed", True),
    (7, "circle", ("`A` color, in the ranges of `clear`<br>`r0` x of the center<br>`r1` y of "
                   "the center<br>`r2` the radius, the whole circle on the bitmap"),
     "none; the circle is the color; `r4` to `r7` changed", True),
    (8, "char", ("`A` color, in the ranges of `clear`<br>`r0` x of the top left<br>`r1` y of the "
                 "top left<br>`r2` the character, 0 to 255, the whole 8 by 8 glyph on the bitmap"),
     "`r0` = x + 8; the glyph's set bits are the color, its clear bits keep the bitmap; `r4` to "
     "`r6` changed", True),
]

# The break modes of con_break: (number, name). The name becomes BREAK_NAME in asm.
BREAK_MODES = [
    (0, "OFF"),
    (1, "END"),
    (2, "CATCH"),
]

# Errors: (number, name, message). The numbers and messages are MS-DOS 2.0's. 21, 29 and 30
# are MS-DOS 3.0's numbers for the critical errors drive not ready, write fault and read fault.
# The name becomes ERR_NAME in asm.
ERRORS = [
    (1, "BAD_FUNCTION", "Invalid function"),
    (2, "NOT_FOUND", "File not found"),
    (3, "NO_PATH", "Path not found"),
    (4, "TOO_MANY_FILES", "Too many open files"),
    (5, "ACCESS", "Access denied"),
    (6, "BAD_HANDLE", "Invalid handle"),
    (8, "NO_MEMORY", "Insufficient memory"),
    (9, "BAD_BLOCK", "Invalid memory block"),
    (11, "BAD_FORMAT", "Invalid format"),
    (12, "BAD_ACCESS_CODE", "Invalid access code"),
    (13, "BAD_DATA", "Invalid data"),
    (15, "BAD_DRIVE", "Invalid drive"),
    (16, "CURRENT_DIR", "Attempt to remove the current directory"),
    (17, "NOT_SAME_DEVICE", "Not the same device"),
    (18, "NO_MORE_FILES", "No more files"),
    (21, "NOT_READY", "Drive not ready"),
    (29, "WRITE_FAULT", "Write fault"),
    (30, "READ_FAULT", "Read fault"),
]

# The SysBAS names of the errors whose ERR_NAME runs past pysyb's 16 characters a name part.
# lib/DOS.SYI gets ERR_ and this name; the other errors keep their asm name there.
SYI_ERROR_NAMES = {
    "TOO_MANY_FILES": "TOO_MANY",
    "BAD_ACCESS_CODE": "BAD_ACCESS",
    "NOT_SAME_DEVICE": "NOT_SAME",
    "NO_MORE_FILES": "NO_MORE",
}

# The find buffer of findfirst and findnext, laid out as MS-DOS 2.0's DTA after the search:
# (offset, size, name, field). The name becomes FIND_NAME in asm.
FIND_BUFFER = [
    (0, 41, None, "the search, for findnext"),
    (41, 1, "ATTR", "attributes"),
    (42, 2, "TIME", "time"),
    (44, 2, "DATE", "date"),
    (46, 4, "SIZE", "size"),
    (50, 33, "NAME", "name: a length byte, then up to 32 characters"),
]
