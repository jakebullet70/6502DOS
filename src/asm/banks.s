; The bank allocator: the calls bank_alloc and bank_free (PLAN section 3, Banked RAM).
;
; BANK_OWNER in RAM bank 0 holds a byte for each RAM bank: 0 when free, BANK_SYSTEM for the
; kernel's banks and the banks the machine lacks, else the exec depth of the program that took it
; plus 1. BANK_FIRST marks the first bank of a run bank_alloc handed out. exit frees the banks of
; the program that ends; keep marks them BANK_KEPT, which nothing frees.

.setcpu "65C02"

.include "mem.inc"
.include "api.inc"

.export api_bank_alloc, api_bank_free, api_bank_call, bank_init, bank_top, bank_exit
.import bank0, host_on, exec_depth
.importzp saved_bank, gate_a

.segment "KERNELRAM"

bank_want:    .res 1            ; bank_alloc, bank_top: the length of the run; bank_exit: the owner

.segment "CODE"

; bank_init: marks bank 0, the last bank, the one before it when the calls go to the host, and the
; banks the machine lacks as the system's, the other banks as free. Sets SHARED_HEAP to the last
; bank. A machine has 64, 128 or 256 banks. Bank 64 or 128 is missing when a byte written to it
; reads back wrong or lands in bank 0. Needs RAM bank 0 selected, and kernel_init before it for
; host_on. Returns Y = the number of banks, 0 for 256. Changes A and X.
bank_init:
        stz BANK_OWNER          ; bank 0's probe byte
        lda #64
@probe:
        sta RAM_BANK
        sta BANK_OWNER          ; the same address in bank A
        cmp BANK_OWNER
        stz RAM_BANK            ; keeps Z
        bne @size               ; bank A reads back wrong
        ldx BANK_OWNER
        bne @size               ; bank A is bank 0
        asl
        bne @probe              ; 128, then 0 for 256 banks
@size:
        tay                     ; the number of banks, 0 for 256
        ldx #0
        lda #BANK_SYSTEM
@system:
        sta BANK_OWNER,x
        inx
        bne @system
        tya
        tax
@free:
        dex
        stz BANK_OWNER,x
        cpx #2
        bcs @free
        lda #BANK_SYSTEM
        dey                     ; the last bank
        sty SHARED_HEAP
        sta BANK_OWNER,y
        bit host_on
        bpl @done
        sta BANK_OWNER - 1,y
@done:
        iny
        rts

; api_bank_alloc: takes the lowest run of A free banks. A = 0 counts the free banks instead.
api_bank_alloc:
        sta bank_want
        jsr bank0
        ldx #0
        ldy #0
        lda bank_want
        bne @scan
@count:
        lda BANK_OWNER,x
        bne @used
        iny
@used:
        inx
        bne @count
        tya
        clc
        bra bank_done
@scan:                          ; Y = the length of the free run that ends at bank X
        inx
        beq bank_none
        lda BANK_OWNER,x
        beq @free
        ldy #0
        bra @scan
@free:
        iny
        cpy bank_want
        bne @scan
bank_take:                      ; takes the Y banks that end at bank X
        lda exec_depth
        inc
@take:
        sta BANK_OWNER,x
        dex
        dey
        bne @take
        inx
        ora #BANK_FIRST
        sta BANK_OWNER,x
        txa
        clc
        bra bank_done
bank_none:
        lda #ERR_NO_MEMORY
        sec
        ; fall through

; bank_done: selects the caller's RAM bank and returns. Keeps A, X and carry.
bank_done:
        ldy saved_bank
        sty RAM_BANK
        rts

; bank_top: takes the highest run of A free banks, A from 1 up, and returns as api_bank_alloc.
bank_top:
        sta bank_want
        jsr bank0
        ldx #0
@used:
        ldy #0
@down:                          ; Y = the length of the free run that starts at bank X
        dex
        beq bank_none
        lda BANK_OWNER,x
        bne @used
        iny
        cpy bank_want
        bne @down
        dex                     ; X = the run's last bank
        txa
        clc
        adc bank_want
        tax
        bra bank_take

; api_bank_free: frees the run of banks that starts at bank A.
api_bank_free:
        tax
        jsr bank0
        lda exec_depth
        inc
        ora #BANK_FIRST
        cmp BANK_OWNER,x
        bne @bad                ; not the first bank of a run of this program
        and #<~BANK_FIRST
@free:
        stz BANK_OWNER,x
        inx
        beq @done
        cmp BANK_OWNER,x
        beq @free
@done:
        clc
        bra bank_done
@bad:
        lda #ERR_BAD_BLOCK
        sec
        bra bank_done

; api_bank_call: calls the routine at r0 with RAM bank A selected, then selects the caller's RAM
; bank again. X goes in; A, X, Y and carry come out, N and Z from A. Y does not go in. The
; caller's bank waits on the stack, so the routine may make calls, bank_call among them.
api_bank_call:
        ldy RAM_BANK
        phy                     ; the caller's bank
        sta RAM_BANK
        jsr @call
        sta gate_a
        pla
        sta RAM_BANK
        lda gate_a              ; keeps carry
        rts
@call:
        jmp (r0)

; bank_exit: gives the banks of the program at exec_depth to owner Y: 0 frees them, BANK_KEPT keeps
; them. Selects RAM bank 0. Changes A and X.
bank_exit:
        stz RAM_BANK
        ldx exec_depth
        inx
        stx bank_want
        ldx #0
@bank:
        lda BANK_OWNER,x
        and #<~BANK_FIRST
        cmp bank_want
        bne @next
        tya
        sta BANK_OWNER,x
@next:
        inx
        bne @bank
        rts
