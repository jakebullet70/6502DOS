"""UXC-DEAD.BL: leave out the SUBs and FUNCTIONs that nothing calls, the branches of an IF that
never run, and the global variables that nothing names.

    dd_strip()   at the start of the link step: cut the code of every SUB that the main
                 program does not reach through a chain of calls, and of every branch logged
                 by dd_branch_add, and count the runtime records again. Out: g.dd_subs, the
                 SUBs left out, g.dd_bytes, the bytes of their code and of runtime records
                 saved, g.dd_branches, the branches left out, and g.dd_branch_bytes, their
                 bytes. g.dd_keep_subs set keeps every SUB, not the branches.
    dd_branch_add() in g.dd_cut_from and g.dd_cut_to, a code range: log a branch that never
                 runs, from uxc_flow
    dd_keep_line() a line that starts with #, with the token at the #: #KEEP or #ENDKEEP,
                   or #REGION_SLOT (uxc_ramreg). #ORG, #DATA, #ROMBANKS, #STRINGFILE and
                   #TARGET lines are skipped; dd_place_scan read them
    dd_place_scan() in sb_scan's pass, a line that starts with #: #ORG, #DATA, #ROMBANKS,
                   #STRINGFILE or #TARGET
    dd_open()      at the end of the source, a #KEEP without its #ENDKEEP is an error
    dv_log()       in g.dv_s, 0 for the variables or 1 for the array space, and g.sb_place:
                   log where a new global variable starts
    dv_strip()     after dd_strip: give no room to a global variable that no fixup names, and
                   move the others down. Out: g.dv_vars, the named variables left out, and
                   g.dv_bytes, the bytes saved. g.dv_keep_vars set keeps every variable.
    ds_strip()     after dv_strip: leave out each string literal that no fixup names, and move
                   the others down. Out: g.ds_strings, the literals left out, and g.ds_bytes,
                   the bytes saved. g.dv_keep_vars set keeps every literal.

    #KEEP NAME[, NAME]...  keeps each SUB or FUNCTION named, and the SUBs it calls
    #KEEP ALL              keeps every SUB, as g.dd_keep_subs does
    #KEEP ... #ENDKEEP     keeps each SUB whose SUB line is between them
A SUB kept has K_SY_LIVE set before the link step.

A call in a branch left out does not keep its SUB. A branch inside another one left out, or
inside a SUB left out, goes with it. A jump into a branch left out from code kept stops the
compile with JUMP INTO A BRANCH LEFT OUT: the GOTO of a label placed in it, or an ASM
reference into it.

    #ORG address    the code starts at the address. The file has no BASIC line and no load
                    address: g.lk_raw is 1.
    #DATA address   the variables, then the array space, start at the address, outside the
                    file, and the startup clears both: g.lk_apart is 1, g.lk_data the address.
    #ROMBANKS a, b [, c] [, name]  the program runs from ROM banks a, b and c (uxc_rombank).
    #STRINGFILE "path"  with #DATA: the string literals go to a file, and the startup reads them
                    from the path on the card: g.lk_strfile (uxc_link). The file is the path's
                    last part in g.out_folder. The startup does not check the read.
#ROMBANKS and #STRINGFILE need 6502DOS. Each is allowed once. The first pass reads them, so they
hold for the whole source wherever they stand.

    #TARGET 6502DOS     the compile stops with NEEDS TARGET 6502DOS for the other target
    #TARGET X16         the same, for the stock X16 ROM
A library that calls one target's system has a #TARGET line, so that a program for the other
target does not compile with it.

A call is a K_SEC_LABEL fixup to the SUB's record, owned by the caller. A SUB's code runs from
the JMP around it, 3 bytes before its value, to the end at K_SY_END of its record. Every
reference into the code is a fixup, or the value of a LABEL or SUB record, so cutting a range
moves the code after it down and changes only those. A SUB left out becomes a K_SK_DEAD record,
and so do the call records and temps it owned, so SB.POOLS gives them no room.

The global variables lie end to end in the order DV.LOG met them, so each logged start runs to
the next. A variable is used when a fixup's value falls in its range; a variable left out
becomes K_SK_DEAD. A local, a temp, and a DIM ... AT variable are never logged.
Trap: in ASM, @name plus a number past the variable's end names the next variable instead.

The string literals lie end to end in SP.ADD's pool, each [max][len][data]. A literal is used
when a K_SEC_STR fixup names it. A literal of a SUB left out, or of a CONST nothing names, has
none once dd_strip has dropped the fixups in the code cut.
"""

from uxc_code import cb_get, cb_put, fx_put, fx_read, rt_clear, rt_use
from uxc_defs import K_DD_MAX, K_DS_MAX, K_DV_MAX, K_FRAME_BASE, K_RT_LIST, K_SEC_BSS, \
    K_SEC_CODE, K_SEC_LABEL, K_SEC_REC, K_SEC_STR, K_SEC_VAR, K_SK_ARRAY, K_SK_CALL, K_SK_DEAD, K_SK_LABEL, K_SK_SUB, \
    K_SK_VAR, K_SY_BLOCK, K_SY_FIXED, K_SY_LIVE, K_SY_TEMP, K_TT_EOL, K_TT_NAME, \
    K_TP_DATA, K_TT_NUM, K_TT_OP, K_TT_STR, K_TY_STR
import uxc_branch
import uxc_inline
import uxc_lex
import uxc_name
import uxc_ramreg
import uxc_sym
from uxc_state import er_stop, er_syntax, g


def dd_strip():
    g.dd_subs = 0
    g.dd_bytes = 0
    g.dd_branches = 0
    g.dd_branch_bytes = 0
    dd_branch_sort()
    if g.dd_keep_subs == 0:
        uxc_inline.il_keep()
        dd_live()
    dd_ranges()
    if g.dd_n == 0:
        return
    dd_owned()
    dd_runtime_bytes()
    g.dd_runtime_before = g.dd_runtime
    dd_into()
    dd_fixups()
    if g.dd_branches != 0:
        uxc_ramreg.rg_moved()
    dd_records()
    uxc_branch.br_offsets()
    uxc_branch.br_moved()
    dd_code()
    dd_runtime()
    dd_runtime_bytes()
    g.dd_bytes = g.dd_bytes + g.dd_runtime_before - g.dd_runtime


def dd_live():
    """DD.LIVE. Set K_SY_LIVE on every SUB the main program, or a SUB kept, reaches. Each
    pass follows the calls of the SUBs found live so far, until a pass finds none new. A
    GOTO to a label inside a SUB keeps that SUB too."""
    g.dd_changed = 1
    while g.dd_changed != 0:
        g.dd_changed = 0
        for g.fx_i in range(g.fx_n):
            fx_read()
            if g.fx_s == K_SEC_LABEL:
                g.dd_at = g.fx_at
                dd_branch_inside()
                if g.dd_inside == 0:
                    dd_follow()


def dd_follow():
    """DD.FOLLOW. With a K_SEC_LABEL fixup read: when its owner is live, so is the SUB it
    calls, or the SUB that owns the label it jumps to."""
    if g.fx_ow != 0:
        g.sy_r = g.fx_ow
        uxc_sym.sy_get()
        if (g.sy_flags & K_SY_LIVE) == 0:
            return
    g.sy_r = g.fx_v
    uxc_sym.sy_get()
    if g.sy_kind == K_SK_LABEL:
        if g.sy_owner == 0:
            return
        g.sy_r = g.sy_owner
        uxc_sym.sy_get()
    if g.sy_kind != K_SK_SUB or (g.sy_flags & K_SY_LIVE) != 0:
        return
    g.sy_flags = g.sy_flags + K_SY_LIVE
    uxc_sym.sy_set()
    g.dd_changed = 1


def dd_ranges():
    """DD.RANGES. The code range of each SUB not live and of each branch logged, in g.dd_from
    and g.dd_to, in code order, and g.dd_sum(k), the bytes cut up to the end of range k. A
    range inside another is dropped. Each such SUB becomes K_SK_DEAD."""
    ranges = []
    if g.dd_keep_subs == 0:
        for g.dd_record in range(1, g.sy_n + 1):
            g.sy_r = g.dd_record
            uxc_sym.sy_get()
            if g.sy_kind == K_SK_SUB and (g.sy_flags & K_SY_LIVE) == 0:
                g.ram[g.sy_ad + 2] = K_SK_DEAD
                uxc_sym.sy_end_get()
                ranges.append((g.sy_val - 3, g.sy_end, 1))
                g.dd_subs = g.dd_subs + 1
    for k in range(g.dd_branch_n):
        ranges.append((g.dd_branch_from[k], g.dd_branch_to[k], 0))
    if len(ranges) > K_DD_MAX:
        er_stop("TOO MANY SUBS TO LEAVE OUT")
    ranges.sort()
    g.dd_n = 0
    g.dd_last = 0
    cut = 0
    for start, end, is_sub in ranges:
        if start < g.dd_last:
            continue
        g.dd_from[g.dd_n] = start
        g.dd_to[g.dd_n] = end
        cut = cut + end - start
        g.dd_sum[g.dd_n] = cut
        g.dd_n = g.dd_n + 1
        g.dd_last = end
        if is_sub == 1:
            g.dd_bytes = g.dd_bytes + end - start
        else:
            g.dd_branches = g.dd_branches + 1
            g.dd_branch_bytes = g.dd_branch_bytes + end - start


def dd_branch_add():
    if g.dd_cut_to <= g.dd_cut_from:
        return
    if g.dd_branch_n >= K_DD_MAX:
        er_stop("TOO MANY BRANCHES TO LEAVE OUT")
    g.dd_branch_from[g.dd_branch_n] = g.dd_cut_from
    g.dd_branch_to[g.dd_branch_n] = g.dd_cut_to
    g.dd_branch_n = g.dd_branch_n + 1


def dd_branch_sort():
    """DD.BRANCH.SORT. The branches logged in code order, without those inside another. An
    inner branch is logged before the one around it. With the short branch log full
    (g.br_full), a short branch across a cut cannot get its new offset, so no branch is cut."""
    if g.br_full != 0:
        g.dd_branch_n = 0
    ranges = sorted((g.dd_branch_from[k], g.dd_branch_to[k]) for k in range(g.dd_branch_n))
    g.dd_branch_n = 0
    g.dd_last = 0
    for start, end in ranges:
        if start < g.dd_last:
            continue
        g.dd_branch_from[g.dd_branch_n] = start
        g.dd_branch_to[g.dd_branch_n] = end
        g.dd_branch_n = g.dd_branch_n + 1
        g.dd_last = end


def dd_branch_inside():
    """DD.BRANCH.INSIDE. In g.dd_at, a code offset; out g.dd_inside, 1 when it is in a branch
    logged, after dd_branch_sort, and g.dd_low, the branches that end at or before it."""
    g.dd_low = 0
    g.dd_high = g.dd_branch_n
    while g.dd_low < g.dd_high:
        g.dd_mid = (g.dd_low + g.dd_high) // 2
        if g.dd_branch_to[g.dd_mid] <= g.dd_at:
            g.dd_low = g.dd_mid + 1
        else:
            g.dd_high = g.dd_mid
    g.dd_inside = 0
    if g.dd_low < g.dd_branch_n and g.dd_branch_from[g.dd_low] <= g.dd_at:
        g.dd_inside = 1


def dd_into():
    """DD.INTO. Before dd_fixups: no fixup or logged short branch outside the cut may name a
    place past the start of a branch left out, nor a label placed there."""
    if g.dd_branches == 0:
        return
    for g.dd_i in range(g.br_byte_n):
        g.dd_at = g.br_byte[g.dd_i]
        dd_shift()
        if g.dd_inside != 0:
            continue
        g.cb_at = g.br_byte[g.dd_i]
        cb_get()
        g.dd_at = g.cb_at + 1 + g.cb_b
        if g.cb_b > 127:
            g.dd_at = g.dd_at - 256
        dd_branch_inside()
        if g.dd_inside != 0 and g.dd_branch_from[g.dd_low] != g.dd_at:
            er_stop("JUMP INTO A BRANCH LEFT OUT")
    for g.dd_i in range(g.fx_n):
        g.fx_i = g.dd_i
        fx_read()
        g.dd_at = g.fx_at
        dd_shift()
        if g.dd_inside != 0:
            continue
        g.dd_at = -1
        if g.fx_s == K_SEC_CODE:
            g.dd_at = g.fx_v
        if g.fx_s == K_SEC_LABEL:
            g.sy_r = g.fx_v
            uxc_sym.sy_get()
            if g.sy_kind == K_SK_LABEL and (g.sy_flags & 1) != 0:
                g.dd_at = g.sy_val
        if g.dd_at < 0:
            continue
        dd_branch_inside()
        if g.dd_inside != 0 and g.dd_branch_from[g.dd_low] != g.dd_at:
            er_stop("JUMP INTO A BRANCH LEFT OUT")


def dd_owned():
    """DD.OWNED. A call record or a temp owned by a SUB left out becomes K_SK_DEAD."""
    for g.dd_record in range(1, g.sy_n + 1):
        g.sy_r = g.dd_record
        uxc_sym.sy_get()
        g.dd_kind = g.sy_kind
        if g.dd_kind == K_SK_VAR and (g.sy_flags & K_SY_TEMP) == 0:
            g.dd_kind = 0
        if (g.dd_kind == K_SK_CALL or g.dd_kind == K_SK_VAR) and g.sy_owner != 0:
            g.sy_r = g.sy_owner
            uxc_sym.sy_get()
            if g.sy_kind == K_SK_DEAD:
                g.sy_r = g.dd_record
                uxc_sym.sy_at()
                g.ram[g.sy_ad + 2] = K_SK_DEAD


def dd_shift():
    """DD.SHIFT. In g.dd_at, a code offset; out g.dd_at, where that code is after the cut,
    and g.dd_inside, 1 when the offset is in a range cut. A binary search finds the ranges
    that end at or before it."""
    g.dd_low = 0
    g.dd_high = g.dd_n
    while g.dd_low < g.dd_high:
        g.dd_mid = (g.dd_low + g.dd_high) // 2
        if g.dd_to[g.dd_mid] <= g.dd_at:
            g.dd_low = g.dd_mid + 1
        else:
            g.dd_high = g.dd_mid
    g.dd_inside = 0
    if g.dd_low < g.dd_n and g.dd_from[g.dd_low] <= g.dd_at:
        g.dd_inside = 1
    if g.dd_low > 0:
        g.dd_at = g.dd_at - g.dd_sum[g.dd_low - 1]


def dd_fixups():
    """DD.FIXUPS. Drop the fixups in the ranges cut, and move the others with the code.
    Trap: the owner does not tell where a fixup is. A call stores its arguments under the
    SUB called as owner, in the caller's code."""
    g.dd_kept = 0
    for g.dd_i in range(g.fx_n):
        g.fx_i = g.dd_i
        fx_read()
        g.dd_at = g.fx_at
        dd_shift()
        if g.dd_inside == 0:
            dd_fixup_keep()
    g.fx_n = g.dd_kept


def dd_fixup_keep():
    """DD.FIXUP.KEEP. With g.dd_at the fixup's place after the cut."""
    g.fx_at = g.dd_at
    if g.fx_s == K_SEC_CODE:
        g.dd_at = g.fx_v
        dd_shift()
        g.fx_v = g.dd_at
    g.fx_i = g.dd_kept
    fx_put()
    g.dd_kept = g.dd_kept + 1


def dd_records():
    """DD.RECORDS. Move the value of each placed LABEL and live SUB with the code, and a live
    SUB's K_SY_END too, for #ROMBANKS."""
    for g.dd_record in range(1, g.sy_n + 1):
        g.sy_r = g.dd_record
        uxc_sym.sy_get()
        if (g.sy_kind == K_SK_LABEL or g.sy_kind == K_SK_SUB) and (g.sy_flags & 1) != 0:
            g.dd_at = g.sy_val
            dd_shift()
            g.sy_val = g.dd_at
            uxc_sym.sy_set()
        if g.sy_kind == K_SK_SUB and (g.sy_flags & 1) != 0:
            uxc_sym.sy_end_get()
            g.dd_at = g.sy_end
            dd_shift()
            g.sy_end = g.dd_at
            uxc_sym.sy_end_set()
    g.dd_at = g.lk_init_at
    dd_shift()
    g.lk_init_at = g.dd_at


def dd_code():
    """DD.CODE. Copy the code down over the ranges cut."""
    g.dd_write = 0
    g.dd_read = 0
    for g.dd_k in range(g.dd_n + 1):
        g.dd_stop = g.cb_n
        if g.dd_k < g.dd_n:
            g.dd_stop = g.dd_from[g.dd_k]
        while g.dd_read < g.dd_stop:
            g.cb_at = g.dd_read
            cb_get()
            g.cb_at = g.dd_write
            cb_put()
            g.dd_read = g.dd_read + 1
            g.dd_write = g.dd_write + 1
        if g.dd_k < g.dd_n:
            g.dd_read = g.dd_to[g.dd_k]
    g.cb_n = g.dd_write


def dd_runtime():
    """DD.RUNTIME. The runtime records needed are those the fixups kept name, in the order
    they first name them, the order RT.USE met them in."""
    rt_clear()
    g.rt_n = 0
    for g.fx_i in range(g.fx_n):
        fx_read()
        if g.fx_s == K_SEC_REC:
            g.rt_id = g.fx_v
            rt_use()


def dd_keep_line():
    """DD.KEEP.LINE. #KEEP, #KEEP ALL, #KEEP NAME[, NAME]... or #ENDKEEP, with the token at
    the #. The token is left at the end of the line."""
    uxc_lex.lx_next()
    if g.tk_t != K_TT_NAME:
        er_syntax()
    if g.tk_s == "ENDKEEP":
        if g.dd_region_line == 0:
            er_stop("#ENDKEEP WITHOUT #KEEP")
        g.dd_region_line = 0
        uxc_lex.lx_next()
        return
    if g.tk_s == "REGION_SLOT":
        uxc_ramreg.rg_line()
        return
    if g.tk_s == "ORG" or g.tk_s == "DATA" or g.tk_s == "ROMBANKS" or \
            g.tk_s == "STRINGFILE" or g.tk_s == "TARGET":
        while g.tk_t != K_TT_EOL:
            uxc_lex.lx_next()
        return
    if g.tk_s != "KEEP":
        er_syntax()
    uxc_lex.lx_next()
    if g.tk_t == K_TT_EOL:
        if g.dd_region_line != 0:
            er_stop("#KEEP INSIDE #KEEP")
        g.dd_region_line = g.lx_no
        g.dd_region_text = g.lx_l
        return
    if g.tk_t == K_TT_NAME and g.tk_s == "ALL":
        g.dd_keep_subs = 1
        uxc_lex.lx_next()
        return
    while True:
        dd_keep_name()
        if g.tk_t != K_TT_OP or g.tk_k != 44:
            return
        uxc_lex.lx_next()


def dd_place_scan():
    """DD.PLACE.SCAN. #ORG address, #DATA address, #ROMBANKS, #STRINGFILE or #TARGET, with the
    token at the #. Any other # line is left to dd_keep_line."""
    uxc_lex.lx_next()
    if g.tk_t == K_TT_NAME and g.tk_s == "ROMBANKS":
        dd_rombanks_scan()
        return
    if g.tk_t == K_TT_NAME and g.tk_s == "STRINGFILE":
        dd_stringfile_scan()
        return
    if g.tk_t == K_TT_NAME and g.tk_s == "TARGET":
        dd_target_scan()
        return
    if g.tk_t != K_TT_NAME or (g.tk_s != "ORG" and g.tk_s != "DATA"):
        return
    g.dd_place = g.tk_s
    uxc_lex.lx_next()
    if g.tk_t != K_TT_NUM or g.tk_v > 65535:
        er_syntax()
    if g.dd_place == "ORG":
        if g.lk_raw != 0:
            er_stop("#ORG TWICE")
        g.lk_raw = 1
        g.lk_org = g.tk_v
    else:
        if g.lk_apart != 0:
            er_stop("#DATA TWICE")
        g.lk_apart = 1
        g.lk_data = g.tk_v
    uxc_lex.lx_next()
    if g.tk_t != K_TT_EOL:
        er_syntax()


def dd_target_scan():
    """DD.TARGET.SCAN. #TARGET 6502DOS or #TARGET X16, with the token at TARGET: the compile stops
    when g.target is the other one. 6502DOS is two tokens, the number 6502 and the name DOS."""
    g.dd_target = "X16"
    uxc_lex.lx_next()
    if g.tk_t == K_TT_NUM and g.tk_v == 6502:
        g.dd_target = "6502DOS"
        uxc_lex.lx_next()
        if g.tk_t != K_TT_NAME or g.tk_s != "DOS":
            er_syntax()
    elif g.tk_t != K_TT_NAME or g.tk_s != "X16":
        er_syntax()
    uxc_lex.lx_next()
    if g.tk_t != K_TT_EOL:
        er_syntax()
    if (g.dd_target == "6502DOS") != (g.target == "6502dos"):
        er_stop("NEEDS TARGET " + g.dd_target)


def dd_stringfile_scan():
    """DD.STRINGFILE.SCAN. #STRINGFILE "path", with the token at STRINGFILE: g.lk_strfile, 1 to 127
    characters."""
    if g.target != "6502dos":
        er_stop("#STRINGFILE NEEDS 6502DOS")
    if g.lk_strfile != "":
        er_stop("#STRINGFILE TWICE")
    uxc_lex.lx_next()
    if g.tk_t != K_TT_STR or g.tk_s == "" or len(g.tk_s) > 127:
        er_syntax()
    g.lk_strfile = g.tk_s
    uxc_lex.lx_next()
    if g.tk_t != K_TT_EOL:
        er_syntax()


def dd_rombanks_scan():
    """DD.ROMBANKS.SCAN. #ROMBANKS first, second [, third] [, name], with the token at ROMBANKS:
    g.rb_on is 1, g.rb_count 2 or 3, and g.rb_bank holds the ROM banks (uxc_rombank); with two,
    g.rb_bank[2] is the first. name, a SUB's name, is g.rb_name."""
    if g.target != "6502dos":
        er_stop("#ROMBANKS NEEDS 6502DOS")
    if g.rb_on != 0:
        er_stop("#ROMBANKS TWICE")
    for g.dd_i in range(2):
        uxc_lex.lx_next()
        if g.dd_i == 1:
            if g.tk_t != K_TT_OP or g.tk_k != 44:
                er_syntax()
            uxc_lex.lx_next()
        if g.tk_t != K_TT_NUM or g.tk_v > 255:
            er_syntax()
        g.rb_bank[g.dd_i] = g.tk_v
    if g.rb_bank[0] == g.rb_bank[1]:
        er_syntax()
    g.rb_on = 1
    g.rb_count = 2
    g.rb_bank[2] = g.rb_bank[0]
    uxc_lex.lx_next()
    if g.tk_t == K_TT_OP and g.tk_k == 44:
        uxc_lex.lx_next()
        if g.tk_t == K_TT_NUM:
            if g.tk_v > 255 or g.tk_v == g.rb_bank[0] or g.tk_v == g.rb_bank[1]:
                er_syntax()
            g.rb_bank[2] = g.tk_v
            g.rb_count = 3
            uxc_lex.lx_next()
            if g.tk_t == K_TT_OP and g.tk_k == 44:
                uxc_lex.lx_next()
                dd_rombanks_name()
        else:
            dd_rombanks_name()
    if g.tk_t != K_TT_EOL:
        er_syntax()


def dd_rombanks_name():
    """DD.ROMBANKS.NAME. The name of #ROMBANKS, at the token: g.rb_name."""
    if g.tk_t != K_TT_NAME:
        er_syntax()
    g.rb_name = g.tk_s
    uxc_lex.lx_next()


def dd_keep_name():
    """DD.KEEP.NAME. One name of #KEEP NAME, found as a CALL finds it."""
    if g.tk_t != K_TT_NAME:
        er_syntax()
    g.sm_n = g.tk_s
    uxc_name.nm_find()
    if g.sy_kind != K_SK_SUB:
        er_stop("NOT A SUB: " + g.sm_n)
    if (g.sy_flags & K_SY_LIVE) == 0:
        g.sy_flags = g.sy_flags + K_SY_LIVE
        uxc_sym.sy_set()
    uxc_lex.lx_next()


def dd_open():
    """DD.OPEN. A #KEEP still open at the end of the source is an error at its line."""
    if g.dd_region_line == 0:
        return
    g.lx_no = g.dd_region_line
    g.lx_l = g.dd_region_text
    er_stop("#KEEP WITHOUT #ENDKEEP")


def dd_runtime_bytes():
    """DD.RUNTIME.BYTES. g.dd_runtime, the bytes of the runtime records needed now. The data
    records are not in the file and do not count."""
    g.dd_runtime = 0
    for g.dd_i in range(g.rt_n):
        g.ram = g.rt_bank
        g.dd_id = g.ram[K_RT_LIST - 0xA000 + g.dd_i * 2] + \
            256 * g.ram[K_RT_LIST - 0xA000 + g.dd_i * 2 + 1]
        g.ram = g.tp_bank
        g.dd_a = g.ram[g.tp_ix + g.dd_id * 2] + 256 * g.ram[g.tp_ix + g.dd_id * 2 + 1]
        if g.ram[g.dd_a + 1] < K_TP_DATA:
            g.dd_runtime = g.dd_runtime + g.ram[g.dd_a]


# Unused variables

def dv_log():
    """DV.LOG. A variable of no bytes is not logged, so that no two starts are the same. A
    full log keeps every variable."""
    if g.sb_place_size == 0:
        return
    if g.dv_count[g.dv_s] == K_DV_MAX:
        g.dv_full = 1
        return
    g.dv_at[g.dv_s * K_DV_MAX + g.dv_count[g.dv_s]] = g.sb_place
    g.dv_count[g.dv_s] = g.dv_count[g.dv_s] + 1


def dv_strip():
    g.dv_vars = 0
    g.dv_bytes = 0
    if g.dv_keep_vars != 0 or g.dv_full != 0:
        return
    dv_mark()
    g.dv_s = 0
    g.dv_end = g.vr_n
    dv_cuts()
    g.dv_s = 1
    g.dv_end = g.bs_n
    dv_cuts()
    g.dv_bytes = g.dv_total[0] + g.dv_total[1]
    if g.dv_bytes == 0:
        return
    dv_fixups()
    dv_records()
    dv_log_cut()
    g.vr_n = g.vr_n - g.dv_total[0]
    g.bs_n = g.bs_n - g.dv_total[1]


def dv_log_cut():
    """DV.LOG.CUT. Drop each variable left out from the log, and move the others' starts down,
    so that the log holds the new offsets for uxc_ramreg."""
    for g.dv_s in range(2):
        g.dv_base = g.dv_s * K_DV_MAX
        g.dv_n = 0
        for g.dv_i in range(g.dv_count[g.dv_s]):
            g.dv_k = g.dv_base + g.dv_i
            if g.dv_used[g.dv_k] != 0:
                g.dv_at[g.dv_base + g.dv_n] = g.dv_at[g.dv_k] - g.dv_cut[g.dv_k]
                g.dv_n = g.dv_n + 1
        g.dv_count[g.dv_s] = g.dv_n


def dv_section():
    """DV.SECTION. g.dv_s for fixup g.fx_s g.fx_v: 0 in the variables, 1 in the array space,
    and -1 for any other section or a local."""
    g.dv_s = -1
    if g.fx_v >= K_FRAME_BASE:
        return
    if g.fx_s == K_SEC_VAR:
        g.dv_s = 0
    if g.fx_s == K_SEC_BSS:
        g.dv_s = 1


def dv_find():
    """DV.FIND. In g.dv_s and g.dv_off, an offset there. Out: g.dv_k, the log entry of the
    variable that holds it, or -1 before the first. A binary search finds the last start at or
    below the offset."""
    g.dv_low = 0
    g.dv_high = g.dv_count[g.dv_s]
    g.dv_base = g.dv_s * K_DV_MAX
    while g.dv_low < g.dv_high:
        g.dv_mid = (g.dv_low + g.dv_high) // 2
        if g.dv_at[g.dv_base + g.dv_mid] <= g.dv_off:
            g.dv_low = g.dv_mid + 1
        else:
            g.dv_high = g.dv_mid
    g.dv_k = -1
    if g.dv_low > 0:
        g.dv_k = g.dv_base + g.dv_low - 1


def dv_mark():
    """DV.MARK. g.dv_used is 1 for each variable a fixup names."""
    for g.dv_i in range(2 * K_DV_MAX):
        g.dv_used[g.dv_i] = 0
    for g.fx_i in range(g.fx_n):
        fx_read()
        dv_section()
        if g.dv_s >= 0:
            g.dv_off = g.fx_v
            dv_find()
            if g.dv_k >= 0:
                g.dv_used[g.dv_k] = 1


def dv_cuts():
    """DV.CUTS. In g.dv_s, and g.dv_end, the end of its variables. g.dv_cut, the bytes left
    out below each variable, and g.dv_total(g.dv_s), the bytes left out in all."""
    g.dv_base = g.dv_s * K_DV_MAX
    g.dv_sum = 0
    for g.dv_i in range(g.dv_count[g.dv_s]):
        g.dv_k = g.dv_base + g.dv_i
        g.dv_cut[g.dv_k] = g.dv_sum
        if g.dv_used[g.dv_k] == 0:
            g.dv_next = g.dv_end
            if g.dv_i + 1 < g.dv_count[g.dv_s]:
                g.dv_next = g.dv_at[g.dv_k + 1]
            g.dv_sum = g.dv_sum + g.dv_next - g.dv_at[g.dv_k]
    g.dv_total[g.dv_s] = g.dv_sum


def dv_fixups():
    """DV.FIXUPS. Move each fixup's value down by the bytes left out below it."""
    for g.fx_i in range(g.fx_n):
        fx_read()
        dv_section()
        if g.dv_s >= 0:
            g.dv_off = g.fx_v
            dv_find()
            if g.dv_k >= 0:
                g.fx_v = g.fx_v - g.dv_cut[g.dv_k]
                fx_put()


def dv_records():
    """DV.RECORDS. A global variable or array left out becomes K_SK_DEAD; the value of each
    other one moves down. A record or string variable lives in the array space."""
    for g.dd_record in range(1, g.sy_n + 1):
        g.sy_r = g.dd_record
        uxc_sym.sy_get()
        dv_kind()
        if g.dv_s >= 0:
            dv_record()


def dv_kind():
    """DV.KIND. g.dv_s for the record in g.sy_*: 0 a global variable, 1 a global in the array
    space, -1 anything else."""
    g.dv_s = -1
    if g.sy_kind == K_SK_VAR:
        g.dv_s = 0
        if (g.sy_flags & K_SY_BLOCK) != 0 or g.sy_type == K_TY_STR:
            g.dv_s = 1
        if (g.sy_flags & K_SY_TEMP) != 0:
            g.dv_s = -1
    if g.sy_kind == K_SK_ARRAY:
        g.dv_s = 1
    if (g.sy_flags & K_SY_FIXED) != 0 or g.sy_val >= K_FRAME_BASE:
        g.dv_s = -1


def dv_record():
    g.dv_off = g.sy_val
    dv_find()
    if g.dv_k < 0:
        return
    if g.dv_used[g.dv_k] == 0:
        g.ram[g.sy_ad + 2] = K_SK_DEAD
        g.dv_vars = g.dv_vars + 1
        return
    g.sy_val = g.sy_val - g.dv_cut[g.dv_k]
    uxc_sym.sy_set()


# Unused string literals

def ds_strip():
    g.ds_strings = 0
    g.ds_bytes = 0
    if g.dv_keep_vars != 0:
        return
    ds_index()
    ds_mark()
    ds_cuts()
    if g.ds_bytes == 0:
        return
    ds_fixups()
    ds_pool()


def ds_index():
    """DS.INDEX. g.ds_at, the start of each literal in the pool, and g.ds_count."""
    g.ds_count = 0
    g.ds_off = 0
    g.ram = g.sp_bank
    while g.ds_off < g.sp_n:
        if g.ds_count == K_DS_MAX:
            er_stop("TOO MANY STRINGS")
        g.ds_at[g.ds_count] = g.ds_off
        g.ds_used[g.ds_count] = 0
        g.ds_count = g.ds_count + 1
        g.ds_off = g.ds_off + g.ram[g.ds_off] + 2


def ds_find():
    """DS.FIND. In g.ds_off, an offset in the pool. Out: g.ds_k, the literal that holds it. A
    binary search finds the last start at or below the offset."""
    g.ds_low = 0
    g.ds_high = g.ds_count
    while g.ds_low < g.ds_high:
        g.ds_mid = (g.ds_low + g.ds_high) // 2
        if g.ds_at[g.ds_mid] <= g.ds_off:
            g.ds_low = g.ds_mid + 1
        else:
            g.ds_high = g.ds_mid
    g.ds_k = g.ds_low - 1


def ds_mark():
    """DS.MARK. g.ds_used is 1 for each literal a fixup names."""
    for g.fx_i in range(g.fx_n):
        fx_read()
        if g.fx_s == K_SEC_STR:
            g.ds_off = g.fx_v
            ds_find()
            g.ds_used[g.ds_k] = 1


def ds_cuts():
    """DS.CUTS. g.ds_cut, the bytes left out below each literal, and g.ds_bytes in all."""
    g.ram = g.sp_bank
    for g.ds_i in range(g.ds_count):
        g.ds_cut[g.ds_i] = g.ds_bytes
        if g.ds_used[g.ds_i] == 0:
            g.ds_bytes = g.ds_bytes + g.ram[g.ds_at[g.ds_i]] + 2
            g.ds_strings = g.ds_strings + 1


def ds_fixups():
    """DS.FIXUPS. Move each K_SEC_STR fixup's value down by the bytes left out below it."""
    for g.fx_i in range(g.fx_n):
        fx_read()
        if g.fx_s == K_SEC_STR:
            g.ds_off = g.fx_v
            ds_find()
            g.fx_v = g.fx_v - g.ds_cut[g.ds_k]
            fx_put()


def ds_pool():
    """DS.POOL. Copy each literal used down over those left out."""
    g.ram = g.sp_bank
    for g.ds_i in range(g.ds_count):
        if g.ds_used[g.ds_i] != 0:
            g.ds_from = g.ds_at[g.ds_i]
            g.ds_to = g.ds_from - g.ds_cut[g.ds_i]
            g.ds_end = g.ds_from + g.ram[g.ds_from] + 2
            while g.ds_from < g.ds_end:
                g.ram[g.ds_to] = g.ram[g.ds_from]
                g.ds_from = g.ds_from + 1
                g.ds_to = g.ds_to + 1
    g.sp_n = g.sp_n - g.ds_bytes
