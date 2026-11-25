"""Tenth SLS: Z-drive bench rig (one piston drive on the desk, before the bin plates arrive).

Uses only donor Prusa MK3S parts: one Z motor with its TR8 lead screw + brass nut, two 8 mm rods,
two LM8UU bearings. Same layout as the real bin drive: guide rods 42 mm either side of the screw.

    python z_bench_rig.py [out_dir]      -> z_base.stl, z_carriage.stl, z_top.stl, z_rig_assembly.step, preview SVGs
Print in PETG, 0.2 mm layers, 4 walls, 30 % gyroid, holes as modelled (sized for a typical FDM shrink).
"""
import sys, os, math
import cadquery as cq

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
os.makedirs(OUT, exist_ok=True)

ROD_Y = 42.0            # guide rods at y = +-42 from the lead screw (matches the bin carriage)
ROD_D = 8.2             # 8 mm rod, slight clearance for FDM
LM8_D = 15.2            # LM8UU 15 x 24 mm, light press fit
LM8_L = 24.0
NEMA_HOLES = 31.0       # NEMA17 bolt square
NEMA_BOSS = 23.0        # clearance for the 22 mm motor pilot boss
NUT_BODY = 11.0         # Prusa TR8 brass nut body ~10.2 mm
NUT_PCD = 16.0          # nut flange screw circle, 4 x M3
M3 = 3.4; M3_TAP = 2.9; M4 = 4.5
LEN_Y = 110.0           # length along the rod axis line
STAND_H = 50.0          # base height above the desk (motor hangs underneath)

# ---------------- base: motor underneath, rods standing up ----------------
T = 8.0
base = cq.Workplane("XY").box(64, LEN_Y, T).translate((0, 0, STAND_H + T / 2))
# side walls down to the desk, motor sits between them (42 mm motor, 52 mm gap)
for sx in (-1, 1):
    wall = cq.Workplane("XY").box(6, LEN_Y, STAND_H).translate((sx * 29, 0, STAND_H / 2))
    foot = cq.Workplane("XY").box(18, LEN_Y, 5).translate((sx * (32 + 6), 0, 2.5))
    base = base.union(wall).union(foot)
    for yy in (-40, 0, 40):
        base = base.cut(cq.Workplane("XY").circle(M4 / 2).extrude(10).translate((sx * 41, yy, -1)))   # desk clamp / screw holes
# rod bosses
for sy in (-1, 1):
    boss = cq.Workplane("XY").circle(10).extrude(16).translate((0, sy * ROD_Y, STAND_H + T))
    base = base.union(boss)
    base = base.cut(cq.Workplane("XY").circle(ROD_D / 2).extrude(22).translate((0, sy * ROD_Y, STAND_H + 4)))
    # M3 grub screw from the side to lock the rod
    base = base.cut(cq.Workplane("YZ").circle(M3_TAP / 2).extrude(12).translate((0, sy * ROD_Y, STAND_H + T + 9)))
# motor: pilot boss hole + 4 x M3 with counterbores on top
base = base.cut(cq.Workplane("XY").circle(NEMA_BOSS / 2).extrude(T + 2).translate((0, 0, STAND_H - 1)))
for sx in (-1, 1):
    for sy in (-1, 1):
        x, y = sx * NEMA_HOLES / 2, sy * NEMA_HOLES / 2
        base = base.cut(cq.Workplane("XY").circle(M3 / 2).extrude(T + 2).translate((x, y, STAND_H - 1)))
        base = base.cut(cq.Workplane("XY").circle(3.3).extrude(3.2).translate((x, y, STAND_H + T - 3)))

# ---------------- carriage: two LM8UU + the TR8 nut ----------------
CH = 26.0
car = cq.Workplane("XY").box(30, LEN_Y, CH)
for sy in (-1, 1):
    car = car.union(cq.Workplane("XY").circle(12).extrude(CH).translate((0, sy * ROD_Y, -CH / 2)))
    car = car.cut(cq.Workplane("XY").circle(LM8_D / 2).extrude(LM8_L + 0.1).translate((0, sy * ROD_Y, -CH / 2 - 0.1)))   # open below, 2 mm lip on top
    car = car.cut(cq.Workplane("XY").circle(ROD_D / 2 + 1.5).extrude(CH + 2).translate((0, sy * ROD_Y, -CH / 2 - 1)))  # rod clearance
    # zip-tie slot round each bearing
    car = car.cut(cq.Workplane("XY").box(30, 4, 2.4).translate((0, sy * ROD_Y, 2)))
car = car.cut(cq.Workplane("XY").circle(NUT_BODY / 2).extrude(CH + 2).translate((0, 0, -CH / 2 - 1)))
for k in range(4):
    a = math.radians(45 + 90 * k)
    car = car.cut(cq.Workplane("XY").circle(M3_TAP / 2).extrude(14).translate((NUT_PCD / 2 * math.cos(a), NUT_PCD / 2 * math.sin(a), -CH / 2 - 1)))
# 4 x M3 on top for a test "piston" plate
for sx in (-1, 1):
    for sy in (-1, 1):
        car = car.cut(cq.Workplane("XY").circle(M3_TAP / 2).extrude(10).translate((sx * 9, sy * 20, CH / 2 - 9)))

# ---------------- top plate: holds the rod tops square ----------------
top = cq.Workplane("XY").box(30, LEN_Y, 10)
for sy in (-1, 1):
    top = top.union(cq.Workplane("XY").circle(12).extrude(10).translate((0, sy * ROD_Y, -5)))
    top = top.cut(cq.Workplane("XY").circle(ROD_D / 2).extrude(8).translate((0, sy * ROD_Y, -5)))     # 8 mm blind socket
    top = top.cut(cq.Workplane("YZ").circle(M3_TAP / 2).extrude(14).translate((0, sy * ROD_Y, -1)))
top = top.cut(cq.Workplane("XY").circle(7).extrude(12).translate((0, 0, -6)))                          # lead screw passes free

parts = {"z_base": base, "z_carriage": car, "z_top": top}
for nm, p in parts.items():
    cq.exporters.export(p, os.path.join(OUT, nm + ".stl"), tolerance=0.02, angularTolerance=0.1)
    bb = p.val().BoundingBox()
    print(f"{nm}: {bb.xlen:.1f} x {bb.ylen:.1f} x {bb.zlen:.1f} mm, volume {p.val().Volume() / 1000:.1f} cm3")
asm = cq.Assembly()
asm.add(base, name="base", color=cq.Color(0.2, 0.2, 0.22))
asm.add(car.translate((0, 0, STAND_H + T + 16 + 60)), name="carriage", color=cq.Color(0.8, 0.3, 0.1))
asm.add(top.translate((0, 0, STAND_H + 4 + 320 - 3)), name="top", color=cq.Color(0.2, 0.2, 0.22))
for sy in (-1, 1):
    asm.add(cq.Workplane("XY").circle(4).extrude(320).translate((0, sy * ROD_Y, STAND_H + 4)), name=f"rod{sy}", color=cq.Color(0.8, 0.8, 0.85))
asm.add(cq.Workplane("XY").box(42, 42, 40).translate((0, 0, STAND_H - 20)), name="motor", color=cq.Color(0.1, 0.1, 0.1))
asm.add(cq.Workplane("XY").circle(4).extrude(300).translate((0, 0, STAND_H)), name="leadscrew", color=cq.Color(0.7, 0.7, 0.7))
asm.save(os.path.join(OUT, "z_rig_assembly.step"))
for nm, p in parts.items():
    cq.exporters.export(p, os.path.join(OUT, nm + "_preview.svg"),
                        opt={"projectionDir": (1, -1.2, 0.8), "showHidden": False, "width": 500, "height": 400})
print("done", OUT)
