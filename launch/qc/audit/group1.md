# Clip audit, group 1 (22 shots)

Method: duration from ffmpeg, then 8-frame tile sheet per clip, denser (2-4 fps) sheets and full-res crops where a detail mattered.
Tile frame i sits at roughly (i+0.5)*dur/8. All clips 1080x1080, 30 fps.

## Summary table

| shot | dur | flags | clean range | quality |
|---|---|---|---|---|
| bin_assembly | 11.0 | INSIDE (mild, 0.5-5 s) | 5.5-11 | ok |
| bin_explode | 6.0 | INSIDE (0-4.5 s, exploded view) | 4.5-6 (subject small) | weak |
| bin_orbit | 5.0 | PLUG (minor, base sockets + cable loop) | 0-5 if base cropped or ignored | good |
| bin_orbit_hero | 5.0 | same as bin_orbit (visually identical, PSNR 44.5 dB) | same | good (duplicate) |
| bin_section_stroke | 8.0 | INSIDE (whole clip, wall cut away) | none | ok |
| carriage_macro | 5.0 | none (blurred coloured wires at top edge ~4.5-5 s) | 0-4.3 | ok |
| cartridge_out | 8.0 | PLUG (prominent 0-4 s, small 4-8 s), wrong removal mechanics | none as-is; 4.5-8 cropped to top ~65% | ok |
| cartridge_out_rev_in | 8.0 | PLUG (small 2.5-5 s, prominent 5-8 s), no insertion shown | 0-2 | weak |
| corner_macro | 5.0 | none | 0-5 | good |
| deck_flyover | 6.0 | none | 0-6 | good |
| deck_push | 5.0 | none | 0-5 | good |
| deck_recoat | 6.0 | none | 0-6 | good |
| deck_recoat_hero | 6.0 | none (near-duplicate of deck_recoat, PSNR 29.9 dB) | 0-6 | good |
| deck_under | 6.0 | PLUG (minor, small round plugs on base plates) | 0-6 (plugs tiny) | ok |
| deck_under_heat | 6.0 | PLUG (minor, same as deck_under) | 0-6 | good |
| down_bore | 6.0 | INSIDE (mild, empty bin seen through top opening 2-6 s) | 0-1.5 | ok |
| dust_plate | 8.0 | BROKEN as a standalone shot (black frame + particles, mean luma 2.3/255) | n/a (overlay only) | weak |
| feed_heat | 5.0 | none (pad labels blank) | 0-5 | good |
| feed_orbit | 5.0 | PLUG (minor, base connectors + cable loop) | 0-5 (plugs small) | good |
| guiderod_slide | 6.0 | none | 0-6 | ok |
| gx12_macro | 6.0 | PLUG (whole clip, hero subject) | none | good render, unusable |
| harness_conn | 5.0 | PLUG (whole clip, hero subject) | none | ok render, unusable |

## Priority shots

### cartridge_out (8.0 s): rolls out sideways, does not lift, but it unplugs two round connectors
- 0-1.2 s: low camera under the machine looking at the two Z-column base plates. Two black cables come up from the floor and plug into round sockets on the RIGHT column's base.
- 1.2-2.5 s: the two round cylindrical plugs pull down out of the base and drop onto the floor. This is an unplugging action shown in the centre of frame. PLUG, prominent.
- 2.5-4 s: camera rises and pulls back. Both cartridges are seen hanging under the deck plate. The unplugged plugs stand on the floor in the foreground.
- 4-8 s: the RIGHT cartridge moves HORIZONTALLY to the right, out from under the deck, together with its whole Z column (motor, lead screw, guide rods, base). It ends about one cartridge-width clear, with its top slightly below deck level. There is no vertical lift out of the deck. No rollers or cam lever are visible. The plugs stay on the floor (small, lower left), and from 7-8 s two lit round panel sockets show on the moving column's base.
- Against the design: spring contacts mean no plugs and no cables to unplug, so the whole 0-4 s action is wrong. The horizontal slide is roughly right, but it shows no rollers, no lever and no 5 mm drop.
- CLEAN RANGE: none as-is. 4.5-8 s works only if cropped to the top ~65% of the frame (cut below y~700 px), which hides the floor plugs and base sockets.
- USE FOR: (cropped 4.5-8 s only) "the cartridge slides out of the machine".

### cartridge_out_rev_in (8.0 s): not an insertion shot
- This is not a reverse of cartridge_out. The cartridge never moves, and the plugs never reconnect.
- 0-4 s: wide view from slightly above. Both cartridges are in place under the deck and the camera drifts in and down. From ~2.5 s the two unplugged round plugs are visible on the floor (small, lower centre).
- 4-6 s: camera descends towards floor level. The plugs grow larger in the foreground, and the round sockets on the right base are visible (~4.5 s).
- 6-8 s: camera is near the floor, ending on the left column's carriage/lead screw with the two disconnected round plugs standing upright in the foreground. PLUG, prominent. The right column has panned out of frame.
- Inconsistent state: the cartridge is "in" while its plugs lie disconnected.
- CLEAN RANGE: 0-2 s (only a faint cable on the floor at the lower left).
- USE FOR: 0-2 s "both cartridges seated under the deck". Do not use it to show insertion.

### gx12_macro (6.0 s): the whole clip is GX12 connectors
- 0-6 s: slow macro push/tilt under a Z base bracket. Two knurled-nut round GX12 connectors are mounted through the bracket with cables going up, and one cable is looped. Below them is a small rectangular JST-style connector with visible red/green/blue wires (clear at ~3 s).
- FLAGS: PLUG for the whole clip as the hero subject. A small wire-to-board connector also shows (borderline ELECTRONICS).
- CLEAN RANGE: none. Pull it from the edit.

### harness_conn (5.0 s): the whole clip is round plugs
- 0-5 s: slow lateral drift across a Z base plate with the lead screw behind it. Two black round cable plugs with silver collars stand up from a bracket (GX12-style), one cable is looped, and a small white rectangular connector and a lit bar sit below.
- FLAGS: PLUG for the whole clip as the hero subject.
- CLEAN RANGE: none. Pull it from the edit.

## Other shots

**bin_assembly (11.0 s).** 0-0.5 s black. 0.5-3 s: bottom plate (bright white/silver, not the greenish G10 look), a small plate/bracket on it, and walls flying in. 3-5 s: open-top box seen from above (empty interior), guide rods and top frame drop on. 5-6.5 s: heater pads fly onto the walls. 6.5-8 s: threaded rods. 8-10.5 s: the Z drive below builds up (bearing block, lead screw, base plate, motor). 10.5-11 s: complete column. Pad labels are blank white rectangles. FLAGS: INSIDE (mild): this is an assembly-style explode, and the empty interior and inner plate are visible 0.5-5 s. CLEAN: 5.5-11 s. USE FOR: "every part is designed to be built by hand", "heater pads wrap the walls". QUALITY: ok (subject small, lots of black).

**bin_explode (6.0 s).** 0-3 s: fully exploded bin with walls, heater pads, top frame, guide rods, piston plate, bottom plate, Z carriage, base and motor stacked vertically. 3-4.5 s: parts collapse together. 4.5-6 s: assembled column, small in frame. FLAGS: INSIDE 0-4.5 s (an exploded view that reveals the piston). CLEAN: 4.5-6 s. USE FOR: assembled cartridge only. QUALITY: weak.

**bin_orbit (5.0 s).** Slow orbit of one complete cartridge column against a dark blue floor. The heater pad has a blank white label rectangle (no text). On the base plate (lower left) there are two round panel connectors with lit rings and a looped black cable, small but recognisable when the light catches them (clearest 0-2.5 s). FLAGS: PLUG (minor). CLEAN: 0-5 s if the base is cropped (bottom ~25%), otherwise accept as minor. USE FOR: "each cartridge is a self-contained unit", "heater pads warm the walls". QUALITY: good.

**bin_orbit_hero (5.0 s).** Visually identical to bin_orbit (different file, PSNR 44.5 dB). Same flags and use. Keep one.

**bin_section_stroke (8.0 s).** Front-on view of a cartridge with the front wall cut away. The piston plate and guide rods inside travel down 0-4 s and back up 4-8 s, with glowing inner walls. FLAGS: INSIDE (whole clip, section view of the piston). CLEAN: none. QUALITY: ok.

**carriage_macro (5.0 s).** Macro of the Z carriage's linear bearing on its guide rod beside the lead screw and brass nut. 0-2 s: the base plate clamp is in view below, then the carriage rises/the camera follows. Shallow focus. At ~4.5-5 s there are blurred red/blue/yellow coloured shapes at the top edge (out-of-focus wires, unreadable). FLAGS: none (the Z axis is correct). CLEAN: 0-4.3 s. USE FOR: "a lead screw drives each piston in 0.1 mm steps". QUALITY: ok (dark). This is a near-duplicate of guiderod_slide.

**corner_macro (5.0 s).** Slow lateral slide along the bottom corner of a bin: wall, red edge seal, bottom-plate edge, threaded rod with nut, and a white heater lead looping under. No text. FLAGS: none. CLEAN: 0-5 s. USE FOR: build-quality / "sealed heated walls" detail. QUALITY: good.

**deck_flyover (6.0 s).** Top-down swooping flyover of the deck plate: two flush gray powder surfaces (feed + build), an overflow slot, and the two recoater rails with end blocks and the roller bar parked at one end. FLAGS: none (no laser gantry). CLEAN: 0-6 s. USE FOR: "two beds side by side, one feeds and one builds", "the recoater rides two rails". QUALITY: good.

**deck_push (5.0 s).** Camera pushes in from the front on a black deck plate with two gray powder squares and the overflow slot. The bins and Z columns below are visible early (0-2 s) and slide out of frame as the push continues to the build square. FLAGS: none (base plates far and dark). CLEAN: 0-5 s. USE FOR: "the build area is 95 mm square", intro to the bed. QUALITY: good.

**deck_recoat (6.0 s).** Three-quarter view from above of the deck with bins below. The recoater roller (spanning between the two rails, with blocks on each rail) travels from the feed side across to the build side, 0-6 s, while the camera drifts. Powder surfaces stay visually unchanged (no visible powder wave). FLAGS: none. CLEAN: 0-6 s. USE FOR: "the roller spreads a fresh 0.1 mm layer". QUALITY: good.

**deck_recoat_hero (6.0 s).** Same move as deck_recoat with small lighting/material differences (red heater leads more visible on the bins). FLAGS: none. CLEAN: 0-6 s. Keep one.

**deck_under (6.0 s).** Low-angle orbit under the deck showing both cartridges hanging with their Z columns. On each base plate there are small upright round connector bodies with cables (seen at 5.5 s in a crop), tiny in the full frame. FLAGS: PLUG (minor). CLEAN: 0-6 s (acceptable), or crop the bottom ~20%. USE FOR: "two pistons move in opposite directions", machine architecture. QUALITY: ok (bins a little washed out).

**deck_under_heat (6.0 s).** Same camera move as deck_under. The heater pads go from dull red to glowing orange/white and the deck underside picks up warm light. Same small base plugs. FLAGS: PLUG (minor). CLEAN: 0-6 s. USE FOR: "heaters bring the powder to 150-180 C", "the bed warms up". QUALITY: good.

**down_bore (6.0 s).** Top-down view into one bin through its red top frame. 0-1.5 s: flush gray powder surface. 1.5-6 s: the surface drops deep into the bin, leaving the empty metal walls and corner rods visible, ending on a deep empty box. FLAGS: INSIDE (mild: not a cutaway, but it shows the empty bin interior and the bin "emptying" far beyond one layer). CLEAN: 0-1.5 s. USE FOR: 0-1.5 s "the build surface"; a short 1.5-2.5 s piece could read as "the piston drops one layer" only if trimmed hard. QUALITY: ok.

**dust_plate (8.0 s).** Almost entirely black (mean luma ~2.3/255) with floating bokeh dust particles drifting. No machine is visible. FLAGS: BROKEN as a standalone shot. It is only usable as a screen/add overlay. CLEAN: n/a. USE FOR: atmosphere overlay over a powder shot. QUALITY: weak alone.

**feed_heat (5.0 s).** Slow orbit of the feed cartridge (top half). The heater pads ramp from dull brick-red to bright glowing peach. The pad label rectangles are blank (no text), and there is a small blank yellow tab on the side wall. FLAGS: none. CLEAN: 0-5 s. USE FOR: "heater pads warm the walls". QUALITY: good.

**feed_orbit (5.0 s).** Slow orbit of the feed cartridge column (with open top showing the powder). Blank pad labels. The base plate has two small round connectors with a cable loop (lower left of base, small). FLAGS: PLUG (minor). CLEAN: 0-5 s (plugs small), or crop the bottom ~20%. USE FOR: "the feed cartridge holds fresh powder". QUALITY: good.

**guiderod_slide (6.0 s).** Macro of the linear bearing sliding on its guide rod with the lead screw behind it. 0-1.5 s: the base plate clamp is visible, then the camera holds on the bearing. Dark, shallow focus. FLAGS: none. CLEAN: 0-6 s. USE FOR: "guide rods keep the piston square". QUALITY: ok (dark, near-duplicate of carriage_macro).

## Notes
- No HEATER_LABEL problems: every heater pad label in this group is a blank white rectangle with no readable text.
- No GANTRY, OPTICS or BRAND in any clip of this group. The only horizontal carriage is the recoater roller on its two rails, which is correct.
- Recurring problem: the Z-column base plates carry round GX12-style sockets and cable loops in every full-column shot (bin_orbit, feed_orbit, deck_under, cartridge_out). They are minor at orbit scale but are the hero subject in gx12_macro and harness_conn.
- Duplicates: bin_orbit = bin_orbit_hero; deck_recoat is near-identical to deck_recoat_hero; carriage_macro is close to guiderod_slide.
- Bottom plate in bin_assembly renders bright white/silver rather than the G10 greenish look (not wrong per the brief, just doesn't match).
- No clip here shows the new spring-contact / cam-lever / roller insertion. That needs a new render.
