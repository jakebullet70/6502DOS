; Programs: the calls exec, exit and exitcode (PLAN section 7).
;
; exec copies the parent's PSP, memory and zero page to RAM banks, gives the child copies of the
; parent's handles in the same PSP and the command tail at COMMAND_TAIL, splits the tail into P1$ to
; P9$, loads the program and calls its start.
; exit, or RTS from the start, closes the child's handles and copies the parent back. keep does
; the same but keeps the child's banks. A file that fills $0801-$9EFF stays open, and exec_rest
; reads the rest of it.
; With PSP_CHAIN set, exec ends the caller once the new file is open, and runs the new program in
; its place, as a child of the caller's parent.

.setcpu "65C02"

.include "mem.inc"
.include "api.inc"
.include "far.inc"

.export api_exec, api_exec_rest, api_exit, api_exitcode, api_keep, api_progpath, exec_break, exec_quit
.export api_getvect, api_setvect, hook, exec_depth
.import handles_inherit, handles_close, heap_exec, heap_exit, api_str_alloc, CHROUT, con_hide, con_cursor, con_shape
.import bank_top, api_bank_free, bank_exit
.import jsrfar, bank0, lib_open, lib_read, lib_close, screen_back, spr_zero, mouse_off, file_size
.importzp saved_bank

SYS_TOKEN     = $9E             ; BASIC's SYS
PROGRAM_SIZE  = PROGRAM_END + 1 - PROGRAM
VECTOR_BRK    = 3               ; getvect and setvect: the BRK hook. 0 is the IRQ hook
.assert PSP_BRK = PSP_HOOK + VECTOR_BRK, error, "vector_slot: a vector is its hook's offset"
ARGUMENT_SLOTS = 9             ; P1$ to P9$: VARBANK's system descriptors 0 to 8
SAVE_PSP      = BANKED_RAM      ; parent_copy: the pages of a save
SAVE_ZP       = BANKED_RAM + $0100
SAVE_PROGRAM  = BANKED_RAM + $0200

.segment "EXECZP" : zeropage    ; call-scoped: the overlay in rom.cfg

copy_low:     .res 2            ; parent_copy: a page from PROGRAM_LOW to PROGRAM_END
copy_high:    .res 2            ; parent_copy: a page of the save
copy_back:    .res 1            ; parent_copy: bit 7 set to copy to the parent

.segment "KERNELRAM"

exec_depth:   .res 1            ; the programs running under exec, 0 to EXEC_LEVELS
exit_code:    .res 1            ; the code of the last program that ended
save_bank:    .res EXEC_LEVELS  ; the first bank of each level's save
exec_open:    .res 1            ; bit 7 set while the running program's file is open
exec_entry:   .res 2            ; the load address, then the program's start
exec_result:  .res 1            ; exec_unwind: A to return; api_exec: PSP_CHAIN at the call
exit_how:     .res 1            ; how the last program ended: 0 exit, 1 break, 3 keep
exec_file:    .res 1            ; the program file's context in the FAT32 library
fill_slot:    .res 1            ; slots_fill: the descriptor's offset from HEAP_SYSTEM
fill_mode:    .res 1            ; word_walk: bit 7 set to store the word, bit 6 inside quotes
; Each hook is as PSP_HOOK. hook is the one irq calls: PSP_HOOK, or hook_kept without one.
; Trap: a program's hook lies in the memory that exec saves, so hook+1 is 0 while exec or exit
; copies the program.
hook:         .res 3
hook_kept:    .res 3            ; the hook of the last program that ended with keep

.segment "CODE"

api_exec:
        lda PSP_CHAIN
        stz PSP_CHAIN
        sta exec_result
        bne @open               ; a chain takes no level
        ldx exec_depth
        cpx #EXEC_LEVELS
        bcc @open
        lda #ERR_NO_MEMORY
        rts                     ; carry set
@open:
        jsr rest_close          ; exec_file takes the new program's file
        lda #0                  ; read
        clc                     ; no create. Trap: with carry set lib_open empties the program's file
        FARCALL lib_open
        bcc @opened
        rts
@opened:
        sta exec_file
        lda file_size+1         ; the load address, then a byte at least
        ora file_size+2
        ora file_size+3
        bne @fits
        lda file_size
        cmp #3
        bcs @fits
        jmp @bad_format
@fits:
        lda exec_result
        beq @nested
        stz hook+1              ; the caller ends here; an error from now on goes to its parent
        jsr path_copy
        jsr tail_copy
        ldx PSP_STACK
        txs                     ; the parent's RAM bank is on the stack
        jsr chain_close
        bra @begin
@nested:
        lda RAM_BANK
        pha                     ; the child's bank, then the parent's again
        stz hook+1
        clc
        jsr parent_copy
        bcc @saved
        jmp @full
@saved:
        inc exec_depth
        pla
        pha
        sta RAM_BANK            ; the caller's: the path and the tail may lie in it
        jsr path_copy           ; first: r0 may point at the old tail
        jsr tail_copy           ; r0 and r1 are the caller's up to here
@begin:
        stz PSP_HOOK+1          ; the child has no hooks
        stz PSP_BRK+1
        jsr hook_load
        jsr handles_inherit
        jsr heap_exec
        jsr slots_fill
        lda #<exec_entry
        sta r0
        lda #>exec_entry
        sta r0+1
        lda #2
        sta r1
        stz r1+1
        jsr exec_read
        bcs exec_fail
        lda exec_entry
        cmp #<PROGRAM
        bne exec_bad
        lda exec_entry+1
        cmp #>PROGRAM
        bne exec_bad
        lda #<PROGRAM
        sta r0
        lda #>PROGRAM
        sta r0+1
        lda #<PROGRAM_SIZE      ; up to PROGRAM_END
        sta r1
        lda #>PROGRAM_SIZE
        sta r1+1
        jsr exec_read
        bcs exec_fail
        lda r1                  ; a full area stays open for exec_rest
        eor #<PROGRAM_SIZE
        bne @short
        lda r1+1
        eor #>PROGRAM_SIZE
        bne @short
        dec exec_open           ; $FF: exec_open is 0 since rest_close
        bra @loaded
@short:
        jsr exec_close
@loaded:
        jsr find_start
        pla
        pha
        sta RAM_BANK
        tsx
        stx PSP_STACK
        stz SYS_P               ; a SysBAS program's first SYS loads P from it
        jsr @start
        lda #0                  ; RTS from the program: exit code 0
        jmp exit_normal
@start:
        jmp (exec_entry)
@bad_format:
        lda #ERR_BAD_FORMAT
        bra @refused
@full:                          ; no run of banks for the save
        pla
        sta RAM_BANK
        jsr hook_load
        lda #ERR_NO_MEMORY
@refused:                       ; the program file is open
        pha
        jsr exec_close
        pla
        sec
        rts

exec_bad:
        lda #ERR_BAD_FORMAT
exec_fail:                      ; A = the error; the child has not run
        pha
        jsr exec_close
        pla
        sec
        jmp exec_unwind

; api_exec_rest: exec_rest, call 52. Reads r1 bytes of the running program's file to r0, or
; closes the file for r1 = 0.
api_exec_rest:
        bit exec_open
        bpl @none
        lda r1
        ora r1+1
        bne exec_read
        jsr rest_close
        clc
        rts
@none:
        lda #ERR_BAD_HANDLE
        sec
        rts

; rest_close: closes the running program's file when exec left it open. Changes A, X and Y.
rest_close:
        bit exec_open
        bpl exec_open_rts
        stz exec_open
        ; fall through

; exec_close: closes the program file. Changes A, X and Y.
exec_close:
        jsr bank0
        lda exec_file
        FARCALL lib_close
exec_bank:
        ldx saved_bank          ; keeps A and carry
        stx RAM_BANK
exec_open_rts:
        rts

; exec_read: reads r1 bytes of the program file to r0. Returns carry set and A = the error.
; Changes X and Y.
exec_read:
        jsr bank0
        lda exec_file
        FARCALL lib_read
        bra exec_bank

api_keep:
        ldy #BANK_KEPT
        ldx exec_depth
        beq exit_none
        pha
        jsr bank_exit           ; exec_unwind's bank_exit then finds none
        lda PSP_HOOK+1
        cmp #>BANKED_RAM        ; a hook in the program's memory ends with it
        bcc @no_hook
        ldx #2
@hook:
        lda PSP_HOOK,x
        sta hook_kept,x
        dex
        bpl @hook
@no_hook:
        pla
        ldx #3                  ; ended by keep
        bra exec_quit

api_exit:
        ldx exec_depth
        bne exit_normal
exit_none:
        lda #ERR_BAD_FUNCTION   ; no program to end
        sec
        rts

; exec_break: prints ^C and ends the running program with code 0, by break. con_status jumps
; here for Ctrl+C in BREAK_END, from inside any call; exec sets that mode only for a child.
exec_break:
        stz con_cursor          ; con_in showed the cursor; the echo overwrites its cell
        stz con_shape
        ldx #0
@echo:
        lda break_text,x
        jsr CHROUT              ; keeps X
        inx
        cpx #BREAK_TEXT_SIZE
        bne @echo
        lda #0
        ldx #1                  ; ended by break
        bra exec_quit

exit_normal:
        ldx #0                  ; ended by exit
        ; fall through

; exec_quit: the program ended with code A, in the way X. Unwinds the stack to PSP_STACK and
; shows the cursor again.
exec_quit:
        stz hook+1
        stx exit_how
        ldx PSP_STACK
        txs
        sta exit_code
        pha
        jsr program_screen
        pla
        clc
        ; fall through

; exec_unwind: closes the child's handles, copies the parent back and returns from exec with A
; and carry. The parent's RAM bank is on the stack.
exec_unwind:
        sta exec_result
        php
        jsr program_close
        dec exec_depth
        sec
        jsr parent_copy
        phx                     ; exec returns the X of parent_copy
        jsr hook_load
        plx
        plp
        pla
        sta RAM_BANK
        lda exec_result
        rts

; program_screen: puts back the screen, the cursor, the mouse and the sprites that the ending program
; had. Changes A, X and Y.
program_screen:
        cld
        stz con_hide
        FARCALL screen_back
        jsr mouse_off
        jsr spr_zero
        cli                     ; the program may have ended with interrupts masked
        rts

; program_close: closes the files of the program at exec_depth, and frees its strings in VARBANK
; and its banks. Changes A, X, Y and RAM_BANK.
program_close:
        jsr rest_close
        jsr handles_close
        jsr heap_exit
        ldy #0                  ; free the banks
        jmp bank_exit

; chain_close: ends the program at exec_depth for the one that takes its place: closes it and gives the
; PSP the parent's handles, not counted yet. Changes A, X, Y and RAM_BANK.
chain_close:
        jsr program_screen
        lda SHARED_HEAP
        sta RAM_BANK
        jsr slots_clear         ; else program_close keeps the blocks of P1$ to P9$
        jsr program_close
        ldx exec_depth
        lda save_bank-1,x
        sta RAM_BANK
        ldx #HANDLES - 1
@handle:                        ; the parent's handles
        lda SAVE_PSP + PSP_HANDLES - PSP,x
        sta PSP_HANDLES,x
        dex
        bpl @handle
        rts

; vector_slot: returns X = the vector A, the offset of its hook from PSP_HOOK, and carry clear. For
; a vector without a hook it returns from the caller with error 1.
vector_slot:
        tax
        beq @known
        eor #VECTOR_BRK
        beq @known
        pla
        pla
        lda #ERR_BAD_FUNCTION
        sec
        rts
@known:
        clc
        rts

; api_getvect: getvect, call 31. Returns the program's hook in r0, 0 in r0+1 for none, and its RAM
; bank in X.
api_getvect:
        jsr vector_slot
        lda PSP_HOOK,x
        sta r0
        lda PSP_HOOK+1,x
        sta r0+1
        lda PSP_HOOK+2,x
        tax
        rts

; api_setvect: setvect, call 32. Sets the program's hook to r0, with the RAM bank selected now.
api_setvect:
        jsr vector_slot
        lda r0
        sta PSP_HOOK,x
        lda RAM_BANK
        sta PSP_HOOK+2,x
        lda r0+1
        sta PSP_HOOK+1,x
        ; fall through

; hook_load: sets hook from PSP_HOOK, or from hook_kept when the program has none. Keeps carry.
; Changes A and X.
hook_load:
        php
        sei
        ldx #2
        lda PSP_HOOK+1
        beq @kept
@own:
        lda PSP_HOOK,x
        sta hook,x
        dex
        bpl @own
        plp
        rts
@kept:
        lda hook_kept,x
        sta hook,x
        dex
        bpl @kept
        plp
        rts

api_exitcode:
        lda exit_code
        ldx exit_how
        clc
        rts

; api_progpath: progpath, call 59. Copies PSP_PATH to r0.
api_progpath:
        ldy PSP_PATH
@char:
        lda PSP_PATH,y
        sta (r0),y
        dey
        cpy #$FF
        bne @char
        clc
        rts

.segment "RODATA"

break_text:
        .byte "^C", $0D, $0A
BREAK_TEXT_SIZE = * - break_text

.segment "CODE"

; path_copy: copies the path at r0 to PSP_PATH, cut to PATH_MAX characters. Changes A and Y.
path_copy:
        lda (r0)
        cmp #PATH_MAX + 1
        bcc @length
        lda #PATH_MAX
@length:
        sta PSP_PATH
        tay
        beq @done
@char:
        lda (r0),y
        sta PSP_PATH,y
        dey
        bne @char
@done:
        rts

; tail_copy: sets PSP_TOP to the whole program area and PSP_BREAK to BREAK_END, copies the
; command tail at r1 to COMMAND_TAIL, cut to TAIL_MAX characters, and puts CR after it. Changes A
; and Y.
tail_copy:
        lda #>PROGRAM_END
        sta PSP_TOP
        lda #BREAK_END
        sta PSP_BREAK
        lda (r1)
        cmp #TAIL_MAX + 1
        bcc @length
        lda #TAIL_MAX
@length:
        tay
        lda #$0D
        sta COMMAND_TAIL+1,y
        sty COMMAND_TAIL
        tya
        beq @done
@char:
        lda (r1),y
        sta COMMAND_TAIL,y
        dey
        bne @char
@done:
        rts

; slots_fill: sets P1$ to P9$ to the first 9 words of COMMAND_TAIL. A space ends a word. A "
; turns quoting on or off and is not part of the word, so "MY FILE.TXT" is one word. A word of
; no characters, "", leaves its slot empty. The slots after the last word are empty. A word with
; no room in VARBANK leaves its slot and the ones after it empty. VARBANK must be selected.
; Changes A, X, Y, r0, r1 and the STRZP overlay.
slots_fill:
        jsr slots_clear
        stz fill_slot
        ldy #0
@space:
        lda COMMAND_TAIL+1,y
        iny
        cmp #' '
        beq @space
        dey
        cmp #$0D
        beq @done
        lda fill_slot
        cmp #ARGUMENT_SLOTS * 2
        bcs @done
        phy
        stz fill_mode           ; count
        jsr word_walk
        txa
        beq @empty
        clc
        lda fill_slot
        adc #<HEAP_SYSTEM
        sta r0
        lda #>HEAP_SYSTEM
        sta r0+1
        txa
        jsr api_str_alloc       ; r1: the length byte
        ply
        bcs @done
        lda #$80                ; store
        sta fill_mode
        jsr word_walk
        bra @next
@empty:
        pla
@next:
        inc fill_slot
        inc fill_slot
        bra @space
@done:
        rts
        .assert <HEAP_SYSTEM + ARGUMENT_SLOTS * 2 < 256, error, "slots_fill adds to <HEAP_SYSTEM alone"

; slots_clear: empties P1$ to P9$. A block whose owner no longer points at it is free. VARBANK must
; be selected. Changes X.
slots_clear:
        ldx #ARGUMENT_SLOTS * 2 - 1
@clear:
        stz HEAP_SYSTEM,x
        dex
        bpl @clear
        rts

; word_walk: walks the word at COMMAND_TAIL+1,y to a space outside quotes, which it passes, or to
; the CR. Returns X = its length without the quotes. With bit 7 of fill_mode set it stores the word
; at r1 + 1 on. Changes A.
word_walk:
        ldx #0
@char:
        lda COMMAND_TAIL+1,y
        cmp #$0D
        beq @end
        iny
        cmp #'"'
        bne @text
        lda fill_mode
        eor #$40
        sta fill_mode
        bra @char
@text:
        cmp #' '
        bne @keep
        bit fill_mode
        bvc @end                ; a space outside quotes
@keep:
        inx
        bit fill_mode
        bpl @char
        phy
        pha
        txa
        tay
        pla
        sta (r1),y
        ply
        bra @char
@end:
        rts

; find_start: sets exec_entry to n when the program starts with the BASIC line SYS n, else to
; PROGRAM. Changes A, X, Y and r2.
find_start:
        stz exec_entry
        stz exec_entry+1
        lda PROGRAM+1           ; the next line's address: a short first line ends in page 8
        cmp #>PROGRAM
        bne @machine
        lda PROGRAM+4           ; after the next line's address and the line number
        cmp #SYS_TOKEN
        bne @machine
        ldx #5
@digit:
        lda PROGRAM,x
        inx
        cmp #' '
        beq @digit
        eor #'0'
        cmp #10
        bcs @done
        tay
        lda exec_entry          ; exec_entry * 10 + the digit
        sta r2
        lda exec_entry+1
        sta r2+1
        asl exec_entry
        rol exec_entry+1
        asl exec_entry
        rol exec_entry+1
        clc
        lda exec_entry
        adc r2
        sta exec_entry
        lda exec_entry+1
        adc r2+1
        sta exec_entry+1
        asl exec_entry
        rol exec_entry+1
        tya
        clc
        adc exec_entry
        sta exec_entry
        bcc @digit
        inc exec_entry+1
        bra @digit
@machine:
        lda #<PROGRAM
        sta exec_entry
        lda #>PROGRAM
        sta exec_entry+1
@done:
        rts

; parent_copy: copies the PSP, the program's zero page, and the pages from PROGRAM_LOW to PSP_TOP,
; at most to PROGRAM_END, to the save of level exec_depth with carry clear, or back from it with
; carry set. The save's first page holds the PSP, its second the zero page. A save takes the
; highest free run of banks, and the copy back frees it. The copy back restores the PSP first, so
; PSP_TOP is the parent's from then on. Returns carry set when no run is free. Changes A, X, Y and
; RAM_BANK.
parent_copy:
        ror copy_back
        bmi @bank
        sec                     ; the banks of 2 pages and PROGRAM_LOW to PSP_TOP, rounded up
        lda PSP_TOP
        sbc #>PROGRAM_LOW - 1
        bcs @pages
        lda #0                  ; no page from PROGRAM_LOW up
@pages:
        adc #2 + 31 - 1         ; carry set, but for 0 pages
        ror
        lsr
        lsr
        lsr
        lsr
        jsr bank_top
        bcc @taken
        rts
@taken:
        ldx exec_depth
        sta save_bank,x
@bank:
        ldx exec_depth
        lda save_bank,x
        sta RAM_BANK
        stz copy_low
        stz copy_high
        ldy #0
        bit copy_back
        bmi @psp_back
@psp:                           ; the kernel's part of both pages is saved too, but not put back
        lda PSP,y
        sta SAVE_PSP,y
        lda a:0,y
        sta SAVE_ZP,y
        iny
        bne @psp
        bra @program
@psp_back:
        lda SAVE_PSP,y
        sta PSP,y
        iny
        bpl @psp_back
        ldy #r0
@zp_back:
        lda SAVE_ZP,y
        sta a:0,y
        iny
        beq @program
        cpy #KERNEL_ZP
        bne @zp_back
        ldy #PROGRAM_ZP_HIGH
        bra @zp_back
@program:
        lda #>PROGRAM_LOW
        sta copy_low+1
        lda #>SAVE_PROGRAM
        sta copy_high+1
@page:                          ; Y = 0
        lda copy_low+1
        cmp #>(PROGRAM_END + 1)
        beq @end
        dec                     ; the page before
        cmp PSP_TOP
        bcs @end
        bit copy_back
        bmi @back
@save:
        lda (copy_low),y
        sta (copy_high),y
        iny
        bne @save
        bra @next
@back:
        lda (copy_high),y
        sta (copy_low),y
        iny
        bne @back
@next:
        inc copy_low+1
        inc copy_high+1
        lda copy_high+1
        cmp #>ROM
        bne @page
        lda #>BANKED_RAM
        sta copy_high+1
        inc RAM_BANK
        bra @page
@end:
        bit copy_back
        bpl @saved
        lda save_bank,x
        jmp api_bank_free       ; carry clear
@saved:
        clc
        rts
        .assert PSP_SIZE = $80, error, "parent_copy ends the PSP with BPL"
        .assert PROGRAM_ZP_END + 1 = KERNEL_ZP, error, "parent_copy skips the kernel's zero page"
        .assert <PROGRAM_LOW = 0 && <(PROGRAM_END + 1) = 0, error, "parent_copy copies whole pages"