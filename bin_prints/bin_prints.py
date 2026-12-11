"""Tenth SLS rev2: every printed part of both powder bins, for the final prototype.

    python bin_prints.py            -> STLs in stl/, assembly STEPs, preview PNGs

Coordinates for the Z drive: z = 0 is the UNDERSIDE of the bin bottom plate, +z up into the bin, +y = machine REAR.
Layout matches the Powder Bin Assembly Guide and the Tenth bed model:
  columns at x = +-25 (build) / +-40 (feed), y = 0;  guide rods at x = 0, y = +-42;  lead screw at 0,0.
Lengths: guide rods 169.8, columns 172.2, lead screw 163 from the motor face, piston travel 115.
All shared numbers live in bed_params.py (2026-11-25: G10 bottoms 2 x 3.0 = 6.0 mm, piston bases 3.0 mm, rear contact
tab on the motor plate). The G10 plates themselves are cut from cut_parts.py's DXFs; the PETG-CF plates here are the
cold-test stand-ins with the SAME holes and thickness.
"""
import os, math
import cadquery as cq
import bed_params as P
import spring_contacts as SC

HERE = os.path.dirname(os.path.abspath(__file__))
STL = os.path.join(HERE, "stl"); os.makedirs(STL, exist_ok=True)

# ---------- shared numbers ----------
ROD = 8.2          # 8 mm rod, FDM clearance
ROD_PRESS = 7.9    # tight bore, ream to fit
LM8_D, LM8_L = 15.2, 24.0
M3, M3_TAP, M3_NUT, M3_HEAD = 3.4, 2.9, 6.4, 6.0     # printed: M3 self-tap pilot 2.9, nut across corners ~6.35
M4, M5 = 4.5, 5.5
M5_TAP_PRINT = 4.6                                  # printed pilot for an M5 screw to cut its own thread
INSERT = P.HW["insert_M3"]["hole"]                  # 4.0 hole for a ruthex M3 x 5.7 heat-set insert
GUIDE_Y = P.GUIDE_Y
SHF8_PCD, SHF8_D, SHF8_H, SHF8_T = P.HW["SHF8"]["pcd"], P.HW["SHF8"]["D"], P.HW["SHF8"]["H"], P.HW["SHF8"]["T"]
NEMA_HOLE = P.HW["NEMA17"]["hole_sq"] / 2
NUT_BODY, NUT_PCD = 10.6, P.HW["TR8_nut"]["pcd"]
T_PLATE = P.T_BOTTOM          # 6.0: two 3 mm G10 layers (was 6.35)
T_LAYER = P.G10               # holes marked "lower layer only" stop at this depth from the underside
T_BASE = P.T_PISTON_BASE      # 3.0 (was 3.2 printed / 3.175 drawn)
GUIDE_LEN, COL_LEN, SCREW_LEN, TRAVEL = P.GUIDE_LEN, P.COL_LEN, P.SCREW_LEN, P.TRAVEL

SPEC = P.SPEC

def cyl(r, h, x=0, y=0, z=0):
    return cq.Workplane("XY").circle(r).extrude(h).translate((x, y, z))

def box(sx, sy, sz, x=0, y=0, z=0):           # z = bottom face
    return cq.Workplane("XY").box(sx, sy, sz).translate((x, y, z + sz / 2))

def hexnut(af, h, x, y, z):                   # hex pocket, flats along x
    return cq.Workplane("XY").polygon(6, af / math.cos(math.pi / 6)).extrude(h).translate((x, y, z))

# ---------- Z carriage ----------
# z here is relative to the carriage reference c = top of the bearing bosses.
# Home: c = -15 (1 mm under the guide-rod flanges). Bottom: c = -130.
def carriage(kind):
    cx = SPEC[kind]["col"]
    H = LM8_L
    c = box(2 * cx, 22, 8, 0, 0, -8)                          # x arm to the column clamps
    c = c.union(box(24, 2 * GUIDE_Y, 8, 0, 0, -8))            # y arm to the bearing bosses
    c = c.union(cyl(14, H, 0, 0, -H))                         # nut hub
    c = c.union(box(18, 14, 8, 13, -17, -8))                  # switch striker pad (under the home switch)
    for sy in (-1, 1):
        c = c.union(cyl(12, H, 0, sy * GUIDE_Y, -H))          # LM8UU bosses
    for sx in (-1, 1):
        c = c.union(cyl(9, 22, sx * cx, 0, -15))              # column clamp, top at +7
        c = c.union(box(14, 11, 12, sx * cx, 11.5, -5))       # clamp ear (+y side)
    # bearings: through pocket, zip-tie grooves, clamping slit on the outside
    for sy in (-1, 1):
        y = sy * GUIDE_Y
        c = c.cut(cyl(LM8_D / 2, H + 2, 0, y, -H - 1))
        c = c.cut(box(1.2, 14, H + 2, 0, y + sy * 12, -H - 1))
        for zz in (-7, -19):
            ring = cyl(14, 4, 0, y, zz - 2).cut(cyl(12.2, 4, 0, y, zz - 2))
            c = c.cut(ring)
    # columns: blind sockets 20 deep, pinch slit + M3 across the ear
    for sx in (-1, 1):
        x = sx * cx
        c = c.cut(cyl(ROD / 2, 20, x, 0, 7 - 20))
        c = c.cut(box(1.5, 13, 22, x, 9, -15))
        c = c.cut(cq.Workplane("YZ").circle(M3 / 2).extrude(20).translate((x - 10, 12.5, 1)))
        c = c.cut(cq.Workplane("YZ").circle(M3_HEAD / 2).extrude(5).translate((x + 4.2, 12.5, 1)))
        c = c.cut(cq.Workplane("YZ").polygon(6, M3_NUT).extrude(5).translate((x - 9.2, 12.5, 1)))
    # TR8 nut: body up into the hub, flange underneath on 4 x M3 into side-entry nut traps
    c = c.cut(cyl(NUT_BODY / 2, H + 2, 0, 0, -H - 1))
    for k in range(4):
        a = math.radians(45 + 90 * k)
        x, y = NUT_PCD / 2 * math.cos(a), NUT_PCD / 2 * math.sin(a)
        c = c.cut(cyl(M3 / 2, 12, x, y, -H - 1))
        trap = (cq.Workplane("XY").polygon(6, M3_NUT).extrude(2.8)
                .union(cq.Workplane("XY").box(10, 5.6, 2.8, centered=(False, True, False)))
                .rotate((0, 0, 0), (0, 0, 1), 45 + 90 * k).translate((x, y, -H + 6)))
        c = c.cut(trap)
    return c

# ---------- motor plate: rods clamp through it, motor hangs underneath, contact tab at the rear (+y) ----------
MP_T = P.MP_T
def contact_tab():
    """Rear tab carrying the spring-contact pad board face up (bed_params: PAD_Y, TAB_*). Local z: 0 = plate underside."""
    yc, y0, y1, hw = P.PAD_Y, P.TAB_Y0 - 0.5, P.TAB_Y1, P.TAB_HW
    zt = MP_T                                                         # tab top flush with the plate top
    ym = (y0 + y1) / 2
    t = box(2 * hw, y1 - y0, P.TAB_TOP_T, 0, ym, zt - P.TAB_TOP_T)    # top plate
    for sx in (-1, 1):                                                # side rails, 20 deep, start under the plate
        xr = sx * (P.TAB_RAIL_IN + hw) / 2
        t = t.union(box(hw - P.TAB_RAIL_IN, y1 - 40.0, P.TAB_RAIL_D, xr, (40.0 + y1) / 2, zt - P.TAB_RAIL_D))
    t = t.union(box(2 * hw, 5.0, P.TAB_RAIL_D, 0, y1 - 2.5, zt - P.TAB_RAIL_D))      # rear cross rail
    ey0, ey1 = yc + P.EAR_Y[0], yc + P.EAR_Y[1]                        # switch-striker ear on the +x side
    t = t.union(box(P.EAR_X1 - hw + 1.0, ey1 - ey0, MP_T, (P.EAR_X1 + hw - 1.0) / 2, (ey0 + ey1) / 2, 0))
    t = t.cut(box(2 * P.TAB_WIN, 2 * P.TAB_WIN, P.TAB_RAIL_D + 2, 0, yc, zt - P.TAB_RAIL_D - 1))   # wire window
    for sx in (-1, 1):                                                # pad board: 4 x M3 heat-set inserts at the corners
        for sy in (-1, 1):
            x, y = sx * SC.M3_AT, yc + sy * SC.M3_AT
            t = t.cut(cyl(INSERT / 2, 8.0, x, y, zt - 8.0))
    sx_, sy_ = P.STRIKER_XY                                           # striker post (contacts_cad.py) sits in a 1 mm seat,
    t = t.cut(cyl(M3 / 2, MP_T + 2, sx_, yc + sy_, -1))               # held by one M3 x 16 from below
    t = t.cut(cyl(M3_HEAD / 2 + 0.2, 3.0, sx_, yc + sy_, -0.01))
    w = P.STRIKER_W + 0.4
    t = t.cut(box(w, w, 1.0, sx_, yc + sy_, MP_T - 1.0))
    for sx in (-1, 1):                                                # zip-tie slots for the 27-wire bundle
        t = t.cut(box(3.0, 4.0, MP_T + 2, sx * 9.0, yc - SC.BOARD / 2 - 6.0, -1))
    return t

def motor_plate():
    m = box(P.MP_W, P.MP_D, MP_T)
    for sy in (-1, 1):
        y = sy * GUIDE_Y
        m = m.union(box(10, 14, MP_T, 15, y))                 # pinch ear (+x side)
        m = m.cut(cyl(ROD / 2, MP_T + 2, 0, y, -1))
        m = m.cut(box(16, 1.5, MP_T + 2, 8, y, -1))
        m = m.cut(cq.Workplane("XZ").circle(M3 / 2).extrude(-20).translate((15, y - 10, MP_T / 2)))
        m = m.cut(cq.Workplane("XZ").circle(M3_HEAD / 2).extrude(-4).translate((15, y + 3.5, MP_T / 2)))   # head side
        m = m.cut(cq.Workplane("XZ").polygon(6, M3_NUT).extrude(-4).translate((15, y - 7.5, MP_T / 2)))    # nut side
    m = m.cut(cyl(12.5, MP_T + 2, 0, 0, -1))                  # screw, motor boss, nut flange at the bottom of travel
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = sx * NEMA_HOLE, sy * NEMA_HOLE
            m = m.cut(cyl(M3 / 2, MP_T + 2, x, y, -1))
            m = m.cut(cyl(3.3, MP_T - 4, x, y, 4))            # counterbore: M3 x 12 into the motor
    m = m.cut(cyl(8, MP_T + 2, -26, -28, -1))                 # 16 mm wire hole
    for sy in (-1, 1):
        m = m.cut(box(4, 3, MP_T + 2, -34, sy * 20, -1))      # zip-tie slots for strain relief
    return m.union(contact_tab())

# ---------- SHF8-pattern flange (printed stand-in until the aluminium ones arrive) ----------
def flange():
    f = cyl(SHF8_D / 2, SHF8_T).union(cyl(9.5, SHF8_H))
    f = f.cut(cyl(ROD / 2, SHF8_H + 2, 0, 0, -1))
    for k in range(4):
        a = math.radians(45 + 90 * k)
        f = f.cut(cyl(M5 / 2, SHF8_T + 2, SHF8_PCD / 2 * math.cos(a), SHF8_PCD / 2 * math.sin(a), -1))
    f = f.cut(cq.Workplane("YZ").circle(M3_TAP / 2).extrude(12).translate((0, 0, 10)))   # M3 grub across the boss
    f = f.cut(cq.Workplane("XY").box(2.8, 5.6, 8).translate((6.8, 0, 10)))                  # M3 nut slot from the top
    return f

# ---------- bin bottom plate: 2 x 3 mm G10 (cut_parts.py), or this PETG-CF stand-in with the same holes ----------
# UPPER layer (powder side) has only the tie-rod and column holes, so powder can't reach any screw.
# LOWER layer adds the guide-rod sockets, the SHF8 screw holes (M5 x 8 from below, tapped), the wiper-cap and
# switch-bracket screw holes (tapped M3). In this print those are blind holes T_LAYER deep from the underside.
SW = (12.0, -20.0)          # home switch bracket centre, under the plate
def bottom_holes(kind):
    """(x, y, d_g10, d_print, layers, what)  layers = 'both' or 'lower'"""
    S = SPEC[kind]; bx, by = S["bore"]; cx = S["col"]; H = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            H.append((sx * (bx / 2 + P.TIE_ROD_OFF), sy * (by / 2 + P.TIE_ROD_OFF), 5.5, 5.5, "both", "tie rod M5"))
    for sx in (-1, 1):
        x = sx * cx
        H.append((x, 0.0, 9.0, 9.0, "both", "column 8 mm"))
        for sy in (-1, 1):
            H.append((x, sy * 11.0, P.HW["M3"]["tap"], M3_TAP, "lower", "wiper cap, tap M3"))
    for sy in (-1, 1):
        y = sy * GUIDE_Y
        H.append((0.0, y, ROD, ROD, "lower", "guide rod socket 8.2"))
        for k in range(4):
            a = math.radians(45 + 90 * k)
            H.append((SHF8_PCD / 2 * math.cos(a), y + SHF8_PCD / 2 * math.sin(a), P.HW["M5"]["tap"], M5_TAP_PRINT,
                      "lower", "SHF8, tap M5"))
    for dx in (-12, 12):
        H.append((SW[0] + dx, SW[1], P.HW["M3"]["tap"], M3_TAP, "lower", "home switch bracket, tap M3"))
    return H

def bottom_plate(kind):
    W, D = SPEC[kind]["bottom"]
    p = box(W, D, T_PLATE)
    for x, y, _, dp, layers, _w in bottom_holes(kind):
        depth = T_PLATE + 2 if layers == "both" else T_LAYER + 1
        p = p.cut(cyl(dp / 2, depth, x, y, -1))
    return p

# ---------- piston base plate: 1 x 3 mm G10 (cut_parts.py), or this PETG-CF stand-in ----------
def base_holes(kind):
    pw, pd = SPEC[kind]["piston"]; cx = SPEC[kind]["col"]; H = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            H.append((sx * (pw / 2 - 6.35), sy * (pd / 2 - 6.35), M4, "corner M4 x 18"))
        x = sx * cx
        H.append((x, 0.0, ROD, "column end"))
        for k in range(4):
            a = math.radians(45 + 90 * k)
            H.append((x + SHF8_PCD / 2 * math.cos(a), SHF8_PCD / 2 * math.sin(a), M5, "SHF8 M5"))
    H.append((0.0, 22.0, 8.0, "heater + thermistor wires"))
    return H

def piston_base(kind):
    pw, pd = SPEC[kind]["piston"]
    p = box(pw, pd, T_BASE)
    for x, y, d, _w in base_holes(kind):
        p = p.cut(cyl(d / 2, T_BASE + 2, x, y, -1))
    return p

# ---------- column wiper cap + TPU washer ----------
def wiper_cap():
    c = box(30, 30, 6).edges("|Z").fillet(6)
    c = c.cut(cyl(10.3, 1.7, 0, 0, 6 - 1.7))          # washer pocket on the face against the plate
    c = c.cut(cyl(5, 8, 0, 0, -1))                    # column clearance
    for sy in (-1, 1):
        c = c.cut(cyl(M3 / 2, 8, 0, sy * 11, -1))
        c = c.cut(cyl(M3_HEAD / 2 + 0.2, 3, 0, sy * 11, -1))
    return c

def wiper_washer():
    return cyl(10, 1.6).cut(cyl(3.7, 3, 0, 0, -1))   # 20 mm, 7.4 mm hole: stretches over the 8 mm column

# ---------- home switch bracket (fits 9.5 mm mini switches and 22.2 mm V-153 switches) ----------
def switch_bracket():
    b = box(34, 10, 4, 0, 0, 0)                                   # flange against the plate (z 0..4 in print)
    b = b.union(box(34, 4, 10, 0, -3, 4))                         # leg, hangs down when fitted
    for dx in (-12, 12):
        b = b.cut(cyl(M3 / 2, 6, dx, 0, -1))
    for dx in (-11.1, -4.75, 4.75, 11.1):                         # vertical slots for the switch screws
        slot = cq.Workplane("XZ").slot2D(5, M3, 90).extrude(-6).translate((dx, -0.5, 9.5))
        b = b.cut(slot)
    return b

# ---------- bore jig (tool): hollow square, 0.15 mm under the bore each side, 4 mm corner chamfers ----------
def bore_jig(kind):
    bx, by = SPEC[kind]["bore"]
    w, d, h = bx - 0.3, by - 0.3, 40.0
    j = box(w, d, h).edges("|Z").chamfer(4)
    j = j.cut(box(w - 12, d - 12, h + 2, 0, 0, -1).edges("|Z").chamfer(2))
    for sx in (-1, 1):
        j = j.cut(cq.Workplane("YZ").slot2D(30, 14, 0).extrude(10).translate((sx * (w / 2) - 5, 0, h - 8)))
    return j

# ---------- TPU piston wiper (cold tests; silicone later) ----------
def piston_wiper(kind):
    bx, by = SPEC[kind]["bore"]; pw, pd = SPEC[kind]["piston"]
    w = box(bx + 1.2, by + 1.2, 1.6).cut(box(pw - 25.4, pd - 25.4, 4, 0, 0, -1))
    for sx in (-1, 1):
        for sy in (-1, 1):
            w = w.cut(cyl(M4 / 2, 4, sx * (pw / 2 - 6.35), sy * (pd / 2 - 6.35), -1))
        w = w.cut(cyl(M4 / 2, 4, sx * (pw / 2 - 6.35), 0, -1))
    for sy in (-1, 1):
        w = w.cut(cyl(M4 / 2, 4, 0, sy * (pd / 2 - 6.35), -1))
    return w

# ---------- TPU base gasket (walls to bottom plate) ----------
def base_gasket(kind):
    bx, by = SPEC[kind]["bore"]
    return box(bx + 6.35, by + 6.35, 1.6).cut(box(bx - 2, by - 2, 4, 0, 0, -1))

# ---------- TPU frame gasket (frame strips to deck): full frame outline, bore opening, 2 dowel holes ----------
def frame_gasket(kind):
    bx, by = SPEC[kind]["bore"]; OX, OY = P.bin_frame(kind)
    g = box(2 * OX, 2 * OY, P.T_SIL).cut(box(bx, by, 4, 0, 0, -1))
    for sy in (-1, 1):
        g = g.cut(cyl(4.0, 4, 0, sy * P.DOWEL_Y, -1))                 # 8 mm: the 6 mm dowels pass through
    return g

# ---------- build + export ----------
PARTS = {}
for k in ("build", "feed"):
    PARTS[f"{k}_carriage"] = (carriage(k), "PETG", 1)
    PARTS[f"{k}_bottom_plate_PETG-CF"] = (bottom_plate(k), "PETG-CF", 1)
    PARTS[f"{k}_piston_base_PETG-CF"] = (piston_base(k), "PETG-CF", 1)
    PARTS[f"{k}_bore_jig"] = (bore_jig(k), "any", 1)
    PARTS[f"{k}_piston_wiper_TPU"] = (piston_wiper(k), "TPU", 1)
    PARTS[f"{k}_base_gasket_TPU"] = (base_gasket(k), "TPU", 1)
    PARTS[f"{k}_frame_gasket_TPU"] = (frame_gasket(k), "TPU", 1)
PARTS["motor_plate"] = (motor_plate(), "PETG-CF", 2)
PARTS["shf8_flange"] = (flange(), "PETG", 8)
PARTS["wiper_cap"] = (wiper_cap(), "PETG", 4)
PARTS["wiper_washer_TPU"] = (wiper_washer(), "TPU", 4)
PARTS["switch_bracket"] = (switch_bracket(), "PETG", 2)

if __name__ == "__main__":
    import glob
    P.checks()
    for old in glob.glob(os.path.join(STL, "*.stl")):
        os.remove(old)                     # names carry the quantity: stale files would mislead
    for nm, (p, mat, qty) in PARTS.items():
        cq.exporters.export(p, os.path.join(STL, f"{nm}_x{qty}.stl"), tolerance=0.02, angularTolerance=0.1)
        bb = p.val().BoundingBox()
        print(f"{nm:34s} x{qty}  {mat:8s} {bb.xlen:6.1f} x {bb.ylen:6.1f} x {bb.zlen:5.1f}  {p.val().Volume()/1000:6.1f} cm3")
