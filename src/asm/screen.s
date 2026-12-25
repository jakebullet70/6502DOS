; 6502DOS ROM bank 5: the console's screen. screen_init sets up all of VERA that the console uses,
; and screen_back gives it back to the console after a program.

.setcpu "65C02"

.include "mem.inc"
.include "far.inc"

.export screen_init, screen_back
.import jsrfar5, gfx_mode, font_stream, vscroll

.segment "B5CODE"

; screen_back: gives the console its screen after a program. VERA's interrupts but VSYNC, its
; effects, the sprites and layer 0 go off. When layer 1, the scale or the window is not the
; console's, or the output is off, screen_init sets up the rest. Else the text, the font and the
; palette stay, but for screens 2 and 3, whose text gfx_mode clears. Changes A, X and Y.
screen_back:
        lda #$01                ; VSYNC
        sta VERA_IEN
        jsr screen_plain
        ldx #SCREEN_LAYER_SIZE - 1
@layer:
        lda VERA_L1_CONFIG,x
        cmp screen_layer,x
        bne screen_init
        dex
        bpl @layer
        lda VERA_DC_VSCALE
        cmp #SCREEN_VSCALE
        bne screen_init
        lda VERA_DC_VIDEO
        and #$03                ; the output
        beq screen_init
        lda VERA_DC_VIDEO
        and #$20                ; layer 1
        beq screen_init
        lda VERA_DC_HSCALE
        bmi @window             ; 80 columns, screen 0 or 1
        lda #0
        jmp gfx_mode            ; from screen 2 or 3
@window:
        cmp #$80
        bne screen_init
        ldx #1 << 1             ; DCSEL 1
        stx VERA_CTRL
        ldx #SCREEN_WINDOW_SIZE - 1
@side:
        lda VERA_DC_HSTART,x
        cmp screen_window,x
        bne screen_init         ; which sets VERA_CTRL
        dex
        bpl @side
        stz VERA_CTRL
        FARCALL vscroll, jsrfar5
        rts

; screen_init: sets up VERA for the console on screen 0: the palette, the font, the layers, the
; scale and the window. Clears the text. The sprites are off, and their attributes stay. Changes A,
; X and Y.
screen_init:
        jsr screen_plain
        .assert <PALETTE = 0, error, "stz VERA_ADDR_L needs PALETTE on a page boundary"
        stz VERA_ADDR_L
        lda #>PALETTE
        sta VERA_ADDR_M
        lda #$10 | ^PALETTE     ; increment 1
        sta VERA_ADDR_H
        ; Trap: the palette is write-only, and a read of it gives the VRAM under it. All 512
        ; bytes are written so that a read gives the palette.
        ldx #0
@palette_low:
        lda default_palette,x
        sta VERA_DATA0
        inx
        bne @palette_low
@palette_high:
        lda default_palette + 256,x
        sta VERA_DATA0
        inx
        bne @palette_high
        lda #SCREEN_VSCALE
        sta VERA_DC_VSCALE
        stz VERA_DC_BORDER
        ldx #SCREEN_LAYER_SIZE - 1
@layer:
        lda screen_layer,x
        sta VERA_L1_CONFIG,x
        dex
        bpl @layer
        ldx #VERA_L1_CONFIG - VERA_L0_CONFIG - 1
@layer0:
        stz VERA_L0_CONFIG,x
        dex
        bpl @layer0
        .assert <CHARSET = 0, error, "stz VERA_ADDR_L needs CHARSET on a page boundary"
        stz VERA_ADDR_L
        lda #>CHARSET
        sta VERA_ADDR_M
        lda #$10 | ^CHARSET
        sta VERA_ADDR_H
        jsr font_stream
        lda #$21                ; VGA output, layer 1 on, the sprites off
        sta VERA_DC_VIDEO
        lda #0
        jmp gfx_mode            ; layer 0, the scale across, the window, the text

; screen_plain: sets VERA_CTRL to 0 and turns off the effects, the sprites and layer 0. Changes A
; and X.
screen_plain:
        stz VERA_CTRL           ; trap: bit 7 resets VERA, so never write it set here
        lda VERA_DC_VIDEO
        and #$2F                ; the output and layer 1
        ldx #2 << 1             ; DCSEL 2
        stx VERA_CTRL
        stz VERA_FX_CTRL        ; trap: a VERA without effects has DC_VIDEO there, so it comes last
        stz VERA_CTRL
        sta VERA_DC_VIDEO
        rts

SCREEN_VSCALE = $40             ; 2 to 1 down: 240 lines
screen_layer:                   ; VERA_L1_CONFIG to VERA_L1_HSCROLL_H
        .byte $60               ; map 64 rows by 128 columns, 1 bpp tiles
        .byte SCREEN_MAP >> 9
        .byte CHARSET >> 11 << 2 ; 8 by 8 tiles
        .byte 0, 0
SCREEN_LAYER_SIZE = * - screen_layer
screen_window:                  ; VERA_DC_HSTART to VERA_DC_VSTOP, as gfx_mode sets them for screen 0
        .byte 0, 160, 0, 240
SCREEN_WINDOW_SIZE = * - screen_window

; VERA's palette at power-up, entries 0 to 255 as $0RGB: byte 0 is green times 16 plus blue,
; byte 1 red.
default_palette:
        .word $000, $FFF, $800, $AFE, $C4C, $0C5, $00A, $EE7, $D85, $640, $F77, $333, $777, $AF6, $08F, $BBB
        .word $000, $111, $222, $333, $444, $555, $666, $777, $888, $999, $AAA, $BBB, $CCC, $DDD, $EEE, $FFF
        .word $211, $433, $644, $866, $A88, $C99, $FBB, $211, $422, $633, $844, $A55, $C66, $F77, $200, $411
        .word $611, $822, $A22, $C33, $F33, $200, $400, $600, $800, $A00, $C00, $F00, $221, $443, $664, $886
        .word $AA8, $CC9, $FEB, $211, $432, $653, $874, $A95, $CB6, $FD7, $210, $431, $651, $862, $A82, $CA3
        .word $FC3, $210, $430, $640, $860, $A80, $C90, $FB0, $121, $343, $564, $786, $9A8, $BC9, $DFB, $121
        .word $342, $463, $684, $8A5, $9C6, $BF7, $120, $241, $461, $582, $6A2, $8C3, $9F3, $120, $240, $360
        .word $480, $5A0, $6C0, $7F0, $121, $343, $465, $686, $8A8, $9CA, $BFC, $121, $242, $364, $485, $5A6
        .word $6C8, $7F9, $020, $141, $162, $283, $2A4, $3C5, $3F6, $020, $041, $061, $082, $0A2, $0C3, $0F3
        .word $122, $344, $466, $688, $8AA, $9CC, $BFF, $122, $244, $366, $488, $5AA, $6CC, $7FF, $022, $144
        .word $166, $288, $2AA, $3CC, $3FF, $022, $044, $066, $088, $0AA, $0CC, $0FF, $112, $334, $456, $668
        .word $88A, $9AC, $BCF, $112, $224, $346, $458, $56A, $68C, $79F, $002, $114, $126, $238, $24A, $35C
        .word $36F, $002, $014, $016, $028, $02A, $03C, $03F, $112, $334, $546, $768, $98A, $B9C, $DBF, $112
        .word $324, $436, $648, $85A, $96C, $B7F, $102, $214, $416, $528, $62A, $83C, $93F, $102, $204, $306
        .word $408, $50A, $60C, $70F, $212, $434, $646, $868, $A8A, $C9C, $FBE, $211, $423, $635, $847, $A59
        .word $C6B, $F7D, $201, $413, $615, $826, $A28, $C3A, $F3C, $201, $403, $604, $806, $A08, $C09, $F0B
