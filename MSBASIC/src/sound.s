; SOUND (CONFIG_SOUND): sound effects on VERA's voices 0 to 3. They play from
; the kernel's IRQ hook, setvect 0, while the program goes on.
;
; A voice has 4 bytes from $1F9C0 + 4 * voice: the tone in 2 bytes, in steps of
; 0.3725 Hz, the volume with the two sides, the wave. The bell of the console is
; on voice 15.

SND_VOICES	= 4
SND_PSG		= $1F9C0
SND_SIDES	= $C0			; left and right, in the volume byte
SND_PULSE	= $3F			; the wave byte: bits 7 and 6 are the wave

; A field of 4 bytes, one a voice, for each byte of a sound, in the order of
; SND_NEW.
.segment "SNDZP": zeropage
SND_FRAMES:	.res SND_VOICES		; the frames left, 0 when the voice rests
SND_WAVE:	.res SND_VOICES
SND_VOLUME:	.res SND_VOICES		; with SND_SIDES
SND_CHANGE_LO:	.res SND_VOICES		; added to the tone in each frame
SND_TONE_LO:	.res SND_VOICES
SND_TONE_HI:	.res SND_VOICES
SND_CHANGE_HI:	.res SND_VOICES
SND_FIELDS	= (* - SND_FRAMES) / SND_VOICES

; SOUND's arguments, in the scratch bytes of vera.s.
SND_NEW		:= VXY			; the frames
SND_NEW_WAVE	:= VXY+1
SND_NEW_VOLUME	:= VXY+2
SND_NEW_CHANGE	:= VXY+3		; low byte; the high byte is VARG
SND_NEW_VOICE	:= VBANK
.assert VADR = SND_NEW+4 && VARG = SND_NEW+6, error, "SPR_WORD puts the tone in field 4"

.segment "EXTRA"
; The IRQ hook. SOUND copies it to SND_HOOK.
; Trap: the kernel calls the hook with ROM bank 0 selected, so it runs in RAM,
; and not in zero page: a hook with a high byte of 0 is no hook.
SND_STUB:
        lda     #2
        sta     ROM_BANK
        jsr     SND_PLAY
        stz     ROM_BANK
        rts
SND_STUB_END:

.segment "IORAM"
SND_HOOK:	.res SND_STUB_END-SND_STUB
.segment "EXTRA"

SND_IQ:
        jmp     IQERR

; ----------------------------------------------------------------------------
; "SOUND" STATEMENT: SOUND VOICE, TONE, FRAMES [,CHANGE [,WAVE [,VOLUME]]]
; PLAYS TONE, 0 TO 65535, ON VOICE 0 TO 3 FOR FRAMES, 0 TO 255, AND ADDS CHANGE,
; -32768 TO 32767, TO IT IN EACH FRAME. THE LAST FRAME IS QUIET, SO 0 AND 1 END
; THE SOUND OF THE VOICE. WAVE: 0 PULSE, 1 SAWTOOTH, 2 TRIANGLE, 3 NOISE. VOLUME
; IS 0 TO 63. WITHOUT THEM: NO CHANGE, PULSE, 63. THE SOUND BEFORE IT ON THE VOICE
; ENDS.
; ----------------------------------------------------------------------------
SOUND:
        jsr     GETBYT			; X = the voice
        cpx     #SND_VOICES
        bcs     SND_IQ
        stx     SND_NEW_VOICE
        jsr     CHKCOM
        jsr     SPR_WORD		; VADR = the tone
        jsr     COMBYTE			; X = the frames
        txa
        bne     @frames
        inx
@frames:
        stx     SND_NEW
        stz     SND_NEW_CHANGE
        stz     VARG
        lda     #SND_PULSE
        sta     SND_NEW_WAVE
        lda     #63 | SND_SIDES
        sta     SND_NEW_VOLUME
        jsr     CHRGOT
        beq     SND_START
        jsr     CHKCOM
        jsr     FRMNUM
        jsr     AYINT
        lda     FAC_LAST-1
        sta     VARG
        lda     FAC_LAST
        sta     SND_NEW_CHANGE
        jsr     CHRGOT
        beq     SND_START
        jsr     COMBYTE			; X = the wave
        txa
        cmp     #4
        bcs     SND_IQ
        lsr     a			; to bits 7 and 6
        ror     a
        ror     a
        ora     #SND_PULSE
        sta     SND_NEW_WAVE
        jsr     CHRGOT
        beq     SND_START
        jsr     COMBYTE			; X = the volume
        txa
        cmp     #64
        bcs     SND_IQ
        ora     #SND_SIDES
        sta     SND_NEW_VOLUME
SND_START:
        ldx     #SND_STUB_END-SND_STUB-1
@stub:
        lda     SND_STUB,x
        sta     SND_HOOK,x
        dex
        bpl     @stub
        lda     #<SND_HOOK
        sta     r0
        lda     #>SND_HOOK
        sta     r0+1
        lda     #0			; the IRQ hook
        jsr     API_SETVECT
        lda     SND_NEW_VOICE
        ora     #(SND_FIELDS-1)*SND_VOICES
        tax
        ldy     #SND_FIELDS-1
        sei				; SND_PLAY sees the old sound or the new
@field:
        lda     SND_NEW,y
        sta     SND_FRAMES,x
        txa
        sec
        sbc     #SND_VOICES
        tax
        dey
        bpl     @field
        cli
        rts

; Ends the sounds of the 4 voices. The cold start and QUIT call it. Changes A and X.
SND_OFF:
        ldx     #SND_VOICES-1
        lda     #1			; the last frame is quiet
@voice:
        sta     SND_FRAMES,x
        dex
        bpl     @voice
        sei
        jsr     SND_PLAY
        cli
        rts

; Plays one frame of the 4 voices. Call with interrupts masked. Keeps r0 to r15
; and VERA's registers, as the IRQ hook must. Changes A and X.
SND_PLAY:
        lda     VERA_CTRL
        pha
        stz     VERA_CTRL		; port 0
        lda     VERA_ADDR_L
        pha
        lda     VERA_ADDR_M
        pha
        lda     VERA_ADDR_H
        pha
        lda     #$10 | ^SND_PSG		; increment 1
        sta     VERA_ADDR_H
        lda     #>SND_PSG
        sta     VERA_ADDR_M
        ldx     #SND_VOICES-1
@voice:
        lda     SND_FRAMES,x
        beq     @next
        dec     SND_FRAMES,x
        bne     @write
        stz     SND_VOLUME,x		; the last frame
@write:
        txa
        asl     a
        asl     a			; carry is clear
        adc     #<SND_PSG
        sta     VERA_ADDR_L
        lda     SND_TONE_LO,x
        sta     VERA_DATA0
        adc     SND_CHANGE_LO,x		; carry is clear: VOICE * 4 + $C0 is below $100
        sta     SND_TONE_LO,x
        lda     SND_TONE_HI,x
        sta     VERA_DATA0
        adc     SND_CHANGE_HI,x
        sta     SND_TONE_HI,x
        lda     SND_VOLUME,x
        sta     VERA_DATA0
        lda     SND_WAVE,x
        sta     VERA_DATA0
@next:
        dex
        bpl     @voice
        pla
        sta     VERA_ADDR_H
        pla
        sta     VERA_ADDR_M
        pla
        sta     VERA_ADDR_L
        pla
        sta     VERA_CTRL
        rts
