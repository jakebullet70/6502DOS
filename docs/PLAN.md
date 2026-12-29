# 6502DOS — design

Draft 3, 2026-10-14. `docs/HANDOFF.md` gives what is built. Section 13 lists what is still open.

## 1. Goal

- 6502DOS is a replacement ROM operating system for the Commander X16, on the 65C02.
- MS-DOS 2.0 is the model for its ideas: file handles, a device driver chain, a per-program
  header block, a command shell, `CONFIG.SYS`, a start-up script and scripts. The shell's
  language is BASIC (section 8).
- One user, and one program runs at a time. A program can run another and get its exit code.
- The base system is asm, assembled with ca65.
- Everything above the base is written in UXCBASIC.
- No code comes from MS-DOS, FreeDOS. MS-DOS 2.0 is x86 code, so only its design
  carries over.
- 6502DOS is under the MIT licence, in `LICENSE`. Code ported from x16-rom keeps its BSD-2
  licence (section 9).

Where to read MS-DOS 2.0: `github.com/microsoft/MS-DOS`, folder `v2.0`, MIT licence.

## 2. Layers

The layers follow MS-DOS's split into `IO.SYS`, `MSDOS.SYS` and `COMMAND.COM`.

| Layer | Part (MS-DOS part) | Language | Contents |
|---|---|---|---|
| 0 | `IO.SYS` | asm, about 2–4 KB | Reset, vectors, IRQ and NMI entry, the syscall gate, `jsrfar`, bank switching, the built-in drivers' inner loops: SPI and I2C bits, the 512-byte sector copy, the VERA glyph write |
| 1 | `UXDOS.SYS` (`MSDOS.SYS`) | asm first, then UXCBASIC | The system file table, handles, path parsing, drives and current directories, FAT32, the bank allocator, the driver chain, `exec` and `exit` |
| 2 | `SYSINIT`, the shell and the utilities (`COMMAND.COM`) | UXCBASIC from the start | `SYSINIT`, `CMDSHELL`, scripts, the commandlets, `DEBUG` |

- Layer 1 is written in asm until UXCBASIC has the features in section 12. Each part then moves
  to UXCBASIC one at a time, and its tests stay the same.
- `SYSINIT.COM` runs at boot. It reads `CONFIG.SYS`, loads the `DEVICE=` drivers, sets `FILES=`,
  and runs the `SHELL=` program.
- `DEBUG.COM` is the full monitor. The asm monitor in ROM is the bring-up tool.

### What each part is written in

| Part | Language | Needs |
|---|---|---|
| `SYSINIT`, `CMDSHELL`, scripts, the commandlets, `DEBUG` | UXCBASIC | nothing new |
| Path splitting, drive letters, 8.3 names, wildcard matching | UXCBASIC `.UXI` | nothing new |
| The bank allocator: the owner table | UXCBASIC `.UXI` | nothing new: `POKE 0, bank`, then `ContentsAt($A000 + n)` |
| Walking the driver chain and calling a vector | UXCBASIC `.UXI` | nothing new: `SYS P%` takes a variable address |
| FAT32: cluster maths, file sizes, `seek` | UXCBASIC | `LONG`, section 12 item 2 |
| The system file table in bank 0, and the drive table | UXCBASIC | records, item 1, and `DIM ... AT ... BANK`, item 3 |
| The API entries in the jump table | UXCBASIC | `SUB ... REGS`, item 5 |
| Layer 1 in ROM | UXCBASIC | ROM-able output, item 6 |
| Loadable drivers that the kernel calls | UXCBASIC | items 4 and 5 |
| The `exec` and `exit` swap | UXCBASIC | item 6. The code must lie outside `$0801–$9EFF`, the range it swaps. |
| Reset, the vectors, IRQ and NMI entry, the gate, `jsrfar`, bank switching | asm | |
| The SPI and I2C bits, the 512-byte sector copy, the VERA glyph write | asm | |
| The copy loop of `xms_move` | asm | |
| Code that runs inside an IRQ: the keyboard scan, the tick | asm | |

- Code that runs inside an IRQ stays asm. A UXCBASIC `SUB` is not re-entrant.
- Compiled UXCBASIC is larger than asm. Layer 1 in UXCBASIC spans more than one 16 KB ROM bank,
  and its calls between banks go through `jsrfar`.

### `DOS.UXI`

The UXCBASIC library is the folder `lib/`. Each file holds one namespace of the same name. A
`BIND` renames a built-in into its namespace.

| File | Namespace | Holds |
|---|---|---|
| `lib/DOS.UXI` | `DOS` | one `SUB` or `FUNCTION` for each API call in section 4; the whole-file routines `EXISTS`, `SIZE` and `COPY` |
| `lib/HEAP.UXI` | `HEAP` | the string heap calls and the system descriptors; include it after `DOS.UXI` |
| `lib/KEYS.UXI` | `KEYS` | the characters and scan codes the console gives for keys, the modifier bits of `con_status`, and `BIND`s of `GETKEY`, `GETEXTKEY`, `WAITKEY` and `KEYMODS`: `KEYS.SCAN_UP`, `KEYS.MOD_CTRL` |
| `lib/CONS.UXI` | `CONS` | the escape sequences the console obeys, as string constants with plain names (`CONS.CSI$`, `CONS.REVERSE$`, `CONS.RED$`, `CONS.ON_WHITE$`, `CONS.CLEAR_EOL$`); `BIND`s of `PRINT`, `INPUT`, `LINPUT`, `POS`, `NEWLINE` for `PRINT`, and `CLS$` for `CLEAR_SCREEN$`; `CLS`, `LOCATE`, `PRINTAT`, `PRINT_BOOL`, `SCREEN_ROWS`, `SCREEN_COLS`, `LAST_ROW` |
| `lib/STR.UXI` | `STR` | a `BIND` of each string built-in; `INSTR_REV`, `PADL`, `PADR` |
| `lib/DB.UXI` | `DB` | tables and indexes through call 57, `db` (`docs/DB.PLAN.md`); include it after `DOS.UXI` |
| `lib/FLOAT.UXI` | `FP` | MSBASIC's 5-byte float through call 58, `fp`: text, the four operations, compare, floor, LONGs; include it after `DOS.UXI` |
| `lib/BANK.UXI` | `BANK` | the RAM bank calls: `ALLOC`, `FREE`, `FREE_COUNT`, `USE`, `CURRENT`, `GET_BYTE`, `PUT_BYTE`, `FAR_CALL`; include it after `DOS.UXI` |
| `lib/INI.UXI` | `INI` | `READ_KEY$` and `WRITE_KEY` of the settings file `C:\6502DOS.INI`, text in `[NAME]` sections of `KEY=VALUE` lines; include it after `DOS.UXI` |
| `lib/VERA.UXI` | `VERA` | direct reads and writes of the text screen in VERA, a stack of saved screen boxes in VRAM, call 61's VRAM, sprite and palette functions, and call 62's screens and drawing; it runs from region 3 |
| `lib/GUI.UXI` | `GUI` | GUI Forms, the text-mode user interface: forms, fields, buttons, menus, dialogs, lists; it runs from regions 1 to 4; include `KEYS.UXI` and `VERA.UXI` first |
| `lib/PICKFILE.UXI` | `GUI` | `GUI.PICKFILE`, a dialog that picks a file, after MS-DOS EDIT's Open dialog, and `GUI.PICKMANAGE`, the same with the keys of a file manager; include `KEYS.UXI`, `DOS.UXI`, `BANK.UXI`, `VERA.UXI` and `GUI.UXI` first |

- Every UXCBASIC program in 6502DOS calls the API through `DOS.UXI`. Each call goes to the
  6502DOS jump table through `SYS`.
- `tools/genapi.py` writes the `API_` constants of `DOS.UXI`, one for each call's entry,
  between two marker lines. The rest of the file is written by hand.
- `DOS.STOP_KEY(mode)` sets the mode of the STOP key, Ctrl+C, with call 47. The modes are the
  members of `ENUM STOP`: `DOS.STOP.OFF` 0, `DOS.STOP.ENDS` 1, `DOS.STOP.CATCH` 2.
  `DOS.STOP_PRESSED()` gives 1 when Ctrl+C was pressed in `CATCH`, and clears the flag.
- `CONS.PRINTAT(row, column, text, color)` prints `text` at `row` and `column` and leaves the
  cursor after it. `text` is `AS CONST`, so a literal is not copied. `color` is the background
  times 16 plus the foreground, 0 by default. A color other than 0 prints the text in that color
  through call 46, then puts the console color back. 0 prints in the console color.
- `CONS.CLS()` prints `CONS.CLEAR_SCREEN$`: it clears the screen and puts the cursor home.
- A constant or a `BIND` adds no bytes to a program. pyuxc leaves out each `SUB` and `FUNCTION`
  that the program does not call.
- A program holds at most 64 `BIND`s (`K_ALIASES` in pyuxc). `CONS.UXI` takes 6, `KEYS.UXI` 4
  and `STR.UXI` 11.

## 3. Memory map

`src/asm/mem.inc` defines these addresses for asm.

| Range | Use |
|---|---|
| `$00` | RAM bank select (hardware) |
| `$01` | ROM bank select (hardware) |
| `$02–$21` | `r0–r15`, the API registers, laid out as in the stock KERNAL |
| `$22–$7F` | the program. The UXCBASIC runtime uses `$22–$4F`, and `$50–$7F` is free |
| `$80–$A8` | the kernel (Kernel zero page, below) |
| `$A9–$FF` | the program |
| `$0100–$01FF` | 6502 stack |
| `$0200–$027F` | the PSP of the running program (section 7) |
| `$0280–$02F7` | kernel variables: the state of the console, the hooks, `exec` and the string heaps, 95 bytes in use |
| `$02F8–$02FF` | the request of a block driver's input command (section 6) |
| `$0300–$0309` | free |
| `$030A` | `SHARED_HEAP`: the RAM bank of VARBANK (String heaps, below) |
| `$030B` | the bell's volume |
| `$030C–$030F` | the A, X, Y and P bytes of UXCBASIC's `SYS` |
| `$0310–$033F` | the gate code |
| `$0340–$03FF` | the call entries, 3 bytes each: room for 64 calls |
| `$0400–$07FF` | the program. `exec` writes the command tail at `$0780` and the byte at `$0701` before the start (section 7) |
| `$0801–$9EFF` | the program |
| `$9F00–$9FFF` | I/O: VIAs, VERA, YM2151 |
| `$A000–$BFFF` bank 0 | kernel tables: the system file table at `$A000`, the FAT32 library's variables at `$A100–$A7FF`, the keyboard queue at `$A800–$A80A`, the keycode ring at `$A80B–$A84F` and the mouse at `$A850–$A863` (section 6), the library's sector buffer at `$A900–$AAFF`, `rename`'s new path at `$AB00–$ABFF`, the bank owner table at `$AC00–$ACFF` (Banked RAM, below), the FAT32 library's 16 contexts at `$AD00–$AEFF`, the library's FAT sector buffer at `$B800–$B9FF`, the monitor's input line at `$BA00` and its output line at `$BA80`, and at `$BB00–$BFFF` the drive table, the variables and file buffers of `reg_get` and `reg_set`, and the monitor's variables, `$BB00–$BCFC` in use |
| `$A000–$BFFF` the last bank | VARBANK, the shared string heap (String heaps, below) |
| `$A000–$BFFF` the other banks | handed out by `bank_alloc`: `exec`'s saves (section 7) and the programs' banks |
| `$C000–$FFFF` ROM bank 0 | kernel core and the vectors. `$FFCF` and `$FFD2` jump to `con_in` and `con_out`, and `$FFF6–$FFF9` hold `MIST` (section 10) |
| `$C000–$FFFF` ROM bank 1 | the FAT32 library, the kernel's file calls on it, and its glue to the SD driver |
| `$C000–$FFFF` ROM bank 2 | MSBASIC, started by `BASIC.COM` |
| `$C000–$FFFF` ROM banks 3 and 4 | the UXCBASIC program in `src/bank3`, the shell `ROMSHELL`, started by its `.COM` stub |
| `$C000–$FFFF` ROM bank 5 | the DB library, call 57, MSBASIC's float, call 58, call 61, `vera`, call 62, `gfx`, the font, and the setup of the screen |
| `$C000–$FFFF` ROM banks 6 to 8 | the UXCBASIC program in `src/bank6`, `DB`, started by `XBASE.COM` |
| `$C000–$FFFF` ROM banks 9 and up | not in the image yet |

The ROM image holds banks 0 to 8: 9 banks, 147456 bytes.

VRAM:

| Range | Use |
|---|---|
| `$00000–$095FF` | the bitmap of layer 0 on screens 1 and 2 (call 62) |
| `$00000–$0F9FF` | the bitmap of layer 0 on screen 3 |
| `$00000`, or past the bitmap, to `$0FFFF` | `VERA.UXI`'s stack of saved screen boxes |
| `$10000–$13FFF` | the text map of layer 1: 64 rows of 128 cells, each a character and a color byte |
| `$1F000–$1F7FF` | the CP437 font |
| `$1F800–$1F87F` | the arrow of the mouse, once `vera`'s function `mouse` shows it |
| `$1FA00–$1FBFF` | the palette |
| `$1FC00–$1FFFF` | the sprite attributes: 128 sprites of 8 bytes |

- Kernel zero page: `src/asm/rom.cfg` lays it out. `$80–$90` lives from one call to the next: the
  low byte of the VSYNC count at `$80`, which `SI.COM` reads, the gate, the console and the FAT32
  library's buffer pointer. `$91–$A8` is call-scoped: segments of routines that never call each
  other share its bytes.
- Trap: a value in a call-scoped segment does not survive a call into a segment at the same
  address. All 41 bytes are taken, so a new variable goes to `KERNELRAM` or RAM bank 0.
- Trap: a routine with variables in `BANK0RAM` runs with RAM bank 0 selected. It selects the
  caller's bank to read or write the caller's buffer.
- The kernel leaves `$22–$7F`, `$A9–$FF` and `$0400–$07FF` alone, but for the two writes of `exec`
  and its copies of a parent.
- Trap: code in ROM that writes `$01` fetches its next instruction from the new bank. Every
  change of ROM bank goes through the gate at `$0310`.
- `FARCALL target` (`src/asm/far.inc`) calls a routine in another ROM bank: 6 bytes a call,
  about 140 cycles. A, X, Y and carry pass both ways. Each bank has its own `jsrfar`, which
  ends in the gate's tail: `jsrfar` in bank 0, `jsrfar1` in bank 1.
- Trap: an interrupt's vector pull selects ROM bank 0, but `$01` reads the interrupted bank
  until code writes it. Each bank holds the same IRQ entry and exit at `$FFA0`: the entry
  saves A and the bank and selects bank 0, the exit selects the saved bank and returns. A BRK
  drops the bank and goes to the monitor in bank 0.
- Trap: the kernel runs in ROM bank 0 or 1, so an address it gets in `$C000–$FFFF` reads
  that bank. A program in another ROM bank passes the kernel no pointer into its own code, and
  its IRQ hook cannot lie in that bank. A UXCBASIC program there uses `#DATA`, which copies its
  string literals to RAM.
- Trap: UXCBASIC's `SYS` loads A, X, Y and P from `$030C–$030F` and stores them back. The gate
  and the vectors must not use those four bytes.
- Trap: `$01` reads back as noise until code writes it. Reset writes 0 to it before the gate
  saves it.
- The system file table, `$A000–$A0FF` in bank 0, has 16 entries of 16 bytes (`SFT_COUNT`,
  `SFT_SIZE`). Entry 0 is `CON`, so at most 15 files are open at once. An entry holds the
  number of handles that refer to it, the access mode and the driver's address. A file's entry
  also holds its context in the FAT32 library, its position and its size. The library has 16
  contexts of 32 bytes, one for each entry, at `$AD00–$AEFF` (`FAT32_CONTEXT_RAM`).

### Banked RAM

A program takes banked RAM from the bank allocator, `src/asm/banks.s`, in runs of 8 KB banks
that it selects itself.

- `BANK_OWNER`, `$AC00–$ACFF` in bank 0, holds a byte for each RAM bank: 0 when free, `$FF` for
  a system bank, `$FE` (`BANK_KEPT`) for a bank of a program that ended with `keep`, else the
  exec depth of the program that took it plus 1. Bit 7 marks the first bank of a run.
- Nothing frees a `BANK_KEPT` bank. `bank_free` of one gives error 9.
- The system banks are bank 0, VARBANK and the banks the machine lacks. VARBANK is the machine's
  last bank: 63, 127 or 255. When the calls go to x16emu's host files, the bank before it is a
  system bank too, for the searches and the listing window of `hostfs.inc`.
- Reset's `bank_init` finds whether the machine has 64, 128 or 256 banks. Bank 64, then bank
  128, is missing when a byte written to it reads back wrong or lands in bank 0. x16emu has 64
  banks, so 62 are free at boot.
- `bank_alloc`, call 29, takes a size in banks in A. It hands out the lowest run of that many
  free banks that follow each other, and gives the run's first bank in A. No such run gives
  error 8.
- `bank_alloc` with a size of 0 gives the number of free banks in A and hands out nothing.
- `bank_free`, call 30, frees the run whose first bank is in A. A bank that is not the first
  bank of a run of the running program gives error 9.
- The program selects a bank by writing `$00`.
- The kernel's calls keep `$00`. A call reads and writes the caller's buffers with the
  caller's bank selected, so a path or a buffer may lie at `$A000–$BFFF`.
- `bank_call`, call 51, calls the routine at `r0` with RAM bank A selected, then selects the
  caller's bank again. X goes in; A, X, Y and carry come back. UXCBASIC's
  `#REGION_SLOT` runs code from RAM banks through it.
- `lib/BANK.UXI` names the bank calls for UXCBASIC: `BANK.ALLOC`, `FREE`, `FREE_COUNT`, `USE`,
  `CURRENT`, `GET_BYTE`, `PUT_BYTE`, `FAR_CALL`.
- `exit` frees each bank whose owner is the ending program's exec depth plus 1. The scan of 256
  bytes takes about 4400 cycles.
- `exec`'s saves take the highest run of free banks, with `bank_top` (section 7). A program's banks
  are the lowest free ones. The free banks then follow each other from bank 1 when a program starts,
  unless a program that ran it, or one that ended with `keep`, holds some.
- A program that takes all the free banks without `bank_alloc` checks them first: `bank_alloc` with
  a size of 0 gives n, and `bank_alloc` with a size of n gives bank 1 when banks 1 to n are free.

Extended memory blocks are not written. A program is to reach them through a copy call. They
follow XMS, the interface of MS-DOS's `HIMEM.SYS`.

- A block is a chain of banks under one handle. `xms_alloc` takes a size in banks in A and
  gives the handle in A. `xms_free` gives back the block whose handle is in A.
- The handle is the number of the block's first bank. Handle 0 means main RAM, where an offset
  is an address. Bank 0 is the kernel's, so no block has handle 0.
- A second table of 256 bytes in bank 0 holds the next bank in each chain, 0 for the last. The
  owner byte marks the block's first bank as it marks a run's. The banks of a block need not be
  contiguous, so any free bank serves.
- An offset into a block is 21 bits: 256 banks of 8 KB is 2 MB. The bank of offset `n` is
  `n >> 13` steps along the chain from the handle, at address `$A000 + (n AND $1FFF)`.
  `xms_move` keeps the bank and step of its last walk and starts the next walk from there when
  it can.
- `xms_move` takes in `r0` the address of a move record in main RAM:

  | Offset | Size | Field |
  |---|---|---|
  | 0 | 4 | the length in bytes |
  | 4 | 1 | the source handle |
  | 5 | 4 | the source offset |
  | 9 | 1 | the destination handle |
  | 10 | 4 | the destination offset |

- `xms_move` copies in runs that end at the end of a bank on either side. Its loop is
  `LDA (src),Y`, `STA (dst),Y`, `INY`, `BNE`: 16 cycles a byte, about 16 ms for 8 KB at 8 MHz.
  A load from a selected bank, `LDA (zp),Y`, takes 5 cycles.
- `xms_move` restores the RAM bank the caller had selected.
- `xms_alloc` with a size of 0 gives the number of free banks in A and allocates nothing.
- Errors: `xms_alloc` with too few free banks gives error 8. A handle that is not the first
  bank of a block, or a length that runs past the end of a block, gives error 9.
- `exit` frees a program's blocks with its other banks.
- Data that fits in one bank is faster in a bank from `bank_alloc`. A block suits data larger
  than 8 KB read in pieces: a whole file, a RAM disk.

### String heaps

A string heap is one RAM bank of strings with garbage collection, in `src/asm/strings.s`. The
calls are `str_alloc`, `str_free`, `str_gc` and `str_heap` (section 4). Heaps hold strings
only; numbers stay at fixed addresses in the program.

- VARBANK, the machine's last bank, is the shared heap: the system's, and every program's at its
  start. The byte `SHARED_HEAP` at `$030A` holds its number. A program should take a bank of its own
  with `str_heap`.
- Trap: a program built with a `HEAP.UXI` that has the constant `VARBANK` looks for `P1$` to `P9$`
  and `PATH$` in bank 11. It must be built again.
- `str_heap` takes VARBANK, or a bank of a run the program took from `bank_alloc`. Any other
  bank gives error 9.
- A heap's bank starts with a header:

  | Address | Size | Field |
  |---|---|---|
  | `$A000` | 2 | the bump pointer: the address of the next block |
  | `$A002` | 10 | the floors: a word for each exec depth, 0 to 4, the lowest block GC moves |
  | `$A00C` | 64 | VARBANK only: 32 system descriptors |

  Blocks follow, from `$A04C` in VARBANK. In a program's own bank they start at the address
  `str_heap` gives; the bytes from `$A00C` up to it are the program's.
- A block is the owner, 2 bytes, the length, 1 byte, then the text. The owner is the address of
  the block's descriptor, 0 for a free block.
- A descriptor is 2 bytes holding the address of its block's length byte, so it points at a
  length-prefixed string. It lies in program RAM, from `$0002`, or at `$A000–$BFFF` in the
  heap's own bank. 0 means no string.
- A block is live while its descriptor points back at it. `str_alloc` on a descriptor that
  holds a string makes the old block dead, so a reassign needs no `str_free` first.
- `str_alloc` takes a block at the bump pointer. When the heap is full it runs GC once, then
  gives error 8.
- GC is one pass from the floor of the current exec depth to the bump pointer. Each live block
  slides down over the dead ones, and its descriptor follows. A block with no dead block below
  it does not move. A byte moved costs 18 cycles.
- `exec` sets the child's floor in VARBANK to the bump pointer, so the child's GC never moves
  its parents' blocks. Their descriptors are in the save banks while the child runs.
- `exit` drops the child's blocks in VARBANK whose owner is below `$A000`, then runs GC from the
  child's floor. A block whose descriptor is a system descriptor stays: that is how a program
  leaves a string for the system.
- `keep` treats VARBANK as `exit` does: the parent's copy-back overwrites the TSR's descriptors.
  A TSR's strings go in its own bank, descriptors included.
- `PSP_HEAP`, byte `$01` of the PSP, holds the bank of the running program's heap. Boot and
  `exec` set it to VARBANK.
- VARBANK's system descriptors 0 to 8 are the slots `P1$` to `P9$`, 9 is `PATH$`, 10 is
  `PROMPT$`, 11 is `EDITOR$`, 12 holds the shell's `BIND` aliases, 13 is `TEMP$`, and 14 to 31
  are unused. Their addresses are constants in
  `lib/HEAP.UXI`: descriptor n is at `$A00C + 2n`.
- `HEAP.UXI`'s `SYS_STRINGS_GET(slot)` reads system descriptor `slot`, 0 to 31, and
  `SYS_STRINGS_SET(slot, text)` sets it. Each sets `PSP_HEAP` to VARBANK for the call and
  restores it.
- Trap: `STR_GET` and `STR_SET` use the bank in `PSP_HEAP`. After a `STR_HEAP` to another bank
  they miss the system descriptors; `SYS_STRINGS_GET` and `SYS_STRINGS_SET` do not.
- Trap: GC moves strings, and a `str_alloc` may run GC. A caller that holds a heap address
  across `str_alloc` or `str_gc` reads the descriptor again after the call.
- Trap: the calls select the heap's bank and restore the caller's. A program reading a string
  selects the bank `str_alloc` gave in A.
- Trap: x16emu fills banked RAM with random bytes at power-on. A heap's free space holds
  noise.
- `exit` frees a program's own heap bank with its other banks.
- Trap: a program that frees its heap's bank with `bank_free` keeps `PSP_HEAP` on that bank
  until it ends. Call `str_heap` with VARBANK first.

## 4. The API

- One source file, `tools/api.py`, lists every call: its number, registers in, registers out,
  errors, and the MS-DOS 2.0 function it matches. `tools/genapi.py` writes from it
  `build/gen/api.inc` (the call and error numbers), `build/gen/api.s` (the routine table and the
  error messages) and `docs/API.md`, the reference for each call's registers.
- The call entries are in RAM from `$0340`, 3 bytes each: a program makes call `n` with
  `JSR $0340 + 3n`. Every entry is `JSR` to the gate. The gate finds `n` from its return address,
  selects ROM bank 0, reads the call's routine and ROM bank from `api_table`, calls the routine
  and restores the caller's ROM bank. A program never writes `$01`.
- MS-DOS has one entry, `INT 21h`, with the function number in `AH`. 6502DOS has one jump table
  entry for each call instead.
- Arguments go in A, X, Y and `r0–r15`. A call keeps `r0–r15`, except its outputs.
- On error the call returns with carry set and the error number in A. On success carry is clear.
  This is MS-DOS 2.0's convention for its handle calls.
- A string argument is a pointer in `r0` to a length-prefixed string.

Calls, with the MS-DOS 2.0 function each matches:

| Call | MS-DOS | Does |
|---|---|---|
| `create` | 3Ch | creates or empties a file and gives a handle |
| `open`, `close` | 3Dh, 3Eh | open a path and give a handle; close a handle |
| `read`, `write` | 3Fh, 40h | move bytes between a handle and memory |
| `seek` | 42h | moves the position of a handle |
| `delete`, `rename` | 41h, 56h | change a directory entry |
| `attrib`, `filetime` | 43h, 57h | get or set a file's attributes and time |
| `ioctl` | 44h | a device request, and whether a handle is a device or a file |
| `dup`, `dup2` | 45h, 46h | copy a handle, for redirection |
| `findfirst`, `findnext` | 4Eh, 4Fh | list the names that match a wildcard pattern |
| `mkdir`, `rmdir`, `chdir`, `getcwd` | 39h, 3Ah, 3Bh, 47h | directories |
| `getdrive`, `setdrive`, `diskfree` | 19h, 0Eh, 36h | the current drive and its free space |
| `con_line` | 0Ah | reads a line from the console with editing; Tab does nothing |
| `con_edit` | none; 0Ah with a template | edits the line kept in the buffer, recalls the lines kept at r1 with Up and Down, moves the cursor in the line, and ends on Enter, Tab or an extended key |
| `con_status` | 0Bh | whether a key is waiting |
| `con_screen` | none | reads a line with the full-screen editor |
| `con_out`, `con_in` | 02h, 08h | write a character; wait for a key, with no echo |
| `con_getkey` | none | reads a key in one call, extended or not, waiting or not, with the modifiers |
| `con_cursor` | none; BIOS 10h, 02h and 03h | get or set the cursor's row and column; a get also gives the screen's rows and columns |
| `con_colour` | none | get or set the console color (section 6) |
| `con_break` | 33h | get or set the mode of the STOP key, and read the break flag (section 7) |
| `exec` | 4Bh | runs a program |
| `exit`, `exitcode` | 4Ch, 4Dh | ends a program with a code; gives the last child's code |
| `keep` | 31h | ends a program and keeps its banks: a TSR |
| `bank_alloc`, `bank_free` | 48h, 49h | hand out and free runs of 8 KB RAM banks; count the free banks (section 3) |
| `bank_call` | none | calls a routine with a RAM bank selected (section 3) |
| `xms_alloc`, `xms_free`, `xms_move` | none; XMS 09h, 0Ah, 0Bh | extended memory blocks (section 3) |
| `str_alloc`, `str_free`, `str_gc`, `str_heap` | none | string heaps with garbage collection (section 3) |
| `getvect`, `setvect` | 35h, 25h | the IRQ hook and the BRK hook (section 7) |
| `getdate`, `setdate`, `gettime`, `settime` | 2Ah–2Dh | the RTC |
| `version` | 30h | the system version |
| `ticks` | none | the VSYNC counter |
| `errmsg` | none | copies the text of an error number to a 128-byte buffer |
| `exec_rest` | none | reads the part of the running program's file past `$9EFF` (section 7) |
| `reg_get`, `reg_set` | none; Windows 3 `GetProfileString`, `WriteProfileString` | read and set a key of the settings store `C:\6502DOS.REG` |

Errors use MS-DOS 2.0's numbers:

| Number | Error |
|---|---|
| 1 | invalid function |
| 2 | file not found |
| 3 | path not found |
| 4 | too many open files |
| 5 | access denied |
| 6 | invalid handle |
| 8 | insufficient memory |
| 9 | invalid memory block |
| 11 | invalid format |
| 12 | invalid access code |
| 13 | invalid data |
| 15 | invalid drive |
| 16 | attempt to remove the current directory |
| 17 | not the same device |
| 18 | no more files |

## 5. Files, drives and handles

- A path is a drive letter, a directory path and a name: `C:\GAMES\TREK.COM`.
- Each drive has its own current directory. The kernel keeps the current drive.
- A character device has a name with no drive: `CON`, `NUL`, `CLOCK$`. The name works in any
  directory, as in MS-DOS.
- The kernel takes `\` (`$5C` in CP437) and `/` (`$2F`) as path separators. A path the kernel
  gives back, as from `getcwd`, uses `\`.
- Wildcards `*` and `?` work in `findfirst`, `DIR`, `DEL` and `COPY`, by Windows rules. `*`
  matches any run of characters, dots too, and `?` one character. A pattern that ends in `.`
  or `.*` also matches a name with no dot. `*` matches every name, and `*.` the names with no
  dot.
- A wildcard in a directory part of a path gives error 3. A pattern over 32 characters gives
  error 2.
- A name is up to 32 characters, and a path up to 255, the most its length byte holds. FAT32
  keeps a long name in entries of 13 characters, so 32 characters take 3 entries. The find
  buffer's name field holds 32 characters.
- A name keeps the case it was made with. A look-up takes `A` to `Z` and `a` to `z` as the
  same.
- Every name also has an 8.3 alias, which works wherever the name does. A name the kernel
  makes that fits 8.3 is its own alias, in capitals. Any other gets an alias of hex digits
  and `~`.
  - A search for an alias gives the long name. A pattern with `*` or `?` is compared with the long
    name only.
  - A create that names a file by its alias empties the file and leaves both its names.
- A name over 32 characters, made on another system, shows as its alias in every call. A create
  that names such a file makes the alias its name, and the long name is lost.
- Create, mkdir and the new name of rename give error 3 for a name part over 32 characters,
  a blank name, a name of dots only, or a name with `*` or `?`. Delete and the old name of
  rename give error 2 for the last three.
- chdir gives error 3 for a directory whose path would pass 254 characters, so getcwd always
  fits.
- rmdir of a read-only directory gives error 5. rename of a directory into another directory
  gives error 5.
- rmdir leaves out one `\` or `/` at the end of the path: `rmdir` of `UTILS\` removes `UTILS`.
- Each unit of a block driver gets the next drive letter from `C:`. The SD card is `C:`, and
  `C:` is the current drive at boot. There are 4 drive letters, `A:` to `D:`. The FAT32
  library serves one volume, `C:`.
- A path with no drive is on the current drive. A path that starts with a separator starts at
  the root directory, any other at the drive's current directory.
- Each drive's DPB keeps the first cluster of its current directory, 0 for the root. `getcwd`
  finds the names through the `..` entries up to the root, long names included, so no path
  text is kept.
- `.` and `..` are the entries a FAT directory holds. The root directory has none; there both
  name the root, as in Unix, in every call. A search for files finds neither, so `open` of
  `..` in the root gives error 2.
- The system file table in bank 0 holds every open file. Each program's PSP holds its own table
  of 20 handles, each the number of a system file table entry.
- Handles 0, 1 and 2 are stdin, stdout and stderr. A child gets copies of its parent's handles, so
  redirection set up by `CMDSHELL` passes to the program it runs.

## 6. Drivers

Drivers follow MS-DOS 2.0's device drivers.

- Each driver starts with a header:

  | Offset | Size | Field |
  |---|---|---|
  | 0 | 2 | the address of the next driver in the chain, or `$FFFF` for the last |
  | 2 | 1 | attribute bits: `$80` character device, `$40` IOCTL, `$08` clock, `$04` `NUL`, `$02` standard output, `$01` standard input |
  | 3 | 1 | the ABI version, 1 |
  | 4 | 1 | the number of vectors |
  | 5 | 8 | a character device's name, padded with spaces, or a block device's number of units |
  | 13 | 2 each | the vectors |
- MS-DOS calls a driver through a strategy entry and an interrupt entry with a request packet.
  6502DOS calls a vector from the table instead, with the arguments in registers.
- Vector slot `n` is MS-DOS 2.0's driver command `n`:

  | Slot | Command |
  |---|---|
  | 0 | init |
  | 1 | media check |
  | 2 | build BPB |
  | 3 | IOCTL input |
  | 4 | input |
  | 5 | non-destructive input |
  | 6 | input status |
  | 7 | input flush |
  | 8 | output |
  | 9 | output with verify |
  | 10 | output status |
  | 11 | output flush |
  | 12 | IOCTL output |

- A vector of 0, or a slot past the number of vectors, means the driver lacks that command.
  The kernel then returns error 1.
- Input and output take the buffer in `r0` and the count in `r1`, and return the bytes moved in
  `r1`.
- `ioctl` subfunction 0 returns a device's attribute byte in `r0`, and 0 for a file. `CON`
  gives `$83`, `NUL` `$84`.
- `NUL` is the head of the chain. A driver loaded by `DEVICE=` in `CONFIG.SYS` joins the chain
  after it, so it replaces a built-in driver of the same name.
- A block driver only reads and writes 512-byte sectors. The kernel holds the FAT code, as
  MS-DOS does: x16-rom's FAT32 library, in ROM bank 1. Each unit of a block driver gets the
  next drive letter.
- A block driver has `DEV_CHAR` clear and holds its number of units in the name field. Its
  input and output commands take a request at `$02F8`: the unit, the number of sectors, the
  buffer, and the first sector in 4 bytes. They return carry set and A = the error on a fault.
- The library's glue, `src/asm/fat32glue.s`, fills the request for each sector the library
  reads or writes: unit 0, one sector, the library's sector buffer. It calls the SD card
  driver's input and output by `FARCALL`.
- The library mounts `C:` when a call first takes a context: it reads the partition table,
  takes the first partition of type `$0B` or `$0C`, and reads its FAT32 boot sector. The
  volume needs 2 FATs. A drive with no card or no FAT32 gives error 21, drive not ready, at
  that call.
- Media check and build BPB are not used yet, so a card changed after the mount is not seen.
- The library's sector buffer at `$A900` in RAM bank 0 keeps the last sector read, and a read
  of the same sector does not reach the driver.
- The library's FAT sector buffer at `$B800` in RAM bank 0 holds FAT sectors only. A cluster
  allocation changes the buffer and writes nothing. The buffer is written before another FAT
  sector is read into it, when a file grows by a cluster, when a file gets its first cluster,
  and when a cluster chain is freed. `close` writes the FS information sector once when an
  allocation changed the free count.
- The SD card driver gives each sector a try and two retries. After the third failure it
  returns a read fault or a write fault, and the next request runs the card's init again. The
  library's glue unmounts the volume on a failed sector read or write.
- `diskfree` takes the free clusters from the FAT32 FS information sector, so it reads no FAT.
- The SD card driver is ported from x16-rom. It reads one unit over VERA's SPI port, at the slow
  speed of 1 byte a loop. Without a card its input gives error 21.
- The console font is CP437, ported from x16-rom.
- The console color is one byte: the background times 16 plus the foreground, each a color of
  VERA's default palette, 0 to 15. It starts at `$05`, green on black. Call 46 `con_colour`
  gives it in A with carry set, and sets it from A with carry clear.
- A character written, a form feed and a scroll take the current color.
- The cursor swaps the two halves of its cell's color byte. A cell whose halves match shows no
  cursor.
- The console is 80 columns by 30 rows on VERA layer 1. It obeys CR, LF, BS, TAB, BEL and FF,
  skips `$0F`, and shows every other byte as its CP437 glyph.
- `screen_init` in `src/asm/screen.s` sets up VERA for the console: the palette, the font, both
  layers, the scale, the window and the output, VGA. It clears the text. Reset calls it.
- `exit` and `keep` call `screen_back`, and so do Ctrl+C and the monitor's `Q`:
  - It sets `VERA_CTRL` to 0, `VERA_IEN` to VSYNC alone and the vertical scroll to the console's. It
    turns off VERA's effects, the sprites and layer 0.
  - A program that changed layer 1, the scale or the window, or turned the output off, gets
    `screen_init` too. The ROM's font comes back then, not one that `FONT` loaded.
  - After any other program the text, the font and the palette stay as they are, so a program that
    changes only the font or the palette puts them back itself.
- Trap: the monitor does not call `screen_back`. After a BRK in a program with a screen of its own the
  monitor's text does not show, but it takes `Q`.
- CR moves to the start of the next line, and an LF right after a CR does nothing. So CR, LF and
  CR LF each end one line.
- The console obeys a part of MS-DOS's `ANSI.SYS`, always: `Esc[r;cH`, `Esc[2J`, `Esc[K` and
  `Esc[...m`. `docs/API.md` lists them under `con_out`.
- `Esc[0m` gives the color `con_colour` last set, so a program's reset keeps the user's `COLOR`.
- The ANSI colors black, red, green, yellow, blue, magenta, cyan and white are palette entries
  0, 2, 5, 9, 6, 4, 3 and 15.
- The screen scrolls in hardware: the map has 64 rows, the vertical scroll register picks the
  top one, and a scroll blanks one row.
- The VSYNC interrupt reads the SMC over I2C. `smc_fill` puts keycodes in a ring of 63 in RAM bank 0,
  `KBD_CODES`, and gives mouse packets to `mouse_packet`. A press and a release are a keycode each.
  The repeat of a held key is left out while an older keycode waits. A full ring leaves the next
  keycodes in the SMC while the mouse is off, and loses them while it is on.
- SMC firmware 46 and up has a fast read: a transfer with no register number gives the next keycode,
  and with the mouse on a mouse packet after it. `smc_mode` sets which. Older firmware is read through
  register `$07`, and `$21` for the mouse. `smc_init` tells them apart at reset by register `$30`.
- The mouse is functions `mouse` and `mouseget` of call 61. It is off until a program turns it on, and
  `exit` turns it off. Sprite 0 is the pointer. `mouse_point` moves it in the interrupt, and puts
  back VERA's port 0 address, `VERA_CTRL` and `FX_CTRL`.
- The pointer's place counts in half pixels on an axis of 320 across or 240 down and fewer, so the
  pointer moves as fast on every screen.
- A packet that changes the buttons is the last one an interrupt takes, so a press and its release
  show in two frames.
- Trap: x16emu hides the PC's own pointer when the PC reaches `$FF68` with A not 0. `mouse_config`
  lies there for that.
- The game pads are function `joyget` of call 61, in `joy.s`. It reads one pad when a program asks. The
  pads share VIA 1's port A with the I2C bus: latch on bit 2, clock on bit 3, pads 4 to 1 on bits 4 to
  7. An interrupt in the middle of a read does no harm.
- The console takes keycodes from the ring and maps them in a US layout, with Shift, Ctrl, Alt and
  Caps Lock, so the modifiers are the ones held when the key went down. The cursor blinks while
  the console waits for a key.
- `i2c_read_byte` and `i2c_write_byte` mask interrupts for the transfer.
- Trap: a program that drives the I2C bus itself sets `VERA_IEN`, `$9F26`, to 0 first and to 1
  after, or the interrupt breaks its transfer. RESTART and SHUTDOWN do.
- An extended key gives two characters, as in MS-DOS: 0, then its IBM PC BIOS scan code.
  `docs/API.md` lists the codes under `con_in`.
- Trap: UXCBASIC's `GETKEY()` gives 0 both for no key and for an extended key's first
  character. A `GETKEY()` poll then takes the scan code for a plain character: Up's $48 is `H`.
  A program polls `con_status` until a key waits, then reads `GETKEY()`, and after a 0 reads
  `GETKEY()` again for the scan code.
- The console takes a key from the keyboard queue in RAM bank 0 before it looks in the ring. The
  queue is the stock KERNAL's: 10 characters at `$A800`, the count at `$A80A`.
- Built-in drivers: `CON` (VERA screen and SMC keyboard), `NUL`, `CLOCK$` (RTC), and the SD card
  block driver. `NUL`, `CON` and the SD card driver exist; their headers are in ROM. The chain
  runs `NUL`, `CON`, SD card.
- The RTC is the MCP7940N, I2C device `$6F`. `getdate`, `setdate`, `gettime` and `settime`
  read and write it in `src/asm/clock.s`, with no `CLOCK$` driver. Its registers hold BCD,
  and its year register the year less 2000, so the calls take the years 2000 to 2099.
- Trap: a `DEVICE=` driver joins the chain after `NUL`, so `NUL`'s header must move to RAM first.
- A driver lives in RAM or in a ROM bank. The kernel calls a banked driver through the gate.
- IRQ:
  - A driver with the IRQ bit in its header joins the IRQ chain.
  - While the kernel is busy, an IRQ only sets a flag. It never calls the file API.
  - The tick counter, the keyboard and the mouse run on VSYNC.

### The host file system

`src/asm/hostfs.inc` serves the disk calls from a folder of the PC when x16emu runs with HostFS, as with `-fsroot`. `host_probe` selects it at boot: `LISTEN` at `$FFB1` clears carry when x16emu traps it, and bank 1 holds an `RTS` there. Real hardware, `-sdcard` and `-nohostfs` use the FAT32 library. `tools/tests.py --host` runs tests this way.

## 7. Programs

- A `.COM` file loads at `$0801`, as an MS-DOS `.COM` file loads at offset `100h`. A relocatable
  format, like MS-DOS's `.EXE`, comes later with UXCBASIC's relocatable output (UXCBASIC plan §5).
- A `.COM` file starts with its load address, which must be `$0801`: else `exec` gives error 11.
  The rest loads at `$0801`, up to `$9EFF`.
- A file that fills `$0801–$9EFF` stays open, and bit 7 of `exec_open`, in the kernel's zero
  page, is set. Call 52 `exec_rest`, entry `$03DC`, reads the rest: `r1` bytes to `r0`, from
  where the last read ended, and gives the count read in `r1`. A count of 0 closes the file.
  With no file open it gives error 6.
- The file closes when the program ends and when it calls `exec`.
- UXCBASIC's `R_RGLOAD` copies the part of a region's image below `$9F00` to its bank and reads
  the rest with `exec_rest`. `T_RGEND` closes the file after the last region.
- A program that starts with a BASIC line `SYS n`, as a UXCBASIC program does, starts at `n`. Any
  other program starts at `$0801`.
- The PSP at `$0200`:

  | Offset | Size | Field |
  |---|---|---|
  | `$00` | 1 | the stack pointer `exec` called the program with; `exit` returns to it |
  | `$01` | 1 | `PSP_HEAP`: the RAM bank of the program's string heap (section 3) |
  | `$02` | 1 | `PSP_TOP`: the last page of the program's RAM that `exec` saves |
  | `$03` | 1 | `PSP_BREAK`: the mode of the STOP key |
  | `$04` | 3 | `PSP_HOOK`: the address of the program's IRQ hook, 0 in the high byte for none, then its RAM bank |
  | `$07` | 3 | `PSP_BRK`: the program's BRK hook, in the same form |
  | `$18` | 20 | the handles: each a system file table entry number, or `$FF` when closed |
  | `$2C` | 84 | the program's path as `exec` got it: a length byte, then up to 83 characters |

  - At boot handles 0, 1 and 2 share the `CON` entry.
  - The command tail is at `$0780`, 128 bytes in the program's own memory: a length byte, the text
    after the program's name, then CR. A program that needs the bytes reads its tail first.
  - The tail keeps the space before the first argument, as MS-DOS's does. `exec` cuts it to 126
    characters.
  - Still to add: the disk error handler in force when the program started, and the bank of
    the environment.
  - Trap: `exec` also writes the bank of `PSP_HEAP` at `$0701`. A program built before the PSP lay
    at `$0200` reads it there. Its write of `PSP_TOP` at `$0702` does nothing, so `exec` saves
    its whole area, 5 banks. A program with a heap of its own from `STR_HEAP` that
    also uses `STR_SET` must be built again.
- `exec` copies the parent's PSP, its zero page and its pages from `$0400` up to `PSP_TOP` to a run
  of banks from `bank_top`: the PSP at `$A000` of its first bank, the zero page at `$A100`, the
  pages from `$A200`. The run is (`PSP_TOP` - `$03` + 2 + 31) / 32 banks: a save of the whole
  program area takes 5, boot's save for the shell 1. `save_bank` holds each level's first bank.
- The copy back leaves out the kernel's bytes: `$80–$A8` and `$0280–$02FF`.
- `exec` reads the path and the tail with the caller's RAM bank selected, so both can lie at
  `$A000–$BFFF`.
- The run belongs to the parent, so `exit` of the child does not free it. The parent frees it
  when the copy back ends.
  `exec` sets a child's `PSP_TOP` to the page of `$9EFF`; a UXCBASIC program sets its own at
  start-up (section 12). `exec` copies no page past `$9EFF`, whatever `PSP_TOP` holds.
- `PSP_TOP` is 0 when boot runs the shell, so that save is 2 pages.
  The monitor's `PSP_TOP` is the page of `$9EFF`.
  It builds the child's PSP in place: copies of the parent's handles, each counted once more in its
  system file table entry, and the command tail. The child starts with the parent's RAM bank.
  `exec` sets the child's `PSP_HEAP` to VARBANK and its floor there to the bump pointer.
- `RTS` from the program's start is `exit(0)`. `exit(code)` closes the child's handles, drops
  the child's strings in VARBANK and compacts it from the child's floor, and copies the parent
  back; `exec` then returns to the parent, and the parent reads the code with
  `exitcode`. This replaces MS-DOS's split of `COMMAND.COM` into a resident part and a transient
  part.
- Trap: a program that writes RAM above its `PSP_TOP` page, by `POKE` or `ContentsAt`, loses it
  across an `exec`.
- Up to 4 programs run one inside another, `EXEC_LEVELS` in `mem.inc`. No free run for a save
  gives error 8, and so does a fifth `exec`.
- The ROM monitor is the top level: `RUN path [tail]` runs a program from it.
- `keep`, call 28, ends a program as `exit` does, and `exitcode` then gives X = 3. Its banks
  go to `BANK_KEPT` (section 3) and stay allocated: a TSR. Its handles close and its VARBANK
  strings drop. `keep` from the monitor gives error 1.
- `setvect` with vector 0 sets the program's IRQ hook, which the VSYNC interrupt calls after it
  counts the tick, with interrupts masked and the RAM bank selected that was selected at `setvect`.
  - The hook keeps `r0` to `r15` and VERA's registers, and calls no API but `ticks`.
  - It stops while a program started with `exec` runs, and ends with its own program.
  - After `keep`, a hook at `$A000` or above runs while the running program has none of its own. The
    last program that ended with `keep` has the only such hook.
  - A BRK that goes to the monitor takes the program's hook away.
- `setvect` with vector 3 sets the program's BRK hook, which `irq` calls at a BRK in place of the
  monitor, with interrupts masked and the RAM bank selected that was selected at `setvect`.
  - `irq` clears the hook in the PSP before the call. A second BRK goes to the monitor, unless
    the hook has set itself again.
  - The stack holds the registers of the BRK. `docs/API.md` lists the bytes at `setvect`. RTS from
    the hook takes them back and goes on 2 bytes past the BRK.
  - A child starts without the hook, so its BRK goes to the monitor. The parent's hook comes back
    with its PSP. `keep` does not keep a BRK hook.
  - Trap: a BRK in the IRQ hook can have stopped a call of the kernel. A BRK hook that goes back
    calls no API but `ticks` and `setvect`.
- Every RAM bank records the exec depth of the program that owns it (section 3). `exit` frees
  the banks of the program that ends.
- The environment is a bank of `NAME=value` strings. A child gets a copy of its parent's.
- The STOP key is Ctrl+C. Call 47 `con_break` sets its mode, which `PSP_BREAK` holds:

  | Mode | Name | Ctrl+C |
  |---|---|---|
  | 0 | `BREAK_OFF` | is the character `$03` |
  | 1 | `BREAK_END` | prints `^C`, CR and LF, and ends the program with code 0; `exitcode` then gives X = 1 |
  | 2 | `BREAK_CATCH` | is dropped and sets the break flag |

  - `exec` starts each child in `BREAK_END`. The parent's mode comes back with its PSP. Boot
    sets `BREAK_OFF` for the monitor.
  - A get, with carry set, gives the mode in A and the flag in X, and clears the flag. A set,
    with carry clear, takes the mode in A; a mode above 2 gives error 13.
  - `con_status` checks for Ctrl+C, in the key queue and in the keycode ring. Ctrl+C is seen only
    while a program asks for a key: `con_status`, `con_in`, `con_line`, UXCBASIC's `GETKEY`.
  - `BREAK_END` ends the program from inside any call: the stack goes back to the pointer at
    PSP offset `$00`.
  - Vectors 1 and 2 of `getvect` and `setvect`, the break handler and the disk error handler, give
    error 1.
- A disk error calls the disk error handler. The default one asks "Abort, Retry, Ignore?".

KERNAL entries:

- The ROM has no KERNAL calls. A program calls the API (section 4).
- `$FFCF` jumps to `con_in` and `$FFD2` to `con_out`, at the stock KERNAL's addresses, for
  x16emu's `-bas` and `-echo` (section 10). They are not API.

## 8. The shell

- The shell is one UXCBASIC program, `src/bas/CMDSHELL.UXI`. `ROMSHELL` runs it from ROM banks
  3 and 4. `CMDSHELL.COM`, on the boot drive, is the same shell built to run from RAM.
  `SHELL=` in `CONFIG.SYS` names another.
- After the banner the ROM runs `C:\sys\ROMSHELL.COM`, a 9-byte stub that starts the shell in ROM
  bank 3, with an empty tail, and runs it again each time it ends. When `exec` fails, as with
  no `C:\sys\ROMSHELL.COM`, the ROM prints `Cannot run C:\sys\ROMSHELL.COM: ` and the error's message
  from `errmsg`, then goes to the monitor.
- It calls the API through `DOS.UXI` (section 2).
- Its language is a small BASIC, not MS-DOS's command language.
- The prompt and a script take the same language. A line typed at the prompt runs as a script of
  one line.
- The prompt starts in column 0: when the cursor is past column 0, the shell prints a new line
  first. An error message does the same.
- The shell runs in `BREAK_CATCH` (section 7). At the prompt a Ctrl+C typed in the line does
  nothing.
- Statement names, variable names and labels are taken in capitals, whatever the case typed.

### Statements

| Group | Statements |
|---|---|
| Screen | `PRINT`, `INPUT`, `CLS`, `LOCATE row,column`, `COLOR foreground[,background]`, `BEEP`, `WAIT seconds` |
| Flow | `IF`, `ENDIF`, `GOTO`, `GOSUB`, `RETURN`, `REPEAT n`, `ENDREP`, `EXIT`, `ONERROR(n)` |
| Files | `FILES [pattern]`, `LIST file`, `COPY from to`, `DELETE file`, `RENAME old new`, `MKDIR`, `RMDIR`, `CHDIR` |
| System | `VERSION`, `PAUSE`, `SETSYS`, `BIND`, `RUN`, `CALL` |

Short names:

| Name | Short name |
|---|---|
| `CHDIR` | `CD` |
| `DELETE` | `DEL` |
| `FILES` | `DIR` |
| `LIST` | `TYPE` |
| `MKDIR` | `MD` |
| `RMDIR` | `RD` |
| `RENAME` | `REN` |
| `VERSION` | `VER` |

- `NAME -?` shows the help of a statement: `DIR -?` runs `HELP DIR`, and so does an alias of `DIR`. The rest of the line is
  dropped, but for a pipe or a redirect. `-H` does not do it, as `PRINT -H` prints a number. In quotes, as in `DIR "-?"`, it is a
  file argument. `REM -?` is a comment.
- `name = expression` sets a variable.
- A line that starts with `REM`, `'` or `//` is a comment and does nothing. A comment may follow
  an `IF` condition: `IF A=1 ' NOTE`. No other statement takes a comment after it. `REMARK` is
  a name, not a comment.
- `NAME:` alone on a line is a label, a place for `GOTO` and `GOSUB`.
- `IF condition [THEN] statement` runs the statement when the condition holds. The statement may
  be an `IF`: `IF A=1 IF B=2 PRINT "X"`. A program named `THEN` needs the word twice:
  `IF A=1 THEN THEN`.
- `IF condition [THEN]` with nothing after it starts a block, and `ENDIF` ends it. There is no
  `ELSE`. Blocks work in a script only (Scripts, below).
- `REPEAT n` runs the lines up to `ENDREP` n times, in a script only.
- `EXIT` ends the script. At the prompt it ends the shell.
- `RUN name` ends the script, then runs the program or script `name`.
- `CALL name` runs the program or script `name`. A called script runs to its end or its `EXIT`;
  then the calling script goes on at the line after the `CALL`, with its `ONERROR`, `GOSUB`s and
  loops. `P1$` to `P9$` hold the called script's words. A called script cannot `CALL`: that
  gives `Insufficient memory`. An error or Ctrl+C that ends the called script ends the caller.
- `LIST file` prints a text file.
- `LOCATE row,column` moves the cursor. Rows run 0 to 29 and columns 0 to 79. A value out of
  range gives `Syntax error`.
- `COLOR foreground[,background]` sets the color of the characters written after it:
  `COLOR WHITE, BLUE`. Each value runs 0 to 15 (Variables, below). With no background, the
  current background stays. A value out of range gives `Syntax error`.
- `BEEP` prints the BEL, `CHR$(7)`. The console plays 880 Hz on PSG voice 15 for about 98 ms, and
  waits for it.
- `PAUSE` waits for a key and drops it. It prints nothing. The key comes from the keyboard, even
  under `FROM`. Ctrl+C ends it too.
- `WAIT seconds` waits that many seconds, 60 VSYNCs each. Only Ctrl+C ends it, checked once a
  second. A value below 0 gives `Syntax error`.
- `BIND LS=FILES` makes `LS` run `FILES` (Aliases, below).

### Variables

- `A` to `Z` are numbers: signed 16-bit, UXCBASIC's `WORD`.
- `A$` to `Z$` are strings of up to 255 characters. Their text lies in VARBANK (section 3), and
  their 26 descriptors in the shell's RAM.
- A number prints with no spaces around it: `PRINT 42` gives `42`.
- The color names are numbers that cannot be set: `BLACK` 0, `WHITE` 1, `RED` 2, `CYAN` 3,
  `PURPLE` 4, `GREEN` 5, `BLUE` 6, `YELLOW` 7, `ORANGE` 8, `BROWN` 9, `LIGHTRED` 10, `DARKGRAY`
  11, `GRAY` 12, `LIGHTGREEN` 13, `LIGHTBLUE` 14, `LIGHTGRAY` 15. `DOS.UXI` gives the same
  names as CONSTs: `DOS.BLUE`.
- `ERRORLEVEL` is a number that cannot be set: the exit code of the last program run, from
  `exitcode` (section 4). `IF ERRORLEVEL = 2 PRINT "NOT FOUND"` tests it. `ERRORLEVEL = 5`
  gives `Syntax error`.
- Trap: the shell's color table in `COLOR_NUMBER` lists the names in the order of their values
  in `DOS.UXI`. Change both together.
- A number expression takes `+`, `-`, `*`, `/`, brackets and a unary minus. `*` and `/` come
  before `+` and `-`. `/` gives a whole number, cut toward 0: `-7 / 2` is `-3`.
- A string expression joins quoted strings and string variables with `+`.
- The six comparisons `=`, `<>`, `<`, `>`, `<=`, `>=` work on two numbers or two strings, in
  `IF` only. A number comparison is signed: `-1 < 0` holds. There is no `MOD`, `AND`, `OR` or
  `NOT`.
- `PRINT` takes expressions separated by `;`. A `;` at the end keeps the line.
- Errors print on a line of their own and stop the statement: `Syntax error`, `Type mismatch`,
  `Division by zero`, and `Bad command or file name` for an unknown name.
- The system variables are `CURDIR$`, `PATH$`, `PROMPT$`, `EDITOR$` and `TEMP$`. `CURDIR$` is
  read only. `PATH$`, `PROMPT$` and `EDITOR$` are VARBANK system descriptors 9 to 11, and
  `TEMP$` is 13 (section 3), so they outlast a program.
- `PATH$ = "C:\BIN"` sets a system variable, as `SETSYS PATH$ = "C:\BIN"` does.
- `SETSYS name = expression` takes a name of 5 characters or more, then `=`, and sets it as an
  assignment does. `SETSYS CURDIR$ = ...`, `SETSYS A$ = ...` and `SETSYS PROMPT$` are syntax
  errors.
- `SETSYS` alone prints `PATH$=`, `CURDIR$=`, `PROMPT$=`, `EDITOR$=` and `TEMP$=`, each with
  its value, one a line.
- `PATH$` holds directories separated by `;`.
- The prompt prints `PROMPT$`. When `PROMPT$` is empty it prints the current drive and `>`:
  `C>`.
- `PROMPT$` takes MS-DOS's `$` codes, the letter in either case:

  | Code | Prints |
  |---|---|
  | `$P` | the current drive and directory |
  | `$N` | the current drive |
  | `$G` | `>` |
  | `$L` | `<` |
  | `$B` | `\|` |
  | `$Q` | `=` |
  | `$_` | a new line |
  | `$$` | `$` |

  A `$` before any other character prints nothing. `PROMPT$ = "$P$G"` gives `C:\>`.
- No part of the system reads `EDITOR$` yet.

### Aliases

- `BIND name = command` makes the name run the command: `BIND LS = FILES`. The command is the
  rest of the line, spaces at its start dropped. A `BIND` of a name that has an alias replaces
  it.
- `BIND name =` with no command removes the alias.
- `BIND` alone prints each alias as `NAME=command`, one a line.
- `BIND name` with no `=`, and `BIND = command`, are syntax errors.
- A line whose first word is an alias runs as the command followed by the rest of the line:
  after `BIND SAY = PRINT "A";`, the line `SAY "B"` prints `AB`.
- The word is the whole name: after `BIND V = VERSION`, `V.COM` runs a program `V.COM`.
- An alias is expanded once. After `BIND XV = VERSION` and `BIND V = XV`, the line `V` runs a
  program `XV`.
- A statement name never reaches an alias.
- The aliases are one string, VARBANK system descriptor 12 (section 3): `NAME=command`, a CR
  after each. A `BIND` that takes the string past 255 characters gives `Insufficient memory`.

### Arguments

- A file argument is a string expression when it starts with a quote, a string variable or
  `CURDIR$`: `FILES "*.CMD"`, `LIST F$`. Any other word is text up to a space:
  `LIST STARTUP.CMD`, and `MKDIR A` makes the directory `A`.
- A quoted argument keeps its spaces: `MKDIR "Z DIR"`. A quote with no closing quote runs to
  the end of the line.
- An option starts with `-`: `FILES -W`. A `/` is always a path separator.
- `CURDIR$` is the current drive and directory: `C:\DOCS`, and `C:\` at the root.

### Files

- `FILES [pattern]` prints as the monitor's `DIR`, then `N File(s)`. A pattern that names a
  directory lists the names in it; no pattern lists the current directory.
- `LIST file` writes the file to handle 1, and ends with a new line when the file does not end
  in a line feed.
- `COPY from to` takes `*` and `?`. `to` is a directory when it ends in `\`, `/` or `:`, or names
  one; each file then keeps its name. A wildcard with a file `to` gives `Target must be a
  directory`. It prints `N File(s) copied`, and `Insufficient disk space` when the drive fills.
- `DELETE` takes no wildcard.
- An API error prints the kernel's message for it.
- Trap: `COPY` onto the same file, as `COPY A.TXT .\A.TXT`, empties it. The shell does not
  compare the two paths.

### Running a name

- A line whose first word is not a statement runs that word as a name. The word ends at the
  first space.
- `RUN name` takes the name as a file argument, and skips the statement names and the aliases:
  `RUN FILES` runs a program `FILES`, and `RUN "TO" + "OL"` runs `TOOL`.
- The name is taken in capitals. A name with `*` or `?` names nothing.
- A name with an extension is looked for as typed. Any other is looked for as `NAME.SCOM`, then
  `NAME.COM`, then `NAME.CMD`.
- A name with a directory is looked for in that directory only. Any other is looked for in the
  current directory, then in each directory of `PATH$`. An empty part of `PATH$` is skipped, and
  a `\` is added to a part that does not end in one. An alias (Aliases, above) comes before
  all of them.
- A name not found prints `Bad command or file name`.
- A `.SCOM` file, a scriptable COM file, is a commandlet. Its format is a `.COM` file's (section 7).
- `NAME.SCOM` is a long name on the card, with an 8.3 alias that ends in `.SCO`.
- A `.SCOM` or `.COM` program runs as a child with `exec`. The script goes on when the child ends.
  An `exec` error prints the kernel's message for it.
- The words after the name are file arguments (Arguments, above). The shell sets `P1$` to `P9$`
  to empty, then puts the first 9 arguments in them, one each. The command tail is every
  argument, each after a space: `TOOL A "B C"` sets `P2$` to `B C` and the tail to ` A B C`.

### Scripts

- A `.CMD` file is a script, in the language of the prompt.
- A script run by name or by `RUN` ends the script that ran it, as an MS-DOS 2.0 batch file
  does. It ends it also when the new script cannot be read.
- The shell reads a script through a read-ahead of 255 bytes, the start of `COPY_BUFFER`. A line
  in the read-ahead is read from it. Otherwise the shell opens the file, seeks to the script's
  position, reads 255 bytes into the read-ahead, and closes the file. A script has no size
  limit.
- A jump empties the read-ahead: `GOTO`, `GOSUB`, `RETURN`, and an `ENDREP` that goes back.
  `LIST` and `COPY` empty it too, since they use `COPY_BUFFER`.
- The shell keeps the script's full path, with the drive and the current directory at the start,
  so a `CHDIR` in the script does not lose its file. A path with a drive and no root, as
  `C:NAME.CMD`, is kept as it is.
- An open or read error is reported and ends the script.
- The end of the file ends the script after its last line runs.
- Trap: a script edited while it runs goes on at its old position. Up to 255 bytes after it
  come from the read-ahead, the text from before the edit.
- A line ends at a line feed. A CR is dropped. A line is cut at 127 characters. The lines are
  not echoed.
- An error in a script line prints the message, then the script and the line number, and ends
  the script:

  ```
  Syntax error
  in C:\SCRIPTS\ERR.CMD line 2
  ```

- `ONERROR(1)` makes an error go on to the next line, with no line number printed. `ONERROR(0)`
  makes an error end the script. The argument is a number expression, of which the low byte
  counts. Each script starts with `ONERROR(0)`. At the prompt `ONERROR` does nothing.
- `EXIT` ends the script. `RUN name` ends the script, then runs `name`.
- `C:\STARTUP.CMD` runs when the shell starts. `C:` is the boot drive. A shell run as a child
  runs it too. Its slots hold the words of the shell's command tail, as `exec` sets them: all
  empty with no tail, and `-S` in `P1$` when it is stepped.
- The shell's command tail takes one switch. `-N` skips `STARTUP.CMD`. `-S` steps through it,
  asking `[Y,N]?` before each line. `-C line` skips it, runs `line` and the script that line
  starts, then ends the shell. DB's `!`, `RUN` and `SHELL` use `-N` and `-C`.
- A label is a name of 2 characters at least, then a colon, alone on a line; spaces may come
  before the name and the colon. A letter and a colon is a drive: `D:` alone gives `Bad command
  or file name`. Text after a label's colon is a syntax error. A label does nothing when it runs.
- `GOTO name` reads the script from its start, one line at a time, to the first line that is the
  label. Not found gives `Label not found`, and the script stays at the line after the `GOTO`.
- `GOSUB name` keeps the line after it, then goes to the label as `GOTO` does. `RETURN` goes back
  to the line kept. `RETURN` with no `GOSUB` gives `RETURN without GOSUB`.
- `GOSUB` and `REPEAT` share one stack of 16 entries; a 17th gives `Insufficient memory`. Each
  script starts with an empty stack.
- A block `IF` whose condition fails skips the lines up to its `ENDIF`. A skipped line is read
  only to its first name: `IF` and `REPEAT` open a block, `ENDIF` and `ENDREP` close one, and
  any other line is skipped. `ENDIF` and `ENDREP` each close a block of either kind. A comment
  is skipped, so `REM ENDIF` closes no block.
- A skipped line prints no error. A skipped division by 0 divides by 1, so a skipped
  `IF A/B=1` block still counts.
- Trap: a skipped `IF` line with a syntax error opens no block.
- A block that runs keeps no state: its `ENDIF` checks its syntax and does nothing, so a `GOTO`
  out of a block is safe.
- `REPEAT n` takes a number expression. An n below 1 skips the body, as a failed block does.
  An n above 255 gives `Syntax error`.
- `ENDREP` goes back to the line after its `REPEAT` until the body has run n times. With no
  `REPEAT` on top of the stack it gives `Syntax error`.
- `RETURN` inside a loop drops the loops above the last `GOSUB`.
- Trap: a `GOTO` out of a loop leaves its entry on the stack; 16 of them fill it.
- A script that ends inside a skipped block ends the skip. So does a script read error.
- At the prompt `GOTO`, `GOSUB`, `RETURN`, `REPEAT` and `ENDREP` check their syntax, then do
  nothing. A block `IF` does nothing.
- A script's arguments go into the string slots: `BACKUP A B` sets `P1$` to `A` and `P2$` to `B`.
- Trap: the next program the script runs clears the slots. A script copies its arguments into its
  own variables first.
- Ctrl+C during a script line, or a program the line runs that Ctrl+C ends, asks after the line:

  ```
  Terminate CMD job (Y/N)?
  ```

  The shell waits for y, Y, n or N and echoes it in capitals. Ctrl+C counts as Y. Y ends the
  script; N goes on to the next line. `PAUSE` and `WAIT` end at Ctrl+C, then the question
  comes.
- Trap: the shell checks only the key at the head of the queue. A Ctrl+C typed ahead is seen
  after the line, before the program that would read it. A Ctrl+C behind another key is seen
  only when a program reads up to it.

### Slots

- The slots pass arguments to a program and results back.
- The slots are `P1$` to `P9$`, strings of up to 255 characters. There are no number slots.
- They are VARBANK's system descriptors 0 to 8 (section 3), so they outlast the program's
  `exit`. A program reaches them with the string heap calls; the kernel has no slot call.
- `exec` sets `P1$` to `P9$` to the first 9 words of the command tail, and the slots after the
  last word to empty. A `"` turns quoting on and off, so `"MY FILE.TXT"` is one word.
- The shell puts an argument that holds a space, or is empty, in quotes in the tail.
- Before it runs a script the shell sets every slot to empty. It then puts the arguments in
  `P1$`, `P2$` and on, one each.
- A program may change any slot. The shell reads them back when the program ends.
- The convention: `P1$` holds the main result.
- The convention: a commandlet given the argument `SILENT` prints nothing and gives its result in
  the slots only.

### Redirection

- `TO file` after a statement sends its output, handle 1, to a new file. `APPEND file` adds the
  output to the file's end; a missing file is created. `FROM file` takes the input, handle 0,
  from the file. `FROM` a missing file gives `File not found`.
- `>`, `>>` and `<` are the same as `TO`, `APPEND` and `FROM`. They need no space around them.
- In the condition of `IF`, `>` and `<` compare: `IF A>1 FILES > LIST.TXT` compares, then redirects.
- The word is found in any case, outside quotes, between spaces. At the end of the line, or before
  `>` or `<`, it is an argument, as in `HELP TO`. The file is a file argument (Arguments, above).
  `PRINT 1 TO`, `PRINT 1 >` and `PRINT 1 TO A B` are syntax errors.
- A statement takes one redirect: `PRINT 1 TO X APPEND` and `GREP 8 < A > B` are syntax errors.
- A word or a symbol of these among a program's arguments is a redirect. In quotes it is an
  argument: `TOOL "FROM" A`, `GREP ">" A`.
- `IF` passes its redirect to the statement after the condition: `IF A=2 PRINT "NO" TO N.TXT`
  creates no file when `A` is not 2. `BIND` keeps the redirect in the alias's command.
- A child program gets the redirected handles, so its `INPUT` reads from a `FROM` file.
- Input from a file is not echoed: `con_line` reads a file on handle 0 (section 4).
- An error prints on the screen and ends the redirect. The file keeps what was written before
  it.
- `RUN X.CMD TO F` leaves `F` empty: the script's lines run after the redirect ends.
- An alias whose command has its own `TO` ends the first one, which leaves that file empty.
- A pipe, `A | B`, runs `A` with its output into a pipe file, then `B` with its input from that
  file. The end of the file gives `B` an empty line.
- A chain, `A | B | C`, takes the pipe files `PIPE1.$$$` and `PIPE2.$$$` in turn. The shell
  deletes both when the line ends.
- The pipe files go in the directory `TEMP$` names: `TEMP$ = "C:\TMP"` gives `C:\TMP\PIPE1.$$$`.
  A `\` goes between unless `TEMP$` ends in `\`, `/` or `:`. An empty `TEMP$` puts them in the
  root of the current drive, as MS-DOS 2.0 does.
- A `TEMP$` over 118 characters, or a missing directory, gives `Path not found`.
- A `|` in quotes is text: `PRINT "A|B"` prints `A|B`.
- A comment line is not read for `|`, `TO`, `APPEND` or `FROM`.
- Each part of a pipe may have its own `TO`, `APPEND` or `FROM`.
- An error in any part prints on the screen and ends the line: `PRINT 1 TO | PRINT 2` gives
  `Syntax error` and runs no `PRINT 2`.
- An `IF` condition covers the whole pipe: `IF A=2 PRINT "NO" | INPUT N$` runs neither part
  when `A` is not 2.
- An alias whose command has a `|` takes the rest of the line into the part after its `|`.

### Commandlets

- These stay out of the shell, as `.SCOM` UXCBASIC programs: `EXIST`, `DISKFREE`, `DISKINFO`,
  `DATE`, `TIME`, `UPTIME`, `WHERE`, `MEM`, `NETSTAT`, `NETTIME`. There is no `FORMAT` and no `MOUNT`.
- `HELP` is a DOS utility, `HELP.COM`, not a commandlet.
- Both lie in the card's folder `\DOS`. `PATH$` is empty at boot, so the shell finds them only
  after `PATH$ = "C:\sys"`.
- The build compiles each `src/scom/NAME.UXB` to `build/DOS/NAME.SCOM`, and each
  `src/dos/NAME.UXB` to `build/DOS/NAME.COM`. It copies each `src/dos/NAME.TXT` to `build/DOS`.
- `src/scom/SCOM.UXI` is included by each commandlet, after `DOS.UXI` and `HEAP.UXI`. It gives
  the constants `SLOT_P1` to `SLOT_P9`, the system string numbers 0 to 8 of `P1$` to `P9$`,
  and the flag `SILENT AS UBYTE`. `HEAP.SYS_STRINGS_GET(SLOT_P1)` reads `P1$`, and
  `HEAP.SYS_STRINGS_SET(SLOT_P1, text)` writes it.
- `DISKFREE [d:] [SILENT]` prints the free kilobytes of drive `d`, or of the current drive with
  no `d:`: `880 KB free`.
  - It sets `P1$` to the number.
  - The colon may be left off, and a small letter is the same as a capital. `SILENT`, in
    capitals, prints nothing. It is `P1$` with no `d:`, else `P2$`.
  - A drive that is not a letter, or that the kernel does not know, prints `Invalid drive`, sets
    `P1$` to empty, and gives exit code 1. The exit code is 0 otherwise.
  - The kernel's `diskfree` reads the free count of the FS information sector (section 6).
- `DISKINFO [d:] [SILENT]` prints the size of a drive, as `CHKDSK` does:

  ```
       1024 KB total
        880 KB free
       1024 bytes a cluster
       1024 clusters
        880 clusters free
  ```

  - It sets `P1$` to `P5$` to the five numbers, in that order.
  - It takes the drive and `SILENT` as `DISKFREE` does, and fails as it does.
  - The kilobytes are counted from the sectors, so a card past 4 GB does not overflow.
- `DATE [yyyy-m-d] [SILENT]` prints the date of the RTC with its weekday, in ISO form:
  `Sun 2026-10-18`.
  - It sets `P1$` to the date, `2026-10-18`, `P2$` to the weekday, `Sun`, and `P3$` to `P5$`
    to the year, the month and the day, `2026`, `10` and `18`.
  - With a date it sets the RTC, prints nothing, and reads the date back into the slots. The
    year is 1 to 4 digits and runs 2000 to 2099. The month and the day are 1 or 2 digits.
  - `SILENT`, in capitals, prints nothing. It is `P1$` with no date, else `P2$`.
  - A date not in that form, or that does not exist, prints `Invalid date`, sets `P1$` to
    empty, and gives exit code 1. The exit code is 0 otherwise.
- `TIME [h:mm[:ss]] [SILENT]` prints the time of the RTC in 24 hours: `13:45:07`.
  - It sets `P1$` to the time, `13:45:07`, and `P2$` to `P4$` to the hours, the minutes and
    the seconds, `13`, `45` and `7`.
  - With a time it sets the RTC, prints nothing, and reads the time back into the slots.
    Each number is 1 or 2 digits. The seconds are 0 when left out.
  - It takes `SILENT` as `DATE` does. A time not in that form, or out of range, prints
    `Invalid time`, sets `P1$` to empty, and gives exit code 1.
- `UPTIME [SILENT]` prints the time since boot: `0 days 01:12:33`.
  - It sets `P1$` to the seconds since boot, `4353`, `P2$` to the days, `0`, and `P3$` to the
    rest, `01:12:33`.
  - It counts VSYNCs, 1250 in 21 seconds: VERA's 25 MHz pixel clock over 800 by 525 pixels.
    The count times 21 over 1250 is worked in two parts, so the product stays in 32 bits.
  - Trap: x16emu's RTC runs on the host's clock. A test reads the time back only straight
    after it sets it.
- `NETSTAT [SILENT]` prints the state of the network: `Network on, address 192.168.1.23`.
  - It asks the modem of the TexElec Serial & ESP32 Network Card at `$9FE0` with `ATI2`.
  - It sets `P1$` to the address, or to empty when the address is not known.
  - It prints `Network on, a connection is open` when the carrier line is on, and sends nothing
    to the card then: the bytes would go to the other side.
  - The exit code is 0 for these two. It is 1 for `No network: no network card`,
    `No network: the card does not answer` and `No network: the card has no address`.
- `NETTIME [SILENT]` sets the RTC to the time of the network: `Clock set to 2026-12-29 15:05:09`.
  - It asks the modem of the same card with `ATI7`. The card gets the time from a time server and
    gives it in its own time zone, as in `12/29/2026 3:05:09pm utc`. NETTIME reads this form only.
  - It sets `P1$` to the date and `P2$` to the time, or both to empty when the clock is not set.
  - The exit code is 0 with the clock set. It is 1 for `No time:` and why: `no network card`,
    `the card does not answer`, `a connection is open`, `the card cannot tell it` or `the card has
    none yet`, a year before 2026.
  - `src/scom/NETCARD.UXI` has the card's registers and the modem's `ATI`, for both commandlets.
- `HELP [topic]` prints the help on a topic from `C:\sys\HELP.HLP`. `HELP` alone lists the
  topics on one line.
  - The topic is taken in capitals: `HELP dir` is `HELP DIR`.
  - In `HELP.HLP` a line `:NAME`, in capitals, starts a topic. Its text runs to the next line
    that starts with `:`.
  - A line past 80 characters is cut. There is no paging.
  - An unknown topic prints `No help for TOPIC` and gives exit code 1. With no `HELP.HLP` it
    prints `File not found` and gives exit code 2. The exit code is 0 otherwise.
- `VIEW name` is a DOS utility, `VIEW.COM`, for the command line. It shows a text file a page at
  a time.
  - The page is 29 rows of text and a footer row. The footer shows the
    name cut to 24 characters, the number of the top line, `Wrap` or the first column shown,
    and the keys.
  - The registry key `THEME` names the theme: `THEME = DARK` reads `C:\sys\themes\DARK.GTH`, and
    a missing key reads `DARK`. `DOS.READ_THEME` reads the file. The text takes the theme's
    `CONSOLE` color, and the footer and the `Find:` prompt its `STATUS` color. With no theme file,
    or one shorter than 15 bytes, the text keeps the console's color and the footer is black on
    light grey. The console's color comes back at the end.
  - Up and Down move one line, PgUp and PgDn a page, Space a page down. Home goes to the first
    line, End to the last page. Left and Right move the view 8 columns sideways.
  - W turns wrap on and off. A wrapped line takes 1 to 4 rows, and Left and Right do nothing.
  - F, f or `/` asks for a text on the footer row and finds it from the top line down, in any
    case. N finds it on the next line after the match. The first match on a line shows in
    reversed colors. When no line has it, the footer says `Not found`, and the next N starts
    at line 1. An empty text finds nothing.
  - Q, q or Esc clears the screen and ends it.
  - A line ends at CR, LF or CR LF. A tab goes to the next column that is a multiple of 8. BS,
    BEL, FF, `$0F` and Esc show as `.`. A line is 255 characters at most; the rest is cut.
  - It keeps an index entry for every 16th line, 1024 entries in 3072 bytes, so it seeks to any
    of the first 16384 lines. A line past them reads on from the last entry.
  - No name prints `Required parameter missing` and gives exit code 4. A file that does not open
    prints its error message and gives exit code 1. The exit code is 0 otherwise.
- `TED name` is a DOS utility, `TED.COM`, for the command line. It edits a text file on the full
  screen: 29 rows of text and a status row. The keys are in the header of `src/dos/TED.UXB`
  and in `C:\sys\TED.HLP`, which F1 shows.
  - The registry key `THEME` names the theme, as in `VIEW`. The text takes the theme's `CONSOLE`
    color and the status row its `STATUS` color. With no theme file, or one shorter than 15
    bytes, the text keeps the console's color and the status row is black on light grey. The console's color comes back at the end.
  - The text takes the RAM from the program's end to `$96FF`, and the clipboard `$9700` to
    `$9EFF`, 2048 bytes.
  - A save writes `TED.$$$` in the file's directory, then gives it the file's name.
  - No name prints `Required parameter missing`, and a second name prints `Too many
    parameters`. Each gives exit code 4. A file too large, or one that does not open, gives
    exit code 2.
- `EDIT [name]` is a DOS utility, `EDIT.COM`, for the command line, after MS-DOS EDIT. It is
  TED with GUI Forms: a menu bar, a box of 26 rows of 78 columns, a status row, and dialogs for
  Find, Change, the file and the save question. The keys and menus are in the header of
  `src/dos/EDIT.UXB`. `docs/EDIT.PLAN.md` holds its steps.
  - The text is a gap buffer of up to 65535 bytes in up to 8 RAM banks. The clipboard is
    `$9700` to `$9EFF`, 2048 bytes.
  - No name gives an empty text, `UNTITLED`.
  - The section `[EDIT]` of `C:\6502DOS.INI` holds its settings and its 4 recent files.
  - A file too large, or no RAM bank free, gives exit code 2.
- `XT` is a DOS utility, `XT.COM`, for the command line. It is a file manager after XTree: a tree
  of folders, a file window, and two rows of commands that change while Ctrl or Alt is held. The
  keys are in the header of `src/utils/xt/XT.UXB`. `docs/XFMGR.PLAN.md` holds its steps.
  - The section `[XT]` of `C:\6502DOS.INI` holds `THEME` and `SORT`: 0 name, 1 extension, 2 size,
    3 date. With no `THEME` there, the registry key `THEME` names the theme.
  - `C:\sys\xt` holds the prompts' histories.
  - Too few free RAM banks give exit code 1. The exit code is 0 otherwise.
- `TREE [d:][path] [-F]` is a DOS utility, `TREE.COM`, for the command line. It draws every
  directory below `path`, or below the root of drive `d`, as a tree.
  - The first line is `ROOT`, or the start path. Each directory prints one line, ` +- ` and its
    name, under its parent and 4 columns in. A ` |  ` bar runs down past the lines of a
    directory that has a later directory beside it.
  - `-F` adds the names of each directory's files under its line, then a line of bars.
  - `.` and `..` are skipped. Hidden and system names are listed.
  - A start with no directories prints `No sub-directories exist`.
  - A directory 32 levels down, or one whose path passes 217 characters, is listed but not
    entered. The `F` may be small.
  - A drive that is not a letter, or that the kernel does not know, prints `Invalid drive`. A
    path that is not a directory prints `Invalid path`. A switch other than `-F` prints
    `Invalid switch`, and a second path prints `Too many parameters`. Each gives exit code 4.
    A read error prints its error message and gives exit code 1. The exit code is 0 otherwise.
- `MORE [file]` is a DOS utility, `MORE.COM`, for the command line. It shows `file`, or with no
  file the input on handle 0, a screen at a time.
  - After each screen of rows less 1 it prints `-- More --` on the last row and waits for a
    key. Any key clears the prompt and shows the next screen. The prompt shows only when more
    text follows. Ctrl+C at the prompt ends it.
  - Rows are counted as the console writes them: CR, LF and CR LF end a line, a line wider
    than the screen takes more rows, a tab goes to the next column that is a multiple of 8, BS
    moves back a column, and FF clears the screen. Each byte of an escape sequence counts as a
    column. Ctrl+Z ends the text.
  - With no file, `MORE` ends when handle 0 has nothing to read, so `MORE` alone at the prompt
    prints nothing.
  - A second name prints `Too many parameters` and gives exit code 4. A file that does not open
    prints its error message and gives exit code 1. The exit code is 0 otherwise.
- `HEAD [-n count] [file]` is a DOS utility, `HEAD.COM`, for the command line. It writes the
  first `count` lines of `file`, or with no file of the input on handle 0.
  - `count` is 0 to 65535, 10 when left out. A file with fewer lines is written whole. The
    `n` may be a capital.
  - CR, LF and CR LF end a line. Ctrl+Z ends the text.
  - With no file, `HEAD` ends when handle 0 has nothing to read, so `HEAD` alone at the prompt
    prints nothing.
  - `-n` with no count prints `Required parameter missing`, a count that is not a number up to
    65535 prints `Invalid parameter`, another switch prints `Invalid switch`, and a second name
    prints `Too many parameters`. Each gives exit code 4. A file that does not open prints its
    error message and gives exit code 1. The exit code is 0 otherwise.
- `TAIL [-n count] [file]` is a DOS utility, `TAIL.COM`, for the command line. It writes the
  last `count` lines of `file`, or with no file of the input on handle 0. It takes the count,
  the line ends and the errors as `HEAD` does.
  - It reads back from the end in blocks of 512 bytes until it has found the lines, then
    writes them forward up to a Ctrl+Z or the end.
  - A line end in the last byte ends no line before it.
  - It reads back only as far as the lines it writes, so it does not see a Ctrl+Z before them.
  - A pipe and `FROM` give handle 0 a file, so `TAIL` seeks on it. A device stays at 0, so
    `TAIL` alone at the prompt prints nothing.
- `GREP [-i] [-n] [-v] [-c] pattern [file]` is a DOS utility, `GREP.COM`, for the command
  line. It writes each line of `file`, or with no file of the input on handle 0, that
  matches `pattern`.
  - The pattern matches anywhere in the line. `^` first matches the start of the line, and
    `$` last matches its end. `.` matches any character.
  - `[abc]` matches one of `a`, `b` and `c`, `[a-z]` one of `a` to `z`, and `[^abc]` any
    other character. A `]` first in the set is one of its characters.
  - `*` after any of these matches it 0 or more times. A `*` first in the pattern is a `*`.
  - `\` before a character that is not a letter or a digit takes that character as it is:
    `\.`, `\*`, `\[`, `\\`. Any other character matches itself, so `C:\sys` matches
    `C:\sys`.
  - `-i` takes the pattern and each line in capitals. `-n` writes the line number and a
    colon before each line. `-v` writes the lines that do not match. `-c` writes only the
    number of lines it would write. Switches may share one `-`: `-in`.
  - CR, LF and CR LF end a line. Ctrl+Z ends the text. A line over 512 characters is taken
    as two or more lines.
  - Each line is matched in one pass, with no backtracking.
  - With no file, `GREP` ends when handle 0 has nothing to read.
  - The exit code is 0 when a line is written or counted, and 1 when none is. No pattern
    prints `Required parameter missing`, a `[` with no `]` prints `Invalid parameter`,
    another switch prints `Invalid switch`, and a third name prints `Too many parameters`.
    Each gives exit code 4. A file that does not open prints its error message and gives exit
    code 2.
- `XCOPY source [target] [-s] [-e] [-p] [-l] [-y]` is a DOS utility, `XCOPY.COM`, for the
  command line. It copies the files of a directory, and with `-s` the directories below it.
  - A source that names a directory copies every file in it. Any other source is a directory
    and a pattern: `DOCS\*.TXT`. With no directory the pattern is looked for in the current
    directory. With `-s` the pattern is used at every level.
  - The target is a directory, the current directory when none is given. The target and each
    missing directory above it are made. Each file keeps its name.
  - `-s` copies each directory below the source that holds a file to copy, as a directory of
    the same name below the target. `-e` also makes the directories with no file to copy, and
    takes `-s` with it. `-l` prints the files it would copy, and copies and makes nothing.
    Switches may share one `-`: `-sy`.
  - `-p` asks `path (Y/N)?` before each file; N skips the file. Without `-y` a target file
    that exists asks `Overwrite path (Y/N/A)?`, and A overwrites the rest with no question.
    Esc at a question stops the copy. Ctrl+C ends it with exit code 0, as any program.
  - Hidden and system files and directories are skipped. A copy is not read-only, and is
    dated when it is made.
  - Each file prints its path as it is copied. The end prints `N File(s) copied`, or with
    `-l` `N File(s)`.
  - The source and the target are made full paths with `chdir` and `getcwd`. A target that
    is the source prints `File cannot be copied onto itself`, and `-s` into the source prints
    `Cannot copy a directory into itself`. The directories made for the target are then
    removed.
  - A directory 32 levels down, or one whose paths would pass 255 characters, prints `Path
    too long` and the path, and is not copied.
  - Trap: a target file is checked with `open`. `DOS.EXISTS` would end the search.
  - The exit code is 0 when the files are copied, 1 when no file matches (`File not found`),
    and 2 on Esc at a question. A missing parameter, a bad switch, a third name, a path not
    found, a copy into itself and `Insufficient disk space` give 4. A read or write error
    prints its error message and gives 5.
- `DELTREE path [-y]` is a DOS utility, `DELTREE.COM`, for the command line. It deletes the
  directory path with every file and directory below it, then path. A path that is a file
  deletes that file.
  - Hidden and system files are deleted too. Wildcards are not supported.
  - It first asks `Delete path and all it holds (Y/N)?`, or `Delete path (Y/N)?` for a
    file. Y deletes. N or Esc deletes nothing. `-y` deletes with no question.
  - The root of a drive, and a directory that holds the drive's current directory, print
    `Cannot delete path`.
  - A read-only file, or any other delete error, prints its error message and path and
    stops. What was deleted up to then stays deleted.
  - The exit code is 0 when deleted, 1 when an error stops it, 2 on N or Esc, and 4 for a
    bad parameter, a path not found or `Cannot delete path`.
- `SUBST [drive: path | drive: -d]` is a DOS utility, `SUBST.COM`, for the command line,
  over call 60 `subst`. It makes drive a name for the directory path: `drive:\X` is
  `path\X`.
  - drive is A:, B:, or a letter past the card's, up to H:. A drive already substituted
    gets the new path. `-d` makes drive no drive. The current drive cannot be changed.
  - With no parameters it lists the substituted drives: `E: => C:\DOCS`.
  - `..` in `drive:\` goes up past path. Host files do not support `SUBST`.
  - The exit code is 0 when done, 1 on a kernel error, and 4 for a bad parameter.
- `HELPBAS [topic]` is a DOS utility, `HELPBAS.COM`. It prints the help on an MSBASIC keyword
  from `basic\HELPBAS.HLP` in its own folder, `C:\sys\basic\HELPBAS.HLP` on the card, and
  with no topic lists the topics.
  - `HELPBAS.HLP` has the format of `HELP.HLP`, with CR LF line ends. MSBASIC's `HELP [topic]`
    reads the same file, from `basic\HELPBAS.HLP` in the folder of `BASIC.COM`.
  - No help for the topic gives exit code 1, and no `HELPBAS.HLP` exit code 2.
- `HELPXBASE [topic]` is a DOS utility, `HELPXBASE.COM`, from `src/dos/HELPXBASE.UXB`. It prints the
  help on a DB command from `C:\sys\xbase\HELPXBASE.HLP`, and with no topic lists the topics. DB's
  `HELP [topic]` runs it.
  - `HELPXBASE.HLP` has the format of `HELP.HLP`, with LF line ends. Its source is
    `card/sys/xbase/HELPXBASE.HLP`. `HELPXBASE -R` writes its index, `HELPXBASE.IDX`.
  - No help for the topic gives exit code 1, and no `HELPXBASE.HLP` exit code 2.
- `HELPUXC [topic]` is a DOS utility, `HELPUXC.COM`, from `src/dos/HELPUXC.UXB`. It prints the help
  on a UXCBASIC topic from `C:\sys\uxcbasic\HELPUXC.HLP`, and with no topic lists the topics.
  - `HELPUXC.HLP` has the format of `HELP.HLP`, with LF line ends. `tools/uxchelp.py` writes it in
    each build from `UXCBASIC/help/UXC-HELP.md`, and holds the names of the topics and the keywords.
    A change made in `HELPUXC.HLP` itself is lost in the next build.
  - `START`, `LANGUAGE`, `COMMANDS`, `LIBRARIES` and `COMPILER` list the topics of a chapter.
  - No help for the topic gives exit code 1, and no `HELPUXC.HLP` exit code 2.
- The utilities lie in the card's folder `\sys`, each with its source in
  `\source\xcbasic\FOLDER`. The build compiles each `src/utils/FOLDER/NAME.UXB` to
  `card/sys/NAME.COM`, and copies each `src/utils/FOLDER` to `card/source/xcbasic/FOLDER`.
  `card/startup.cmd` puts `C:\sys` in `PATH$`.
- The card's folders: `sys`, with `sys/temp`, `sys/basic`, `sys/xbase` and `sys/edit`; `source`,
  with `source/basic`, `source/xcbasic` and `source/xbase`; `apps`; `games`. `sys` holds the
  programs, the fonts and the themes, and its subfolders hold data.
- `HDIR [d:][path] [-1..-9] [-l] [-n] [-e] [-d] [-s] [-t] [-a] [-c]` is a utility,
  `HDIR.COM`, for the command line. It lists a directory as a grid in colors, after HotDIR
  (`github.com/jakebullet70/HotDir`, Unlicense).
  - A path that names a directory lists every name in it. Any other path is a directory and a
    pattern: `DOCS\*.TXT`.
  - Directories come first, then files, each sorted by name, case aside. `-e` sorts by
    extension, `-d` by date and time, `-s` by size, `-n` by name. A tie sorts by name.
  - `-1` to `-9` set the columns, 2 by default. `-l` runs the names across each row. `-t`
    shows the dates. `-a` skips hidden and system names. `-c` clears the screen first.
    Switches may share one `-`: `-2le`.
  - Directories are purple, hidden and system names red, and each file takes the color of its
    extension's group. The last row gives the counts and the drive's free space and size.
  - It stops at each full screen; Esc or Ctrl+C there ends it. At most 256 names are listed.
  - When handle 1 is not the console (`ioctl` subfunction 0 lacks `$02`), the output is
    plain: no colors, no stops, no clear, and the lines drawn with `-`, `|` and `+`.
- `HELPED [name]` is a utility, `HELPED.COM`, for the command line. It edits a text file of up
  to 2047 bytes in a form of GUI Forms, `lib/GUI.UXI`.
  - The form holds the field File, 12 characters in capitals; the list Folder, with `Current`,
    `C:\sys`; the check box Backup; the radio buttons Theme, with Dark, Light and
    Gray; the memo Text, 64 columns by 12 rows; and the buttons Load, Save and Quit, pressed by
    Alt+L, Alt+S and Alt+Q.
  - The name starts as `name`, or `README.TXT`, in the current directory. That file loads at
    the start.
  - Load reads the file that the name and the folder give. A CR in the file is dropped. A file
    over 2047 bytes loads its first 2047, and Save then writes nothing.
  - Save writes the text to that file, each line ending in LF. With Backup checked, Save first
    renames the old file to its name with the extension `.BAK`, in place of an old `.BAK`.
  - The status line, the screen's last row, gives what Load and Save did.
  - A theme chosen takes effect when a button ends the form.
  - Quit or Esc ends it without saving and puts back the console color it started with. The
    exit code is 0.
- `THEMED [name]` is a utility, `THEMED.COM`, for the command line. It builds a color theme of
  GUI Forms and saves it as a theme file, which `GUI.THEME_FILE` loads.
  - A theme file holds 15 bytes, one color a role in `GUI.ROLE`'s order, each the background
    times 16 plus the foreground.
  - The name starts as `name` in capitals, or `CUSTOM`. A name with no extension, given or
    typed, takes `.GTH`. That file loads at the start when it exists; else the theme starts as
    DARK.
  - The left of the screen is a sample form in the theme. The right lists the 15 roles, each
    with a sample and its background and foreground as hex digits. A change shows at once.
  - Up and Down choose a role. Left and Right step its background or foreground through the 16
    colors. Tab switches between the background and the foreground. 1, 2 and 3 start again
    from DARK, LIGHT and GRAY.
  - L and S load and save. An input box asks for the name first; Cancel or Esc there keeps the
    name and does nothing.
  - Load of a file that does not exist shows `Not found:` in a message box. Save of a file
    that exists asks `exists. Replace it?`, and No writes nothing. A file that does not open
    for writing shows `Cannot write`.
  - Esc ends it. When the theme differs from the one last loaded or saved, it asks `The theme
    is not saved. Quit anyway?` first.
  - The status line gives what Load and Save did. At the end the console color it started with
    comes back. The exit code is 0.
- `GUIDEMO` is a utility, `GUIDEMO.COM`, that shows each part of GUI Forms. It starts in the
  GRAY theme.
  - The main form has the menus Program (Memory, Exit) and Demos (Forms, Controls, Memo, Lists,
    Dialogs, Files, Look), and a button for each item. F10, or Alt and a menu's letter, opens a
    menu. Alt and a button's letter presses it. Esc ends the program.
  - Memory shows the low RAM the program fills, the RAM banks by owner, the free bytes of the
    string heap, and a map of the banks.
  - The status line gives how each demo ended and what it returned. The exit code is 0.
- `WHERE name [SILENT]` prints the path of the program the shell runs for `name`:
  `C:\sys\HEAD.COM`. It is for the command line and scripts.
  - The look-up is the shell's. A name with an extension is looked for as typed, any other
    as `NAME.SCOM`, then `NAME.COM`, then `NAME.CMD`. A name with a directory is looked for
    there only, any other in the current directory, then in each directory of `PATH$`.
  - Only the first match prints. A match in the current directory prints after the drive
    and the current directory.
  - Aliases and the shell's statements are not looked up. A name with `*` or `?` names
    nothing.
  - It sets `P1$` to the path, and to an empty string when nothing is found. `SILENT`, in
    capitals, prints nothing.
  - A name not found prints `File not found` and gives exit code 1. No name prints
    `Required parameter missing` and gives exit code 2. The exit code is 0 otherwise.
- `MEM [SILENT]` prints the free low RAM, then the free 8 KB RAM banks and their kilobytes,
  such as `38655 bytes low RAM free` and `53 banks free, 424 KB`.
  - The free low RAM is the program area, `$0801-$9EFF`. It is fixed: `exec` gives each
    program all of it.
  - It gets the bank count from `bank_alloc` with a size of 0 (section 3).
  - The banks that hold the saves of the programs that ran `MEM` are not free.
  - It sets `P1$` to the number of free banks and `P2$` to the free low RAM bytes.
    `SILENT`, in capitals, prints nothing.
  - The exit code is 0.
- `EXIST name` is for scripts. It tells whether a file or a directory `name` exists, and prints
  nothing.
  - It takes one name with no wildcard. It does not check for a wildcard.
  - It sets `P1$` to `1` when the name exists and to `0` when it does not. With no name `P1$`
    stays empty.
  - The exit code is 0 when the name exists, 1 when it does not, and 2 with no name. The shell
    does not read the exit code.

Tab completion:

- At the prompt Tab completes the last word of the line: the word after the last space outside
  quotes. A quote at its start is not part of the name.
- The matches come in this order. For a first word with no directory part and no dot, the
  statement names that start with it, in any case. Then the files and directories that match
  the word and `*`, with `.*` added when its name part has no dot; a directory has a `\` after
  it, and a name that starts with `.` is left out. Then, for a first word, the `.SCOM`,
  `.COM` and `.CMD` files that match in each directory of `PATH$`, shown without the extension.
- The statement names are `BUILTIN_NAMES$` in `CMDSHELL.UXI`. It leaves out the script
  statements `ENDIF`, `ENDREP`, `GOSUB`, `GOTO`, `IF`, `INPUT`, `ONERROR`, `PAUSE`, `REM`,
  `REPEAT`, `RETURN` and `WAIT`. `EXIT` is in it. The others but `REM` are in `SCRIPT_NAMES$`, for `-?`.
- After a first word `CD`, `CHDIR`, `RD` or `RMDIR`, Tab gives directories only.
- Each Tab puts the next match in place of the word, and Shift+Tab the one before. After the
  last comes the first. A word with no match stays as it is.
- A line that Tab did not leave starts again from its first match.
- A match with a space goes in quotes. A directory's closing quote is left off, so a name can
  follow it: `CD Z` and Tab gives `CD "Z DIR\`.
- A word that ends in a quote finds no match.

Line editing, in `con_edit` when it gets the lines kept:

- Left and Right move the cursor one character, Home to the start of the line and End after its
  last character. Del deletes the character at the cursor, Backspace the one before it.
- A typed character goes in at the cursor. Ins changes to overwrite mode, where it takes the
  place of the character there, and back. Each new line starts in insert mode. The cursor is a
  half block in overwrite mode, and a block in insert mode.
- Enter takes the whole line, wherever the cursor is. Tab completes the last word and leaves the
  cursor after it. Up and Down show another line with the cursor after its text.
- XBASE's dot prompt has the same keys.

Command history:

- The shell keeps the last 8 lines typed at the prompt in its own RAM, as records of 128
  bytes, and passes them to `con_edit` through `DOS.CON_PROMPT`. Up brings back the line
  before, and Down the line after. Down past the newest gives an empty line.
- An empty line, a line over 127 characters, or a repeat of the newest, is not kept.
- `exec` saves the history with the shell. It ends when the shell ends.
- XBASE keeps its last 10 lines the same way, at `$BB00` of its variables' bank, reads them
  from `C:\sys\xbase\cmds.bin` at start and saves them there at `QUIT`.

## 9. Reuse

- x16-rom is BSD-2. These parts are ported from it as drivers or kernel code, with their copyright
  headers:
  - SD card over SPI, and FAT32. The FAT32 library is `fat32/` at master `fbe32a6`:
    `src/asm/fat32.s`, `fat32_match.s`, `fat32_lib.inc` and `fat32_regs.inc`. Each file's
    header lists its changes.
  - SMC over I2C, the keyboard and the mouse
  - the RTC
  - the VERA console and the charset
- Checklist for each file ported from x16-rom:
  - Read its own header for its licence. A subfolder can differ from the top-level `LICENSE`.
  - Keep its copyright notice, the two BSD-2 conditions and the disclaimer in the source.
  - Add its copyright notice and the BSD-2 text to `NOTICE`.
- `build.py` copies `LICENSE` and `NOTICE` into `build/` beside the ROM image. BSD-2 requires
  the notice with every binary.
- New code: the kernel, the gate, the API, the monitor and the shell.
- Ideas taken:
  - MS-DOS 2.0: handles, the system file table, the driver chain and its commands, the PSP,
    `exec` and exit codes, the environment, `CONFIG.SYS`, `AUTOEXEC.BAT`, batch files, pipes
    through temporary files, TSRs, the break and disk error handlers, the error numbers.
  - CP/M-65: relocatable programs.
  - A syscall gate in RAM, so the kernel spans ROM banks.

## 10. Tools and build

| Tool | Where |
|---|---|
| ca65, ld65 V2.19 | `tools/cc65/bin`, in the repo, zlib licence |
| x16emu R49 | `C:\8bitProgramming\x16emu\x16emu.exe` |
| Python 3.13 | `C:\Users\Admin\AppData\Local\Programs\Python\Python313\python.exe` |
| UXCBASIC | `UXCBASIC/`; its compiler pyuxc, in `UXCBASIC/pyuxc/`, runs on the PC |
| 64tass 1.60 | `tools/64tass`, for the UXCBASIC templates |

Folders:

| Folder | Holds |
|---|---|
| `src/asm/` | layer 0 and the asm parts of layer 1 |
| `src/bas/` | the shell and the programs the tests run |
| `lib/` | the UXCBASIC library (section 2, `DOS.UXI`) |
| `src/scom/` | the commandlets and `SCOM.UXI` |
| `src/dos/` | the DOS utilities and their text files |
| `src/utils/` | the utilities, a folder each, for the card's `\sys` |
| `tools/` | `api.py`, the generator, `build.py`, `tests.py` |
| `tools/cc65/` | `ca65.exe`, `ld65.exe` and the cc65 licence |
| `tests/` | test programs and their expected output |
| `docs/` | this plan, `HANDOFF.md`, the generated API reference |
| `build/` | the ROM image, the SD card image, logs |

- `build.py` runs ca65 and ld65 from `tools/cc65/bin` only, never from `PATH`.
- `build.py` assembles the ROM, compiles each `src/bas/NAME.UXB` to `build/bas/NAME.COM` with
  `tools/uxb.py`, and puts `CMDSHELL.COM` and `ROMSHELL.COM` in the root of the SD card image
  and the others in `\TEST`. A compile takes under 0.1 s.
- `uxb.py` compiles with pyuxc for its default target, 6502DOS. A source compiles again when its
  COM file is older than the source, than `UXCBASIC/tpl/UXDOS/UXC.TPL.BIN`, or than a
  file the source includes, or than a file of pyuxc. `#INCLUDE` looks in the source's folder,
  then `lib/`.
- `src/asm/rom.cfg` links ROM banks 0, 1 and 5. `build.py` appends MSBASIC's 6502dos target as
  bank 2, the program of `src/bank3` as banks 3 and 4, bank 5, and the program of `src/bank6`
  as banks 6 to 8, so `build/6502DOS.ROM` is 147456 bytes.
- `src/bank3` holds one `NAME.UXB`, now `ROMSHELL.UXB`, with `#ORG $C000`, `#DATA $0801` and
  `#ROMBANKS 3, 4`; it includes `DOS.UXI`, `HEAP.UXI` and `../bas/CMDSHELL.UXI`. pyuxc compiles
  it to `build/bank3/BANK3.BIN` and `BANK4.BIN`, empty when the program fits bank 3.
  `bank.s` and `bank.cfg`, assembled once a bank with `-D BANK=3` and `-D BANK=4`, put each at
  `$C000` with the IRQ entry and the vectors. `stub.s` assembles to `build/bas/NAME.COM`: it
  selects bank 3 and jumps to `$C000`. ld65 stops the link when the code reaches `$FFA0`.
- `tools/mksd.py` writes an SD card image from a folder: an MBR, one partition of type `$0C` at
  sector 2048, and FAT32. A name that is 8.3 goes in as its 8.3 name in capitals. Any other
  name, up to 255 characters, goes in as a long name as typed, with an 8.3 alias `BASE~N.EXT`.
  `build.py --card` makes `build/6502DOS.IMG` from the folder `card`, 4 MB with 1 sector per cluster:
  6016 clusters, 3008 KB. Files saved on that image stay in it, and the next `--card` overwrites
  them.
- The folder `card` is the whole card. Git tracks all of it but its empty folders and
  `card/sys/temp`. The build writes its programs there. `CMDSHELL.COM`, `ROMSHELL.COM` and
  `BASIC.COM` go in `card/sys`. The other `src/bas` programs and the entries of `tests/sd` go in
  `card/TEST`.
- `build.py --release` builds as above, then empties `build/release` and fills it with `6502DOS.IMG`,
  `6502DOS.ROM`, `LICENSE`, `NOTICE`, the files of `tools/release`, and x16emu with the DLLs it
  loads in the folder `x16emu`. `tools/release` holds `RUN.BAT`, which starts x16emu with the
  ROM and the card, and the licences of x16emu, SDL2, zlib and winpthreads. That `6502DOS.IMG` is
  4 MB and holds the folder `card` less the names in `RELEASE_SKIP`, `CMDSHELL.COM`,
  `ROMSHELL.COM`, `MSBASIC.COM`, `DOS` and `UTILS`. `RELEASE_SKIP` holds `TEST`, `WIDE.TXT`,
  `BIG.TXT`, `ss111`, `test.PAL`, `test.SPR`, `gobugs.cmd`, `*.HIS`, the history files of `XT`, and
  `cmds.bin`, the history of XBASE.
  Then it zips `build/release` to `release/6502DOS-VERSION-win.zip`, under the folder
  `6502DOS`. VERSION comes from `VERSION` and `VERSION_LABEL` in `tools/api.py`, as in
  `0.1.0-beta1`. The folder `release` is tracked.
- `build.py --force` rebuilds the template tables and compiles every program, stale or not.
  `build.py --list` prints each program as its group, name, state (`stale`, `fresh` or `rom`),
  source and program, split by tabs. `build.py --only NAME...` compiles the named stale
  programs. A `rom` program needs a full build.
- `tests.py --list` prints each test as its group (`tests` or `msbasic`), name and state
  (`stopped` or `run`), split by tabs.
- `tools/gui/buildgui.py` is a tkinter window over `build.py` and `tests.py`, which it runs as
  subprocesses with the repo's Python. The Build tab lists the programs; the Tests tab lists
  the tests and runs one at a time. Output goes to a shared log pane. Stop kills the run's
  process tree by PID. Each run's time is kept in `build/gui-baselines.json`; a run past twice
  its baseline plus 5 s logs a warning. `MKGUI.BAT` freezes it with `tools/gui/buildgui.spec`
  to `BUILDGUI.EXE` in the repo root, which git ignores.
- `tools/fatcheck.py IMAGE` checks a card image: the FATs are equal, no cluster is lost or in
  two chains, and each file's chain fits its size. Each run of long-name entries must count
  down from the entry with bit 6 to 1, hold one checksum, type 0 and cluster 0, and end at the
  8.3 entry whose checksum it holds. A run cut by a deleted entry, another run or the end of
  the directory is reported as an orphan.
- Trap: `fatcheck.py` lists lost clusters on each test card. They are the clusters of the
  program block that `tests.py` reserves and the programs leave unused, which the FAT marks
  as bad.
- The emulator runs `x16emu -rom build/6502DOS.ROM -fsroot card`, or with `-sdcard build/6502DOS.IMG`
  in place of `-fsroot card`.
- `build.py` copies the ROM to `build/TEST.ROM` with the byte `boot_shell` 0, found through the
  label file. `TEST.ROM` boots to the monitor, `6502DOS.ROM` to the shell (section 8).
- `tests.py` boots `TEST.ROM`, except for the tests in its list `SHELL_ROM_TESTS`, which boot
  `6502DOS.ROM`.
- The emulator's host file system needs the stock KERNAL. 6502DOS reads files only from the SD
  card image.
- `tests.py` boots a test ROM headless and compares what it prints with a golden file, as in
  UXCBASIC. A test that has not printed its whole golden file within 5 s fails.
- `tests.py --update` runs each test for 4.5 s (`UPDATE_SECONDS`) and writes `NAME.OUT` from
  what it printed.
- The test output channel is `x16emu -echo raw`. It prints A each time the PC reaches `$FFD2`,
  which jumps to `con_out`. Every console write goes through `$FFD2`.
- Trap: x16emu turns on `-echo` only when ROM bank 0 holds `MIST` at `$FFF6`.
- Trap: x16emu's stdout turns LF into CR LF, so a console CR LF arrives as CR CR LF.
  `tests.py` folds it back.
- Trap: Windows reserves the file names `CON`, `NUL`, `AUX`, `PRN`, `COM1`–`COM9` and
  `LPT1`–`LPT9`, with any extension. A source file named `con.s` cannot be opened.
- x16emu prints `Unable to find KERNAL cbdos_flags` for a ROM without the stock symbols.
  `tests.py` drops that line.
- A test types keys with `x16emu -bas`: first `tests/NAME.S`, a program that `tests.py`
  assembles to run at `$1000` and types in with the monitor's `E`, or `RUN NAME.COM` for
  `tests/NAME.UXB`; then the lines of `tests/NAME.IN`.
- Every test runs with an SD card image that `tests.py` makes from `tests/sd`: 256 MB, 2
  sectors per cluster and 259079 clusters (`CLUSTERS`), so files cross sectors and clusters.
  The programs go in a block of 4096 clusters (`RESERVE`) after the files of `tests/sd`. Its
  root also holds the COM files in
  `build/bas`, each `tests/com/NAME.S` assembled to `NAME.COM` with its code from `$0801`, and each
  `tests/com/NAME.UXB` compiled to `NAME.COM`. A test runs these as child programs. x16emu prints
  `SD card attached.`, and `tests.py` drops that line.
- Trap: x16emu `-bas` reads `\X` as a hex escape, so `Q:\X` types `Q:` and one byte. Test input
  avoids `\X`.
- Trap: `-bas` writes into the keyboard queue at `$A800` and its count at `$A80A` in RAM bank 0.
  It starts once the PC reaches `$FFCF`, and writes only while the I flag is clear. So
  every console read goes through `$FFCF`, and the console takes from the queue with I set.

## 11. Order of work

Each step boots and shows something, and each has a test.

0. Skeleton: `build.py`, the ld65 config, a ROM that boots to a colored screen, and `tests.py`
   with one boot test.
1. The memory map and `tools/api.py` with its generator.
2. Console: reset, stack, IRQ, the `CON` driver with scrolling, CR and LF and a cursor, and the
   SMC keyboard. Keys echo to the screen.
3. Gate and monitor: the syscall gate, the driver chain with `CON` and `NUL`, handles 0, 1 and 2,
   and an asm monitor in ROM with commands named after MS-DOS `DEBUG`: `D` dump, `E` enter,
   `F` fill, `G` go.
4. Reading files: the SD block driver, FAT32 read, drive letters, `findfirst`, and `DIR` and
   `TYPE` in the monitor.
5. Programs: `exec`, `exit`, the PSP with its command tail, and the KERNAL console entries.
   A UXCBASIC "hello" runs from the SD card and prints its command tail.
   5b. The KERNAL file entries: `SETLFS`, `SETNAM`, `OPEN`, `CLOSE`, `CHKIN`, `CHKOUT`, `CLRCHN`,
   `READST`, `LKUPLA`, and logical file 15. A UXCBASIC program reads a file.
6. CBM DOS leaves. A program works with handles only: no device numbers, logical files,
   secondary addresses, command channel, status lines, `@0:NAME,S,W` names or `$` listings.
   6a. `lib/DOS.UXI`: each call goes to the jump table at `$0340` through `SYS`, with
       its arguments in A, X, Y and `r0–r15`. Calls not written give error 1. `DOSAPI` runs on
       6502DOS against `tests/sd`.
   6b. The kernel's file calls, each with a test: the current directory of each drive with `.`
       and `..` (`chdir`, `getcwd`); `seek`; FAT32 write (`write` to a file, `create`); `delete`,
       `rename`, `mkdir`, `rmdir`, `diskfree`; `dup`, `dup2`; `ioctl` input status (MS-DOS 44h
       subfunction 6), which UXCBASIC's `EOF` uses.
   6c. The stock harness goes: the stock `DOS.UXI`, the stock tests, the stock branch of
       `tools/tests.py`, and the folder choice in `tools/uxb.py`.
   6d. A 6502DOS target in pyuxc (UXCBASIC plan section 5).
       - pyuxc compiles for 6502DOS. The stock ROM is not supported; `compile_file`'s
         `target` is `"stock"` in UXCBASIC's `compare.py` only.
       - `tpl/MKTPL.PY` builds a second table, `tpl/UXDOS/UXC.TPL.BIN`, with `tpl/UXDOS/SYS.ASM`
         and `tpl/UXDOS/R-FILE.ASM`. Its record ids are the stock table's.
       - `OPEN` passes the name as it is. It calls `open` with access 0 for `O.READ`, `create`
         for `O.WRITE`, and `open` with access 1 for `O.APPEND`, then `create` when the file is
         missing. `O.WRITE` and `O.APPEND` then `seek` to the end. Carry set gives `NOFILE`.
       - `PRINT` sends a string with one `write` to the output handle, 1 or the handle of
         `PRINT #`. A line ends with CR LF. `INPUT` reads with `con_line`. `EOF` calls `ioctl`
         input status. `POS` calls `con_cursor`. `GETKEY` calls `con_status`, then `con_in`.
       - The startup and exit drop the `$0372` charset save and the screen rewrite. `END` calls
         `exit` with code 0, and `END code` with that code. A run-time error exits with code 255.
       - Calls 40 to 42, `con_out`, `con_in` and `con_cursor`, are in the jump table.
       - UXCBASIC's `tests.py` runs its tests on this ROM.
   6e. The KERNAL entries leave the ROM: the file entries, the PSP's `$30–$45`, `CHANNEL_CMD`,
       `tests/KERNAL.*`, and `CHROUT`, `CHRIN`, `GETIN`, `PLOT`, `screen_set_charset` and the
       `$0372` byte. In their place:

       | KERNAL | 6502DOS call | MS-DOS |
       |---|---|---|
       | `CHROUT` | `con_out`: writes the character in A | 02h |
       | `CHRIN` | `con_in`: waits for a key, returns it in A, no echo | 08h |
       | `GETIN` | `con_status`, then `con_in` | 0Bh, 08h |
       | a string through `CHROUT` | `write` to handle 1 | 40h |
       | `PLOT` | `con_cursor`: gets the row and column with carry set, sets them with carry clear | BIOS 10h, 02h and 03h |
       | `screen_set_charset`, `$0372` | none: the console keeps CP437 | |

       The three calls are in the jump table from 6d. `con_in` still passes through `$FFCF` and
       `con_out` through `$FFD2`, and `MIST` stays at `$FFF6`, for x16emu's `-bas` and `-echo`
       (section 10). Those addresses are not API. Call 16 stays free, so the calls after it keep
       their numbers.
       UXCBASIC's tests that called `$FFD2`, or wrote the sector buffer at `$0400` or the kernel
       variables at `$0600`, moved to `pyuxc/cases`, where they match their GPC golden. Their
       copies in `tests/` call `con_out` at `$03B8` and use `$9E00–$9E11`, the top of program RAM:

       | In `pyuxc/cases` | In `tests/` |
       |---|---|
       | `ASM1` | `ASMBYTES` |
       | `ASM2` | `ASMOPS` |
       | `DIMAT` | `DIMADDR` |
       | `SYS1` | `SYSREGS` |
       | `EXPR2` | `EXPRPEEK` |
       | `POINTER` | `POINTERS` |
       | `RECORD2` | `RECSTR` |

       `ERRSYS` keeps `SYS $FFD2` and `ERRATKIND` keeps `AT $0400`: neither compiles, so neither
       runs. `ZP_MODE` (`$27`) is defined in UXCBASIC's stock table only.
   Order: 6a, then 6b and 6d, 6c when 6b is done, 6e when 6d is done.
7. `CMDSHELL`, the BASIC shell of section 8, built with the one `DOS.UXI`:
   7a. `PRINT` of strings and numbers, `CLS`, `VERSION`, `END`. They replace the first 7a's
       `VER`, `ECHO` and `EXIT`.
   7b. The variables `A` to `Z` and `A$` to `Z$`, `=`, expressions, `PRINT` lists, `INPUT`.
   7c. `FILES`, `LIST`, `CHDIR`, `MKDIR`, `RMDIR`, `DELETE`, `RENAME`, `COPY`, `CURDIR$`.
   7d. `A$` to `Z$` in VARBANK. The slots `P1$` to `P9$` in VARBANK's system descriptors.
       Running `.SCOM` and `.COM` by name, with `PATH$`. `RUN`.
   7e. Scripts, in five parts:
       7e1. A `.CMD` file, read and run one line at a time. `ONERROR`, script arguments,
            `STARTUP.CMD`.
       7e2. Labels, `GOTO`, `GOSUB`, `RETURN`.
       7e3a. `IF` and `ENDIF`, with the six comparisons.
       7e3b. `REPEAT` and `ENDREP`, on the stack `GOSUB` uses.
       7e4. The shell's chains on one value become UXCBASIC's `SELECT CASE`.
   7f. `SETSYS`, `BIND`, `PROMPT$`, `EDITOR$`.
   7g. `TO`, `APPEND`, `FROM`, and the pipe.
   7h. `LOCATE`, `BEEP`, `WAIT`, `PAUSE`, `COLOR`.
   7i. The commandlets of section 8, one a part: 7i1 `EXIST`, 7i2 `DISKFREE`, 7i3 `DISKINFO`,
       7i4 `WHERE`, 7i5 `HELP`, 7i6 `DATE`, `TIME` and `UPTIME` on the clock calls. `MEM`
       comes with step 10. The DOS utilities `VIEW`, `TREE`, `MORE`, `HEAD`, `TAIL`,
       `GREP`, `XCOPY`, `HELPBAS` and `HELPXBASE`, and the utility `HDIR`, follow, one a part.
8. `SYSINIT.COM` with `CONFIG.SYS` and `DEVICE=`. Until then the ROM runs `C:\sys\ROMSHELL.COM`
   itself (section 8).
9. Layer 1 moves to UXCBASIC, one part at a time, as the compiler features land. The parts that
   need nothing new (section 2) are written as `.UXI` libraries first and tested on 6502DOS.
10. The bank allocator: `bank_alloc` and `bank_free`, `exec`'s saves from it, `str_heap`'s
    check of the owner, `MEM`, then `keep`. Extended memory blocks, `xms_alloc`, `xms_free` and
    `xms_move`, follow when a RAM disk or a UXCBASIC array that spans banks needs them.

## 12. What UXCBASIC needs

Steps 0 to 8 need nothing new from UXCBASIC but the 6502DOS target of step 6d. A program reads its command tail at `$0780` with
`PEEK`. Section 2 lists which parts need which feature. Step 9 needs these features. They are in
the UXCBASIC plan, section 5, in this order:

1. **Records with `AT`.** `TYPE ... END TYPE` declares a record of `BYTE`, `WORD` and
   `STRING * n` fields. A record at a fixed address describes a kernel table: an SFT entry, a
   DPB, the PSP.
2. **`LONG`**, a 32-bit unsigned type. File sizes, positions and FAT32 sector numbers are 32-bit.
   A 32-bit field is two `WORD` fields until `LONG` exists.
3. **Banked variables:** `DIM SFT(15) AT $A000 BANK 0` puts a kernel table in banked RAM.
4. **Calling a `SUB` by address:** `CALL AT P%`, where `P% = AddrOf(KOPEN)`. Driver vector
   tables need it.
5. **Register-entry `SUB`.** A `SUB` entered by `JSR`, with the registers as variables:

   ```
   SUB KOPEN() REGS        ' REG.A, REG.X, REG.Y hold the registers on entry
     IF REG.A = 0 THEN RETURN ERROR 12   ' sets carry, A = 12
     REG.X = HANDLE                       ' X on exit
   END SUB
   ```

   Such a `SUB` is a valid entry in the jump table.
6. **ROM-able output.** Written in pyuxc. `#ORG address` puts the code at the address, with no
   load address in the file. `#DATA address` puts the string literals, the variables and the
   array space at a RAM address outside the file. The startup copies the literals there and
   clears the rest. The runtime's writable bytes are data
   records after the array space. No runtime template writes its own code or a source string.
   `#ROMBANKS first, second [, third]` splits a program across two or three ROM banks.
7. **Relocatable output.**

`LONG` and records are the features being written in UXCBASIC now.

pyuxc's `#REGION_SLOT n` runs a program's `SUB`s from RAM banks at `$A000`, a bank a region,
through `bank_call` (section 3).

Layer 1 does not need arrays that span RAM banks, in the UXCBASIC plan section 5. Programs use
them for data larger than 8 KB, and on 6502DOS their banks come from one extended memory block
(section 3).

pyuxc compiles for 6502DOS (step 6d). The stock ROM is not supported. UXCBASIC's tests run on
the 6502DOS ROM. A program's start-up stores the page of the end of its variables in `PSP_TOP`
(section 7), with the template `T_TOP`: 5 bytes.

The UXCBASIC compiler is pyuxc, in Python, and programs are compiled on the PC and copied to the
SD card image. The GPC BASIC compiler is frozen. The compiler runs on 6502DOS only once UXCBASIC
is self-hosted. UXCEDIT is GPC BASIC, and the GPC runtime needs the stock KERNAL, so it does not
run on 6502DOS.

## To do

- Refactor every help: `HELP`, `HELPBAS`, `HELPXBASE`, `TED.HLP`, `HELPED`, and the `HELP` statement
  of MSBASIC.

## 13. Still to decide

Each item waits until after beta 1. What the other sections say of it is unstable and may
change.

- The rest of the PSP: the handlers, the environment's bank.
- Which ROM bank holds which part past bank 4.
- Whether `A:` and `B:` stay free, or go to IEC drives.
- FAT12 and FAT16: the kernel reads FAT32 only.
- The calls not written: `attrib` and `filetime` (`docs/API.md`). Their
  numbers hold. Their registers may change.
- The shell (section 8):
  - Whether a child program sees `PATH$` and the other system variables, through the
    environment (section 7).
  - Whether one Markdown reference, `docs/SHELL.md`, holds the shell language, and
    `tools/build.py` makes the shell topics of `HELP.HLP` from it.
- Graphics, sound and loadable drivers: not before step 5 works.
- The 65C816: not in the first version.
- What `xms_move` does when the source and the destination overlap.
- How a program reads the bank list of a block, for a UXCBASIC array that spans banks.
- String heaps (section 3): which of VARBANK's system descriptors 14 to 31 go to which use;
  whether `str_free` of the last block lowers the bump pointer, so a temporary string costs no
  GC; how UXCBASIC's strings use a heap.
