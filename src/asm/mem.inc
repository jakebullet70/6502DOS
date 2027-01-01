; 6502DOS memory map, PLAN section 3, and the I/O registers in use.

; Zero page
RAM_BANK      = $00             ; selects the RAM bank at $A000-$BFFF
ROM_BANK      = $01             ; selects the ROM bank at $C000-$FFFF
r0            = $02             ; r0-r15: the API registers, 2 bytes each
r1            = $04
r2            = $06
r3            = $08
r4            = $0A
r5            = $0C
r6            = $0E
r7            = $10
r8            = $12
r9            = $14
r10           = $16
r11           = $18
r12           = $1A
r13           = $1C
r14           = $1E
r15           = $20
PROGRAM_ZP    = $22             ; $22-$7F: the program
KERNEL_ZP     = $80             ; $80-$A8: the kernel; rom.cfg lays it out
PROGRAM_ZP_HIGH = $A9           ; $A9-$FF: the program

; RAM
STACK         = $0100
PSP           = $0200           ; $0200-$027F: the PSP of the running program
PSP_STACK     = $0200           ; the stack pointer exec called the program with
PSP_HEAP      = $0201           ; the RAM bank of the program's string heap
PSP_TOP       = $0202           ; the program's last page, the last one exec saves; >PROGRAM_END
                                ; until the program sets it
PSP_BREAK     = $0203           ; what Ctrl+C does: a BREAK_ mode of api.inc
PSP_HOOK      = $0204           ; the program's IRQ hook: its address, 0 in the high byte for none,
                                ; then its RAM bank
PSP_BRK       = $0207           ; the program's BRK hook, as PSP_HOOK
PSP_CHAIN     = $020A           ; not 0: the next exec runs its program in place of this one
PSP_HANDLES   = $0218           ; 20 handles, each an SFT entry number, $FF when closed
HANDLES       = 20
PSP_PATH      = $022C           ; a length byte, then the path exec ran the program with
PATH_MAX      = 83              ; the longest path PSP_PATH keeps
PSP_SIZE      = $80
.assert PSP_PATH + PATH_MAX + 1 = PSP + PSP_SIZE, error, "the path ends the PSP"
KERNEL_RAM    = $0280           ; $0280-$02F7: kernel variables, segment KERNELRAM
; The request of a block driver's input command. The kernel fills it before each call.
BLK_UNIT      = $02F8           ; the unit
BLK_COUNT     = $02F9           ; the number of sectors, 1 to 255
BLK_BUFFER    = $02FA           ; where the sectors go, 2 bytes
BLK_SECTOR    = $02FC           ; the first sector, 4 bytes, the low byte first
GATE_PAGE     = $0300           ; $0300-$0309 free, SHARED_HEAP, BELL_LEVEL, SYS_A to SYS_P, the gate,
                                ; the call entries
SHARED_HEAP   = $030A           ; the RAM bank of VARBANK: the machine's last. HEAP.SYI reads it
BELL_LEVEL    = $030B           ; the bell's volume, 0 to 63; con_init sets 63, VOL.SCOM changes it
; Trap: SysBAS's SYS loads A, X, Y and P from these four bytes and stores them back.
; The gate and the vectors must not use them.
SYS_A         = $030C
SYS_X         = $030D
SYS_Y         = $030E
SYS_P         = $030F
; The gate code runs at $0310-$033F. GATE_ENTRIES, the first call entry, is in api.inc.
PROGRAM_LOW   = $0400           ; $0400-$07FF: the program. exec writes the next two before the start
; Trap: programs built before the PSP moved read the bank of their string heap here, and STR_SET
; of their HEAP.SYI writes to that bank.
OLD_PSP_HEAP  = $0701
COMMAND_TAIL  = $0780           ; a length byte, then the text after the program's name, then CR
TAIL_MAX      = 126             ; the longest command tail
PROGRAM       = $0801           ; $0801-$9EFF: the program
PROGRAM_END   = $9EFF
; exec saves the parent's PSP, its zero page, r0 to PROGRAM_ZP_END and PROGRAM_ZP_HIGH to $FF, and
; its pages from PROGRAM_LOW to PSP_TOP to a run of banks from bank_alloc. EXEC_LEVELS programs run
; one inside another at most, while the saves fit.
PROGRAM_ZP_END = $7F
EXEC_LEVELS   = 4
BANKED_RAM    = $A000           ; $A000-$BFFF, the bank in RAM_BANK
ROM           = $C000           ; $C000-$FFFF, the bank in ROM_BANK

; The RAM bank before VARBANK, taken only when the calls go to the host: hostfs.inc's directories
; of the searches in progress, 128 bytes each, and its window on a listing.
HOST_DIRS     = $A000
HOST_WINDOW   = $B400
HOST_ITEM_SIZE = 42
HOST_WINDOW_COUNT = 73
.assert HOST_WINDOW + HOST_WINDOW_COUNT * HOST_ITEM_SIZE <= ROM, error, "the window fits the bank"

; A string heap (strings.s): a RAM bank of string blocks. VARBANK is the shared one. SHARED_HEAP
; holds its bank.
HEAP_BUMP     = $A000           ; the address of the next block
HEAP_FLOORS   = $A002           ; a word for each exec depth: the lowest block GC moves
HEAP_SYSTEM   = $A00C           ; VARBANK: the system descriptors, SYSTEM_STRINGS words
SYSTEM_STRINGS = 32
VARBANK_BLOCKS = HEAP_SYSTEM + 2 * SYSTEM_STRINGS
.assert HEAP_FLOORS + 2 * (EXEC_LEVELS + 1) = HEAP_SYSTEM, error, "a floor for each exec depth"

; RAM bank 0
SFT           = $A000           ; the system file table: SFT_COUNT entries of SFT_SIZE bytes
SFT_COUNT     = 16
SFT_SIZE      = 16
SFT_REFS      = 0               ; the number of handles that refer to the entry, 0 when free
SFT_ACCESS    = 1               ; 0 read, 1 write, 2 read and write
SFT_DRIVER    = 2               ; the address of the driver header, 2 bytes
SFT_FLAGS     = 4               ; SFT_DEVICE for a device, SFT_LIB for a file
SFT_CONTEXT   = 5               ; a file: its context in the FAT32 library
SFT_POS       = 6               ; a file: the position, 4 bytes
SFT_FILE_SIZE = 10              ; a file: the size, 4 bytes
SFT_STATE     = 9               ; the bytes from SFT_CONTEXT to the end of SFT_FILE_SIZE
SFT_DEVICE    = $80
SFT_LIB       = $01
FAT32_RAM     = $A100           ; $A100-$A7FF: the FAT32 library's variables, FATRAM in rom.cfg
FAT32_BUFFER  = $A900           ; $A900-$AAFF: the FAT32 library's sector buffer, FATBUFRAM
RENAME_PATH   = $AB00           ; $AB00-$ABFF: api_rename's new path
BANK_OWNER    = $AC00           ; $AC00-$ACFF: the owner of each RAM bank (banks.s)
FAT32_CONTEXT_RAM = $AD00       ; $AD00-$AEFF: the FAT32 library's contexts, 32 bytes each
HOST_CWD      = $AF00           ; $AF00-$AF4F: hostfs.inc's current directory, from the root
HOST_LINE     = $AF50           ; $AF50-$AFCF: hostfs.inc's line of a listing or a status
HOST_PATHS    = $B000           ; $B000-$B7FF: hostfs.inc's path of each channel, 128 bytes each
FAT32_FAT_BUFFER = $B800        ; $B800-$B9FF: the FAT32 library's FAT sector buffer, FATCACHERAM
MONITOR_LINE  = $BA00           ; the monitor's input line: maximum, length, text
MONITOR_OUT   = $BA80           ; the monitor's output line, and its byte list for E and F
MONITOR_END   = $BB00
BANK0_VARIABLES = $BB00         ; $BB00-$BFFF: the drive table, and the variables of reg.s and
                                ; monitor.s, segment BANK0RAM
BANK_SYSTEM   = $FF             ; BANK_OWNER: a kernel bank, or a bank the machine lacks
BANK_FIRST    = $80             ; BANK_OWNER: the first bank of a run
BANK_KEPT     = $FE             ; BANK_OWNER: a bank of a program that ended with keep

; Directory entry attributes
ATTR_READ_ONLY = $01
ATTR_HIDDEN   = $02
ATTR_SYSTEM   = $04
ATTR_LABEL    = $08
ATTR_DIR      = $10
ATTR_ARCHIVE  = $20
ATTR_LONG_NAME = $0F

; Directory entry fields
DIR_ATTR      = 11
DIR_CLUSTER_HIGH = 20
DIR_TIME      = 22
DIR_CLUSTER_LOW = 26
DIR_FILE_SIZE = 28
; Trap: x16emu -bas pastes characters into KBD_QUEUE and counts them in KBD_COUNT, the stock
; KERNAL's keyboard queue. It starts once the PC reaches CHRIN, $FFCF.
KBD_QUEUE     = $A800           ; 10 characters, the oldest first
KBD_QUEUE_SIZE = 10
KBD_COUNT     = $A80A
; The keycodes irq took from the SMC that no program has read yet, a ring: they run from
; KBD_TAIL to the one before KBD_HEAD, and both are the same when there is none.
KBD_HEAD      = $A80B           ; the index of the next keycode to put in
KBD_TAIL      = $A80C           ; the index of the next keycode to take out
KBD_LAST      = $A80D           ; the last keycode from the SMC
SMC_FAST      = $A80E           ; bit 7 set when the SMC has the fast read (mouse.s)
KBD_CODES     = $A810
KBD_CODES_SIZE = 64
; What smc_read last took from the SMC, and the mouse (mouse.s). smc_init zeroes it to MOUSE_END.
SMC_EVENT     = $A850           ; a keycode, 0 for none, then a mouse packet, its first byte 0 for none
MOUSE_SIZE    = $A855           ; the bytes of a mouse packet, 3 or 4; 0 while the mouse is off
MOUSE_BUTTONS = $A856           ; bit 0 the left, 1 the right, 2 the middle button held
MOUSE_WHEEL   = $A857           ; the wheel's steps since the last mouseget, signed
MOUSE_AT      = $A858           ; the pointer's place across, then down, 2 bytes each
MOUSE_MAX     = $A85C           ; the last place across, then down, 2 bytes each
MOUSE_HALF    = $A860           ; 1 when a place across is half a pixel, and 2 bytes on down
MOUSE_CLICK   = $A863           ; 1 when smc_fill stopped at a packet that changed the buttons
MOUSE_END     = $A864
.assert KBD_CODES + KBD_CODES_SIZE <= SMC_EVENT, error, "KBD_CODES ends below SMC_EVENT"
.assert MOUSE_END <= FAT32_BUFFER, error, "the mouse's variables end below FAT32_BUFFER"

; Driver header, PLAN section 6
DRV_NEXT      = 0               ; the next driver in the chain, $FFFF for the last
DRV_ATTR      = 2               ; DEV_ bits
DRV_ABI       = 3               ; the ABI version, DRV_ABI_VERSION
DRV_COUNT     = 4               ; the number of vectors
DRV_NAME      = 5               ; a character device's name: 8 bytes, padded with spaces
DRV_VECTORS   = 13              ; a vector for each command, 0 when the driver lacks it
DRV_ABI_VERSION = 1
DEV_CHAR      = $80             ; a character device
DEV_IOCTL     = $40
DEV_CLOCK     = $08
DEV_NUL       = $04
DEV_STDOUT    = $02
DEV_STDIN     = $01
; Driver commands: the vector slots
DRV_INIT      = 0
DRV_INPUT     = 4               ; r0 buffer, r1 count; returns r1 bytes read
DRV_INPUT_STATUS = 6            ; a character device: returns A = $FF when input waits, else 0
DRV_OUTPUT    = 8               ; r0 buffer, r1 count; returns r1 bytes written
DRV_IOCTL_OUTPUT = 12           ; r0 control data, r1 count, BLK_UNIT; returns r1 bytes taken
; A block driver: DRV_ATTR has DEV_CHAR clear, and DRV_NAME holds the number of units. Its
; input and output commands take the BLK_ request and return carry set and A = the error on a
; fault. They may change BLK_COUNT.

; Drives
DRIVES        = 8               ; A: to H:
FIRST_DRIVE   = 2               ; C:, the drive of the first block unit
; The fields of a drive's DPB, in kernel.s. A substituted drive, made by api_subst, has the
; block driver of its volume, and its \ names the directory at DPB_TOP.
DPB_DRIVER    = 0               ; the block driver header, 2 bytes; 0 when the drive does not exist
DPB_CWD       = 2               ; the current directory's first cluster, 4 bytes; 0 for the root
DPB_TOP       = 6               ; the first cluster of the directory \ names, 4 bytes; 0 for the root
DPB_TOP_LEN   = 10              ; the length of that directory's path from the volume's root
DPB_SIZE      = 16

IO_PAGE       = $9F00           ; $9F00-$9FFF: the I/O registers. A read into it streams.

; VIA 1
VIA1_PRA     = $9F01           ; bit 0 I2C data, bit 1 I2C clock
VIA1_DDRA     = $9F03

; VERA
VERA_ADDR_L   = $9F20
VERA_ADDR_M   = $9F21
VERA_ADDR_H   = $9F22
VERA_DATA0    = $9F23
VERA_DATA1    = $9F24
VERA_CTRL     = $9F25
VERA_IEN      = $9F26
VERA_ISR      = $9F27
VERA_DC_VIDEO = $9F29           ; DC_ registers: with DCSEL 0 in VERA_CTRL
VERA_DC_HSCALE = $9F2A
VERA_DC_VSCALE = $9F2B
VERA_DC_BORDER = $9F2C
VERA_DC_HSTART = $9F29          ; with DCSEL 1, in 4 pixels
VERA_DC_HSTOP = $9F2A           ; with DCSEL 1
VERA_DC_VSTART = $9F2B          ; with DCSEL 1
VERA_DC_VSTOP = $9F2C           ; with DCSEL 1
VERA_DC_VER0  = $9F29           ; with DCSEL 63: 'V', then the major, minor and build numbers
VERA_DC_VER1  = $9F2A
VERA_DC_VER2  = $9F2B
VERA_DC_VER3  = $9F2C
VERA_FX_CTRL  = $9F29           ; with DCSEL 2
VERA_FX_X_INCR_L = $9F29        ; with DCSEL 3, write only
VERA_FX_X_INCR_H = $9F2A
VERA_FX_CACHE_L = $9F29         ; with DCSEL 6, write only: the 32-bit cache, low byte first
VERA_FX_CACHE_M = $9F2A
VERA_FX_CACHE_H = $9F2B
VERA_FX_CACHE_U = $9F2C
VERA_L0_CONFIG = $9F2D
VERA_L0_TILEBASE = $9F2F
VERA_L0_HSCROLL_H = $9F31
VERA_L1_CONFIG = $9F34
VERA_L1_MAPBASE = $9F35
VERA_L1_TILEBASE = $9F36
VERA_L1_HSCROLL_L = $9F37
VERA_L1_HSCROLL_H = $9F38
VERA_L1_VSCROLL_L = $9F39
VERA_L1_VSCROLL_H = $9F3A
VERA_SPI_DATA = $9F3E
VERA_SPI_CTRL = $9F3F           ; bit 0 selects the SD card, bit 1 the slow clock, bit 7 busy

; VRAM
BITMAP        = $00000          ; layer 0 bitmap: 240 rows of 160 bytes; screen 3 200 rows of 320
BITMAP_SIZE   = 38400           ; screens 1 and 2
BITMAP3_SIZE  = 64000           ; screen 3
SCREEN_MAP    = $10000          ; layer 1 text: 64 rows of 128 cells, a character and a color
CHARSET       = $1F000          ; the font: 256 glyphs of 8 bytes
PALETTE       = $1FA00          ; palette entry 0
SPRITES       = $1FC00          ; sprite 0's attributes: 128 sprites of 8 bytes
POINTER       = $1F800          ; the arrow of the mouse: 16 rows of 8 bytes

; I2C
SMC           = $42             ; the I2C address of the SMC
SMC_KEYCODE   = $07             ; SMC register: the next keycode, 0 when none
SMC_MOUSE     = $21             ; the next mouse packet, 3 or 4 bytes, or a 0 when none
SMC_MOUSE_ID  = $22             ; 0 a mouse with no wheel, 3 or 4 with one, $FC no mouse
SMC_VERSION   = $30             ; the firmware's major version
SMC_DEFAULT_READ = $40          ; takes the register that a read with no register number gives
SMC_FAST_KEY  = $41             ; the next keycode; does not answer when none
SMC_FAST_BOTH = $43             ; the next keycode, then the next mouse packet; does not answer
                                ; when neither
