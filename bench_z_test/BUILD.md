# SUPERSEDED: use `bin_prints/BUILD.md`

**2026-11-25:** this bench rig is no longer part of the build. `bin_prints/` prints the bins' real Z-drive parts and
tests the build bin's drive hanging from its own bottom plate, so nothing is thrown away. The rod lengths, carriage and
motor plate here (320 mm rods, 30 x 110 mm carriage) don't match rev2. Don't print or cut from this folder. It's kept
for reference only.

---

# Z-drive bench rig: build sheet

One piston drive on the desk, built only from donor Prusa MK3S parts and 3 printed parts. It has the same
layout as the real bin drive (guide rods 42 mm either side of the lead screw), so what you learn here carries
straight over to the cartridges.

## From the Prusa
- 1 x Z motor with its built-in TR8 lead screw, plus its brass TR8 nut
- 2 x 8 mm smooth Z rods (320 mm)
- 2 x LM8UU bearings
- 4 x M3x10 (motor), 4 x M3x10 (nut), 4 x M3x6 grub or set screws (rod locks), 2 small zip ties
- The Prusa itself (Einsy board + PSU + LCD) to drive the motor

## Print (PETG, 0.2 mm layers, 4 walls, 30 % gyroid)
| File | Size | Orientation | Rough time |
|---|---|---|---|
| `z_base.stl` | 94 x 110 x 74 mm | feet flat on the bed | 4–5 h |
| `z_carriage.stl` | 30 x 110 x 26 mm | flat, bearing pockets open-side down | 2 h |
| `z_top.stl` | 30 x 110 x 10 mm | flat, rod sockets down | 45 min |

**Before printing, measure your nut.** The carriage assumes the Prusa TR8 nut: body about 10.2 mm, flange
screws on a 16 mm circle. If yours differs, change `NUT_BODY` / `NUT_PCD` at the top of `z_bench_rig.py`
and rerun it (`python z_bench_rig.py`). Bearing pocket (`LM8_D` 15.2) and rod holes (`ROD_D` 8.2) are there
too. Print one carriage first and test-fit before printing the base.

## Assemble
1. Screw the motor to the underside of the base (4 x M3, heads in the counterbores on top). The lead screw
   points up through the centre hole and the motor hangs between the two side walls.
2. Press the two LM8UU into the carriage from below and zip-tie them through the slots.
3. Screw the brass nut to the underside of the carriage (4 x M3), then thread the carriage onto the lead screw.
4. Slide the two rods down through the bearings into the base sockets and lock them with the side grub screws.
5. Press the top plate onto the rod tops and lock it. The lead screw passes free through its centre hole.
6. Clamp or screw the feet to the desk.

## Test (the first real proof that the piston drive works)
1. Plug the motor into the Prusa's **Z** port. Unplug the other Z motor, or leave it on the frame.
2. On the Prusa LCD: *Settings → Move axis → Move Z*. Run the carriage over its full travel slowly, then faster.
3. Check: no binding at either end (if it binds, loosen the top plate, run the carriage to the top, retighten),
   no wobble from the screw, and quiet motion.
4. Measure the travel against a ruler: 100 mm commanded should be 100 mm moved (TR8 lead, 400 steps/mm on the Prusa).
5. Bonus: bolt a flat plate on top of the carriage (4 x M3 holes) and step it down by 0.1 mm per click, the
   real layer step. Watch it with a dial indicator if robotics has one.

Model: `z_rig_assembly.step` (opens in Fusion).
