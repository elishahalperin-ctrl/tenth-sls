"""SLS PoC rev2.1: galvo optics module (replaces the rev1 XY laser gantry).

Parametric CadQuery model. Origin = centre of the build field ON the powder surface, Z up,
+X to the right, +Y to the back. Change a number below and rerun:
    python galvo_cad.py <out_dir>
Outputs: STEP assembly, DXF for the two cut parts, STL for the printed parts, PNG renders,
and a text sheet of the optical numbers.
"""
import sys, os, math
import cadquery as cq

OUT = sys.argv[1] if len(sys.argv) > 1 else "galvo_cad_out"
os.makedirs(OUT, exist_ok=True)

# ---------------- key numbers (mm) ----------------
FIELD = 95.25            # build bin inside
WD = 220.0               # Y-mirror centre to powder surface (working distance)
MIRROR_GAP = 12.0        # X mirror to Y mirror (DT-40 class mount)
LENS_TO_X = 18.0         # f250 lens to X mirror
F_LENS = 250.0
HOOD_TOP = 56.0          # top of window glass above powder (42 hood + 12 board + skin)
WIN = 152.4; WIN_T = 3.2  # borosilicate 6 x 6 x 1/8 in
PLATE = (300.0, 200.0, 6.35)   # optics plate, fits a 12 x 12 in 6061 1/4 plate
PLATE_CX = -25.0               # plate centre is shifted toward the laser
PLATE_TOP = WD - 35.0          # beam line sits 35 mm above the plate top
BEAM_HOLE = 60.0               # clear hole for the scan cone through the plate
EXT = 20.0                     # 2020 extrusion
BEAM_SPAN = 160.0              # centre-to-centre of the two support beams (front/back)

Z_BEAM = WD                     # beam line height
Y_X = -MIRROR_GAP               # X mirror sits in front of the Y mirror

# ---------------- optics numbers ----------------
corner = math.hypot(FIELD / 2, FIELD / 2)
mid_r = corner / 2
path = lambda r: LENS_TO_X + MIRROR_GAP + math.hypot(WD, r)
opt_corner = math.degrees(math.atan(corner / WD))
sheet = [
    f"Working distance (Y mirror to powder): {WD:.0f} mm",
    f"Lens-to-surface path: centre {path(0):.1f} mm, mid-radius {path(mid_r):.1f} mm, corner {path(corner):.1f} mm",
    f"Set focus halfway between centre and corner path ({(path(0)+path(corner))/2:.1f} mm; adjust with the expander): error +/-{(path(corner)-path(0))/2:.1f} mm vs ~+/-4.8 mm depth of focus for a ~300 um spot. Extreme corners run a slightly larger spot; fine for the PoC, dynamic focus is the later fix",
    f"Scan angle at the field corner: {opt_corner:.1f} deg optical = {opt_corner/2:.1f} deg mechanical (DT-40 class allows ~+/-12 deg)",
    f"Window top {HOOD_TOP:.0f} mm, plate underside {PLATE_TOP-PLATE[2]:.0f} mm above powder",
    f"Scan cone at the window top: {2*corner*(WD-HOOD_TOP)/WD:.0f} mm across the diagonal (window clear opening must exceed this)",
    f"Scan cone at the plate: {2*corner*(WD-PLATE_TOP)/WD + 10:.0f} mm incl. 10 mm beam; plate hole is {BEAM_HOLE:.0f} mm",
]
open(os.path.join(OUT, "galvo_optics_numbers.txt"), "w").write("\n".join(sheet) + "\n")
print("\n".join(sheet))

# ---------------- parts ----------------
def box(x, y, z, cx, cy, cz):
    return cq.Workplane("XY").box(x, y, z).translate((cx, cy, cz))

def cyl_x(d, L, x0, y, z):
    return cq.Workplane("YZ").circle(d / 2).extrude(L).translate((x0, y, z))

def cyl_z(d, L, x, y, z0):
    return cq.Workplane("XY").circle(d / 2).extrude(L).translate((x, y, z0))

# optics plate: beam hole under the Y mirror, slots for the 2020 beams, mounting holes
px, py, pt = PLATE
L = lambda x: x - PLATE_CX   # global X -> plate-local X
plate = (cq.Workplane("XY").box(px, py, pt)
         .faces(">Z").workplane()
         .pushPoints([(L(0), 0)]).hole(BEAM_HOLE)
         .pushPoints([(x, y) for x in (-130, -60, 60, 130) for y in (-BEAM_SPAN / 2, BEAM_SPAN / 2)])
         .hole(5.5)                       # M5 into 2020 T-nuts
         .pushPoints([(L(x), Y_X + dy) for x in (-140, -116, -80, -36, -18) for dy in (-14, 14)]).hole(3.4)   # M3 printed saddles
         .pushPoints([(L(20), -25), (L(20), 25), (L(50), -25), (L(50), 25)]).hole(4.5)    # galvo bracket M4
         .translate((PLATE_CX, 0, PLATE_TOP - pt / 2)))

# galvo bracket (cut from the 1/4 in plate): L bracket holding the galvo block + heatsink
gb_base = box(60, 70, 6.35, 35, -5, PLATE_TOP + 3.175)
gb_up = box(6.35, 70, 45, 63, -5, PLATE_TOP + 6.35 + 22.5)
galvo_bracket = gb_base.union(gb_up)

# galvo stand-in: mount block + two motors + mirrors (bought part, drawn as envelope)
gblock = box(34, 40, 30, 20, -6, Z_BEAM - 4)
x_motor = cyl_z(23, 45, 0, Y_X, Z_BEAM + 6)             # X motor axis vertical, ABOVE the X mirror (keeps the scan cone clear)
y_motor = cyl_x(23, 45, 14, 0, Z_BEAM)                   # Y motor axis along X, behind block
x_mirror = (cq.Workplane("XY").box(16, 1.2, 10).rotate((0, 0, 0), (0, 0, 1), 45)
            .translate((0, Y_X, Z_BEAM)))
y_mirror = (cq.Workplane("XY").box(10, 16, 1.2).rotate((0, 0, 0), (1, 0, 0), 45)
            .translate((0, 0, Z_BEAM)))
heatsink = box(40, 40, 20, 87, -5, PLATE_TOP + 6.35 + 22.5)

# beam train on the plate: laser, expander, lens (bought parts as envelopes) + printed holders
laser = box(70, 33, 33, -128, Y_X, Z_BEAM)
expander = cyl_x(25, 60, -88, Y_X, Z_BEAM)
lens = cyl_x(25.4, 4, -LENS_TO_X - 2, Y_X, Z_BEAM)

def holder(cx, w, bore):
    h = Z_BEAM - PLATE_TOP
    base = box(w, 40, h + bore / 2 + 6, cx, Y_X, PLATE_TOP + (h + bore / 2 + 6) / 2)
    return base.cut(cyl_x(bore, w + 2, cx - w / 2 - 1, Y_X, Z_BEAM))

laser_holder = (box(70, 40, Z_BEAM - PLATE_TOP - 16.5, -128, Y_X, PLATE_TOP + (Z_BEAM - PLATE_TOP - 16.5) / 2))
exp_holder = holder(-80, 14, 25.2).union(holder(-36, 14, 25.2))
lens_holder = holder(-LENS_TO_X, 8, 24.0)   # 25.4 lens sits on a 24 mm step; retain with a printed ring

# reference geometry: support beams, window, hood outline, build field
beams = (box(505, EXT, EXT, 0, -BEAM_SPAN / 2, PLATE_TOP - pt - EXT / 2)
         .union(box(505, EXT, EXT, 0, BEAM_SPAN / 2, PLATE_TOP - pt - EXT / 2)))
window = box(WIN, WIN, WIN_T, 0, 0, HOOD_TOP - WIN_T / 2)
hood = box(394, 180, HOOD_TOP - WIN_T, 0, 0, (HOOD_TOP - WIN_T) / 2).faces(">Z").shell(-3)
field = box(FIELD, FIELD, 0.5, 0, 0, -0.25)

# beam rays: in, between mirrors, and down to the four corners + centre
def ray(p0, p1, d=1.2):
    v = cq.Vector(*p1) - cq.Vector(*p0)
    return cq.Solid.makeCylinder(d / 2, v.Length, cq.Vector(*p0), v)

rays = [ray((-93, Y_X, Z_BEAM), (0, Y_X, Z_BEAM)), ray((0, Y_X, Z_BEAM), (0, 0, Z_BEAM))]
for sx, sy in [(1, 1), (1, -1), (-1, 1), (-1, -1), (0, 0)]:
    rays.append(ray((0, 0, Z_BEAM), (sx * FIELD / 2, sy * FIELD / 2, 0), 0.8))
ray_solid = cq.Workplane("XY").add(cq.Compound.makeCompound(rays))

# ---------------- assembly + exports ----------------
C = lambda r, g, b: cq.Color(r, g, b)
parts = [
    ("optics_plate_6061_6.35", plate, C(0.55, 0.65, 0.85)),
    ("galvo_bracket_6061_6.35", galvo_bracket, C(0.45, 0.55, 0.8)),
    ("galvo_block_BOUGHT", gblock, C(0.15, 0.15, 0.15)),
    ("galvo_motor_x_BOUGHT", x_motor, C(0.1, 0.1, 0.1)),
    ("galvo_motor_y_BOUGHT", y_motor, C(0.1, 0.1, 0.1)),
    ("mirror_x", x_mirror, C(0.9, 0.9, 1.0)),
    ("mirror_y", y_mirror, C(0.9, 0.9, 1.0)),
    ("heatsink_40x40", heatsink, C(0.7, 0.7, 0.7)),
    ("laser_10W_450nm_BOUGHT", laser, C(0.2, 0.2, 0.25)),
    ("beam_expander_BOUGHT", expander, C(0.3, 0.3, 0.3)),
    ("lens_f250_BOUGHT", lens, C(0.6, 0.85, 1.0)),
    ("PRINT_laser_saddle", laser_holder, C(0.95, 0.55, 0.15)),
    ("PRINT_expander_saddles", exp_holder, C(0.95, 0.55, 0.15)),
    ("PRINT_lens_holder", lens_holder, C(0.95, 0.55, 0.15)),
    ("REF_2020_beams", beams, C(0.6, 0.6, 0.6)),
    ("REF_window_borosilicate", window, C(0.7, 0.9, 1.0)),
    ("REF_hood", hood, C(0.5, 0.35, 0.25)),
    ("REF_build_field", field, C(0.95, 0.9, 0.7)),
    ("REF_beam_rays", ray_solid, C(0.2, 0.4, 1.0)),
]
asm = cq.Assembly(name="SLS_rev2_1_galvo_module")
for n, w, c in parts:
    asm.add(w, name=n, color=c)
asm.save(os.path.join(OUT, "SLS_rev2_1_galvo_module.step"))

# DXF of the two cut parts (top view), STL of printed parts
def flat_dxf(w, ztop, path):
    face = w.faces(">Z").val().translate(cq.Vector(0, 0, -ztop))
    cq.exporters.export(cq.Workplane("XY").add(face), path, "DXF")
flat_dxf(plate.translate((-PLATE_CX, 0, 0)), PLATE_TOP, os.path.join(OUT, "CUT_optics_plate_6.35mm.dxf"))
gb_flat = (cq.Workplane("XY").rect(60 + 45, 70).extrude(6.35)
           .faces(">Z").workplane().pushPoints([(-52.5 + 15, -25), (-52.5 + 15, 25), (-52.5 + 45, -25), (-52.5 + 45, 25)]).hole(4.5)
           .pushPoints([(52.5 - 22, -15), (52.5 - 22, 15)]).hole(3.4))
flat_dxf(gb_flat, 6.35, os.path.join(OUT, "CUT_galvo_bracket_flat_6.35mm_bend_at_60.dxf"))
for n, w, _ in parts:
    if n.startswith("PRINT_"):
        cq.exporters.export(w, os.path.join(OUT, n + ".stl"))

# ---------------- renders (matplotlib, shaded) ----------------
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

def tris(w, tol=0.4):
    shape = w.val() if hasattr(w, "val") else w
    vs, fs = shape.tessellate(tol)
    V = np.array([(v.x, v.y, v.z) for v in vs])
    return V[np.array(fs)] if len(fs) else np.zeros((0, 3, 3))

meshes = [(n, tris(w), c.toTuple()[:3]) for n, w, c in parts]
light = np.array([0.4, -0.6, 0.7]); light /= np.linalg.norm(light)

def render(fname, elev, azim, title, skip=(), zoom=None):
    fig = plt.figure(figsize=(10, 8), dpi=140)
    ax = fig.add_subplot(111, projection="3d")
    allT=[]; allC=[]
    for n, T, col in meshes:
        if n in skip or not len(T):
            continue
        nrm = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0])
        nrm /= (np.linalg.norm(nrm, axis=1)[:, None] + 1e-9)
        sh = 0.45 + 0.55 * np.clip(np.abs(nrm @ light), 0, 1)
        fc = np.clip(np.array(col)[None, :] * sh[:, None], 0, 1)
        a = 0.18 if n.startswith("REF_hood") or n.startswith("REF_window") else 1.0
        allT.append(T); allC.append(np.hstack([fc, np.full((len(fc), 1), a)]))
    pc = Poly3DCollection(np.vstack(allT), facecolors=np.vstack(allC), edgecolors="none", zsort="average")
    ax.add_collection3d(pc)
    lo, hi = zoom if zoom else ((-260, -130, -5), (260, 130, 290))
    ax.set_xlim(lo[0], hi[0]); ax.set_ylim(lo[1], hi[1]); ax.set_zlim(lo[2], hi[2])
    ax.set_box_aspect((hi[0] - lo[0], hi[1] - lo[1], hi[2] - lo[2]))
    ax.view_init(elev=elev, azim=azim); ax.set_axis_off()
    ax.set_title(title, fontsize=11)
    fig.savefig(os.path.join(OUT, fname), bbox_inches="tight", facecolor="white"); plt.close(fig)

render("render_1_overview.png", 22, -60, "Galvo module over the hood: laser > expander > f250 lens > X mirror > Y mirror > window > powder")
render("render_2_beam_train.png", 40, -125, "Beam train on the optics plate (orange = printed, blue = cut 6061)",
       skip=("REF_hood", "REF_window_borosilicate", "REF_build_field", "REF_2020_beams", "REF_beam_rays"),
       zoom=((-180, -70, 150), (130, 70, 280)))
render("render_3_side.png", 0, -90, f"Side view: Y mirror {WD:.0f} mm above the powder, scan cone to the 95 mm field corners")
print("exported to", OUT)
