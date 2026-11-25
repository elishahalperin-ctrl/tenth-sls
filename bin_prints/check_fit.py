"""Places the build-bin Z drive at home and at full depth, checks moving vs fixed parts for overlap, saves STEP + previews."""
import sys, cadquery as cq
sys.argv = ["x"]; import bin_prints as B
from bin_prints import cyl, box
def fixed(kind):
    S = B.SPEC[kind]; parts = {}
    parts["bottom_plate"] = B.bottom_plate(kind)
    for sy in (-1, 1):
        parts[f"flange_g{sy}"] = B.flange().mirror("XY").translate((0, sy * 42, 0))
        parts[f"guide{sy}"] = cyl(4, B.GUIDE_LEN, 0, sy * 42, 2 - B.GUIDE_LEN)
    zmp = 2 - B.GUIDE_LEN                         # motor plate bottom = rod ends
    parts["motor_plate"] = B.motor_plate().translate((0, 0, zmp))
    parts["motor"] = box(42.3, 42.3, 34, 0, 0, zmp - 34)
    parts["screw"] = cyl(4, B.SCREW_LEN, 0, 0, zmp)
    for sx in (-1, 1):
        parts[f"cap{sx}"] = B.wiper_cap().translate((sx * S["col"], 0, -6))
    parts["switch"] = B.switch_bracket().mirror("XY").translate((B.SW[0], B.SW[1], 0))
    return parts, zmp
def moving(kind, c):
    S = B.SPEC[kind]; p = {"carriage": B.carriage(kind).translate((0, 0, c))}
    col_bot = c + 7 - 20
    for sx in (-1, 1):
        p[f"col{sx}"] = cyl(4, B.COL_LEN, sx * S["col"], 0, col_bot)
    ztop = col_bot + B.COL_LEN
    for sx in (-1, 1):
        p[f"flange_p{sx}"] = B.flange().mirror("XY").translate((sx * S["col"], 0, ztop))
    p["piston_base"] = B.piston_base(kind).translate((0, 0, ztop))
    return p
bad = 0
for kind in ("build", "feed"):
    F, zmp = fixed(kind)
    print(kind, "motor plate top", zmp + B.MP_T, " screw top", zmp + B.SCREW_LEN)
    for c in (-15, -15 - B.TRAVEL):
        M = moving(kind, c)
        for mn, m in M.items():
            for fn, f in F.items():
                if (mn.startswith("col") and fn in ("bottom_plate",) ) or (mn.startswith("col") and fn.startswith("cap")) : continue
                if fn == "screw" and mn == "carriage": continue
                try: v = m.intersect(f).val().Volume()
                except Exception: v = 0
                if v > 0.5: print(f"  c={c}: {mn} hits {fn} ({v:.1f} mm3)"); bad += 1
        pb = M["piston_base"].val().BoundingBox().zmin
        print(f"  c={c}: piston base bottom at {pb:.1f} (plate top {B.T_PLATE})")
    if kind == "build":
        asm = cq.Assembly()
        for n, s in {**F, **moving(kind, -15)}.items(): asm.add(s, name=n)
        asm.save("build_bin_z_drive_home.step")
print("collisions:", bad)
