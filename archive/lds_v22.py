#!/usr/bin/env python3
"""
OLRS Lock Difficulty Score v2.2 -- reference implementation.

v2.2 = v2.1 plus the keyway-access demotion. No new constants: the keyway
rule reuses the rank-demotion mechanism already used for levers and for
disc-blocking systems.

    LDS = clamp(0, 100, round(100 * (log2 P - 3) / 20))

Linear in bits: 5 LDS = 1 bit = double the probe work.
"""
import math

SHAPES = ["standard", "serrated", "spool", "T-pin",
          "barrel/countermilled", "false gate", "none"]
F = {s: (len(SHAPES) - 1 - i) / (len(SHAPES) - 1) for i, s in enumerate(SHAPES)}

S_DEFAULT = {"pin": 6, "dimple": 5, "lever": 5, "disc": 6, "slider": 4, "wafer": 5}

W_MIN, W_SPAN = 3.0, 20.0


def demote(shape, steps=1):
    return SHAPES[min(len(SHAPES) - 1, SHAPES.index(shape) + steps)]


def row_probes(mech, n, shape, mastered=0, s=None,
               restricted_keyway=False, disc_blocking=False):
    """Probes to resolve one row.

    Demotions, all reusing one mechanism:
      lever            -- nothing springs a lever home                (-1 rank)
      disc detainer    -- every production disc has a false gate      (floor 6)
      disc_blocking    -- Protec/Protec2 DBS: discs couple under load  (-1 more)
      restricted_keyway-- tool cannot reach an element directly        (-1 rank)
    """
    n = max(1, n - mastered)
    s = s or S_DEFAULT[mech]
    sh = shape

    if mech == "lever":
        sh = demote(sh)
    if mech == "disc":
        if SHAPES.index(sh) < SHAPES.index("false gate"):
            sh = "false gate"
        if disc_blocking:
            sh = demote(sh)
    if restricted_keyway:
        sh = demote(sh)

    f = F[sh]
    q = (1 + f) / 2
    c = s ** (1 - f) * max(math.log2(s), 1) ** f
    if q >= 1:
        return c * n
    qn = q ** n
    return c * (1 - qn) / (qn * (1 - q))


BLOCKER_ROW = dict(mech="pin", n=1, shape="none", s=2)   # yields P = 4, derived


def lds(rows, blocker=False):
    """rows: list of kwargs dicts. Rows here are already GATED (they multiply).
    Holdable rows must be merged into one row by the scorer before calling."""
    total = 1.0
    for r in rows:
        total *= row_probes(**r)
    if blocker:
        total *= row_probes(**BLOCKER_ROW)
    bits = math.log2(total)
    return max(0, min(100, round(100 * (bits - W_MIN) / W_SPAN))), bits


R = lambda m, n, sh, **kw: dict(mech=m, n=n, shape=sh, **kw)

CATALOGUE = [
    # name, gated rows, blocker, ~LPU level, coding note
    ("Master Lock #5",        [R("pin", 4, "standard")], 0, 1, "4 pin"),
    ("ABUS 55/30",            [R("pin", 4, "standard")], 0, 1, "4 pin"),
    ("American 1100",         [R("pin", 6, "serrated")], 0, 2, "6 pin serrated"),
    ("PACLOCK 90A",           [R("pin", 6, "spool")], 0, 2, "6 pin spool"),
    ("ABUS C83",              [R("pin", 5, "T-pin")], 0, 3, "5 pin T"),
    ("PACLOCK 90A-PRO",       [R("pin", 7, "spool")], 0, 3, "7 pin spool"),
    ("Mul-T-Lock Interactive",[R("dimple", 10, "spool", restricted_keyway=True)],
                              0, 4, "pin-in-pin merged n=10, dimple keyway"),
    ("ASSA 700",              [R("pin", 7, "barrel/countermilled")], 0, 5, "7 pin barrel"),
    ("Chubb 110",             [R("lever", 5, "false gate")], 0, 5, "5 lever, demoted"),
    ("Abloy Classic 9",       [R("disc", 9, "false gate")], 0, 5, "9 disc"),
    ("Kaba Penta",            [R("dimple", 17, "spool", restricted_keyway=True)],
                              0, 6, "5 rows merged n=17, dimple keyway"),
    ("BiLock 12/4 mastered",  [R("slider", 6, "false gate", mastered=2),
                               R("slider", 6, "false gate", mastered=2)], 0, 5,
                              "two gated banks"),
    ("Fichet 450 8-lever",    [R("lever", 8, "false gate")], 1, 6, "8 lever + fence"),
    ("ASSA Twin 6000",        [R("pin", 6, "barrel/countermilled"),
                               R("slider", 5, "false gate")], 0, 6, "pin gated w/ side"),
    ("EVVA 3KS",              [R("slider", 6, "false gate"),
                               R("slider", 6, "false gate")], 0, 5, "two gated banks"),
    ("BiLock 12 unmastered",  [R("slider", 6, "false gate"),
                               R("slider", 6, "false gate")], 0, 6, "two gated banks"),
    ("Abloy Protec2",         [R("disc", 11, "false gate", disc_blocking=True)],
                              1, 7, "11 disc DBS + controller"),
    ("NATO Mersey 14-lever",  [R("lever", 14, "false gate")], 0, 7, "14 lever"),
]

if __name__ == "__main__":
    print(f"{'lock':24s}{'bits':>7s}{'v2.2':>6s}{'~LPU':>6s}  coding")
    print("-" * 78)
    rows = []
    for nm, spec, bl, lvl, note in sorted(CATALOGUE, key=lambda r: lds(r[1], r[2])[1]):
        v, b = lds(spec, bl)
        rows.append((nm, v, lvl))
        print(f"{nm:24s}{b:7.1f}{v:6d}{lvl:6d}  {note}")

    vals = sorted(r[1] for r in rows)
    print("\ndistribution:", {f"{lo}-{hi}": sum(1 for x in vals if lo <= x <= hi)
                              for lo, hi in [(0,20),(21,40),(41,60),(61,80),(81,100)]})
    print(f"max score {vals[-1]};  LDS 100 needs {W_MIN+W_SPAN:.0f} bits")
    print(f"scale: {100/W_SPAN:.0f} LDS per bit\n")

    byl = sorted(rows, key=lambda r: r[2])
    inv = [(a[0], a[1], b[0], b[1]) for a, b in zip(byl, byl[1:]) if a[1] > b[1] + 6]
    print("ordering inversions vs LPU (>6 LDS):")
    for a, av, b, bv in inv:
        print(f"   {a} ({av}) scores above {b} ({bv})")
    print(f"   blocker row check: P = {row_probes(**BLOCKER_ROW):.1f}")
