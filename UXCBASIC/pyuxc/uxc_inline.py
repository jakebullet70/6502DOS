"""SUBs in line: the code of a SUB with one call goes to the place of the call.

    il_rewind()   in br_rewind: drop what the logs hold past g.cb_n
    il_moved()    in br_moved, after a cut's tables are set: the logs move with the code
    il_asm()      in as_instruction and as_items: note the ASM in a SUB
    il_keep()     in dd_strip, before dd_live: note the SUBs that #KEEP names
    il_subs()     in the link step, after ds_strip and before br_relax. Out: g.il_count, the SUBs
                  put in line

sb_call logs each call in g.il_calls, the code offset of its JSR, and em_rts each return in
g.il_returns, the offset of its RTS or of the JMP that a JSR before it became.

A SUB goes in line when one call is all that names it, no jump enters or leaves its body, it has the
same #REGION_SLOT as its caller, and the program gets smaller. #KEEP NAME keeps a SUB out of line. So
do @NAME, a JSR or SYS to it, a full log of branches, and ASM in it that uses RTS, RTI, JMP, BRK, TSX,
TXS or bytes, or pulls more or less than it pushes. #KEEP ALL and a #ROMBANKS with a name keep every SUB.

With #ROMBANKS this pass is before the split. The main code is in the first bank, and so is a SUB in line
in it. A SUB in line in another SUB goes with that one to its bank.

The JSR, the JMP around the SUB and its last return go. Another return becomes a branch to the place
after the call:

    BRA end                        for RTS, or JMP end out of reach
    JSR other, BRA end             for JMP other
    Bxx +3, JMP end                for Bxx +3, JMP next, RTS, which is IF c THEN RETURN; br_relax
                                   makes it one branch

A call that is a return itself, a JMP to the SUB, takes the body with the returns of its place: as
they are, or as above when the caller is in line too.

The SUB's record stays a K_SK_SUB with its frame, level and temps, as its fixups keep it as owner. Its
flag 1, placed, goes, so that nothing after this pass looks for its code.
Trap: a code offset is in the fixups, the LABEL and SUB records, g.br_at, g.br_byte, g.rg_pins and
g.lk_init_at. One kept in a new place must move in il_write too.
"""

from bisect import bisect_left, bisect_right

from uxc_code import cb_add, cb_get, fx_put, fx_read
from uxc_defs import K_BR_MAX, K_F_ABS, K_SEC_CODE, K_SEC_LABEL, K_SK_LABEL, K_SK_SUB, K_SY_LIVE
import uxc_branch
import uxc_dead
import uxc_sym
from uxc_state import er_stop, g

K_JSR = 0x20
K_JMP = 0x4C
K_RTS = 0x60
K_BRA = 0x80
# The bit of a branch's opcode that is its flag.
K_FLAG = 0x20
_RISKY = ("RTS", "RTI", "JMP", "BRK", "TSX", "TXS")
_PUSH = ("PHA", "PHP", "PHX", "PHY")
_PULL = ("PLA", "PLP", "PLX", "PLY")


def il_asm(mnemonic):
    """IL.ASM. In as_instruction and as_items: an instruction of ASM in SUB g.sb_current, or "" for bytes.
    g.il_stack is the pushes less the pulls of each SUB, g.il_risky the SUBs that stay."""
    if g.sb_current == 0:
        return
    if mnemonic == "" or mnemonic in _RISKY:
        g.il_risky.add(g.sb_current)
    if mnemonic in _PUSH:
        g.il_stack[g.sb_current] = g.il_stack.get(g.sb_current, 0) + 1
    if mnemonic in _PULL:
        g.il_stack[g.sb_current] = g.il_stack.get(g.sb_current, 0) - 1


def il_rewind():
    for log in (g.il_calls, g.il_returns):
        while len(log) > 0 and log[-1] >= g.cb_n:
            log.pop()


def il_moved():
    g.il_calls = il_shift(g.il_calls)
    g.il_returns = il_shift(g.il_returns)


def il_shift(log):
    """IL.SHIFT. The offsets of log after the cut, without those in it."""
    kept = []
    for g.dd_at in log:
        uxc_dead.dd_shift()
        if g.dd_inside == 0:
            kept.append(g.dd_at)
    return kept


def il_keep():
    for g.sy_r in range(1, g.sy_n + 1):
        uxc_sym.sy_get()
        if g.sy_kind == K_SK_SUB and (g.sy_flags & K_SY_LIVE) != 0:
            g.il_risky.add(g.sy_r)


def il_subs():
    g.il_count = 0
    if g.dd_keep_subs != 0 or g.br_full != 0 or g.rb_name != "":
        return
    il_tables()
    il_names()
    il_fit()
    if len(g.il_site) == 0:
        return
    il_choose()
    while len(g.il_site) > 0:
        il_layout()
        if g.br_byte_n + len(g.il_out) > K_BR_MAX:
            return
        if il_reach() != 0:
            il_write()
            g.il_count = len(g.il_site)
            return


def il_tables():
    """IL.TABLES. g.il_from, g.il_end and g.il_record: the body of each SUB left in, in code order,
    from its value to its end, and its record. g.il_code is the code. g.il_fix has the fixups,
    each (at, kind, section, value, owner)."""
    ranges = []
    for g.sy_r in range(1, g.sy_n + 1):
        uxc_sym.sy_get()
        if g.sy_kind == K_SK_SUB and (g.sy_flags & 1) != 0:
            uxc_sym.sy_end_get()
            ranges.append((g.sy_val, g.sy_end, g.sy_r))
    ranges.sort()
    g.il_from = [r[0] for r in ranges]
    g.il_end = [r[1] for r in ranges]
    g.il_record = [r[2] for r in ranges]
    g.il_code = bytearray()
    for g.cb_at in range(g.cb_n):
        cb_get()
        g.il_code.append(g.cb_b)
    g.il_fix = []
    for g.fx_i in range(g.fx_n):
        fx_read()
        g.il_fix.append((g.fx_at, g.fx_k, g.fx_s, g.fx_v, g.fx_ow))


def il_part(at):
    """IL.PART. The SUB whose body holds code offset at, or -1 for the main code. The JMP around a
    SUB is main code."""
    t = bisect_right(g.il_from, at) - 1
    if t >= 0 and at < g.il_end[t]:
        return t
    return -1


def il_names():
    """IL.NAMES. g.il_named: for each SUB, the fixups that name it. g.il_crossed: the SUBs that a
    jump enters or leaves."""
    index = {}
    for t in range(len(g.il_record)):
        index[g.il_record[t]] = t
    g.il_named = [[] for _ in g.il_record]
    g.il_crossed = set()
    for at, kind, section, value, _ in g.il_fix:
        if section == K_SEC_LABEL:
            if value in index:
                g.il_named[index[value]].append((at, kind))
                continue
            g.sy_r = value
            uxc_sym.sy_get()
            if g.sy_kind != K_SK_LABEL or (g.sy_flags & 1) == 0:
                continue
            value = g.sy_val
        elif section != K_SEC_CODE:
            continue
        here = il_part(at)
        there = il_part(value)
        if here != there:
            g.il_crossed.add(here)
            g.il_crossed.add(there)


def il_slot(t):
    """IL.SLOT. The #REGION_SLOT of SUB t, 0 for low RAM and for the main code, -1."""
    if t >= 0 and g.il_record[t] in g.rg_subs:
        return g.rg_sub_slots[g.rg_subs.index(g.il_record[t])]
    return 0


def il_fit():
    """IL.FIT. g.il_site: the offset of the call of each SUB that can go in line. g.il_inside: the
    SUBs that can go into each SUB, and into the main code, -1. g.il_back: the returns of each
    SUB, in code order."""
    g.il_back = [[] for _ in g.il_record]
    for at in sorted(g.il_returns):
        t = il_part(at)
        if t >= 0:
            g.il_back[t].append(at)
    calls = set(g.il_calls)
    g.il_site = {}
    g.il_inside = {}
    for t in range(len(g.il_record)):
        record = g.il_record[t]
        if len(g.il_named[t]) != 1 or t in g.il_crossed or record in g.il_risky or \
                g.il_stack.get(record, 0) != 0:
            continue
        at, kind = g.il_named[t][0]
        if kind != K_F_ABS or at - 1 not in calls:
            continue
        host = il_part(at)
        if host == t or il_slot(host) != il_slot(t):
            continue
        if g.il_code[at - 1] == K_JMP and (host < 0 or at - 1 not in g.il_back[host]):
            continue
        if len(g.il_back[t]) == 0 or il_after(g.il_back[t][-1]) != g.il_end[t]:
            continue
        g.il_site[t] = at - 1
        g.il_inside.setdefault(host, []).append(t)


def il_after(at):
    """IL.AFTER. The offset after the return at offset at, an RTS or a JMP."""
    if g.il_code[at] == K_RTS:
        return at + 1
    return at + 3


def il_guards():
    """IL.GUARDS. g.il_guard: for each RTS that is all of an IF c THEN RETURN, the offset of the Bxx +3
    before it. Bxx skips a JMP to the code after the RTS. An RTS that a short branch lands on is
    not in it, as the end can be out of that branch's reach."""
    g.il_guard = {}
    longs = set(g.br_at[:g.br_n])
    lands = set()
    for g.br_i in range(g.br_byte_n):
        lands.add(il_target(g.br_byte[g.br_i]))
    nexts = {}
    for at, kind, section, value, _ in g.il_fix:
        if kind == K_F_ABS and section == K_SEC_CODE:
            nexts[at] = value
    for backs in g.il_back:
        for at in backs:
            if g.il_code[at] == K_RTS and at - 5 in longs and at not in lands and \
                    nexts.get(at - 2, -1) == at + 1:
                g.il_guard[at] = at - 5


def il_choose():
    """IL.CHOOSE. Drop from g.il_site each SUB whose code in line makes the program no smaller. The
    bytes are those after br_relax: g.br_go says which long jumps go short, and dd_shift gives
    the offsets. In line, a SUB saves its JSR and its last RTS. It costs a byte or more for each
    other return, and 3 for each short jump of the caller that would reach over it no more."""
    il_guards()
    uxc_branch.br_reach()
    # The jumps gone short in each part, as [from, to, the bytes between].
    g.il_jumps = {}
    for i in range(g.br_n):
        if g.br_go[i] != 0:
            at = g.br_at[i]
            to = g.br_to[i]
            room = abs(il_short(to) - il_short(at) - 2)
            g.il_jumps.setdefault(il_part(at), []).append([min(at, to), max(at, to), room])
    g.il_size = [il_short(g.il_end[t]) - il_short(g.il_from[t]) for t in range(len(g.il_record))]
    done = set()
    # An explicit stack, as SUBs in line nest without a limit.
    work = [(-1, 0)] + [(t, 0) for t in range(len(g.il_record))]
    while len(work) > 0:
        host, ready = work.pop()
        if ready == 0:
            if host in done:
                continue
            done.add(host)
            work.append((host, 1))
            for t in g.il_inside.get(host, []):
                work.append((t, 0))
            continue
        for t in g.il_inside.get(host, []):
            il_weigh(host, t)


def il_short(at):
    """IL.SHORT. Code offset at after br_relax, from the tables of br_reach."""
    g.dd_at = at
    uxc_dead.dd_shift()
    return g.dd_at


def il_weigh(host, t):
    """IL.WEIGH. SUB t, with the SUBs in line in it counted in g.il_size, stays in g.il_site when its
    code in line in host saves a byte or more. g.il_size and g.il_jumps of host grow with it."""
    site = g.il_site[t]
    grow = g.il_size[t] - 3
    if g.il_code[site] == K_JSR:
        end = il_short(g.il_end[t])
        for at in g.il_back[t][:-1]:
            far = end - il_short(at) > 127
            if at in g.il_guard:
                grow = grow + (2 if far else -1)
            else:
                grow = grow + (3 if far else 2) - (1 if g.il_code[at] == K_RTS else 0)
        if g.il_code[g.il_back[t][-1]] == K_RTS:
            grow = grow - 1
    lost = 0
    over = []
    for jump in g.il_jumps.get(host, []):
        if jump[0] <= site < jump[1]:
            over.append(jump)
            if jump[2] <= 127 and jump[2] + grow > 127:
                lost = lost + 3
    if grow + lost >= g.il_size[t]:
        del g.il_site[t]
        return
    for jump in over:
        jump[2] = jump[2] + grow
    if host >= 0:
        g.il_size[host] = g.il_size[host] + grow + lost


def il_layout():
    """IL.LAYOUT. The new code, g.il_new, with the SUBs of g.il_site in line, and where each old byte
    is in it: g.il_copies, runs of (old offset, its end, new offset), and g.il_points, the new
    place of an old offset whose instruction changed. A branch to an end is BRA, or JMP in
    g.il_far when a pass finds it out of reach, until a pass finds none."""
    il_marks()
    g.il_far = set()
    while True:
        g.il_new = bytearray()
        g.il_copies = []
        g.il_points = {}
        # The jumps to an end: (new offset, old offset, the end's number, owner), and the ends.
        g.il_out = []
        g.il_ends = []
        # The branches over a JMP to an end: (the new offset of the JMP's address, the old offset
        # of the RTS, the end's number, owner).
        g.il_longs = []
        # The SUBs not in line: their new value and end.
        g.il_new_from = {}
        g.il_new_end = {}
        il_place()
        far = set(at for new, at, end, _ in g.il_out if at not in g.il_far and
                  g.il_ends[end] - new - 2 > 127)
        if len(far) == 0:
            break
        g.il_far = g.il_far | far
    for _, at, end, _ in g.il_longs:
        g.il_points[at] = g.il_ends[end]
    g.il_copies.sort()
    g.il_copy_from = [copy[0] for copy in g.il_copies]


def il_marks():
    """IL.MARKS. g.il_at_site: the SUB that goes in line at each offset of a call. g.il_marks: for
    each SUB, and for the main code, -1, the offsets of those calls and of its returns, in code
    order. g.il_is_back: all the returns."""
    g.il_at_site = {}
    marks = {}
    for t, at in g.il_site.items():
        g.il_at_site[at] = t
        marks.setdefault(il_part(at), set()).add(at)
    g.il_is_back = set()
    for t in range(len(g.il_record)):
        marks.setdefault(t, set()).update(g.il_back[t])
        g.il_is_back.update(g.il_back[t])
    g.il_marks = {t: sorted(offsets) for t, offsets in marks.items()}


def il_place():
    """IL.PLACE. Lay out the main code and, each after its JMP around, the SUBs not in line."""
    old = 0
    for t in range(len(g.il_record)):
        il_run(-1, old, g.il_from[t] - 3, -1, 0)
        if t not in g.il_site:
            il_copy(g.il_from[t] - 3, g.il_from[t])
            g.il_new_from[t] = len(g.il_new)
            il_run(t, g.il_from[t], g.il_end[t], -1, 0)
            g.il_new_end[t] = len(g.il_new)
        old = g.il_end[t]
    il_run(-1, old, g.cb_n, -1, 0)


def il_copy(start, stop):
    """IL.COPY. The code from offset start to stop as it is."""
    if stop > start:
        g.il_copies.append((start, stop, len(g.il_new)))
        g.il_new.extend(g.il_code[start:stop])


def il_run(t, start, stop, end, last):
    """IL.RUN. The code of SUB t, or of the main code, -1, from offset start to stop. end is the number
    of the end that its returns go to, -1 for an RTS as they are. last is 1 when that end
    comes straight after this code."""
    marks = g.il_marks.get(t, [])
    old = start
    for at in marks[bisect_left(marks, start):bisect_left(marks, stop)]:
        inside = g.il_at_site.get(at, -1)
        if inside < 0 and end < 0:
            continue
        guard = -1
        if inside < 0 and at in g.il_guard:
            guard = g.il_guard[at]
        if guard >= old and not (last == 1 and at + 1 == stop):
            il_copy(old, guard)
            g.il_points[guard] = len(g.il_new)
            g.il_longs.append((len(g.il_new) + 3, at, end, g.il_record[t]))
            g.il_new.extend((g.il_code[guard] ^ K_FLAG, 3, K_JMP, 0, 0))
            old = at + 1
            continue
        il_copy(old, at)
        g.il_points[at] = len(g.il_new)
        if inside >= 0:
            old = at + 3
            if g.il_code[at] == K_JMP:
                # A call that is a return: the body returns as this place does.
                il_run(inside, g.il_from[inside], g.il_end[inside], end,
                       1 if last == 1 and old == stop else 0)
                continue
            own = len(g.il_ends)
            g.il_ends.append(0)
            il_run(inside, g.il_from[inside], g.il_end[inside], own, 1)
            g.il_ends[own] = len(g.il_new)
            continue
        old = il_after(at)
        if g.il_code[at] == K_JMP:
            del g.il_points[at]
            il_copy(at, old)
            g.il_new[-3] = K_JSR
        if last == 1 and old == stop:
            continue
        g.il_out.append((len(g.il_new), at, end, g.il_record[t]))
        if at in g.il_far:
            g.il_new.extend((K_JMP, 0, 0))
        else:
            g.il_new.extend((K_BRA, 0))
    il_copy(old, stop)


def il_map(at):
    """IL.MAP. The new offset of old code offset at, after il_layout. The JMP around a SUB in line is
    the place after that SUB."""
    while True:
        if at in g.il_points:
            return g.il_points[at]
        k = bisect_right(g.il_copy_from, at) - 1
        if k >= 0 and at < g.il_copies[k][1]:
            return g.il_copies[k][2] + at - g.il_copies[k][0]
        if at == g.cb_n:
            return len(g.il_new)
        t = bisect_right(g.il_from, at)
        if t == len(g.il_from) or at < g.il_from[t] - 3 or t not in g.il_site:
            er_stop("CODE LOST IN A SUB IN LINE")
        at = g.il_end[t]


def il_target(at):
    """IL.TARGET. The old offset that the short branch with its offset byte at at goes to."""
    return at + 1 + (g.il_code[at] ^ 128) - 128


def il_reach():
    """IL.REACH. 1 when each logged short branch still reaches its target. Else 0, and a SUB is out
    of g.il_site: the largest whose call lies between the branch and its target, or when there
    is none, the SUB that holds the branch, whose returns grew."""
    for g.br_i in range(g.br_byte_n):
        at = g.br_byte[g.br_i]
        to = il_target(at)
        if -128 <= il_map(to) - il_map(at) - 1 <= 127:
            continue
        over = [(g.il_size[t], t) for t, site in g.il_site.items()
                if min(at, to) <= site < max(at, to)]
        if len(over) > 0:
            del g.il_site[max(over)[1]]
        elif il_part(at) in g.il_site:
            del g.il_site[il_part(at)]
        else:
            er_stop("BRANCH LOST IN A SUB IN LINE")
        return 0
    return 1


def il_write():
    """IL.WRITE. Put g.il_new in the code buffer, and move with it every code offset kept."""
    for g.br_i in range(g.br_byte_n):
        at = g.br_byte[g.br_i]
        new = il_map(at)
        g.il_new[new] = (il_map(il_target(at)) - new - 1) & 255
        g.br_byte[g.br_i] = new
    ends = [(at, end, owner) for at, _, end, owner in g.il_longs]
    for new, _, end, owner in g.il_out:
        if g.il_new[new] == K_JMP:
            ends.append((new + 1, end, owner))
            continue
        g.il_new[new + 1] = g.il_ends[end] - new - 2
        g.br_byte[g.br_byte_n] = new + 1
        g.br_byte_n = g.br_byte_n + 1
    g.br_at[:g.br_n] = sorted(il_map(at) for at in g.br_at[:g.br_n])
    il_fixups(ends)
    il_pins()
    il_records()
    g.lk_init_at = il_map(g.lk_init_at)
    g.cb_n = 0
    for g.cb_b in g.il_new:
        cb_add()
    g.il_calls = []
    g.il_returns = []


def il_fixups(ends):
    """IL.FIXUPS. Move the fixups. That of each call and of each JMP that went goes. ends has the new
    ones, (address of a JMP to an end, the end's number, owner)."""
    gone = set(g.il_guard[at] + 3 for _, at, _, _ in g.il_longs)
    for t, at in g.il_site.items():
        gone.add(at + 1)
        gone.add(g.il_from[t] - 2)
    g.fx_i = 0
    for at, g.fx_k, g.fx_s, g.fx_v, g.fx_ow in g.il_fix:
        if at in gone:
            continue
        g.fx_at = il_map(at)
        if g.fx_s == K_SEC_CODE:
            g.fx_v = il_map(g.fx_v)
        fx_put()
        g.fx_i = g.fx_i + 1
    for g.fx_at, end, g.fx_ow in ends:
        g.fx_k = K_F_ABS
        g.fx_s = K_SEC_CODE
        g.fx_v = g.il_ends[end]
        fx_put()
        g.fx_i = g.fx_i + 1
    g.fx_n = g.fx_i


def il_pins():
    """IL.PINS. g.rg_pins hold offsets from the value of the SUB that has the code: a pin in a SUB in
    line goes to the SUB around it. A pin with a call in it becomes one for each run of its
    code, as the code in line there has pins of its own."""
    index = {}
    for t in range(len(g.il_record)):
        index[g.il_record[t]] = t
    pins = []
    for record, pin_from, pin_to, callee in g.rg_pins:
        if record not in index:
            continue
        t = index[record]
        start = g.il_from[t] + pin_from
        stop = g.il_from[t] + pin_to
        while t in g.il_site:
            t = il_part(g.il_site[t])
        for copy_from, copy_to, new in g.il_copies:
            low = max(start, copy_from)
            high = min(stop, copy_to)
            if low < high:
                base = new - copy_from - g.il_new_from[t]
                pins.append((g.il_record[t], low + base, high + base, callee))
    g.rg_pins = pins


def il_records():
    """IL.RECORDS. The value of each LABEL and SUB, and the end of each SUB. A LABEL that no fixup
    names can be one that dd_strip cut, with no place, and stays as it is."""
    named = set(value for _, _, section, value, _ in g.il_fix if section == K_SEC_LABEL)
    for g.sy_r in sorted(named):
        uxc_sym.sy_get()
        if g.sy_kind == K_SK_LABEL and (g.sy_flags & 1) != 0:
            g.sy_val = il_map(g.sy_val)
            uxc_sym.sy_set()
    for t in range(len(g.il_record)):
        g.sy_r = g.il_record[t]
        uxc_sym.sy_get()
        if t in g.il_site:
            g.sy_flags = g.sy_flags - 1
            uxc_sym.sy_set()
            continue
        g.sy_val = g.il_new_from[t]
        uxc_sym.sy_set()
        g.sy_end = g.il_new_end[t]
        uxc_sym.sy_end_set()
