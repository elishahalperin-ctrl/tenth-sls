# Clip audit brief (shared by the 3 audit agents)

Project: tenth, a student-built desktop SLS 3D printer (laser fuses nylon powder, 0.1 mm layers, 95 mm square build area,
150-180 C bed, two powder cartridges: feed + build). All clips are Blender renders of the CAD, 30 fps, no audio.
Clips: <repo>/tenth_media/clips/bed/bed_<shot>_1x1.mp4 (1080x1080, the full square render).
ffmpeg: <repo>/launch/.tools/ffmpeg   (no ffprobe; use `ffmpeg -i f` and read stderr for Duration)

THE CURRENT DESIGN (2026-11-25) - renders may be OUT OF DATE against it:
- Cartridges connect by SPRING CONTACTS: a pad board on the cartridge presses up into spring pins on the machine when a
  cam lever is lifted. NO plugs, NO GX12 / GX16 round screw connectors, NO cables to unplug. A cartridge ROLLS IN/OUT
  horizontally on rollers (lever down), then the lever lifts it 5 mm into place. It does NOT lift vertically out of the deck.
- All heaters are 24 V (any visible "120V"/"110V"/"AC" label text on a heater pad is wrong).
- Bin plates (bottom plate, piston base) are G10/FR4 sheet (greenish-yellow glass-epoxy look is fine).
- Laser: a fixed laser + galvo (two mirrors steer the beam). There is NO moving X/Y laser gantry/carriage over the bed.
  (Vertical Z pistons on guide rods with a lead screw are correct; the recoater roller on two rails is correct.)
- Kept off camera (flag if shown): exact optics layout (galvo/mirror internals, beam path between mirrors), the control
  board/electronics, readable supplier/brand labels, and the INSIDE of the powder bins (section cuts, cutaways,
  exploded views that reveal the piston internals).

YOUR JOB for each shot in your list:
1. Get the duration, then extract ~8 evenly spaced frames (e.g. `ffmpeg -ss T -i clip -frames:v 1 -vf scale=540:-1 out.jpg`,
   or one tile sheet with `fps=8/DUR,scale=360:-1,tile=4x2`). Put frames in /private/tmp/... or your scratchpad, NOT in the project.
   Zoom into a frame at full res if a detail (label text, connector) needs checking.
2. LOOK at the frames (Read the jpg). Write, for each shot:
   - `shot` | `dur` | what it shows over time, with time ranges (e.g. "0-2.5 s camera orbits closed bin; 2.5-5 s piston rises")
   - FLAGS: any of: PLUG (round GX12/GX16 connector, socket, or plug visible - say when and how prominent),
     LIFT_OUT (cartridge lifts vertically), HEATER_LABEL (readable text on pads - quote it), GANTRY (moving laser head),
     INSIDE (bin interior/section/explode), OPTICS (galvo internals/beam between mirrors), BRAND (readable supplier label),
     ELECTRONICS (control board), BROKEN (black/blank/blown frames, intersections, weak framing).
   - CLEAN RANGE: the time range (s) that is safe to use if part of the clip is flagged, or "none".
   - USE FOR: what narration it could honestly illustrate (e.g. "the roller spreads a layer", "heater pads warm the walls").
   - QUALITY: good / ok / weak.
3. Write your results as a markdown table + notes to the output file named in your task. Be factual and specific; don't guess
   what you can't see. Keep it under ~250 lines. Don't edit anything else in the project.
