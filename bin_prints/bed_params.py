"""Tenth SLS rev2 bed core: every shared number in one place (mm). Plain Python, no libraries.

Imported by bin_prints.py, check_fit.py, cut_parts.py, contacts_cad.py and verify_all.py, so a change here reaches
every STL, DXF and check. Run it on its own to print the derived stack:   python3 bed_params.py

Frames
  D (drive frame, bin_prints.py): z = 0 is the UNDERSIDE of the bin bottom plate, +z up into the bin, origin on the
    bin's centre line. +y = towards the REAR of the machine (the cartridge rolls out towards -y, the front).
  M (machine frame, the Blender bed model): z = 0 is the TOP face of the cartridge's frame strips with the lever UP.
Decisions of 2026-11-25 reflected here: G10 bin bottom = 2 x 3.0 mm, piston base = 1 x 3.0 mm, all heaters 24 V,
spring contacts on a rear motor-plate tab (see contacts_cad.py).
"""

# ---------------- stock (what the order actually buys) ----------------
STOCK = {
    "alu_1-8": dict(t=3.175, w=304.8, h=609.6, what="6061-T6 1/8 x 12 x 24 in (Zoro 61P.125X12-24): 8 walls + 8 clamp bars"),
    "alu_1-4": dict(t=6.35, w=304.8, h=304.8, what="6061 1/4 x 12 x 12 in (Zoro 61P.25X12-12): 8 frame strips + 2 piston tops"),
    "g10_A":   dict(t=3.0, w=300.0, h=300.0, what="FR4/G10 300 x 300 x 3 mm, sheet A"),
    "g10_B":   dict(t=3.0, w=300.0, h=300.0, what="FR4/G10 300 x 300 x 3 mm, sheet B"),
    "copper":  dict(t=1.6, w=180.0, h=120.0, what="single-sided copper-clad FR4 12 x 18 cm, 1.6 mm"),
}
NEST_EDGE = 5.0      # keep cuts this far from the sheet edge (sheet edges are rarely square or clean)
NEST_GAP = 3.0       # between parts: Wazer kerf ~1.1 mm + lead-in; also fine for a jigsaw / bandsaw
NEST_GAP_PCB = 1.0   # copper board: score-and-snap or a fine saw

# ---------------- hardware in the order, and the holes that go with it ----------------
# clearance = through hole, tap = tap drill.  Printed holes get +0.2-0.4 (FDM shrink), cut/drilled holes don't.
HW = {
    "M3": dict(clear=3.4, tap=2.5, head_d=5.5, head_h=3.0, button_d=5.7, button_h=1.65, nut_af=5.5, nut_h=2.4),
    "M4": dict(clear=4.5, tap=3.3, head_d=7.0, head_h=4.0, button_d=7.6, button_h=2.2, nut_af=7.0, nut_h=3.2),
    "M5": dict(clear=5.5, tap=4.2, head_d=8.5, head_h=5.0, button_d=9.5, button_h=2.75, nut_af=8.0, nut_h=4.0),
    "insert_M3": dict(od=4.6, L=5.7, hole=4.0),            # ruthex RX-M3x5.7 (in the order): print 4.0 hole, >= 6.5 deep
    "rod8": dict(d=8.0),                                    # h8 rods, guide rods + columns + cam shaft
    "LM8UU": dict(d=15.0, L=24.0),
    "SHF8": dict(D=32.0, pcd=24.0, boss_d=19.0, H=14.0, T=5.0, hole=5.5),   # MEASURE on arrival: listings vary
    "608": dict(d=8.0, D=22.0, B=7.0),
    "dowel6": dict(d=6.0, L=20.0),                          # DIN 7979 6 x 20, pressed into the deck
    "P75_H2": dict(d=1.02, L_free=16.5, L_comp=14.2),       # Adafruit P75-H2 data: stroke 2.3 mm
    "R75_2W": dict(d=1.32, hole=1.35),                      # 1.35-1.40 hole recommended for R75 receptacles
    "V153": dict(L=27.8, W=10.3, H=15.9, hole_d=3.1, hole_pitch=22.2),   # Omron V-15x body (clone V-153-1C25 = long hinge lever)
    "NEMA17": dict(body=42.3, hole_sq=31.0, boss_d=22.0, boss_h=2.0),
    "TR8_nut": dict(flange_d=22.0, flange_t=3.5, body_d=10.2, pcd=16.0, hole=3.5),
}

# ---------------- bin geometry ----------------
T_WALL = 3.175         # 1/8 in 6061 walls, pinwheel
T_FRAME = 6.35         # 1/4 in 6061 frame strips (cartridge top flange)
T_SIL = 1.6            # gaskets: frame-to-deck, walls-to-bottom (TPU for cold tests, 1.5-1.6 silicone hot)
G10 = 3.0              # one FR4/G10 sheet layer
N_BOTTOM_LAYERS = 2
T_BOTTOM = G10 * N_BOTTOM_LAYERS     # 6.0  (was 6.35 = T_PLATE)
T_PISTON_BASE = G10                  # 3.0  (was 3.175 in the bed model, 3.2 in the old PETG-CF print)
WALL_H = 142.7
T_DECK = 6.35          # MIC-6
T_PISTON_TOP = 6.35    # 1/4 in 6061
T_CLAMP_BAR = 3.175    # 1/8 in 6061
T_SPACER = 2 * HW["M4"]["nut_h"]     # two M4 nuts per corner between the clamp bars and the base

SPEC = {
    "build": dict(bore=(95.25, 95.25), col=25.0, bottom=(125.0, 127.0), piston=(88.9, 88.9)),
    "feed":  dict(bore=(146.05, 95.25), col=40.0, bottom=(175.0, 127.0), piston=(139.7, 88.9)),
}
FRAME_OX_ADD, FRAME_OY_ADD = 15.9, 28.6   # frame strip outer edge beyond the bore half-size, x and y
GUIDE_Y = 42.0
TIE_ROD_OFF = 8.0                          # tie rods at (bore/2 + 8) in x and y
DOWEL_Y = None                             # set below: centre of the front/back frame strips

# Z drive (D frame) -------------------------------------------------------------
MP_T = 12.0                        # printed motor plate
GUIDE_LEN = 169.8
GUIDE_INTO_PLATE = 2.0             # guide-rod tip sits 2 mm up into a socket in the LOWER G10 layer (top layer solid)
SCREW_LEN = 163.0                  # lead screw from the motor face
TRAVEL = 115.0
CAR_H = 24.0                       # carriage = LM8UU length
CAR_SOCKET_TOP = 7.0               # column socket top above the carriage reference c
CAR_SOCKET_DEPTH = 20.0
FLANGE_GAP = 1.0                   # carriage boss top stays this far under the guide flanges at home

def bin_frame(kind):
    bx, by = SPEC[kind]["bore"]
    return bx / 2 + FRAME_OX_ADD, by / 2 + FRAME_OY_ADD     # OX, OY half sizes of the frame-strip outline

# ---------------- derived stack ----------------
Z_PLATE_UNDER_M = -(T_FRAME + WALL_H + T_SIL + T_BOTTOM)    # bottom-plate underside in the M frame  (-156.65)
DECK_TOP_M = T_SIL + T_DECK                                 # deck top surface (gasket uncompressed)  (7.95)
PISTON_STACK = T_PISTON_TOP + T_SIL + T_CLAMP_BAR + T_SPACER + T_PISTON_BASE   # top face to base underside (20.525)
Z_MP = GUIDE_INTO_PLATE - GUIDE_LEN                         # motor-plate underside, D frame (-167.8)
Z_MP_TOP = Z_MP + MP_T                                      # (-155.8)
C_HOME_MAX = -HW["SHF8"]["H"] - FLANGE_GAP                  # carriage reference at home must be <= this (-15)
# Columns: socket bottom at c - 13, column top = piston-base underside. Piston top flush with the deck at c_home.
PISTON_TOP_HOME_D = DECK_TOP_M - Z_PLATE_UNDER_M            # 164.6 above the plate underside
COL_LEN = 172.2
C_HOME = PISTON_TOP_HOME_D - PISTON_STACK - COL_LEN + (CAR_SOCKET_DEPTH - CAR_SOCKET_TOP)
C_BOTTOM = C_HOME - TRAVEL
DOWEL_Y = (SPEC["build"]["bore"][1] / 2 + bin_frame("build")[1]) / 2   # 61.925: middle of the front/back strips


# ---------------- rev2 spring contacts: pad board on a rear tab of the motor plate (D frame) ----------------
# The pad board must sit BEHIND everything else on the cartridge in plan view, because the pin carrier hangs over it
# from a machine beam behind the cartridge. The highest-reaching rear part is the frame-strip edge at y = OY = 76.225;
# the housing sleeve (rev2, not in the bed core) is allowed 1.5 mm + 0.5 mm outside that.
import spring_contacts as SC
CART_REAR_Y = bin_frame("build")[1] + 1.5 + 0.5          # 78.225 (same for feed: both bores are 95.25 deep)
PAD_Y = 104.0                                             # pad board centre
PAD_FRONT_GAP = PAD_Y - SC.BOARD / 2 - CART_REAR_Y        # 3.775: pad board front edge behind the envelope
MP_W, MP_D = 76.0, 2 * GUIDE_Y + 26.0                     # motor plate 76 x 110
TAB_Y0 = MP_D / 2                                         # 55: tab grows out of the plate's rear face
TAB_Y1 = PAD_Y + SC.BOARD / 2 + 3.0                       # 129
TAB_HW = 27.0                                             # tab half width (board 44 + 5 mm rails each side)
TAB_WIN = 15.0                                            # wire window under the pad grid, half size (wire holes reach 14.55)
TAB_TOP_T = 6.0                                           # tab top plate thickness
TAB_RAIL_D = 20.0                                         # side rails' depth below the tab top face (stiffness)
TAB_RAIL_IN = 15.0                                        # rails run from |x| = 15 to TAB_HW
Z_TAB_TOP = Z_MP_TOP                                      # tab top flush with the motor-plate top (-155.8)
Z_PAD_TOP = Z_TAB_TOP + 1.6                               # pad copper with the lever UP (-154.2), D frame
PAD_TOP_M = Z_PLATE_UNDER_M + Z_PAD_TOP                   # same in the M frame (-310.85)
# switch striker on a side ear of the tab (pad-relative x, y)
STRIKER_XY = (35.45, 5.3)                                 # under the switch lever, 15 mm from its pivot
STRIKER_W = 8.0                                           # printed striker post, square
EAR_X1 = 43.0                                             # tab ear reaches x = +43 for the striker
EAR_Y = (-7.0, 17.0)                                      # ear spans these pad-relative y

# ---------------- rev2 lift ----------------
LIFT = 5.0              # cam lift (2 x 2.5 mm eccentric)
DOWEL_CLEAR_DOWN = 1.0  # dowel tips are this far above the frame-strip top with the lever down
TIE_ROD = 164.0

def eccentric_lift(phi_deg, e=LIFT / 2):
    """lift above the lever-down position for a lever angle phi measured FROM THE TOP (0 = lever fully up)"""
    import math
    return e * (1 + math.cos(math.radians(phi_deg)))

def checks():
    out = {}
    out["plate_underside_M"] = Z_PLATE_UNDER_M
    out["piston_stack"] = PISTON_STACK
    out["c_home"] = C_HOME
    out["c_bottom"] = C_BOTTOM
    out["home_gap_to_guide_flange"] = -HW["SHF8"]["H"] - C_HOME
    out["bottom_gap_to_motor_plate"] = (C_BOTTOM - CAR_H) - Z_MP_TOP
    out["screw_top_below_plate"] = -(Z_MP + SCREW_LEN)
    # tie rod: tapped through the frame strip, nut + washer under the bottom plate
    need = T_FRAME - 0.5 + WALL_H + T_SIL + T_BOTTOM + 1.0 + HW["M5"]["nut_h"]
    out["tie_rod_spare"] = TIE_ROD - need
    # piston corner screw M4 x 18 from under the base into the blind-tapped top
    out["m4x18_engagement"] = 18 - (T_PISTON_BASE + T_SPACER + T_CLAMP_BAR + T_SIL)
    assert out["home_gap_to_guide_flange"] >= 0.8, out
    assert out["bottom_gap_to_motor_plate"] >= 1.0, out
    assert out["screw_top_below_plate"] > 2.0, out
    assert 0.5 <= out["tie_rod_spare"] <= 6.0, out
    assert 3.0 <= out["m4x18_engagement"] <= 4.5, out    # blind tap 5.0 deep in the 6.35 top: usable thread ~4.3
    out["pad_front_gap"] = PAD_FRONT_GAP
    assert PAD_FRONT_GAP >= 3.0, out
    return out


if __name__ == "__main__":
    for k, v in checks().items():
        print(f"{k:28s} {v:8.3f}")
