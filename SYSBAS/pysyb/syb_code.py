"""UXC-CODE.BL: the template table, the code buffer, the string literals, the fixups, and EMIT.

    tp_load(folder)     load SYB.TPL.BIN from folder into g.tp_bank
    cb_put()   in  g.cb_at g.cb_b      the byte at offset g.cb_at of the code
    cb_get()   in  g.cb_at             out g.cb_b
    cb_add()   in  g.cb_b              append a byte; g.cb_n is the length of the code
    sp_add()   in  g.sp_s              out g.sp_v, the string's offset among the strings, and
                                       g.sp_new, 0 when an equal string was there already
    fx_add()   in  g.fx_at g.fx_k g.fx_s g.fx_v    a fixup, owned by g.sb_current
    fx_read()  in  g.fx_i              out g.fx_at g.fx_k g.fx_s g.fx_v g.fx_ow
    fx_put()   in  g.fx_i g.fx_at g.fx_k g.fx_s g.fx_v g.fx_ow    overwrite fixup g.fx_i
    emit(id)                           copy record id into the code, with slots g.sl_s g.sl_v
    em_plain()                         True when slot 0 is no DIM ... AT that can be a port
    em_rts()                           a SUB's return: an RTS, or the JSR before it turned to a JMP
    rt_use()   in  g.rt_id             the runtime routine is needed at the end of the program
    rt_clear()                         no runtime routine is needed yet
    rt_close()                         every record the used ones name is used, and the bytes
                                       of the data records
    rt_data_zero()                     the startup's 0 in the data records that ask for it
    rt_place() rt_data_place() rt_address()    the record addresses, for the link step
    cs_clear() cs_put() cs_get()       the ON CASE targets in g.cs_bank, for UXC-CASE.BL
    sp_copy()                          append the strings to the code

syb_defs.py has the layout of a fixup. UXC-CODE.BL has the layout of the code buffer. Offset n of the code is index
n MOD 8192 of g.cb_bank[n // 8192]. cb_put, fx_add and fx_put take a bank when the offset is past the
last one. A K_RT_ address is index K_RT_x - $A000 of g.rt_bank.
"""

import os

from syb_defs import K_CS_SIZE, K_F_ABS, K_F_HI, K_F_LO, K_F_REC, K_F_REC_HI, K_F_SELF, K_FX_BANK, \
    K_RT_ADDR, K_RT_LIST, K_RT_USED, K_SEC_CODE, K_SEC_CONST, K_SEC_REC, K_TP_DATA
import syb_tpl as T
from syb_state import er_stop, g, syb_bank

# The opcodes with an absolute operand that have a zero page form, which is the opcode less 8: ORA
# AND EOR ADC STA LDA CMP SBC, ASL ROL LSR ROR STX LDX DEC INC, TSB BIT STY LDY CPY CPX, TRB. STZ
# is $9C and $64.
_ZP_FORM = (0x0D, 0x2D, 0x4D, 0x6D, 0x8D, 0xAD, 0xCD, 0xED, 0x0E, 0x2E, 0x4E, 0x6E, 0x8E, 0xAE, 0xCE,
            0xEE, 0x0C, 0x2C, 0x8C, 0xAC, 0xCC, 0xEC, 0x1C, 0x9C)
# The branches of the records, BPL BMI BVC BVS BRA BCC BCS BNE BEQ.
_BRANCHES = (0x10, 0x30, 0x50, 0x70, 0x80, 0x90, 0xB0, 0xD0, 0xF0)


def tp_load(folder):
    syb_bank()
    g.tp_bank = g.syb_b
    path = os.path.join(folder, "SYB.TPL.BIN")
    if not os.path.exists(path):
        er_stop("FILE NOT FOUND: SYB.TPL.BIN")
    with open(path, "rb") as table:
        data = table.read()
    g.tp_bank[:len(data)] = data
    g.ram = g.tp_bank
    if g.ram[0:4] != b"UXT\x01":
        er_stop("SYB.TPL.BIN IS NOT A TEMPLATE TABLE")
    # syb_tpl gave this program the record ids. A table from another build has others.
    if g.ram[4] + 256 * g.ram[5] != T.TPL_COUNT:
        er_stop("SYB.TPL.BIN DOES NOT MATCH SYSBAS")
    g.tp_ix = g.ram[6] + 256 * g.ram[7]


def cb_put():
    g.cb_bi = g.cb_at // 8192
    while g.cb_bi >= len(g.cb_bank):
        syb_bank()
        g.cb_bank.append(g.syb_b)
    g.ram = g.cb_bank[g.cb_bi]
    g.ram[g.cb_at - g.cb_bi * 8192] = g.cb_b


def cb_get():
    g.cb_bi = g.cb_at // 8192
    g.ram = g.cb_bank[g.cb_bi]
    g.cb_b = g.ram[g.cb_at - g.cb_bi * 8192]


def cb_add():
    g.cb_at = g.cb_n
    cb_put()
    g.cb_n = g.cb_n + 1


def sp_add():
    """SP.ADD. A string literal, kept as [max][len][data] with max = len. A literal equal to
    one kept already is that one."""
    g.sp_l = len(g.sp_s)
    g.sp_v = 0
    g.sp_new = 0
    g.ram = g.sp_bank
    while g.sp_v < g.sp_n:
        if g.ram[1 + g.sp_v] == g.sp_l:
            g.sp_i = 1
            while g.sp_i <= g.sp_l and g.ram[1 + g.sp_v + g.sp_i] == ord(g.sp_s[g.sp_i - 1]):
                g.sp_i = g.sp_i + 1
            if g.sp_i > g.sp_l:
                return
        g.sp_v = g.sp_v + g.ram[g.sp_v] + 2
    if g.sp_n + g.sp_l + 2 > 8192:
        er_stop("TOO MANY STRINGS")
    g.sp_new = 1
    g.ram[g.sp_n] = g.sp_l
    g.ram[1 + g.sp_n] = g.sp_l
    for g.sp_i in range(1, g.sp_l + 1):
        g.ram[1 + g.sp_n + g.sp_i] = ord(g.sp_s[g.sp_i - 1])
    g.sp_v = g.sp_n
    g.sp_n = g.sp_n + g.sp_l + 2


def fx_add():
    g.fx_bi = g.fx_n // K_FX_BANK
    while g.fx_bi >= len(g.fx_bank):
        syb_bank()
        g.fx_bank.append(g.syb_b)
    g.ram = g.fx_bank[g.fx_bi]
    g.fx_ad = (g.fx_n - g.fx_bi * K_FX_BANK) * 10
    g.ram[g.fx_ad] = g.fx_at & 255
    g.ram[g.fx_ad + 1] = (g.fx_at >> 8) & 255
    g.ram[g.fx_ad + 2] = g.fx_at >> 16
    g.ram[g.fx_ad + 3] = g.fx_k
    g.ram[g.fx_ad + 4] = g.fx_s
    g.ram[g.fx_ad + 5] = g.fx_v & 255
    g.ram[g.fx_ad + 6] = (g.fx_v >> 8) & 255
    g.ram[g.fx_ad + 7] = g.fx_v >> 16
    g.ram[g.fx_ad + 8] = g.sb_current & 255
    g.ram[g.fx_ad + 9] = g.sb_current >> 8
    g.fx_n = g.fx_n + 1


def fx_put():
    """FX.PUT. Write fixup g.fx_i from g.fx_at g.fx_k g.fx_s g.fx_v g.fx_ow."""
    g.fx_bi = g.fx_i // K_FX_BANK
    while g.fx_bi >= len(g.fx_bank):
        syb_bank()
        g.fx_bank.append(g.syb_b)
    g.ram = g.fx_bank[g.fx_bi]
    g.fx_ad = (g.fx_i - g.fx_bi * K_FX_BANK) * 10
    g.ram[g.fx_ad] = g.fx_at & 255
    g.ram[g.fx_ad + 1] = (g.fx_at >> 8) & 255
    g.ram[g.fx_ad + 2] = g.fx_at >> 16
    g.ram[g.fx_ad + 3] = g.fx_k
    g.ram[g.fx_ad + 4] = g.fx_s
    g.ram[g.fx_ad + 5] = g.fx_v & 255
    g.ram[g.fx_ad + 6] = (g.fx_v >> 8) & 255
    g.ram[g.fx_ad + 7] = g.fx_v >> 16
    g.ram[g.fx_ad + 8] = g.fx_ow & 255
    g.ram[g.fx_ad + 9] = g.fx_ow >> 8


def fx_read():
    g.fx_bi = g.fx_i // K_FX_BANK
    g.ram = g.fx_bank[g.fx_bi]
    g.fx_ad = (g.fx_i - g.fx_bi * K_FX_BANK) * 10
    g.fx_at = g.ram[g.fx_ad] + 256 * g.ram[g.fx_ad + 1] + 65536 * g.ram[g.fx_ad + 2]
    g.fx_k = g.ram[g.fx_ad + 3]
    g.fx_s = g.ram[g.fx_ad + 4]
    g.fx_v = g.ram[g.fx_ad + 5] + 256 * g.ram[g.fx_ad + 6] + 65536 * g.ram[g.fx_ad + 7]
    g.fx_ow = g.ram[g.fx_ad + 8] + 256 * g.ram[g.fx_ad + 9]


def emit(record_id):
    """EM.EMIT. The record's code is read out of the table first, into g.em_b, because the
    code buffer is in another bank. em_fix reads each fixup from the table at g.em_fa, and em_short
    makes an instruction on a known zero page address 2 bytes.
    g.em_fx is the fixup count at the record's start. The record before the last is kept as
    g.em_pid, g.em_pstart, g.em_pend, g.em_ps, g.em_pv and g.em_pfx, for sm_step."""
    g.em_pid = g.em_id
    g.em_pstart = g.em_start
    g.em_pend = g.em_end
    g.em_ps = g.em_s
    g.em_pv = g.em_v
    g.em_pfx = g.em_fx
    g.em_fx = g.fx_n
    g.em_id = record_id
    g.ram = g.tp_bank
    g.em_a = g.ram[g.tp_ix + g.em_id * 2] + 256 * g.ram[g.tp_ix + g.em_id * 2 + 1]
    g.em_len = g.ram[g.em_a]
    g.em_nf = g.ram[g.em_a + 1]
    for g.em_i in range(g.em_len):
        g.em_b[g.em_i] = g.ram[g.em_a + 2 + g.em_i]
    g.em_fa = g.em_a + 2 + g.em_len
    g.em_start = g.cb_n
    g.em_cuts = []
    for g.em_j in range(g.em_nf):
        em_fix()
    if len(g.em_cuts) > 0:
        em_short()
    for g.em_i in range(g.em_len):
        g.cb_b = g.em_b[g.em_i]
        cb_add()
    g.em_end = g.cb_n


def em_short():
    """EM.SHORT. The record in g.em_b loses the byte at each offset in g.em_cuts, the high byte of an
    address in zero page. Its branches and the fixups it added follow.
    Trap: a record with a #self and a slot that can be in zero page would need its #self words
    changed too. There is none."""
    at = 0
    while at < g.em_len:
        if g.em_b[at] in _BRANCHES:
            to = at + 2 + g.em_b[at + 1]
            if g.em_b[at + 1] > 127:
                to = to - 256
            for cut in g.em_cuts:
                if at < cut and cut < to:
                    g.em_b[at + 1] = g.em_b[at + 1] - 1
                if to <= cut and cut < at:
                    g.em_b[at + 1] = g.em_b[at + 1] + 1
        # An instruction made short still has its 3 bytes here.
        if at + 2 in g.em_cuts:
            at = at + 3
        else:
            at = at + em_size(g.em_b[at])
    for g.fx_i in range(g.em_fx, g.fx_n):
        fx_read()
        g.fx_at = g.fx_at - sum(1 for cut in g.em_cuts if g.em_start + cut < g.fx_at)
        fx_put()
    kept = [g.em_b[at] for at in range(g.em_len) if at not in g.em_cuts]
    g.em_len = len(kept)
    for at in range(g.em_len):
        g.em_b[at] = kept[at]


def em_size(opcode):
    """EM.SIZE. The bytes of the 65C02 instruction opcode."""
    low = opcode & 15
    if opcode == 0x20 or low >= 12 or (low == 9 and (opcode & 16) != 0):
        return 3
    if low in (8, 10, 11, 3) or opcode in (0x40, 0x60):
        return 1
    return 2


def em_plain():
    """EM.PLAIN. True when g.sl_s[0] g.sl_v[0] is a variable of the program, or an address in zero
    page past the bank registers $00 and $01. Any other DIM ... AT address can be a port, where a
    read does not give back what was written."""
    return g.sl_s[0] != K_SEC_CONST or (g.sl_v[0] >= 2 and g.sl_v[0] < 256)


def em_rts():
    """EM.RTS. A SUB's return. A T_JSR that ended at g.cb_n, with no jump landing there, becomes a
    JMP and no RTS follows: 1 byte and 9 cycles less. rb_label and rg_label take that JMP to a
    veneer as they take a JSR. g.il_returns logs the offset of the RTS or the JMP for syb_inline.

    Trap: every place that sets a jump's target to g.cb_n must set g.em_end to -1. A return left
    out there would make the jump land on the code after it."""
    if g.em_id == T.T_JSR and g.em_end == g.cb_n:
        g.cb_at = g.cb_n - 3
        g.cb_b = 0x4C
        cb_put()
        g.em_end = -1
        g.il_returns.append(g.cb_n - 3)
        return
    emit(T.T_RTS)
    g.il_returns.append(g.em_start)


def em_fix():
    """EM.FIX. Fixup g.em_j of the record being emitted. rt_use and fx_add leave other banks
    selected, so g.tp_bank is selected again for each fixup."""
    g.ram = g.tp_bank
    g.em_fp = g.em_fa + g.em_j * 3
    g.em_o = g.ram[g.em_fp]
    g.em_k = g.ram[g.em_fp + 1]
    g.em_g = g.ram[g.em_fp + 2]
    g.fx_at = g.em_start + g.em_o
    # SELF: the record's own address, which is its code offset from the program's start.
    if g.em_k == K_F_SELF:
        g.fx_k = K_F_ABS
        g.fx_s = K_SEC_CODE
        g.fx_v = g.em_start
        fx_add()
        return
    # REC: another record, which the link step places once. REC_HI is record <arg> + 256.
    if g.em_k == K_F_REC_HI:
        g.em_k = K_F_REC
        g.em_g = g.em_g + 256
    if g.em_k == K_F_REC:
        g.rt_id = g.em_g
        rt_use()
        g.fx_k = K_F_ABS
        g.fx_s = K_SEC_REC
        g.fx_v = g.em_g
        fx_add()
        return
    g.em_s = g.sl_s[g.em_g]
    g.em_v = g.sl_v[g.em_g]
    if g.em_s != K_SEC_CONST:
        g.fx_k = g.em_k
        g.fx_s = g.em_s
        g.fx_v = g.em_v
        fx_add()
        return
    # A constant goes into the code now.
    g.em_hi = g.em_v // 256
    g.em_lo = g.em_v - g.em_hi * 256
    if g.em_k == K_F_LO:
        g.em_b[g.em_o] = g.em_lo
        return
    if g.em_k == K_F_HI:
        g.em_b[g.em_o] = g.em_hi
        return
    g.em_w = g.em_b[g.em_o] + 256 * g.em_b[g.em_o + 1] + g.em_v
    if g.em_w > 65535:
        g.em_w = g.em_w - 65536
    g.em_hi = g.em_w // 256
    g.em_b[g.em_o] = g.em_w - g.em_hi * 256
    g.em_b[g.em_o + 1] = g.em_hi
    if g.em_hi == 0 and g.em_b[g.em_o - 1] in _ZP_FORM:
        if g.em_b[g.em_o - 1] == 0x9C:
            g.em_b[g.em_o - 1] = 0x64
        else:
            g.em_b[g.em_o - 1] = g.em_b[g.em_o - 1] - 8
        g.em_cuts.append(g.em_o + 1)


def rt_use():
    """RT.USE. K_RT_LIST lists the records needed, in the order they were first needed. It
    leaves g.rt_bank selected."""
    g.ram = g.rt_bank
    if g.ram[K_RT_USED - 0xA000 + g.rt_id] != 0:
        return
    g.ram[K_RT_USED - 0xA000 + g.rt_id] = 1
    g.ram[K_RT_LIST - 0xA000 + g.rt_n * 2] = g.rt_id & 255
    g.ram[K_RT_LIST - 0xA000 + g.rt_n * 2 + 1] = g.rt_id // 256
    g.rt_n = g.rt_n + 1


def rt_used():
    """RT.USED. In g.rt_id, out g.rt_got: 1 when record g.rt_id is needed, else 0."""
    g.ram = g.rt_bank
    g.rt_got = g.ram[K_RT_USED - 0xA000 + g.rt_id]


def rt_clear():
    g.ram = g.rt_bank
    for g.cb_i in range(T.TPL_COUNT + 1):
        g.ram[K_RT_USED - 0xA000 + g.cb_i] = 0


def rt_get():
    """RT.GET. In g.lk_i, out g.rt_id, record g.lk_i of K_RT_LIST, and g.rt_dn, its size when
    it is a data record, else 0, and g.rt_dz, 1 when the startup sets its first byte to 0.
    Out: g.rt_a, its place in the table, with g.tp_bank selected."""
    g.ram = g.rt_bank
    g.rt_id = g.ram[K_RT_LIST - 0xA000 + g.lk_i * 2] + \
        256 * g.ram[K_RT_LIST - 0xA000 + g.lk_i * 2 + 1]
    g.ram = g.tp_bank
    g.rt_a = g.ram[g.tp_ix + g.rt_id * 2] + 256 * g.ram[g.tp_ix + g.rt_id * 2 + 1]
    g.rt_dn = 0
    g.rt_dz = 0
    if g.ram[g.rt_a + 1] >= K_TP_DATA:
        g.rt_dn = g.ram[g.rt_a]
        g.rt_dz = g.ram[g.rt_a + 1] - K_TP_DATA


def rt_close():
    """RT.CLOSE. Add to K_RT_LIST every record that a record on it names, so that the data
    records are known before the startup sets them. Out: g.rt_dn_all, the bytes of the data
    records."""
    g.rt_dn_all = 0
    g.lk_i = 0
    while g.lk_i < g.rt_n:
        rt_get()
        g.rt_dn_all = g.rt_dn_all + g.rt_dn
        if g.rt_dn == 0:
            g.rt_nf = g.ram[g.rt_a + 1]
            g.rt_fa = g.rt_a + 2 + g.ram[g.rt_a]
            for g.rt_j in range(g.rt_nf):
                g.ram = g.tp_bank
                g.rt_k = g.ram[g.rt_fa + g.rt_j * 3 + 1]
                g.rt_g = g.ram[g.rt_fa + g.rt_j * 3 + 2]
                if g.rt_k == K_F_REC_HI:
                    g.rt_k = K_F_REC
                    g.rt_g = g.rt_g + 256
                if g.rt_k == K_F_REC:
                    g.rt_id = g.rt_g
                    rt_use()
        g.lk_i = g.lk_i + 1


def rt_data_place():
    """RT.DATA.PLACE. In g.rt_data_at: each data record's address, in turn from there. A data
    record that rt_close did not count stops the link: the startup did not see it."""
    g.rt_at = g.rt_data_at
    g.rt_dn_all_placed = 0
    for g.lk_i in range(g.rt_n):
        rt_get()
        if g.rt_dn > 0:
            rt_address_set()
            g.rt_at = g.rt_at + g.rt_dn
            g.rt_dn_all_placed = g.rt_dn_all_placed + g.rt_dn
    if g.rt_dn_all_placed != g.rt_dn_all:
        er_stop("DATA RECORD LINKED LATE")


def rt_data_zero():
    """RT.DATA.ZERO. At startup, the first byte of each data record that asks for it = 0."""
    for g.lk_i in range(g.rt_n):
        rt_get()
        if g.rt_dz != 0:
            g.sl_s[0] = K_SEC_REC
            g.sl_v[0] = g.rt_id
            emit(T.T_STZ)


def rt_place():
    """RT.PLACE. In g.lk_i, out g.rt_id and g.rt_dn as rt_get: record g.lk_i of K_RT_LIST,
    whose address is set to the end of the code. A data record is left to rt_data_place."""
    rt_get()
    if g.rt_dn > 0:
        return
    g.rt_at = g.lk_org + g.cb_n
    rt_address_set()


def rt_address_set():
    """RT.ADDRESS.SET. In g.rt_id g.rt_at: the record's address."""
    g.ram = g.rt_bank
    g.rt_hi = g.rt_at // 256
    g.ram[K_RT_ADDR - 0xA000 + g.rt_id * 2] = g.rt_at - g.rt_hi * 256
    g.ram[K_RT_ADDR - 0xA000 + g.rt_id * 2 + 1] = g.rt_hi


def rt_address():
    """RT.ADDRESS. In g.fx_v, out g.lk_v: the address rt_place gave record g.fx_v."""
    g.ram = g.rt_bank
    g.lk_v = g.ram[K_RT_ADDR - 0xA000 + g.fx_v * 2] + \
        256 * g.ram[K_RT_ADDR - 0xA000 + g.fx_v * 2 + 1]


def cs_clear():
    """CS.CLEAR. In g.cs_at: the K_CS_SIZE bytes of ON CASE targets at g.cs_at are 0."""
    g.ram = g.cs_bank
    for g.cs_i in range(K_CS_SIZE):
        g.ram[g.cs_at + g.cs_i] = 0


def cs_put():
    """CS.PUT. In g.cs_at g.cs_w: the word at g.cs_at in g.cs_bank."""
    g.ram = g.cs_bank
    g.cs_hi = g.cs_w // 256
    g.ram[g.cs_at] = g.cs_w - g.cs_hi * 256
    g.ram[1 + g.cs_at] = g.cs_hi


def cs_get():
    """CS.GET. In g.cs_at, out g.cs_w: the word at g.cs_at in g.cs_bank."""
    g.ram = g.cs_bank
    g.cs_w = g.ram[g.cs_at] + 256 * g.ram[1 + g.cs_at]


def sp_copy():
    for g.sp_i in range(g.sp_n):
        g.ram = g.sp_bank
        g.cb_b = g.ram[g.sp_i]
        cb_add()
