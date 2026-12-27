; What the FAT32 library imports, in ROM bank 1: its zero page, its variables, the sector
; buffer, the FAT sector buffer, the sector reads and writes through the SD card driver in
; bank 0, the time from the clock in bank 0, and to_lower.

.setcpu "65C02"

.include "mem.inc"
.include "far.inc"

.exportzp fat32_bufptr, fat32_lfn_bufptr, fat32_ptr, fat32_ptr2, krn_ptr1, bank_save
.export fat32_size, fat32_dirent, fat32_errno, fat32_readonly, skip_mask
.export sector_buffer, sector_buffer_end, sector_lba
.export fat_buffer, fat_buffer_end, fat_lba
.export sdcard_read_sector, sdcard_write_sector, sdcard_set_fast_mode, to_lower
.export sdcard_read_fat, sdcard_write_fat, read_clock
.import jsrfar1, sd_input, sd_output, unmount, api_getdate, api_gettime
.import fat32_time_year, fat32_time_month, fat32_time_day
.import fat32_time_hours, fat32_time_minutes, fat32_time_seconds

.segment "KERNELZP" : zeropage

; Trap: the library keeps the current context's bufptr here from one call to the next.
fat32_bufptr:     .res 2        ; the current context's byte in sector_buffer

.segment "FATZP" : zeropage     ; call-scoped: the overlay in rom.cfg

; Trap: x16_banked_copy moves bank_save on when a copy ends at $BFFF, so bank_save is not
; saved_bank: lib_bank would return in the next bank.
bank_save:        .res 1        ; the RAM bank of a buffer at $A000-$BFFF

fat32_lfn_bufptr: .res 2
fat32_ptr:        .res 2        ; the first path or buffer of a call
fat32_ptr2:       .res 2        ; the second path of fat32_rename
krn_ptr1:         .res 2        ; fat32_read, fat32_write: bit 7 set for a stream copy

.segment "FATBUF"

sector_buffer:    .res 512
sector_buffer_end:

.segment "FATCACHE"

; fat_buffer holds sectors of the FAT only. sector_buffer holds every other sector.
fat_buffer:       .res 512
fat_buffer_end:

; Trap: fat32_init clears the library's variables, not these. The caller sets fat32_readonly.
.segment "FATBSS"

fat32_size:       .res 4
fat32_dirent:     .res 256 + 22 ; struct dirent in fat32_regs.inc
fat32_errno:      .res 1
fat32_readonly:   .res 1        ; not 0: the library writes no sector
skip_mask:        .res 1        ; match_type: the attribute bits that skip an entry
sector_lba:       .res 4        ; the sector in sector_buffer
fat_lba:          .res 4        ; the sector in fat_buffer; mount sets byte 3 to $FF for none
.assert fat_lba = sector_lba + 4, lderror, "blk_request_fat reads fat_lba at sector_lba + 4"

.segment "B1CODE"

; sdcard_read_fat: reads sector fat_lba into fat_buffer. RAM bank 0 must be selected. Returns
; carry set on success. Changes A, X and Y. A failure unmounts the volume; mount then marks
; fat_buffer as holding no sector.
sdcard_read_fat:
        jsr blk_request_fat
        FARCALL sd_input, jsrfar1
        bcc sector_done
        bra sector_failed

; sdcard_write_fat: writes fat_buffer to sector fat_lba. RAM bank 0 must be selected. Returns
; carry set on success. Changes A, X and Y. A failure unmounts the volume.
sdcard_write_fat:
        jsr blk_request_fat
        bra write_request

; sdcard_read_sector: reads sector sector_lba into sector_buffer. RAM bank 0 must be selected.
; Returns carry set on success. Changes A, X and Y. A failure unmounts the volume and leaves
; no sector in the buffer.
sdcard_read_sector:
        jsr blk_request
        FARCALL sd_input, jsrfar1
        bcc sector_done         ; the driver returns carry set on an error
        lda #$FF
        sta sector_lba+3        ; no sector in the buffer
; sector_failed: unmounts the volume, so the next call mounts the card that is present. Returns
; carry clear.
sector_failed:
        lda #0
        jsr unmount
        clc
        rts

; sdcard_write_sector: writes sector_buffer to sector sector_lba. RAM bank 0 must be selected.
; Returns carry set on success. Changes A, X and Y. A failure unmounts the volume.
sdcard_write_sector:
        jsr blk_request
write_request:
        FARCALL sd_output, jsrfar1
        bcs sector_failed
sector_done:
        sec
; sdcard_set_fast_mode: does nothing. sdcard.s has the slow read loop only.
sdcard_set_fast_mode:
        rts

; blk_request_fat: the request of one sector between fat_lba and fat_buffer, unit 0. Changes A,
; X and Y.
blk_request_fat:
        ldy #>fat_buffer
        ldx #7                  ; fat_lba+3, from sector_lba
        bra blk_fill

; blk_request: the request of one sector between sector_lba and sector_buffer, unit 0. Changes A,
; X and Y.
blk_request:
        ldy #>sector_buffer
        ldx #3
blk_fill:
        .assert <sector_buffer = 0, lderror, "blk_fill takes the buffers on a page boundary"
        .assert <fat_buffer = 0, lderror, "blk_fill takes the buffers on a page boundary"
        sty BLK_BUFFER+1
        stz BLK_BUFFER
        stz BLK_UNIT
        ldy #3
@lba:
        lda sector_lba,x
        sta BLK_SECTOR,y
        dex
        dey
        bpl @lba
        lda #1
        sta BLK_COUNT
        rts

; read_clock: sets the fat32_time variables from the RTC. fat32_time_year is the year less 1980, or
; $FF, no time, when no RTC answers. RAM bank 0 must be selected. Changes A, X and Y.
; A midnight between its two reads gives the time of the old day and the new date.
read_clock:
        lda #$FF
        sta fat32_time_year
        FARCALL api_gettime, jsrfar1
        bcs @done
        sta fat32_time_seconds
        sty fat32_time_minutes
        stx fat32_time_hours
        lda r0                  ; api_getdate gives the year there. The caller of the call has it
        pha
        lda r0+1
        pha
        FARCALL api_getdate, jsrfar1
        bcs @absent
        sty fat32_time_day
        stx fat32_time_month
        lda r0
        sbc #<1980 - 1          ; carry is clear. 2000 to 2099 give 20 to 119
        sta fat32_time_year
@absent:
        pla
        sta r0+1
        pla
        sta r0
@done:
        rts

; to_lower: A to Z in A become a to z; any other byte stays. Changes carry.
; The names of the library are ISO-8859-15: a letter past Z keeps its case.
to_lower:
        cmp #'A'
        bcc @done
        cmp #'Z' + 1
        bcs @done
        ora #$20
@done:
        rts
