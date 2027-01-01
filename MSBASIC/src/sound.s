; SOUND (CONFIG_SOUND): sound effects on VERA's voices 0 to 3, and a tune on voice
; 2. They play from the kernel's IRQ hook, setvect 0, while the program goes on.
;
; A voice has 4 bytes from $1F9C0 + 4 * voice: the tone in 2 bytes, in steps of
; 0.3725 Hz, the volume with the two sides, the wave. The bell of the console is
; on voice 15.

SND_VOICES	= 4
SND_PSG		= $1F9C0
SND_SIDES	= $C0			; left and right, in the volume byte
SND_PULSE	= $3F			; the wave byte: bits 7 and 6 are the wave
SND_TUNE_VOICE	= 2
SND_NOTES_SIZE	= 48			; the longest tune

; The tones of the letters A to G: C is 523 Hz, and A and B are above it.
.define SND_LETTERS 2362, 2652, 1405, 1577, 1770, 1875, 2105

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
SND_LEFT:	.res 1			; the notes of the tune left, 0 without a tune
SND_TUNE_FRAMES: .res 1			; the frames of a note
SND_NOTES:	.res SND_NOTES_SIZE	; the letters, the last one first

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

SND_LETTER_LO:	.lobytes SND_LETTERS
SND_LETTER_HI:	.hibytes SND_LETTERS

; ----------------------------------------------------------------------------
; "SOUND" STATEMENT WITH A STRING: SOUND NOTES$, FRAMES
; PLAYS THE NOTES ON VOICE 2, PULSE, FRAMES, 0 TO 255, EACH, THE LAST ONE QUIET. A
; NOTE IS A LETTER A TO G, OR a TO g AN OCTAVE UP. THERE ARE 0 TO SND_NOTES_SIZE
; NOTES. THE TUNE OR SOUND BEFORE IT ON THE VOICE ENDS. SOUND JUMPS HERE WITH THE
; STRING IN FAC.
; ----------------------------------------------------------------------------
SND_TUNE:
        jsr     FREFAC			; A = the length, INDEX = the text
        cmp     #SND_NOTES_SIZE+1
        bcs     SND_IQ
        stz     SND_LEFT		; the tune before it ends
        ldx     #0
        tay
        beq     @copied
@note:
        dey
        lda     (INDEX),y
        sta     SND_NOTES,x
        and     #$DF			; a small letter as a capital
        sbc     #'A'-1			; carry is clear from the cmp
        cmp     #7
        bcs     SND_IQ
        inx
        tya
        bne     @note
@copied:
        phx
        jsr     SND_GETFRAMES
        stx     SND_TUNE_FRAMES
        jsr     SND_SETHOOK
        lda     #SND_PULSE
        sta     SND_WAVE+SND_TUNE_VOICE
        stz     SND_CHANGE_LO+SND_TUNE_VOICE
        stz     SND_CHANGE_HI+SND_TUNE_VOICE
        lda     #1			; the next frame is quiet
        sta     SND_FRAMES+SND_TUNE_VOICE
        plx
        stx     SND_LEFT		; last: SND_PLAY starts the tune
        rts

; Evaluates ",FRAMES" into X, 1 for 0.
SND_GETFRAMES:
        jsr     COMBYTE
        txa
        bne     @done
        inx
@done:
        rts

; Sets the IRQ hook.
SND_SETHOOK:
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
        jmp     API_SETVECT

SND_IQ:
        jmp     IQERR

; ----------------------------------------------------------------------------
; "SOUND" STATEMENT: SOUND VOICE, TONE, FRAMES [,CHANGE [,WAVE [,VOLUME]]]
; PLAYS TONE, 0 TO 65535, ON VOICE 0 TO 3 FOR FRAMES, 0 TO 255, AND ADDS CHANGE,
; -32768 TO 32767, TO IT IN EACH FRAME. THE LAST FRAME IS QUIET, SO 0 AND 1 END
; THE SOUND OF THE VOICE. WAVE: 0 PULSE, 1 SAWTOOTH, 2 TRIANGLE, 3 NOISE. VOLUME
; IS 0 TO 63. WITHOUT THEM: NO CHANGE, PULSE, 63. THE SOUND BEFORE IT ON THE VOICE
; ENDS, AND ON VOICE 2 THE TUNE ENDS. A STRING IN PLACE OF VOICE: SEE SND_TUNE.
; ----------------------------------------------------------------------------
SOUND:
        jsr     FRMEVL
        bit     VALTYP
        bmi     SND_TUNE
        jsr     CONINT			; X = the voice
        cpx     #SND_VOICES
        bcs     SND_IQ
        stx     SND_NEW_VOICE
        jsr     CHKCOM
        jsr     SPR_WORD		; VADR = the tone
        jsr     SND_GETFRAMES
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
        jsr     SND_SETHOOK
        lda     SND_NEW_VOICE
        cmp     #SND_TUNE_VOICE
        bne     @fields
        stz     SND_LEFT
@fields:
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

; Ends the tune and the sounds of the 4 voices. The cold start and QUIT call it.
; Changes A and X.
SND_OFF:
        stz     SND_LEFT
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
; and VERA's registers, as the IRQ hook must. Changes A and X, and Y in a tune.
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
        ldx     SND_LEFT
        beq     @voices
        lda     SND_FRAMES+SND_TUNE_VOICE
        bne     @voices
        dec     SND_LEFT		; the next note
        lda     SND_NOTES-1,x
        pha
        and     #7
        tay
        lda     SND_LETTER_LO-1,y
        sta     SND_TONE_LO+SND_TUNE_VOICE
        lda     SND_LETTER_HI-1,y
        sta     SND_TONE_HI+SND_TUNE_VOICE
        pla
        and     #$20
        beq     @capital
        asl     SND_TONE_LO+SND_TUNE_VOICE ; a small letter
        rol     SND_TONE_HI+SND_TUNE_VOICE
@capital:
        lda     #63 | SND_SIDES
        sta     SND_VOLUME+SND_TUNE_VOICE
        lda     SND_TUNE_FRAMES
        sta     SND_FRAMES+SND_TUNE_VOICE
@voices:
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
