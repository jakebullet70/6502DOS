; UXC.TPL.ASM -- the template table of the UXCBASIC compiler.
;
; Built by tpl/MKTPL.PY with 64tass into UXC.TPL.BIN. MACROS.ASM describes the format.
; A record's id is its place in this file, so add new records at the end of a file, and
; rebuild the compiler after any change here.
;
; UXDOS is 0 for the stock ROM's table, tpl/UXC.TPL.BIN, and 1 for the 6502DOS table,
; tpl/UXDOS/UXC.TPL.BIN. The 6502DOS table takes SYS.ASM and R-FILE.ASM from tpl/UXDOS. Both
; tables hold the same records in the same order, so a record has one id in both.

        .cpu "65c02"
        .include "MACROS.ASM"
        .include "ZP.ASM"
        .if UXDOS != 0
        .include "UXDOS/API.ASM"
        .endif

        .text "UXT"
        .byte 1                 ; the format version
        .word tpl_count
        .word index

        .include "T-CORE.ASM"
        .include "T-PRINT.ASM"
        .include "R-PRINT.ASM"
        .if UXDOS != 0
        .include "UXDOS/SYS.ASM"
        .else
        .include "SYS.ASM"
        .endif
        .include "T-EXPR.ASM"
        .include "R-MATH.ASM"
        .include "R-ERROR.ASM"
        .include "T-FLOW.ASM"
        .include "T-ARRAY.ASM"
        .include "T-STRING.ASM"
        .include "R-STRING.ASM"
        .include "T-FILE.ASM"
        .if UXDOS != 0
        .include "UXDOS/R-FILE.ASM"
        .else
        .include "R-FILE.ASM"
        .endif
        .include "T-RECORD.ASM"

; At startup, for 6502DOS only: the high byte of S0, the end of the program, into PSP_TOP, byte 2
; of the PSP. exec saves the program's pages up to that one. pyuxc emits it only for 6502DOS.
T_TOP   .block
        #tpl
        #hi lda, S0
        sta $0202
        #endtpl
        .endblock

; An F_REC fixup holds a record id in one byte, so a record that #rec names needs an id below 256.
; Ids 256 and up go to records that no #rec names, here.

; A = the screen's rows. POS(2) uses it. 6502DOS's con_cursor returns them in r0L.
T_POSROWS .block
        #tpl
        phx
        .if UXDOS != 0
        sec
        jsr SYS_PLOT
        lda $02
        .else
        jsr $ffed               ; SCREEN: X = columns, Y = rows
        tya
        .endif
        plx
        #endtpl
        .endblock

; A = the screen's columns. POS(3) uses it. 6502DOS's con_cursor returns them in r0H.
T_POSCOLS .block
        #tpl
        phx
        .if UXDOS != 0
        sec
        jsr SYS_PLOT
        lda $03
        .else
        jsr $ffed               ; SCREEN: X = columns, Y = rows
        txa
        .endif
        plx
        #endtpl
        .endblock

; A = the next key, or 0 when no key is waiting. An extended key gives 0, then its scan code.
T_GETKEY .block
        #tpl
        .if UXDOS != 0
        phx
        #rec jsr, S_GETIN
        plx
        .else
        #rec jsr, R_GETKEY
        .endif
        #endtpl
        .endblock

; GETEXTKEY(): A/Y = the waiting key, or 0 when no key waits.
T_GETEXTKEY .block
        #tpl
        sec
        #rec jsr, R_KEY
        #endtpl
        .endblock

; WAITKEY(): A/Y = the next key. It waits for one, the cursor blinking.
T_WAITKEY .block
        #tpl
        clc
        #rec jsr, R_KEY
        #endtpl
        .endblock

; KEYMODS(): A = the modifiers of the last GETEXTKEY() or WAITKEY().
T_KEYMODS .block
        #tpl
        #rec lda, R_KEYMODS
        #endtpl
        .endblock

; The data records, RAM outside the file (MACROS.ASM).

; The modifiers of the last key R_KEY returned, 0 before the first.
R_KEYMODS .block
        #data 1, 1
        .endblock

; R_PRLONG's digits: [max][len], a sign and 10 digits.
R_LBUF  .block
        #data 13, 0
        .endblock

; S_CHRIN's line.
R_LINE  .block
        #data 84, 1
next    = 0                     ; the offset in line of the next character, 0 when none is left
line    = 1                     ; [max][len], the text, the CR
        .endblock

; At startup: the first byte of the data record S0 = 0.
T_STZ   .block
        #tpl
        #ab stz, S0
        #endtpl
        .endblock

; T_OPEN for O.APPEND, 6502DOS only.
T_OPENA .block
        #tpl
        #rec jsr, R_FILE, R_FILE.append - R_FILE.rec_code
        #endtpl
        .endblock

; At startup, with #DATA: copy S2 bytes, 1 or more, from S0 to S1. The string literals go from
; the file to the data area, where the kernel reads them from any ROM bank. Keeps X.
T_LITCOPY .block
        #tpl
        #lo lda, S0
        sta ZP_PTR
        #hi lda, S0
        sta ZP_PTR+1
        #lo lda, S1
        sta ZP_DST
        #hi lda, S1
        sta ZP_DST+1
        phx
        ldy #0
        #hi ldx, S2             ; the whole pages
page    beq part
whole   lda (ZP_PTR),y
        sta (ZP_DST),y
        iny
        bne whole
        inc ZP_PTR+1
        inc ZP_DST+1
        dex
        bra page
part    #lo ldx, S2             ; the rest
        beq done
rest    lda (ZP_PTR),y
        sta (ZP_DST),y
        iny
        dex
        bne rest
done    plx
        #endtpl
        .endblock

; #ROMBANKS: T_FAR's 3 bytes: the address of the SUB it calls, then A on the way back.
R_FARVEC .block
        #data 3, 0
        .endblock

; #ROMBANKS: the call into another ROM bank of the program. pyuxc places it at K_FAR in each
; bank, so that its 43 bytes end at $FFA0, where the IRQ entry starts. S0, S1 and S2 are the
; program's banks. A T_FARCALL enters with the SUB's address in A/Y: at +0 to call into bank S0,
; +7 into S1, +14 into S2. The caller's bank is read from ROM_BANK and selected again after the
; call. Keeps X; returns A, Y and C, and N and Z from A.
; Trap: a write to ROM_BANK goes on at the next address in the other bank, so every copy must
; lie at one address with one layout.
T_FAR   .block
        #tpl
        #rec sty, R_FARVEC, 1
        #lo ldy, S0
        bra common
        #rec sty, R_FARVEC, 1
        #lo ldy, S1
        bra common
        #rec sty, R_FARVEC, 1
        #lo ldy, S2
common  #rec sta, R_FARVEC
        lda $01
        pha
        sty $01                 ; ROM_BANK: the called bank's copy goes on at the jsr
        #self jsr, jump
        #rec sta, R_FARVEC, 2
        pla
        sta $01                 ; the caller's copy goes on at the lda
        #rec lda, R_FARVEC, 2
        rts
jump    #recind R_FARVEC
        #endtpl
        .endblock

; #ROMBANKS: the veneer of a SUB in the other ROM bank, which a call to it reaches. A/Y = S0, the
; SUB's address there, then a jump to T_FAR at S1.
T_FARCALL .block
        #tpl
        #lo lda, S0
        #hi ldy, S0
        #ab jmp, S1
        #endtpl
        .endblock

; The records below with an API_ name in them are 6502DOS only. The stock table assembles them with
; these placeholders, and pyuxc never emits them for it.
        .if UXDOS == 0
API_R0  = $02
API_R1  = $04
API_BANK_ALLOC = 0
API_BANK_CALL = 0
API_EXEC_REST = 0
API_OPEN = 0
API_READ = 0
API_CLOSE = 0
        .endif
; The end of low RAM: exec loads a program up to here, and exec_rest reads the rest of the file.
LOW_END = $9f00

; #REGION_SLOT: the gate between low RAM and one region, one a region, in low RAM. A T_FARCALL
; enters with the SUB's address in A/Y. bank_call, R_RGCALL on the stock ROM, calls it with the
; region's bank selected, then selects the caller's bank again. Keeps X; returns A, Y and C, and N
; and Z from A. A call out of a region to a SUB in low RAM goes through the region's own gate, so a
; SUB that selects another bank returns to the region. Changes r0.
; On the stock ROM S0 is the region's bank.
; Trap: on 6502DOS the operand of the lda, at byte 5, is the region's bank, which T_RGLOAD writes
; at startup.
T_RGGATE .block
        #tpl
        sta API_R0
        sty API_R0+1
        .if UXDOS != 0
        lda #0
        jmp API_BANK_CALL
        .else
        #lo lda, S0
        #rec jmp, R_RGCALL
        .endif
        #endtpl
        .endblock

; #REGION_SLOT, first at startup.
; 6502DOS: ZP_PTR = S0, where the first region's image starts. The images follow each other.
; The stock ROM: the KERNAL's file name = the text at S0, S1 characters: the region file.
T_RGFROM .block
        #tpl
        .if UXDOS != 0
        #lo lda, S0
        sta ZP_PTR
        #hi lda, S0
        sta ZP_PTR+1
        .else
        #lo lda, S1
        #lo ldx, S0
        #hi ldy, S0
        jsr $ffbd               ; SETNAM
        .endif
        #endtpl
        .endblock

; #REGION_SLOT, at startup after T_RGFROM.
; 6502DOS, one a region: copy the region's S0 bytes into a RAM bank, then put the bank at S1, the
; bank byte of the region's T_RGGATE.
; The stock ROM, one a program: load the region file into the RAM banks 1 to S1, one a region, and
; select the bank after them. The file holds 8192 bytes a bank, and S2, the build's stamp, in the
; last two. A machine without bank S1 stops with OUT OF MEMORY. An error of the load or another
; stamp stops with S0, the file's name, as the message. X is 0 before and after.
; Checklist: rg_file in pyuxc/uxc_ramreg.py writes the file and the stamp.
T_RGLOAD .block
        #tpl
        .if UXDOS != 0
        #lo lda, S0
        #hi ldy, S0
        #rec jsr, R_RGLOAD
        #ab sta, S1
        .else
        sec
        jsr $ff99               ; MEMTOP: A = the number of RAM banks, 0 for 256
        dec a
        #lo cmp, S1
        bcs room
        #rec jsr, R_EMEM
room    lda #1                  ; the first bank, and the KERNAL's file number
        sta $00
        ldx #8
        ldy #2                  ; the file has no load address in front
        jsr $ffba               ; SETLFS
        lda #0
        tax                     ; X/Y = $A000
        ldy #$a0
        jsr $ffd5               ; LOAD: past $BFFF it goes on in the next bank. C set: an error
        #lo lda, S1
        sta $00
        ldx #0
        bcs bad
        lda STAMP
        #lo cmp, S2
        bne bad
        lda STAMP+1
        #hi cmp, S2
        beq good
bad     #hi lda, S0             ; R_ERROR takes the message, then the site: this startup's JSR
        pha
        #lo lda, S0
        pha
        #rec jmp, R_ERROR
good    inc $00
        .endif
        #endtpl
        .endblock
STAMP   = $bffe

; #REGION_SLOT, 6502DOS only: take a RAM bank and copy A/Y bytes, 1 or more, from ZP_PTR to $A000
; there.
; The bytes from LOW_END on come from the program's file, by exec_rest. Out: A the bank, ZP_PTR
; just past the bytes copied, at most LOW_END. No bank free stops with OUT OF MEMORY, and a read
; fault with LOAD ERROR. Keeps X and the caller's bank. Changes r0 and r1.
; Trap: the images lie where the array space, the temps and the data records go, so nothing may
; write there before the last copy ends.
R_RGLOAD .block
        #tpl
        phx
        ldx $00
        phx                     ; the caller's bank
        sta API_R1              ; the size
        sty API_R1+1
        lda #1
        jsr API_BANK_ALLOC
        bcc got
        #rec jsr, R_EMEM
got     sta $00
        stz ZP_DST
        lda #$a0
        sta ZP_DST+1
        sec                     ; r0: the bytes from ZP_PTR to LOW_END, at most the size
        lda #<LOW_END
        sbc ZP_PTR
        tax
        lda #>LOW_END
        sbc ZP_PTR+1
        cmp API_R1+1
        bcc less
        bne all
        cpx API_R1
        bcc less
all     ldx API_R1
        lda API_R1+1
less    stx API_R0
        sta API_R0+1
        sec                     ; r1: the bytes the file holds
        lda API_R1
        sbc API_R0
        sta API_R1
        lda API_R1+1
        sbc API_R0+1
        sta API_R1+1
        ldy #0
        ldx API_R0+1            ; the whole pages
page    beq part
whole   lda (ZP_PTR),y
        sta (ZP_DST),y
        iny
        bne whole
        inc ZP_PTR+1
        inc ZP_DST+1
        dex
        bra page
part    ldx API_R0              ; the rest
        beq done
rest    lda (ZP_PTR),y
        sta (ZP_DST),y
        iny
        dex
        bne rest
        tya                     ; ZP_PTR past the rest
        clc
        adc ZP_PTR
        sta ZP_PTR
        bcc done
        inc ZP_PTR+1
done    lda API_R1
        ora API_R1+1
        beq loaded
        sty API_R0              ; the read goes on where the copy ended
        lda ZP_DST+1
        sta API_R0+1
        jsr API_EXEC_REST
        bcc loaded
        #rec jsr, R_ERROR
        .byte 10
        .text "LOAD ERROR"
loaded  lda $00
        plx
        stx $00
        plx
        rts
        #endtpl
        .endblock

R_EMEM  .block
        #tpl
        #rec jsr, R_ERROR
        .byte 13
        .text "OUT OF MEMORY"
        #endtpl
        .endblock

; R_ERROR for a program with #REGION_SLOT: a site in the region prints as $<bank>:<site>. pyuxc
; places it in R_ERROR's stead.
R_ERRORB .block
        #tpl
        #error_body 1
        #endtpl
        .endblock

; A = the BYTE at the address in the WORD variable S0, plus the BYTE variable S1:
; ContentsAt(P + B).
T_PEEK_VB .block
        #tpl
        #ab lda, S0
        sta ZP_PTR
        #ab lda, S0, 1
        sta ZP_PTR+1
        #ab ldy, S1
        lda (ZP_PTR),y
        #endtpl
        .endblock

; The BYTE at the address in the WORD variable S0, plus the BYTE variable S1, = A:
; ContentsAt(P + B) = A.
T_POKE_VB .block
        #tpl
        #ab ldy, S0
        sty ZP_PTR
        #ab ldy, S0, 1
        sty ZP_PTR+1
        #ab ldy, S1
        sta (ZP_PTR),y
        #endtpl
        .endblock

; A = the BYTE at the address S0, plus the BYTE variable S1: ContentsAt(@X + B).
T_PEEK_AB .block
        #tpl
        #ab ldy, S1
        #aby lda, S0
        #endtpl
        .endblock

; The BYTE at the address S0, plus the BYTE variable S1, = A: ContentsAt(@X + B) = A.
T_POKE_AB .block
        #tpl
        #ab ldy, S1
        #aby sta, S0
        #endtpl
        .endblock

; A/Y = the WORD array S0, element A. A is below 128. The flags are Y's.
T_LDW_AY .block
        #tpl
        asl a
        tay
        #aby lda, S0, 1
        pha
        #aby lda, S0
        ply
        #endtpl
        .endblock

; The WORD array S0, at the BYTE index popped off the expression stack, = A/Y. The index is
; below 128.
T_STW_SY .block
        #tpl
        dex
        dex
        phy
        asl ESTK,x
        ldy ESTK,x
        #aby sta, S0
        pla
        #aby sta, S0, 1
        #endtpl
        .endblock

; #REGION_SLOT, 6502DOS only, at startup after the last T_RGLOAD: closes the program's file, which exec leaves
; open when it fills low RAM. It returns error 6 when the file is not open.
T_RGEND .block
        #tpl
        stz API_R1
        stz API_R1+1
        jsr API_EXEC_REST
        #endtpl
        .endblock

; At startup, with #STRINGFILE: read S2 bytes of string literals from a file to S1. S0 is the path
; in the file, a length byte and S3 bytes, S3 below 128. The path goes to S1 first, as the kernel
; reads no ROM bank of the program, and the read writes over it. Keeps X.
T_LITFILE .block
        #tpl
        #lo ldy, S3
path    #aby lda, S0
        #aby sta, S1
        dey
        bpl path
        #lo lda, S1
        sta API_R0
        #hi lda, S1
        sta API_R0+1
        phx
        lda #0                  ; access 0: read
        jsr API_OPEN            ; X = the handle
        #lo lda, S1
        sta API_R0
        #hi lda, S1
        sta API_R0+1
        #lo lda, S2
        sta API_R1
        #hi lda, S2
        sta API_R1+1
        phx
        jsr API_READ
        plx
        jsr API_CLOSE
        plx
        #endtpl
        .endblock

        .include "R-KEY.ASM"

; The codes R_PRCHR obeys on the stock ROM. The KERNAL ignores both.
; Checklist: lib/x16/CONS.SYI has them as CLEAR_EOL$ and NORMAL$, and LX_TAGS in
; pyuxc/uxc_lex.py as {CLEAR EOL} and {NORMAL}. Change all three together.
CODE_EOL    = $1a       ; blank from the cursor to the end of the row, the cursor staying
CODE_NORMAL = $0c       ; the color ZP_COLOR

; Print the character in A on the stock ROM. Keeps X and Y. Quote mode is turned off first, as the
; KERNAL prints a code in it as a character. A file, and the byte after code $80, which the KERNAL
; prints as a character, get every code as it is.
; WARNING: assumes the KERNAL text screen, VRAM $1B000 with 256 bytes a row.
R_PRCHR .block
        #tpl
        .if UXDOS == 0
        pha
        lda $028c               ; the KERNAL's output device
        cmp #3
        bne raw
        bit $038a               ; bit 7: the last code was $80
        bmi raw
        stz $0381               ; quote mode
        pla
        cmp #CODE_EOL
        beq eol
        cmp #CODE_NORMAL
        bne out
        lda ZP_COLOR
        sta $0376
        rts
raw     pla
out     #rec jmp, S_CHROUT
eol     phx
        phy
        php
        sei                     ; the KERNAL's IRQ moves the VERA address
        ldx $0263               ; the row the KERNAL's line starts on
        lda $0380               ; the cursor in that line, which can be longer than a row
-       cmp $0386               ; the screen's columns
        bcc +
        sbc $0386
        inx
        bra -
+       tay
        asl a
        sta $9f20
        txa
        adc #$b0                ; C is clear, from asl
        sta $9f21
        lda #$11
        sta $9f22
cell    lda #" "
        sta $9f23
        lda $0376               ; the color
        sta $9f23
        iny
        cpy $0386
        bcc cell
        plp
        ply
        plx
        rts
        .endif
        #endtpl
        .endblock

; #REGION_SLOT on the stock ROM, bank_call of 6502DOS: call the SUB at r0 with RAM bank A selected,
; then select the caller's bank again. A T_RGGATE jumps here. Keeps X; returns A, Y and C, and N and
; Z from A. Changes r0. It is in low RAM.
R_RGCALL .block
        #tpl
        .if UXDOS == 0
        ldy $00
        phy                     ; the caller's bank
        sta $00
        #self jsr, call
        sta API_R0
        pla
        sta $00
        lda API_R0
        rts
call    jmp (API_R0)
        .endif
        #endtpl
        .endblock

; A = the BYTE array S0, element A/Y: T_IDXB and T_PEEK in one. The BYTE at A/Y plus the constant S0
; is the same: T_ADDW_C and T_PEEK in one. T_PEEK_WC is shorter for a constant below 256.
T_PEEK_AW .block
        #tpl
        clc
        #lo adc, S0
        sta ZP_PTR
        tya
        #hi adc, S0
        sta ZP_PTR+1
        lda (ZP_PTR)
        #endtpl
        .endblock

; A = the BYTE at the address in A/Y, plus the constant S0, which is below 256: ContentsAt(P + 5).
T_PEEK_WC .block
        #tpl
        sta ZP_PTR
        sty ZP_PTR+1
        #lo ldy, S0
        lda (ZP_PTR),y
        #endtpl
        .endblock

tpl_count = len(tpl_all)
index   .word tpl_all
