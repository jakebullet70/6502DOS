; R-KEY.ASM -- the stock target's keys. The records give each key the code 6502DOS gives it. They
; are the stock target's only, and call the KERNAL as SYS.ASM does.
;
; The KERNAL queues one byte a key, and two keys can share it: Down and Ctrl+Q are both $11. So
; the handler R_KEYHOOK, at the KERNAL's vector $032E, takes the keys below. It queues KEY_EXT and
; then a scan code for an extended key. KEY_EXT is no scan code, and no keyboard layout of ROM R49
; types it in ISO mode.
;   the cursor and editing keys, F1 to F12, Backspace, Tab, Enter, Space, Pause and Menu
;   the left Alt with a letter, a digit, - or =, and Ctrl with a digit, - or =
;   Ctrl with a letter, [ \ or ] while Shift is held or Caps Lock is on, which the KERNAL drops
; Every other key goes on to the KERNAL, so the keyboard layout holds. While INPUT or LINPUT reads
; the keyboard, every key does: the KERNAL's line editor needs its own codes. The keys above are taken by
; their place on the US layout. The right Alt is Alt+Ctrl to the KERNAL and types the layout's
; characters.
;
; Not as on 6502DOS: the keypad gives its digits and signs, Pause gives 3, and the right Alt gives
; no scan code with a letter or a digit.
; Trap: the KERNAL's joystick 0, the keyboard, does not see the keys the handler takes.
; Checklist: lib/x16/KEYS.SYI has KEY_EXT as QUEUE_PREFIX. Its HELD_KEYS hooks a handler in front of
; R_KEYHOOK, and unhook takes both out. lib/x16/DOS.SYI has KEY_EXT as SCAN_PREFIX.

KEY_EXT  = $8f
KEY_VEC  = $032e        ; the KERNAL calls it with a keycode in A, bit 7 set on release
KBD_PEEK = $febd        ; X = the codes queued
KBD_MODS = $fec0        ; A = 1 Shift, 2 Alt, 4 Ctrl, 16 Caps Lock on. Changes X
KBD_PUT  = $fec3        ; queues A, when fewer than 10 are queued

; The startup of a program that uses R_KEY or R_GETKEY.
T_KEYINIT .block
        #tpl
        .if UXDOS == 0
        #rec jsr, R_KEYINIT
        .endif
        #endtpl
        .endblock

; What R_KEYHOOK keeps: the vector from before, and the modifiers of the key, as KBD_MODS gives
; them.
R_KEYDATA .block
old     = 0
mods    = 2
        #data 3, 0
        .endblock

; Hook R_KEYHOOK in. S_EXIT ends with the stack at ZP_SP and an RTS. This puts the address of
; unhook on the stack there, above BASIC's return address, so that RTS runs unhook, and unhook's
; RTS returns to BASIC. Returns X = 0.
; Trap: only the startup may call it, as it takes two return addresses off the stack: its own and
; the startup's.
R_KEYINIT .block
        #tpl
        .if UXDOS == 0
        ldx #3
take    pla
        sta ZP_PTR,x            ; ZP_PTR and ZP_TMP
        dex
        bpl take
        #self lda, exit_at+1
        pha
        #self lda, exit_at
        pha
        tsx
        stx ZP_SP
        ldx #0
give    lda ZP_PTR,x
        pha
        inx
        cpx #4
        bne give
        sei
        lda KEY_VEC
        #rec sta, R_KEYDATA, R_KEYDATA.old
        lda KEY_VEC+1
        #rec sta, R_KEYDATA, R_KEYDATA.old+1
        #self lda, hook_at
        sta KEY_VEC
        #self lda, hook_at+1
        sta KEY_VEC+1
        cli
        ldx #0
        rts
unhook  #rec jsr, R_LINEIN      ; BASIC reads the keys left with the same editor
        sei
        #rec lda, R_KEYDATA, R_KEYDATA.old
        sta KEY_VEC
        #rec lda, R_KEYDATA, R_KEYDATA.old+1
        sta KEY_VEC+1
        cli
        rts
exit_at #recdw R_KEYINIT, unhook - rec_code - 1
hook_at #recdw R_KEYHOOK
        .endif
        #endtpl
        .endblock

; The handler, called in the KERNAL's IRQ with RAM bank 0. A = the keycode. Returns A = 0 for a
; key it took, else what the handler from before returns. The keycodes are those of kbd_key in
; 6502DOS's src/asm/console.s, and so are the rules.
R_KEYHOOK .block
        #tpl
        .if UXDOS == 0
        tay                     ; Y = the keycode
        bpl down
pass    tya                     ; a release, or a key for the KERNAL
        #recind R_KEYDATA, R_KEYDATA.old
drop    lda #0                  ; a key that gives nothing
        rts
down    #rec lda, R_LINEON
        bne pass
        jsr KBD_MODS
        #rec sta, R_KEYDATA, R_KEYDATA.mods
        tya
        cmp #$3e
        bcs right
        cmp #$1e                ; Caps Lock
        beq pass
        cmp #$2c                ; the left Shift
        beq pass
        cmp #$39                ; the right Shift, the left Ctrl, Logo and the left Alt
        bcc main
        cmp #$3d
        bcc pass
main    #rec lda, R_KEYDATA, R_KEYDATA.mods
        and #6
        lsr a
        lsr a                   ; C = Alt, Z clear = Ctrl
        bcc no_alt
        bne pass                ; the right Alt
        tya
        cpy #$0e
        bcc digit
        cpy #$11                ; Q to P
        bcc drop
        cpy #$1b
        bcc row
        cpy #$1f                ; A to L
        bcc drop
        cpy #$28
        bcc row
        cpy #$2e                ; Z to M
        bcc drop
        cpy #$35
        bcs drop
        dec a
row     dec a
        bra ext
digit   cpy #2                  ; 1 to =
        bcc drop
        adc #$78 - 2 - 1        ; carry set
        bra ext
no_alt  beq table
        cpy #$0e
        bcs table
        lda #3
        cpy #3                  ; Ctrl+2
        beq ext
        lda #$1e
        cpy #7                  ; Ctrl+6
        beq one
        inc a
        cpy #$0c                ; Ctrl+-
        beq one
        bra drop
right   #rec lda, R_KEYDATA, R_KEYDATA.mods
        and #7
        tax
        tya
        sec
        sbc #$70
        cmp #10
        bcs table
        #recx adc, R_KEYTAB, R_KEYTAB.f1        ; F1 to F10; carry clear
        bra ext
table   tya
        ldx #R_KEYTAB.count - 1
find    #recx cmp, R_KEYTAB, R_KEYTAB.codes
        beq found
        dex
        bpl find
        #rec lda, R_KEYDATA, R_KEYDATA.mods
        bit #4
        beq other
        and #$11                ; Shift, Caps Lock
        beq other
        tya
        sec
        sbc #$11                ; Q to M
        cmp #$24
        bcs other
        tax
        #recx lda, R_KEYTAB, R_KEYTAB.letters
        bne one
other   #self jmp, pass
found   cpx #6
        bcs plain
        #rec lda, R_KEYDATA, R_KEYDATA.mods
        and #4
        beq plain
        #recx lda, R_KEYTAB, R_KEYTAB.ctrls
        bra ext
plain   #recx lda, R_KEYTAB, R_KEYTAB.gives
        beq taken
        bpl one
        and #$7f
ext     pha                     ; A = the scan code
        jsr KBD_PEEK
        cpx #9
        bcs full                ; no room for two
        lda #KEY_EXT
        jsr KBD_PUT
        pla
one     jsr KBD_PUT
taken   lda #0
        rts
full    pla
        bra taken
        .endif
        #endtpl
        .endblock

; The tables of R_KEYHOOK. codes are the keycodes it takes in any case and gives what they give:
; $80 + a scan code, a character, or 0 for nothing. Change codes, gives and count together.
R_KEYTAB .block
count   = 20
f1      = 0
ctrls   = f1 + 8
codes   = ctrls + 6
gives   = codes + count
letters = gives + count
        #tpl
        .if UXDOS == 0
        ; f1: the scan code of F1 for Shift 1 + Alt 2 + Ctrl 4
        .byte $3b, $54, $68, $68, $5e, $5e, $68, $68
        ; ctrls: the first six of codes with Ctrl
        .byte $73, $74, $75, $76, $77, $84
        ; codes: Left, Right, End, PgDn, Home, PgUp, Up, Down, Insert, Delete; Backspace, Tab,
        ; Enter, Space, the keypad's Enter, Esc, Pause; F11, F12, Menu
        .byte $4f, $59, $51, $56, $50, $55, $53, $54, $4b, $4c
        .byte $0f, $10, $2b, $3d, $6c, $6e, $7e
        .byte $7a, $7b, $41
        ; gives
        .byte $80+$4b, $80+$4d, $80+$4f, $80+$51, $80+$47, $80+$49, $80+$48, $80+$50
        .byte $80+$52, $80+$53
        .byte 8, 9, 13, 32, 13, 27, 3
        .byte 0, 0, 0
        ; letters: Ctrl with the keycodes $11 to $34
        .byte 'q'-96, 'w'-96, 'e'-96, 'r'-96, 't'-96, 'y'-96, 'u'-96, 'i'-96, 'o'-96, 'p'-96
        .byte 27, 29, 28, 0
        .byte 'a'-96, 's'-96, 'd'-96, 'f'-96, 'g'-96, 'h'-96, 'j'-96, 'k'-96, 'l'-96
        .byte 0, 0, 0, 0, 0, 28
        .byte 'z'-96, 'x'-96, 'c'-96, 'v'-96, 'b'-96, 'n'-96, 'm'-96
        .endif
        #endtpl
        .endblock

; X = 0: the KERNAL's cursor blinks. X = 1: it stops, and the character under it is as before.
; Does nothing after CURSOR OFF, and nothing on a ROM before R49, whose extapi has no
; blink_enable. Changes A, X and Y.
S_BLINK .block
        #tpl
        .if UXDOS == 0
        #rec bit, R_CURHIDE     ; V = hidden
        bvs old
        lda $01
        stz $01
        ldy $ff80               ; the ROM's version, in ROM bank 0
        sta $01
        cpy #49
        bcc old
        lda #20                 ; blink_enable
        jmp $feab               ; extapi
        .endif
old     rts
        #endtpl
        .endblock

; What POS(1) = v keeps for v = $80 or above, 0 at the start: bit 6 set hides the cursor.
R_CURHIDE .block
        #data 1, 1
        .endblock

; GETKEY(): A = the next byte of the KERNAL's queue, 0 for KEY_EXT and for none. So an extended key
; gives 0, then its scan code. Keeps X.
R_GETKEY .block
        #tpl
        .if UXDOS == 0
        phx
        #rec jsr, S_GETIN
        cmp #KEY_EXT
        bne +
        lda #0
+       plx
        rts
        .endif
        #endtpl
        .endblock

; Not 0 while INPUT or LINPUT reads the keyboard: R_KEYHOOK takes no key. R_LINEIN sets it, and the
; end of R_INPUT clears it.
R_LINEON .block
        #data 1, 1
        .endblock

; Before the KERNAL's line editor reads: set R_LINEON, and put the queue in the editor's codes. An
; extended key is dropped, and Backspace becomes $14. Changes A, X and Y.
R_LINEIN .block
        #tpl
        .if UXDOS == 0
        php
        sei                     ; no key comes in between
        lda #1
        #rec sta, R_LINEON
        jsr KBD_PEEK
next    txa                     ; X = the codes left to read
        beq done
        dex
        phx
        #rec jsr, S_GETIN
        cmp #KEY_EXT
        bne plain
        #rec jsr, S_GETIN       ; its scan code
        plx
        dex
        bra next
plain   cmp #8
        bne +
        lda #$14
+       jsr KBD_PUT             ; to the end of the queue
        plx
        bra next
done    plp
        rts
        .endif
        #endtpl
        .endblock
