# Bin printed parts, spring contacts and the cold bed test

**Changes on 2026-11-25:**
- The FR4/G10 bin plates are now 3 mm sheet: 2 layers glued for each bin bottom (6 mm), 1 layer for each piston base (3 mm). They are never laser cut.
- Added making the spring-contact boards (score, drill, solder, meter-test), a bench jig that sets the pin height, the first-power checklist and the cold bed tests.
- Added safety for cutting and for handling powder, and the rule that a motor is never plugged in or unplugged while the board is powered.
- GX16 plugs are gone. Every cartridge connection goes through the spring contacts and is 24 V.
- `bench_z_test/` is superseded by this folder.

Nothing here is throwaway. You print the bins' real Z-drive parts, then test the build bin's drive hanging from its
own bottom plate. When the rest of the order arrives, the walls and frame go on the same plate.

**Print everything before you strip the Prusa.** Once its Z motors and rods are off, it can't print.

## 0. When the parts arrive

Check each item against the "Bed core (budget)" tab of `SLS_PoC_rev2_Master_Order.xlsx` before you cut anything.

- **6061 sheet (1/8 in) and plate (1/4 in):** measure the thickness in 4 places and check the sheet is flat on the
  glass. There is **one** 1/8 in sheet, with about 0.2 of a sheet spare. A ruined wall means buying a second sheet ($40.75).
  Lay out every wall and clamp bar on it in marker first, walls first, and cut one wall and check it before you cut the rest.
- **FR4/G10 sheets (2 x 300 x 300 x 3 mm):** the cut edge should show glass-fibre weave and the sheet should be
  pale green or yellow and stiff. Brown, papery sheet is "PF" or "Ghetinax" (paper board). Send that back.
- **Copper board (12 x 18 cm, 1.6 mm):** single-sided, copper bright. 8 contact boards fit and 4 are needed.
- **Spring pins (P75-H2) and sockets (R75-2W):** check the head is the 4-claw crown, not a spear point. Measure one
  pin's full stroke with a calliper (length free minus length pushed to the stop). Put it in `STROKE` at the top of
  `spring_contacts.py` and run `python3 spring_contacts.py`. It prints the working compression and the lever-down clearance.
  With the default 2.65 mm stroke they are 1.72 mm and 3.28 mm. The script refuses if the clearance falls under 2.5 mm.
- **SHF8 flanges, M5 threaded rod, silicone sheet, inserts:** count them. The silicone listing gives no temperature
  rating, so use it for cold tests only until you've checked it.

## 1. Print list (`stl/`, the file name ends in the quantity)

| Part | Qty | Material | Notes |
|---|---|---|---|
| build_carriage / feed_carriage | 1 + 1 | PETG, 100 %, 5 walls | Bosses down on the bed, supports only in the side nut slots |
| motor_plate | 2 | PETG, 100 % | Flat |
| shf8_flange | 8 | PETG, 100 % | Same bolt pattern as an SHF8. Swap for the aluminium ones bolt for bolt when they arrive |
| wiper_cap | 4 | PETG | Pocket side up |
| switch_bracket | 2 | PETG | Fits mini switches (9.5 mm holes) and V-153 (22.2 mm) |
| build / feed bottom_plate_PETG-CF | 1 + 1 | PETG-CF, 100 % | Stand-in for the FR4 bottom (same holes). Use it until the FR4 plate is cut |
| build / feed piston_base_PETG-CF | 1 + 1 | PETG-CF, 100 % | Stand-in for the 3 mm FR4 piston base |
| build / feed bore_jig | 1 + 1 | Any | Tool. Sand until it drops in the bore with about 0.15 mm each side |
| build / feed piston_wiper_TPU | 1 + 1 | TPU 95A | Cold seal test. Silicone for hot runs |
| build / feed base_gasket_TPU | 1 + 1 | TPU 95A | Walls to bottom plate. Cold only: TPU softens at about 100-130 °C |
| wiper_washer_TPU | 4 | TPU 95A | 20 mm, 7.4 mm hole, wipes the columns |

Test-fit one carriage on a rod, a bearing and your TR8 nut before you print the rest. All the sizes are at the top
of `bin_prints.py`. Change them and run `python bin_prints.py` again.

The carriage holds the TR8 nut with M3 nuts in side slots, so it needs **no heat-set inserts**.

The pad-board tab behind the motor plate and the machine-side pin-board bracket come from the CAD session's
`CAD_CHANGES.md`. Until that file says they're in the STLs, use the bench jig in section 4.

## 2. Cutting safely

- **Eyes:** safety glasses for every cut and every hole. Add a face shield for the cut-off wheel.
- **Hardened rod and lead screw:** a hacksaw won't cut case-hardened rod. Use an abrasive cut-off wheel (Dremel or
  angle grinder), with the rod clamped in a vice, not held. Cut in short bursts so it stays cool enough to touch.
  Chamfer the ends with a file or stone.
- **Aluminium:** clamp the work to the drill press table or in a vice. Never hold it by hand: a grabbing bit spins it.
  Centre-punch, drill a 3 mm pilot, then the final size. Use cutting fluid or WD-40, clear chips often, and
  deburr every edge and hole. The chips are sharp, so brush them off; don't wipe them with your hand.
- **FR4/G10 (bin plates and contact boards):** the dust is fine glass fibre and epoxy. Cut it with the Wazer, or by
  hand saw or bandsaw with the cut kept wet, or with a vacuum nozzle at the blade. Wear a P100 (or at least N95) mask,
  glasses, gloves and long sleeves, and wipe up with a damp cloth. **Never put FR4, G10 or PCB in a laser cutter**: the
  laser chars the epoxy instead of cutting the glass, and the smoke is toxic. HSS bits dull fast in FR4. Use carbide
  or sharp new bits, a backing board, and a light feed.

## 3. Cut the donor and plate parts (permanent, so do it once the printing is done)

- **Rods:** from each 370 mm Prusa X rod, cut 170.3 mm (column) and 169.8 mm (guide rod). That's all four build-bin rods.
  The 330 and 320 rods give one feed-bin rod each, later. Check every rod is straight by rolling it on the glass before you cut.
- **Lead screw:** cut one Z motor's screw to 163 mm from the motor face. File the end so the nut starts cleanly.
- **FR4 bin bottom (when you're ready to replace the PETG-CF stand-in):** cut two layers per bin, build 125 x 127 mm,
  feed 175 x 127 mm. Clamp each pair together with the drill template on top and drill them as one stack, so the
  holes line up. M5 holes 5.5 mm. Wiper-cap and switch-bracket holes: drill 2.5 mm and tap M3. Bond the two layers with
  a thin coat of high-temp epoxy, pressed flat on the glass under weight. If you have no epoxy yet, the tie rods and
  flange screws clamp the layers well enough for the cold tests. The stack is 6 mm, not 6.35 mm. That puts the piston
  about 0.5 mm lower, and Z homing takes it out.
- **FR4 piston base:** one 3 mm layer, build 88.9 x 88.9 mm, feed 139.7 x 88.9 mm, same holes as the PETG-CF part.

## 4. Spring-contact boards

Each cartridge gets a **pad board** (copper up, on the cartridge) and a **pin board** (copper down, on the machine).
You make 2 of each. The map is the same on both cartridges and is printed on the template.

1. Print `spring_contacts_template.pdf` at 100 % ("Actual size"). The scale bar must measure 50.0 mm.
2. Cut four 44 x 44 mm squares from the copper board. 1.6 mm board scores and snaps: score both faces deeply
   along a steel rule, then snap over a table edge. File the edges. FR4 dust rules apply (section 2).
3. **Pad board:** tape the PAD template to the copper side. Centre-punch lightly through it, then drill the four
   M3 corners at 3.4 mm and the 36 wire holes at 1.0 mm. Use a drill press or pin vise, a carbide PCB bit, and a backing board.
4. **Pin board:** tape the PIN template to the **plain** side (the copper faces down in use, and the template is
   drawn from above). Drill the four M3 corners at 3.4 mm and every crosshair at 1.3 mm, spares too. If a socket
   won't go in, open that hole to 1.35 mm.
5. **Score the copper** into the 6 x 6 grid plus the outer ring. Use a sharp utility knife along a steel rule, 2-3 firm
   passes per line, until a thin line of bare fibreglass shows all along it. On the pin board, put the rule
   midway between the rows of holes.
6. **Meter every island** on the continuity/beep setting: no beep to each neighbour or to the border copper. Then use
   the ohms range: open (OL) between neighbours. Re-score any pair that beeps. Do this before you solder anything.
7. Clean the copper with isopropyl alcohol, flux it, and tin each pad thinly. On the pad board, keep the centre of
   each pad flat: that's where the pin lands. Solder only at the corner by the wire hole.
8. **Wires:** use one 22 AWG silicone lead per pin, coming up through the 1.0 mm hole on the pad board. The 4 wall-heater
   leads join into one 18 AWG lead at a crimp splice off the board, and so do the heater returns. Label both ends of
   every lead with the map code (W+, A1, TP...).
9. **Pin board:** push an R75-2W socket into each used hole from the copper side, solder it to its island, solder its
   lead to the same island, then push a P75 pin into the socket. Leave the 9 spare holes empty. A worn pin later
   pulls out and swaps in seconds.
10. **Heater pins (open point):** each heater needs its own + and − pins. The Octopus heater outputs and the wall
    MOSFET modules switch the − side, so a shared 0 V return would let either one turn on both heaters. Until
    `CAD_CHANGES.md` or `spring_contacts.py` gives a new map, wire the wall heater W+ (4 pins) and W− (4 pins) and the
    piston heater P+ (2) and P− (2) on separate pins, using spares. Mark the change on both templates in pen.

### Bench jig and pin height

For the bench tests there's no machine yet, so hold the pin board over the pad board on four M3 standoffs:

1. Measure how far a pin tip sticks out below the pin board's copper (P, with a calliper depth rod).
2. The gap between the two copper faces with the boards working should be **P − 1.72 mm** (P minus the compression
   the script printed). Make the standoffs that height, with washers or shims to fine-tune.
3. Screw the pin board down on the pad board, copper to copper, the REAR EDGE marks on the same side.
4. Check: each pin is pushed in clearly but none is bottomed out. In the machine, the cam's 5 mm lift does the
   same job, and lever down leaves the tips about 3.3 mm clear.

### Meter test (do it on every cartridge, every time you change a board)

With the boards pressed together at working height:
- Every machine-side lead to its cartridge-side lead: under 1 Ω (short the meter leads first and subtract that).
- Every lead to every other lead: open, except the leads that share a code (the 4 W+, the 2 A1, and so on).
- PE to the cartridge metal: under 1 Ω.
Write the readings down. They're your baseline when a contact goes bad later.

## 5. Assemble the build-bin Z drive

1. Bolt two flanges **under** the bottom plate at the guide-rod holes (front and back), boss down, 4 × M5 + nuts each.
2. Push the 169.8 mm guide rods up into them until they touch the plate, then tighten the M3 grub in each flange.
3. Carriage: press an LM8UU into each tall boss and zip-tie both grooves. Drop M3 nuts into the 4 side slots and bolt
   the TR8 nut on underneath (4 × M3 × 10), body pointing up into the hub. Fit the column clamp screws loose
   (M3 × 16 + nut).
4. Slide the carriage up the guide rods.
5. Motor plate: slide it onto the rod ends until they're flush with its bottom face and tighten the two pinch screws.
6. Thread the cut lead screw up through the plate into the nut and bolt the motor under the plate (4 × M3 × 12).
   Turn the screw by hand: the carriage should run the full length with no tight spot.
7. Put a TPU washer in each wiper cap and screw the caps under the column holes (2 × M3 each).
8. Piston stand-in: bolt two flanges under the piston base (boss down). Slide the 170.3 mm columns down through the
   bottom plate and the wiper caps into the carriage clamps, and tighten the clamps.
9. Home switch: screw the bracket under the plate (2 × M3) with the switch lever pointing down at the carriage's
   striker pad.
10. Wiring: run the motor, home switch and (later) thermistor and heater leads through the 16 mm hole in the motor plate,
    zip-tie them through the two strain-relief slots, and solder them to the pad board. No lead should take any pull at
    the solder joint. Leave a loose loop in any lead that goes up to the piston, so the piston can travel 115 mm.

Clamp one edge of the bottom plate to a table edge so the drive hangs over the floor.

## 6. First power (bench, on the donor Prusa)

The Prusa's Einsy board drives the motor through the bench jig and the contacts, so this tests the contacts as well as the drive.
Cut the Z motor's plug off with about 50 mm of lead and crimp it back onto the four motor leads from the pin board
(A1, A2, B1, B2 in the same order as the motor wires), so the Prusa plug now sits on the machine side.

Before you switch on (everything unplugged, meter only):
1. **Motor coils:** A1 to A2 and B1 to B2 each read a few ohms, about the same. A to B reads open.
2. **Home switch:** HM to HM changes between open and closed when you press the lever.
3. **Thermistors (if fitted):** about 100 kΩ at 25 °C.
4. **Heater pads (if fitted):** R = 24² / P. A 25 W pad reads about 23 Ω, a 35 W pad about 16.5 Ω, a 10 W pad
   about 58 Ω. Every heater lead to the metal reads open. The listings don't give wattage, so the reading tells you
   what you have: W = 576 / R.
5. **Contacts:** repeat the readings from the machine side of the pin board. They must match.
6. **Shorts:** no lead to any other lead (the meter test above).

Power on:
1. **Never plug in or unplug a stepper while the board is powered.** It can destroy the driver. Power off, wait for
   the Prusa screen to go dark, then change the plug.
2. Plug the motor into the Prusa's Z port (the other Z motor unplugged) and switch on, with your hand on the switch.
3. Move Z 1 mm from the LCD (*Settings → Move axis → Move Z*). If it buzzes without moving, or jumps the wrong way,
   switch off and check the coil pairs.
4. Then 10 mm, then the full 115 mm.

Don't power a heater pad through the contacts on the Prusa. Wall pads draw up to 5 A, and the first heat test belongs
in the machine with its cutoffs fitted (Assembly guide, stage 4).

## 7. Cold tests

1. **Travel:** the full 115 mm should be quiet with no binding. If it binds, loosen the motor plate clamps, run the
   carriage to the bottom and tighten them again.
2. **Distance:** 100 mm commanded = 100 mm moved (8 mm lead, 400 steps/mm).
3. **Layer step:** step the piston 0.1 mm at a time with a dial indicator or calliper on it. That's the real layer step.
4. **Column wipers:** the columns slide through the TPU washers without sticking.
5. **Wiper drag** (once the walls are built): the TPU piston wiper drags evenly over the full 115 mm, and the motor
   never skips.
6. **Powder seal** (needs the powder): put a cup of powder on the piston, run it down 50 mm and back twice, and look
   under the bottom plate with a torch. You should see no powder.
7. **Rough spread:** lower the piston 0.1 mm under the frame top and drag a steel rule across the frame. The layer
   should be even with no bare patches. The real test is with the recoater on the deck.
8. **Contacts after use:** redo the meter test after 20 lever cycles or 20 jig on/off cycles. A reading that climbs
   means a dirty or bent pin.

**Powder rules for every test:** P100 half mask, nitrile gloves and glasses. Clip the bin metal (PE) to earth with
the 14 AWG green wire, and clip yourself to it too if you can. Clean up with a damp cloth. Never use compressed air
or a shop vac on nylon powder: dust clouds of it can explode, and a shop vac motor can light them. Keep the powder in
its sealed tub when you're not using it.

Checked in CAD (`check_fit.py`): no collisions anywhere in the 115 mm stroke, for both bins. At the top of travel
the carriage stops 1 mm under the guide flanges, and at the bottom it's 1.8 mm above the motor plate.

## Still waiting on the order

Aluminium walls, frame strips, piston top plates and clamp bars, M5 tie rods, real SHF8 flanges, silicone sheet and
the FR4 sheets come in the bed-core order. Heaters, thermistors, KSD301 cutoffs and the ceramic blanket come with the
heater stage. The frame gasket isn't printed yet because it needs the deck screw positions from the frame drawing.

**Build piston top for airflow cooling:** when the aluminium arrives, drill it from `build_piston_top_airflow_template.pdf`
(print at 100 %, check the 50 mm bar). The DXF is `CUT_build_piston_top_airflow.dxf`. Regenerate both with
`python3 piston_top_airflow.py`. The stack and the reasons are in `reports/SLS cake forced gas cooling.md`, under Filter stack.

## Depends on CAD that may still change

The parts that hold the boards and set their height come from the CAD session (`CAD_CHANGES.md` at the project root):
the pad-board tab, the pin-board bracket, the lever-switch mount, and the pin map. If that file changes them, update
sections 1, 4 and 6.
