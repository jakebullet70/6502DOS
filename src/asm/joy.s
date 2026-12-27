; 6502DOS game pads: function joyget of call 61. A pad is read when a program asks for it.
;
; The port, the order of the bits, the times and the test for a pad follow x16-rom,
; kernal/drivers/x16/joystick.s, (C)2019 Michael Steil, License: 2-clause BSD. Written anew: it reads
; one pad, and gives a held button as 1.

.setcpu "65C02"

.include "mem.inc"
.include "api.inc"

.export vera_joyget

JOY_LATCH     = $04             ; the pads' bits on VIA1_PRA, below them the I2C bus
JOY_CLOCK     = $08
JOY_DATA      = $F0             ; pad 1 on bit 7 to pad 4 on bit 4
JOY_ID        = $0F             ; the bits after an SNES pad's 12 buttons, all 1 on the port

.segment "B5CODE"

; vera_joyget: r0 = the buttons held on pad X, 1 to 4, as api.py lists them. Returns carry set,
; A = ERR_NOT_READY and r0 = 0 when there is no such pad. About 1300 cycles.
; An interrupt may come in the middle. irq reads the SMC over the same port, and i2c_init, which
; starts that, leaves the pads' clock as it was or low. A pad moves on only when the clock rises.
vera_joyget:
        txa
        dec
        cmp #4
        bcs @none               ; not 1 to 4
        lda #JOY_DATA
        trb VIA1_DDRA
        lda #JOY_LATCH | JOY_CLOCK
        tsb VIA1_DDRA
        lda #JOY_CLOCK
        sta VIA1_PRA            ; the I2C bits stay 0, as i2c_init sets them
        lda #JOY_LATCH | JOY_CLOCK
        sta VIA1_PRA            ; the pads take the state of their buttons
        ldy #5
@latch:
        pha
        pla
        dey
        bne @latch
        ldy #16
@bit:
        jsr next_bit
        rol r0+1
        rol r0                  ; the first 8 bits end in r0, the next 8 in r0+1
        dey
        bne @bit
        jsr next_bit            ; 0 from a pad, 1 from an empty port
        lda r0+1
        and #JOY_ID
        eor #JOY_ID
        beq @held               ; an SNES pad or an empty port. Keeps carry
        lda #$FF                ; another pad, as the NES's: it has the first 8 buttons only
        sta r0+1
        clc
@held:
        lda r0
        eor #$FF
        sta r0
        lda r0+1
        eor #$FF
        sta r0+1
        bcs @none               ; an empty port
        rts
@none:
        stz r0
        stz r0+1
        lda #ERR_NOT_READY
        sec
        rts

; next_bit: returns the next bit of pad X in carry, 0 for a button held, and moves the pads on.
; Keeps X and Y. Changes A.
next_bit:
        stz VIA1_PRA            ; clock low: the pads hold their bits
        pha                     ; the time a slow pad needs
        pla
        lda VIA1_PRA
        pha
        lda #JOY_CLOCK
        sta VIA1_PRA            ; clock high: the pads move on
        pla
        phx
@shift:
        asl
        dex
        bne @shift
        plx
        rts
