# Voiceover scripts (draft)

These scripts explain the project, and the on-screen text stays as the short headline.
- **Pace:** calm, about 2.3 words a second, no music bed under the first line.
- **Timing:** each block starts on the cut shown.
- **Numbers:** spoken in full ("a tenth of a millimetre", "a hundred and sixty degrees").

## P03 reveal trailer (50 s, ~115 words)

| Time | Line |
|---|---|
| 0.5 | This is tenth: a 3D printer that makes parts out of nylon powder. |
| 5.5 | A laser traces each layer and fuses the powder, a tenth of a millimetre at a time. |
| 14.5 | The bed drops, a roller spreads fresh powder, and it repeats, hundreds of times. |
| 19.0 | The powder is kept just under its melting point, around a hundred and sixty degrees, so the laser only adds a little heat. |
| 27.0 | The loose powder holds the part up, so there are no supports. Shapes other printers can't make come out in one piece. |
| 34.2 | Machines that do this cost tens of thousands of dollars. Tenth is being designed from scratch to cost a fraction of that. |
| 42.6 | It's being built now, in the open. Follow the build. |

## P04 how it works (31 s, ~70 words)

| Time | Line |
|---|---|
| 0.4 | Here's how selective laser sintering works. One: a roller lays down a tenth of a millimetre of powder. |
| 5.8 | Two: the laser traces the layer, fusing only where the part is. |
| 12.2 | Three: the build piston steps down by one layer. |
| 17.6 | Four: repeat, hundreds of times. |
| 23.0 | Five: dig the finished part out of the powder. No supports needed. |

## P10 the machine (26 s, ~55 words)

| Time | Line |
|---|---|
| 0.4 | This is tenth, a desktop SLS printer. |
| 5.0 | Two powder cartridges sit under the laser: one feeds fresh powder, one holds the build. |
| 10.6 | An aluminium frame, heated beds, and one laser behind a laser-safe window. |
| 17.4 | Every part of it is being designed and built in the open. |

## Short posts (P01, P02, P05 to P09, P11)
These are best with no voice: just the on-screen text and a track from the app. The captions do the explaining.

---

# v2 scripts (2026-11-28, used by `make_ready.py`; these are what the videos in `ready/` say)

Voice: Holden (Higgsfield `seed_audio`, preset `3c9d6053-6334-592c-8997-4e325286af3f`), played at 1.06x. Every line is its own beat:
the clips and headline under it show what it says. New lines were recorded on 2026-11-25 and 2026-11-28; job ids are in `vo/MANIFEST_2026-11-25.tsv`.

## teaser  (20 s)

| Time | Line | Says | On screen |
|---|---|---|---|
| 0.3 | T1 | A laser. A bed of nylon powder. Layers a tenth of a millimetre thick. | SELECTIVE LASER SINTERING 0.1 mm at a time. |
| 6.6 | T2 | A 3D printer small enough for a desk, designed from scratch. | DESKTOP SLS Designed from scratch. |
| 12.0 | T3 | This is tenth. The real one is being built now. | Being built now. |

## reveal-trailer  (54 s)

| Time | Line | Says | On screen |
|---|---|---|---|
| 0.3 | L00 | This is tenth: a 3D printer that makes parts out of nylon powder. | It starts as powder. |
| 6.2 | L01 | A laser traces each layer and fuses the powder, a tenth of a millimetre at a time. | SELECTIVE LASER SINTERING Fused by a laser, 0.1 mm at a time. |
| 13.2 | L02 | Then the bed drops, fresh powder is spread on top, and it repeats hundreds of times. | Layer by layer. |
| 19.0 | L03 | The powder is kept just under its melting point, around a hundred and sixty degrees, so the laser only adds a little heat. | BED TEMPERATURE 150–180 °C |
| 27.7 | L04 | The loose powder holds the part up, so there are no supports. Shapes other printers can't make come out in one piece. | NO SUPPORTS The powder holds the part. |
| 35.1 | L05 | Machines that do this cost tens of thousands of dollars. Tenth is being designed from scratch to cost a fraction of that. | DESKTOP SLS A fraction of the cost. |
| 43.7 | L06 | It's being built now, in the open. Follow the build. | Built in the open. |
| end card | X1 | Rendered from the CAD. The real one is being built now. Follow the build. | mark + tenth |

## how-it-works  (35 s)

| Time | Line | Says | On screen |
|---|---|---|---|
| 0.3 | L10 | Here's how selective laser sintering works. One: a roller lays down a tenth of a millimetre of powder. | 1 · SPREAD A roller lays 0.1 mm of powder. |
| 7.6 | L11 | Two: the laser traces the layer, fusing only where the part is. | 2 · SINTER The laser traces the layer. |
| 14.5 | L12 | Three: the build piston steps down by one layer. | 3 · DROP The build piston steps down 0.1 mm. |
| 19.4 | L13 | Four: repeat, hundreds of times. | 4 · REPEAT Hundreds of times. |
| 23.3 | L14 | Five: dig the finished part out of the powder. No supports needed. | 5 · DIG OUT No supports needed. |
| end card | X1 | Rendered from the CAD. The real one is being built now. Follow the build. | mark + tenth |

## the-machine  (32 s)

| Time | Line | Says | On screen |
|---|---|---|---|
| 0.3 | L20 | This is tenth, a desktop SLS printer. | THE MACHINE A desktop SLS printer. |
| 3.9 | L21 | Two powder cartridges sit under the laser: one feeds fresh powder, one holds the build. | TWO CARTRIDGES Feed and build. |
| 11.2 | L22 | An aluminium frame, heated beds, and one laser behind a laser-safe window. | INSIDE Aluminium frame. Heated beds. One laser. |
| 17.5 | M5 | The laser doesn't move. Two mirrors steer the beam across the powder. | GALVO The laser doesn't move. Two mirrors do. |
| 22.8 | L23 | Every part of it is being designed and built in the open. | Built in the open. |
| end card | X1 | Rendered from the CAD. The real one is being built now. Follow the build. | mark + tenth |

## heat  (32 s)

| Time | Line | Says | On screen |
|---|---|---|---|
| 0.3 | H1 | Before the laser fires, the powder has to be hot. | HEAT The powder starts hot. |
| 4.3 | H2 | Heater pads on the cartridge walls bring it to between a hundred and fifty and a hundred and eighty degrees, just under the melting point of nylon. | BED TEMPERATURE 150–180 °C |
| 14.0 | H3 | Every heater runs on twenty-four volts, and each cartridge has its own temperature sensors and a thermal cutoff. | 24 V Every heater runs on 24 V. Sensors on every cartridge. |
| 20.5 | H4 | So the laser only adds the last few degrees, and the part doesn't curl as it cools. | WHY The laser adds the last few degrees. |
| end card | X1 | Rendered from the CAD. The real one is being built now. Follow the build. | mark + tenth |

## cartridges  (42 s)

| Time | Line | Says | On screen |
|---|---|---|---|
| 0.3 | C1 | There are two powder cartridges. The feed cartridge holds fresh powder. The build cartridge is where the part grows. | TWO CARTRIDGES Feed and build. |
| 8.8 | C2 | Each one rolls in on rollers. Lift the lever, and a cam raises it five millimetres into place. | Roll in. Lever up. |
| 17.3 | C3 | As it rises, copper pads on the cartridge press into spring pins on the machine. Heaters, motor and sensors connect in one move. | Pads press into spring pins. |
| 28.3 | C4 | No plugs, no cables to undo. Lever down, roll it out, roll the next one in. | No plugs. No cables. |
| end card | X1 | Rendered from the CAD. The real one is being built now. Follow the build. | mark + tenth |

## the-drive  (32 s)

| Time | Line | Says | On screen |
|---|---|---|---|
| 0.3 | D1 | Under each cartridge, one stepper motor turns a lead screw. | DRIVE One stepper. One lead screw. |
| 4.7 | D2 | Two guide rods keep the piston square as it moves. | GUIDE RODS Two per piston. |
| 11.3 | D3 | Every layer, the build piston steps down a tenth of a millimetre, and the feed piston rises to push up fresh powder. | LAYER 0.1 mm per step. |
| 22.1 | D4 | The build area is ninety-five millimetres square. | BUILD AREA 95 mm square. |
| end card | X1 | Rendered from the CAD. The real one is being built now. Follow the build. | mark + tenth |

## recoater  (31 s)

| Time | Line | Says | On screen |
|---|---|---|---|
| 0.3 | E1 | This is the recoater: one roller on two rails. | RECOATER One roller. Two rails. |
| 7.6 | E2 | It spins against its direction of travel, so it rolls the powder forward instead of packing it down. | COUNTER-ROTATING It rolls the powder forward. |
| 14.6 | E3 | One pass carries powder from the feed cartridge and leaves a layer a tenth of a millimetre thick over the build. | LAYER 0.1 mm per pass. |
| 21.1 | E4 | Then it parks out of the way, and the laser draws the next slice. | Park. Then the laser. |
| end card | X1 | Rendered from the CAD. The real one is being built now. Follow the build. | mark + tenth |

## explainer  (162 s)

| Time | Line | Says | On screen |
|---|---|---|---|
| 0.3 | Y1 | This is tenth, a desktop selective laser sintering printer. Here's how it works, part by part. | TENTH A desktop SLS printer. |
| 8.5 | L05 | Machines that do this cost tens of thousands of dollars. Tenth is being designed from scratch to cost a fraction of that. | DESKTOP SLS A fraction of the cost. |
| 17.0 | L10 | Here's how selective laser sintering works. One: a roller lays down a tenth of a millimetre of powder. | 1 · SPREAD A roller lays 0.1 mm of powder. |
| 24.2 | L11 | Two: the laser traces the layer, fusing only where the part is. | 2 · SINTER The laser traces the layer. |
| 31.2 | L12 | Three: the build piston steps down by one layer. | 3 · DROP The build piston steps down 0.1 mm. |
| 36.1 | L13 | Four: repeat, hundreds of times. | 4 · REPEAT Hundreds of times. |
| 40.0 | L14 | Five: dig the finished part out of the powder. No supports needed. | 5 · DIG OUT No supports needed. |
| 45.8 | H1 | Before the laser fires, the powder has to be hot. | HEAT The powder starts hot. |
| 49.8 | H2 | Heater pads on the cartridge walls bring it to between a hundred and fifty and a hundred and eighty degrees, just under the melting point of nylon. | BED TEMPERATURE 150–180 °C |
| 59.5 | H3 | Every heater runs on twenty-four volts, and each cartridge has its own temperature sensors and a thermal cutoff. | 24 V Every heater runs on 24 V. Sensors on every cartridge. |
| 66.0 | H4 | So the laser only adds the last few degrees, and the part doesn't curl as it cools. | WHY The laser adds the last few degrees. |
| 72.1 | C1 | There are two powder cartridges. The feed cartridge holds fresh powder. The build cartridge is where the part grows. | TWO CARTRIDGES Feed and build. |
| 80.5 | C2 | Each one rolls in on rollers. Lift the lever, and a cam raises it five millimetres into place. | Roll in. Lever up. |
| 89.0 | C3 | As it rises, copper pads on the cartridge press into spring pins on the machine. Heaters, motor and sensors connect in one move. | Pads press into spring pins. |
| 100.0 | C4 | No plugs, no cables to undo. Lever down, roll it out, roll the next one in. | No plugs. No cables. |
| 108.4 | D1 | Under each cartridge, one stepper motor turns a lead screw. | DRIVE One stepper. One lead screw. |
| 112.7 | D3 | Every layer, the build piston steps down a tenth of a millimetre, and the feed piston rises to push up fresh powder. | LAYER 0.1 mm per step. |
| 123.5 | D4 | The build area is ninety-five millimetres square. | BUILD AREA 95 mm square. |
| 128.5 | E1 | This is the recoater: one roller on two rails. | RECOATER One roller. Two rails. |
| 135.7 | E3 | One pass carries powder from the feed cartridge and leaves a layer a tenth of a millimetre thick over the build. | LAYER 0.1 mm per pass. |
| 142.2 | E4 | Then it parks out of the way, and the laser draws the next slice. | Park. Then the laser. |
| 146.5 | M5 | The laser doesn't move. Two mirrors steer the beam across the powder. | GALVO The laser doesn't move. Two mirrors do. |
| 151.8 | L06 | It's being built now, in the open. Follow the build. | Built in the open. |
| end card | X1 | Rendered from the CAD. The real one is being built now. Follow the build. | mark + tenth |

