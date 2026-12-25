; 6502DOS mouse: functions mouse and mouseget of call 61, and how the SMC is read.
;
; smc_fill in console.s, which irq calls, gives each packet of the mouse to mouse_packet. Axis 0
; is across and axis 2 down: the offset of an axis in MOUSE_AT, MOUSE_MAX and MOUSE_HALF.
; Sprite 0 is the pointer.
;
; The packet's layout, the half pixels and the choice of the SMC's read follow x16-rom,
; kernal/drivers/x16/ps2mouse.s, (C)2019 Michael Steil, and ps2data.s, License: 2-clause BSD.

.setcpu "65C02"

.include "mem.inc"
.include "api.inc"

.export smc_init, mouse_packet, mouse_set, mouse_get, mouse_off
.import i2c_read_byte, i2c_write_byte, smc_fill
.importzp con_last_row, con_last_col

FAST_VERSION  = 46              ; the first SMC firmware with the fast read
HALF_WIDTH    = 320             ; MOUSE_HALF is 1 up to this width
HALF_HEIGHT   = 240             ; and up to this height

.segment "CODE"

; smc_init: turns the mouse off and finds out how to read the SMC. Call with RAM bank 0 selected.
; Changes A, X and Y.
smc_init:
        ldx #MOUSE_END - SMC_EVENT - 1
@zero:
        stz SMC_EVENT,x
        dex
        bpl @zero
        stz SMC_FAST
        ldx #SMC
        ldy #SMC_VERSION
        jsr i2c_read_byte
        bcs smc_mode            ; the SMC does not answer
        inc a                   ; $FF: firmware without the register
        cmp #FAST_VERSION + 1
        ror SMC_FAST
        ; fall through

; smc_mode: tells the SMC what its fast read gives: a keycode, and with MOUSE_SIZE not 0 a mouse
; packet after it. Call with RAM bank 0 selected. Changes A, X and Y.
smc_mode:
        bit SMC_FAST
        bpl @done
        lda #SMC_FAST_KEY
        ldx MOUSE_SIZE
        beq @set
        lda #SMC_FAST_BOTH
@set:
        ldx #SMC
        ldy #SMC_DEFAULT_READ
        jmp i2c_write_byte
@done:
        rts

; mouse_set: with A 0 turns the mouse off. Else turns it on and puts the pointer in the middle of
; r0 by r1 pixels, 0 for the screen's. Returns carry clear, or carry set and A = ERR_NOT_READY
; when the SMC has no mouse. Changes A, X and Y.
mouse_set:
        ldx RAM_BANK
        phx
        stz RAM_BANK
        php
        sei                     ; MOUSE_SIZE and the SMC's mode change together
        cmp #0
        beq mouse_stop
        ldx #SMC
        ldy #SMC_MOUSE_ID
        jsr i2c_read_byte
        bcs @none
        cmp #5                  ; 0, 3 or 4, and $FC for no mouse
        bcs @none
        cmp #1
        lda #3                  ; the packet has a wheel byte but with mouse 0
        adc #0
        sta MOUSE_SIZE
        jsr smc_mode
@old:
        jsr smc_fill            ; the packets from before the call
        lda MOUSE_CLICK
        bne @old
        ldx #0
        lda r0
        ldy r0+1
        jsr mouse_range
        ldx #2
        lda r1
        ldy r1+1
        jsr mouse_range
        stz MOUSE_BUTTONS
        stz MOUSE_WHEEL
        jsr mouse_point
        lda MOUSE_SIZE
        jsr mouse_config
        bra mouse_done
@none:
        plp
        lda #ERR_NOT_READY
        sec
        bra mouse_bank

; mouse_off: turns the mouse off. Returns carry clear. Changes A, X and Y.
mouse_off:
        ldx RAM_BANK
        phx
        stz RAM_BANK
        php
        sei
mouse_stop:
        lda MOUSE_SIZE
        beq mouse_done
        stz MOUSE_SIZE
        stz MOUSE_BUTTONS
        stz MOUSE_WHEEL
        jsr smc_mode
        lda #0
        jsr mouse_config
mouse_done:
        plp
        clc
mouse_bank:
        plx
        stx RAM_BANK
        rts

; mouse_get: returns the pointer's pixel in r0 and r1, the buttons held in A, bit 0 the left, 1 the
; right and 2 the middle one, and in X the steps of the wheel since the last call, signed, below 0
; away from the user. Returns carry clear. Changes Y.
mouse_get:
        ldx RAM_BANK
        phx
        stz RAM_BANK
        php
        sei
        ldx #0
        jsr mouse_at
        sta r0
        sty r0+1
        ldx #2
        jsr mouse_at
        sta r1
        sty r1+1
        ldy MOUSE_BUTTONS
        ldx MOUSE_WHEEL
        stz MOUSE_WHEEL
        plp
        pla
        sta RAM_BANK
        tya
        clc
        rts

; mouse_range: gives axis X the range of A and Y, the high byte, in pixels, or the screen's for 0,
; and puts the pointer in its middle. Changes A.
; An axis of few pixels counts in halves, so the pointer moves as fast on every screen.
mouse_range:
        sta MOUSE_MAX,x
        tya
        sta MOUSE_MAX+1,x
        ora MOUSE_MAX,x
        bne @given
        lda con_last_col
        cpx #0
        beq @cells
        lda con_last_row
@cells:
        inc a                   ; at most 80, times 8
        asl a
        asl a
        rol MOUSE_MAX+1,x
        asl a
        rol MOUSE_MAX+1,x
        sta MOUSE_MAX,x
@given:
        stz MOUSE_HALF,x
        lda mouse_halves,x
        cmp MOUSE_MAX,x
        lda mouse_halves+1,x
        sbc MOUSE_MAX+1,x
        bcc @whole
        inc MOUSE_HALF,x
        asl MOUSE_MAX,x
        rol MOUSE_MAX+1,x
@whole:
        lda MOUSE_MAX,x         ; the last place is the range less 1
        bne @low
        dec MOUSE_MAX+1,x
@low:
        dec MOUSE_MAX,x
        lda MOUSE_MAX+1,x
        lsr a
        sta MOUSE_AT+1,x
        lda MOUSE_MAX,x
        ror a
        sta MOUSE_AT,x
        rts

mouse_halves:
        .word HALF_WIDTH, HALF_HEIGHT

; mouse_packet: takes the packet at SMC_EVENT + 1: the buttons, the move and the wheel. Goes on into
; mouse_point. Call with interrupts masked and RAM bank 0 selected. Changes A, X and Y.
; Byte 0: bits 0 to 2 the buttons, bit 4 the sign of x, bit 5 the sign of y. Then x, y, which is
; above 0 for a move up, and with a MOUSE_SIZE of 4 the wheel, signed, in bits 0 to 3.
mouse_packet:
        lda SMC_EVENT+1
        and #$07
        cmp MOUSE_BUTTONS
        beq @held
        sta MOUSE_BUTTONS
        inc MOUSE_CLICK
@held:
        ldy #0
        lda SMC_EVENT+1
        and #$10
        beq @right
        dey
@right:
        lda SMC_EVENT+2
        ldx #0
        clc
        jsr mouse_move
        ldy #$FF                ; y is taken off: its complement and carry are added
        lda SMC_EVENT+1
        and #$20
        beq @up
        iny
@up:
        lda SMC_EVENT+3
        eor #$FF
        ldx #2
        sec
        jsr mouse_move
        lda MOUSE_SIZE
        cmp #4
        bcc mouse_point
        lda SMC_EVENT+4
        and #$0F
        eor #$08                ; bits 0 to 3 to a signed byte
        sec
        sbc #$08
        clc
        adc MOUSE_WHEEL
        bvs mouse_point         ; past a signed byte: the step is lost
        sta MOUSE_WHEEL
        ; fall through

; mouse_point: moves sprite 0 to the pointer. Keeps VERA's registers as they were, as irq needs.
; Call with interrupts masked and RAM bank 0 selected. Changes A, X and Y.
; Trap: with FX on, a write to VRAM may write 4 bytes from the cache, so FX is off for the move.
; FX goes on again before the address is put back: bits 1 and 2 of VERA_ADDR_H depend on it.
mouse_point:
        lda VERA_CTRL
        pha
        lda #2 << 1             ; DCSEL 2, data port 0
        sta VERA_CTRL
        lda VERA_ADDR_L
        pha
        lda VERA_ADDR_M
        pha
        lda VERA_ADDR_H
        pha
        lda VERA_FX_CTRL
        pha
        stz VERA_FX_CTRL
        lda #<SPRITES + 2       ; x, then y
        sta VERA_ADDR_L
        lda #>SPRITES
        sta VERA_ADDR_M
        lda #$10 | ^SPRITES     ; increment 1
        sta VERA_ADDR_H
        ldx #0
        jsr mouse_at
        sta VERA_DATA0
        sty VERA_DATA0
        ldx #2
        jsr mouse_at
        sta VERA_DATA0
        sty VERA_DATA0
        pla
        sta VERA_FX_CTRL
        pla
        sta VERA_ADDR_H
        pla
        sta VERA_ADDR_M
        pla
        sta VERA_ADDR_L
        pla
        sta VERA_CTRL
        rts

; mouse_at: returns the pointer's pixel on axis X in A and Y, the high byte. Keeps X.
mouse_at:
        lda MOUSE_AT+1,x
        ldy MOUSE_HALF,x
        beq @whole
        lsr a
        tay
        lda MOUSE_AT,x
        ror a
        rts
@whole:
        tay
        lda MOUSE_AT,x
        rts

.segment "MOUSEJUMP"

; mouse_config: does nothing. Call with A = 0 when the mouse goes off, else when it goes on.
; Trap: x16emu hides the PC's own pointer when the PC reaches $FF68 with A not 0.
mouse_config:
        rts

; mouse_move: adds A and Y, the high byte, and carry to MOUSE_AT on axis X, and keeps it from 0 to
; MOUSE_MAX. Changes A.
mouse_move:
        adc MOUSE_AT,x
        sta MOUSE_AT,x
        tya
        adc MOUSE_AT+1,x
        sta MOUSE_AT+1,x
        bmi @first
        lda MOUSE_MAX,x
        cmp MOUSE_AT,x
        lda MOUSE_MAX+1,x
        sbc MOUSE_AT+1,x
        bcs @done
        lda MOUSE_MAX,x
        sta MOUSE_AT,x
        lda MOUSE_MAX+1,x
        sta MOUSE_AT+1,x
@done:
        rts
@first:
        stz MOUSE_AT,x
        stz MOUSE_AT+1,x
        rts
