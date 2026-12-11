# Clip audit - group 2 (bed_*_1x1.mp4, 1080x1080, 30 fps)

Method: 8 evenly spaced frames per clip as a tile sheet, plus full-res crops wherever a label, connector or panel detail needed checking.
Frames are in the session scratchpad (not in the project).

Side note: each `*_hero` clip is close to identical to its base clip (PSNR 37-46 dB against base: head_scan, heat_up, laser_ignite,
light_sweep, low_crane). They look like the same render with a slightly different grade or encode, so the flags for the base clip apply to both.
`machine_night_slow` is `machine_night` stretched to 2x length (14 s vs 7 s), same content.

## Summary table

| shot | dur | what it shows | FLAGS | CLEAN RANGE | USE FOR | QUALITY |
|---|---|---|---|---|---|---|
| harness_isolate | 8.0 s | 0-1.5 s low angle on underside of one bin: bottom plate, guide rods, lead screw, Z motor, sub-plate with **two round panel connectors with hex nuts and cables plugged in**, lit with a bright rim. 1.5-5.5 s bin and frame fade out, leaving only the red/white wire harness floating, with the connector box still at the bottom (small). 5.5-8 s bin fades back in; connector box half hidden at the left edge of the plate. | **PLUG** (prominent 0-1.5 s, small but visible 1.5-5.5 s, partial 5.5-8 s); BROKEN-ish (very dark, mostly empty frame 2-5.5 s) | none (plugs in every section). Upper half of 2-5 s (harness only) is usable if cropped. | "the wiring is routed along the bin" (crop only) | weak |
| harness_under | 5.0 s | Slow move under a bin: bottom plate, guide rods, lead screw, bearing blocks, coupler. A sub-plate under the bottom plate carries **two round connectors with silver nut rings** and cables, plus a small white JST-style plug on a lead. Visible the whole time, mid-size. | **PLUG** (whole clip, medium) | none | "Z axis: lead screw and guide rods drive the piston" (only if plugs are acceptable) | ok |
| harness_wall | 5.0 s | Close-up on the bin wall: red wire running down from a red cap, white cable clip, red edge trim, lead screw in the foreground, blurred bluish shapes below. Slight push and pan. | none seen | 0-5 s | "the heater leads are clipped along the wall" / "wiring is tidy" | ok |
| hatch_outline_macro | 8.0 s | Macro on the powder bed: a white-blue beam traces a gear-shaped outline that glows orange, then the beam moves to the centre (5-8 s). The beam angle shifts as it moves, which reads as steering, not a moving head. Blurred white machine in the background. | none | 0-8 s | "the laser traces each layer's outline" / "fuses powder where the part is" | good |
| head_scan | 6.0 s | Orbit around the laser/optics plate above the bed: laser module, beam expander and lens tubes, a galvo box with a vertical cylinder (motor) on top, all on a plate that sits on two aluminium extrusions. The beam comes down to the build area and the spot moves across it. The head does **not** move along the rails (plate-to-rail position is constant; only the camera moves), but the extrusions under the plate could be read as gantry rails. | **OPTICS** (full optics bench layout clearly shown, 0-6 s); possible GANTRY misreading (static plate on rails) | none by brief (optics layout shown throughout) | "a fixed laser steers the beam" (only if the optics layout may be shown) | good |
| head_scan_hero | 6.0 s | Same as head_scan (near-identical frames). | **OPTICS**; possible GANTRY misreading | none | same as head_scan | good |
| heat_up | 5.0 s | Slow push in on a closed bin (steel walls, white top frame). The heater pads go dark red, then orange, then bright pink-white glow (0-2.5 s) and stay lit (2.5-5 s). Amber Kapton patch with lead, red wiring at the bottom corners. The pad label is a **blank white rectangle**: no text, even at full res. | none (HEATER_LABEL: label blank, no readable text) | 0-5 s | "heater pads warm the bin walls" / "the chamber heats to 150-180 C" | good |
| heat_up_hero | 5.0 s | Same as heat_up (near-identical frames). | none | 0-5 s | same as heat_up | good |
| heater_pad_macro | 6.0 s | Macro along the bin wall: amber Kapton patch with a rod, the heater pad with a white label, glowing from dark red (0 s) through orange to light salmon (4-6 s). Shallow focus, camera tracks right. Full-res crops at 0, 2.5, 4.5 and 5.9 s: the label is a **plain white/grey rectangle with no text**. No "120V"/"110V"/"AC" anywhere. | none (HEATER_LABEL: label blank) | 0-6 s | "silicone heater pads glow as they heat" | good |
| hepa_macro | 6.0 s | Very dark slow push on a louvred box (HEPA/filter housing) on the back panel of the enclosure. Navy-on-black, low contrast. | BROKEN-ish (very dark, little to read) | 0-6 s (no content flags) | "filtered exhaust / HEPA filter" | weak |
| kapton_macro | 5.0 s | Very shallow-focus macro: amber Kapton patch (with a small dark sensor) on the steel wall, rod in front, heater pad with a blank white label below. Slow drift. | none | 0-5 s | "a thermistor taped to the wall reads the temperature" | ok |
| laser_ignite | 5.0 s | Low macro on the powder surface: 0-1.2 s a small orange spot, 1.2 s a white-blue beam strikes with an orange flare, 1.9-5 s the beam drags a glowing orange line across the bed, with a flare at the spot at the end. Beam tilts as it moves. | none | 0-5 s | "the laser fires and melts a line of nylon" | good |
| laser_ignite_hero | 5.0 s | Same as laser_ignite (near-identical). | none | 0-5 s | same | good |
| light_sweep | 6.0 s | One bin assembly standing alone (bin with red heater pad, bottom plate, pistons/rods, lead screw, Z motor). A light sweeps across: dark at 0 s, bright white top/walls at 1.5-2.25 s, then a floor spotlight. On the left of the base sub-plate, **a round connector with a nut and cable** is visible from about 0.75 s to the end (small but clear at full res). Pad label blank. | **PLUG** (small, 0.75-6 s) | 0-0.6 s only (nearly black) | "each cartridge is a self-contained heated bin" (if a small plug is acceptable) | ok |
| light_sweep_hero | 6.0 s | Same as light_sweep (near-identical). | **PLUG** (small, 0.75-6 s) | 0-0.6 s only | same | ok |
| low_crane | 5.0 s | Crane up a single bin assembly. 0-2 s starts under the bottom plate: pistons, guide rods, lead screw, and a sub-plate with **round connectors with nuts, cables, and a white JST-style plug**. 2-5 s rises to show the full bin with red heater pads and wiring, ending looking down into the open top frame (3.75-5 s). At 4.4 s full res, **the two round connectors are still clearly visible at the bottom**. | **PLUG** (0-2 s prominent, 2-5 s small but clear); minor: open top of the bin seen from above at 3.75-5 s (no section cut, just the empty opening) | none (plugs visible all through) | "Z stage lowers the piston layer by layer" | ok |
| low_crane_hero | 5.0 s | Same as low_crane (near-identical). | **PLUG** (whole clip) | none | same | ok |
| machine_door | 8.0 s | 0-1 s closed black enclosure: upper door with orange window (reflections only, no text), lower fascia with two small doors with vertical bar handles. About 1.5-2 s the upper door swings open. 2-8 s push in to the chamber: **optics bench on an upper shelf** (laser module, expander, galvo box with motor), vertical beam to the bed, recoater on two rods across the bed, the two bins with red heater pads seen through the gap below the bed. No GX16 row, no lever, no control board visible. | **OPTICS** (optics bench layout visible, 2-8 s, medium); none on PLUG/lever | 0-1.5 s (closed machine) | "open the door to the build chamber" (0-2 s); "inside: laser above, powder bed below" (2-8 s if optics may be shown) | good |
| machine_hero | 8.0 s | Slow orbit of the closed black enclosure: orange window (only faint interior reflections and a beam line inside, no text), handle on the right edge, lower fascia with two small hinged-looking doors with bar handles (cartridge bays). No connector row, no lever. | none | 0-8 s | "this is tenth" / "a desktop SLS printer" / "two cartridges load from the front" (doors only, no mechanism) | good |
| machine_night | 7.0 s | Almost all black; only the orange window glows, brightening from dim to vivid orange (0-3 s) and holding. The interior shows through: optics shapes and a slanted beam line. Slow push. Machine edges barely visible. | none | 0-7 s | "it prints overnight" / "the window glows while it works" | ok |
| machine_night_slow | 14.0 s | machine_night at half speed. | none | 0-14 s | same, for a longer beat | ok |
| machine_turntable | 12.0 s | Full 360 turn of the closed enclosure. 0-1.5 s front (orange window, two fascia doors); 1.5-6.5 s right side: **a row of 5 small round parts plus a white rectangular part (switch/inlet) low on the side panel**. This reads as a panel connector row (GX16-like) and power inlet; small at full res. 3-9 s back: louvred HEPA box near the top. 9-12 s left side, then front again. | **PLUG?** (row of 5 round items on the side panel, about 1.2-6.5 s, small) | 0-1.2 s and 6.8-12 s | "a compact desktop footprint" / turntable reveal | good |
| machine_xray | 9.0 s | 0-~2.25 s closed enclosure (front three-quarter view, orange window, fascia doors). At about 2.25 s it **cuts** to the bare aluminium frame with all panels removed: optics bench on the top shelf with the beam, recoater rails over the bed, two bins with heater pads, pistons and lead screws below, with small connector boxes at the bottom of each Z stage (tiny, dark). At about 6.7 s it cuts back to the enclosure (side view), where **the same row of 5 round items plus white switch** is visible low on the side panel (6.7-9 s, small). | **OPTICS** (optics bench layout, 2.25-6.7 s, medium); PLUG (tiny connector boxes under the Z stages 2.25-6.7 s; side-panel round-item row 6.7-9 s) | 0-2.2 s | "what's inside the box: laser on top, powder bins below" (if the optics layout is OK) | good |

## Notes on the special checks

**Heater pad label text.** I checked heat_up at 0 s, heater_pad_macro at 0, 2.5, 4.5 and 5.9 s, and light_sweep at 2.25 s, all at full-res
crops, plus kapton_macro. Every label is a blank white/grey rectangle. **No text at all** (no "120V", "110V", "AC" or anything else),
so no HEATER_LABEL problem in this group.

**Round GX12/GX16 connectors on the harness shots.** Yes, and this is the main problem in this group. Every shot of a single bin from below shows a sub-plate
under the bin's bottom plate with **two round panel connectors (hex nut, collar, cable entering from above)** and a small white JST-style plug:
- harness_isolate: very prominent and rim-lit at 0-1.5 s, still in frame through 5.5 s, partial after.
- harness_under: whole clip, medium size.
- low_crane / low_crane_hero: prominent 0-2 s, still clear at the bottom of the frame at 4.4 s.
- light_sweep / light_sweep_hero: one connector at the left of the sub-plate, small, 0.75-6 s.
- machine_xray: tiny dark versions under each Z stage in the frameless section (2.25-6.7 s). Low prominence.
harness_wall, heat_up, heater_pad_macro and kapton_macro frame above the bottom plate and show no plugs.

**machine_* shots: GX16 row, lever/fascia, orange window.**
- Orange window: present in machine_hero, machine_door (0-1.5 s), machine_night (/slow), machine_turntable (front segments) and machine_xray (0-2.25 s). It shows only reflections or faint interior shapes. No readable text.
- Cartridge fascia: two small rectangular doors with vertical bar handles on the lower front, in machine_hero, machine_door, machine_turntable and machine_xray. **No cam lever and no roll-out mechanism is visible**, so nothing contradicts the spring-contact design, but nothing shows it either.
- Connector row: **machine_turntable (about 1.2-6.5 s) and machine_xray (6.7-9 s) show a row of 5 small round parts and a white rectangular switch/inlet low on the side panel.** At this size they read as a panel-mount circular connector row (GX16-style) and a power inlet. Prominence is low (small, dark), but they are recognisable at full res. No such row appears on the front.
- Electronics/control board: not seen in any machine_* shot.

**head_scan: gantry or galvo internals?** It shows no moving gantry. The optics plate stays fixed relative to its two aluminium extrusions while the camera orbits,
and the beam spot moves on the bed (consistent with galvo steering). However, it **does show the whole optics layout**: laser module, beam expander and lens tubes, and a
galvo box with a motor cylinder on top. That breaks "keep the exact optics layout off camera". The mirrors themselves and the beam between them are not visible
(enclosed in the box). The extrusions under the plate may look like gantry rails to a viewer. machine_door (2-8 s) and machine_xray (2.25-6.7 s)
show the same optics bench, smaller.

**Inside the bins.** No section cuts, cutaways or exploded views in this group. low_crane ends looking down into the open (empty) top of a bin. That is minor and not a
cutaway.
