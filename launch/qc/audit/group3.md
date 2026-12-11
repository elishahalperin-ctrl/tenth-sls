# Clip audit, group 3 (35 shots)

Method: I took 8-frame tile sheets of every clip. For print_cycle and print_cycle_hero I also sampled at 2 fps and 5 fps, and I checked connectors, labels and the beam origin in full-res crops. Times are in seconds, accurate to about ±0.2 s.

## Summary table

| shot | dur | flags | clean range | quality |
|---|---|---|---|---|
| motor_macro | 5.0 | PLUG (minor: out-of-focus round panel connectors on the plate above; white rectangular JST plug on the motor, in focus) | none fully clean; 0-5 if JST plus blurred collars are acceptable | weak (soft focus, dark) |
| pad_apply | 7.0 | none (label patch is a blank white rectangle, no text) | 0-7 | ok |
| panel_macro | 6.0 | possible PLUG/ELECTRONICS: 5 round flush dark caps, a blank white block and a dark rectangle on a dark panel (could read as capped round connectors or switches) | 0-6 if accepted | weak (dark, no context) |
| part_grows | 10.53 | INSIDE (section-cut bin for the whole clip) | none | good render, unusable |
| part_rise | 7.0 | none | 0-7 | good |
| piston_rise | 5.0 | INSIDE (mild): you look down into the empty open bin pocket at 0-2 s, with a vertical rod visible in the corner | 2.5-5 (pocket filled to flush) | good |
| piston_stack | 5.0 | INSIDE (exploded piston layer stack, 0-3.2 s) | 3.3-5 (assembled plate only) | ok |
| powder_macro | 0.23 | BROKEN (7 frames only) | none | weak |
| print_cycle | 20.0 | GANTRY-LOOKING (see notes) | 0-20 if the overhead unit is accepted | good |
| print_cycle_hero | 20.0 | same as print_cycle (near-identical render, PSNR 41 dB vs print_cycle) | same | good |
| rail_block_macro | 6.0 | none | 0-6 | ok (shallow DOF, static) |
| recoat_macro | 6.0 | none | 0-6 | good |
| recoater_explode | 7.0 | none (recoater roller/end-block explode, not bin internals) | 0-7 | ok |
| rod_slide | 5.0 | none (amber tag at 3.1-5 s is blurred, no readable text) | 0-5 | ok |
| roller_headon | 6.0 | BROKEN (mild): 4.5-6 s is a defocused smear | 0-4.4 | ok |
| screw_macro | 5.0 | none | 0-5 | good |
| section_reveal | 6.0 | INSIDE from 2.6 s (walls cut away to show the piston plate and guide rods) | 0-2.5 | good |
| silhouette_turn | 5.0 | none | 0-5 | ok |
| sleeve_macro | 6.0 | PLUG (prominent, whole clip) | none | good render, unusable |
| thermal_deck | 7.0 | none | 0-7 | good |
| thermal_heat_up | 7.0 | none | 0-7 | good |
| thermal_section | 7.0 | INSIDE (false-colour cutaway that shows the piston and legs inside the bin, whole clip) | none | good render, unusable |
| tierod_macro | 6.0 | none (amber tag at 3.7-6 s, blurred, no readable text) | 0-6 | ok |
| top_down_layers | 5.6 | none | 0-5.6 | good |
| top_spin | 6.0 | none | 0-6 | ok |
| turn_build | 12.0 | PLUG (small): round panel connectors with cables on the bottom motor plate, visible on most of the orbit | 0-12 at normal viewing size | good |
| turn_deck | 12.0 | PLUG (tiny, at the bottom plates, barely visible) | 0-12 | good |
| turn_feed | 12.0 | PLUG (small, same as turn_build) | 0-12 at normal size | good |
| turn_twin | 12.0 | PLUG (small, bottom plates) | 0-12 at normal size | good |
| twin_bins | 6.0 | PLUG (very small, bottom plates) | 0-6 | good |
| twin_bins_hero | 6.0 | same as twin_bins (near-identical, PSNR 42.5 dB) | 0-6 | good |
| wiper_dolly | 7.0 | INSIDE (section-cut bin interior, piston plate and walls, whole clip) | none | ok render, unusable |
| wire_trace | 9.0 | PLUG (ends on a round panel connector, prominent from about 6.5 s to the end) | 0-5.5 | good |
| worm_eye | 6.0 | PLUG (probable): a black knurled round connector shell is prominent in the foreground the whole clip, with a JST plug below it | none | ok |

## Priority questions

### print_cycle / print_cycle_hero: laser source and phase timing
- **Laser source.** The beam comes from a **fixed point**: a small bracket just under the front edge of the overhead plate, above the far end of the build bin. In full-res crops (2.3-4.1 s) the top of the beam stays put while its angle tilts to follow the spot, which is galvo-like. The beam is clearly tilted at 13.5 s and 18.5 s. Nothing on the overhead unit translates during the clip.
- **Gantry risk.** The overhead unit looks like a gantry even though it never moves. It is a black plate sitting on **two long aluminium linear rails**, carrying two stepper/servo-like boxes and a vertical cylindrical module (a laser module plus a box). A viewer could read it as an X/Y carriage. The galvo internals and the beam between mirrors are not shown, so it is not an OPTICS flag. If narration says "fixed laser + galvo", this hardware contradicts it visually, and the beam-on frames are the most convincing part.
- **Cycle.** The cycle repeats every 5.0 s, 4 times. The roller and the beam never run at the same time: the beam fires only while the roller is parked at the far end.

| phase | cycle 1 | cycle 2 | cycle 3 | cycle 4 |
|---|---|---|---|---|
| idle, roller parked at near/feed end | 0-0.8 | 5.0-5.8 | 10.0-10.8 | 15.0-15.8 |
| recoat pass (near/feed end to far end, across both bins) | 0.8-2.1 | 5.8-7.1 | 10.8-12.1 | 15.8-17.1 |
| roller parked at far end, no beam | 2.1-2.3 | 7.1-7.3 | 12.1-12.3 | 17.1-17.3 |
| beam fires, scanning the build-bin patch (orange glow) | 2.3-3.9 | 7.3-8.9 | 12.3-13.9 | 17.3-18.9 |
| roller return pass (far end back to near end, over both bins); the patch cools to dull red | 4.0-4.9 | 9.0-9.9 | 14.0-14.9 | 19.0-20.0 |

- The next recoat covers the fused patch with fresh grey powder (the patch is gone by about 7.0 s, 12.0 s and 17.0 s).
- **Piston drop.** I could not see one at this framing. The bin surfaces stay flush with the deck, and the pistons below the deck do not visibly move. Don't narrate "the piston drops" over this clip.
- **Lighting.** The camera orbits in a slow arc: high 3/4 view at 0-7 s, descending to near front-on by 15-20 s. The deck goes from bright over-lit white (0-9 s) to dark (14-20 s).

### wire_trace: does it end on a round connector?
- **Yes.** At 0-4.5 s it follows a red heater wire down the bin wall, through clips, to under the bottom plate. At 5.6-6.5 s it descends past the lead screw and guide rods with a black cable in the foreground. From about **6.5 s to the end (9.0 s)** it settles on the motor plate: a black cable with a metal strain-relief collar feeding a **round panel-mount connector** through the plate, with a nut underneath. The connector is centred in frame and in focus. A white rectangular JST plug on the motor is also visible below it.
- Clean range: 0-5.5 s.

### sleeve_macro: does it end on a round connector?
- **Yes, for the entire clip (0-6 s).** It is a macro of round panel-mount connectors: a metal collar above the plate, the body and nut below. There is a cable loop on the left and a white JST plug in the lower right. It is in focus from about 1.5 s onward.
- Clean range: none.

### motor_macro: is a plug visible?
- **Yes, both kinds.** A white rectangular JST plug with coloured wires sits on the stepper body for the whole clip; it is the brightest object in frame. The round collars on the plate above (the same round panel connectors as in sleeve_macro) are visible at 0-5 s but out of focus. A cable loop is in the foreground.
- Clip is soft and dark overall.

### pad_apply: is there label text?
- **No.** Orange heater pads fly in from both sides at 0-2.6 s and settle onto the bin walls; the camera orbits at 2.6-7 s. Each pad has a small **blank white rectangle**; a full-res zoom shows no text. A small amber tag (top-right corner) is also blank.
- The bin walls render semi-transparent/frosted at 0-0.9 s, then become opaque metal. There is no HEATER_LABEL issue.

### part_grows / section_reveal / thermal_section: is the bin interior shown?
- **part_grows: yes, the whole clip.** The front wall is cut away, and the part (tan/orange) grows inside the white powder cake above the piston plate and its legs.
- **section_reveal: yes, from 2.6 s.** At 0-2.5 s you see the closed bin exterior with a heater pad, lead screw and rods. At 2.6-2.8 s the walls go transparent or cut away. From 2.8-6 s the interior is shown: piston plate, piston legs and guide rods inside the bin.
- **thermal_section: yes, the whole clip.** It is a false-colour (purple to yellow/white) heat-up of a bin cut open. The piston and legs inside are clearly visible as arches at mid-height.

## Notes on other shots (what each shows / USE FOR)
- **part_rise:** a gear-like tan part rises out of a white powder sheet on the bin top plate (0-7 s), with a slow orbit. Use for: "the finished part comes up out of the powder cake". Exterior only, OK.
- **piston_rise:** close-up of the empty bin opening in the deck; the floor/powder rises to flush by about 3.7 s. Use for: "the feed piston pushes powder up". Use 2.5-5 s to avoid the dark empty pocket and the visible rod.
- **piston_stack:** an exploded stack (top plate, red heater layer, frame, insulation block, base plate, round feet) collapses together at 0-3.2 s. This counts as an exploded view of the piston, so only 3.3-5 s (the assembled plate) is safe.
- **powder_macro:** 0.23 s long. It is a macro of a powder ridge and unusable as a clip; it could serve as a still frame at most.
- **rail_block_macro:** a shallow-DOF macro of the black roller end block with cap screws, with slight drift. Use for: "a roller rides on two rails".
- **recoat_macro:** the roller carriage end block travels along the deck rail at 0-6 s, passing the bins, and the far end block appears at 4.5-6 s. Use for: "the roller sweeps a fresh layer".
- **recoater_explode:** the roller assembly (end blocks, roller, shaft, bearings) explodes at 0.9-4.4 s and reassembles by 6.1 s. It is not bin internals, so OK. Use for: "a simple roller recoater".
- **roller_headon:** a low, deck-level view as the roller approaches the camera at 0-4.4 s. It goes out of focus at 4.5-6 s.
- **rod_slide / tierod_macro:** macros sliding along a threaded tie-rod at the bin corner, past heater pads (blank white patches) and a blurred amber tag on a guide rod. Use for: "threaded rods clamp the bin".
- **screw_macro:** a brass lead nut on the lead screw, at the piston carriage between guide rods. Use for: "a lead screw drives the piston".
- **silhouette_turn:** a rim-lit/x-ray-style orbit of one cartridge (box and drive below). Use for a stylised intro.
- **thermal_deck:** a false-colour view under the deck of both cartridges heating from purple to white at 0-7 s; exterior only. Use for: "both bins warm up".
- **thermal_heat_up:** the same treatment on a single cartridge, exterior only. Use for: "heater pads warm the walls".
- **top_down_layers:** top-down on the powder square in the build bin; the roller enters at 3.0 s and crosses to 5.6 s. Use for: "a fresh 0.1 mm layer".
- **top_spin:** top-down of the deck plate with the two bin openings, slowly rotating. Use for: "two bins, feed and build".
- **turn_build / turn_feed:** a 12 s full orbit of one cartridge with the lighting changing. The small round connectors on the bottom motor plate are visible on most of the orbit (clearest at 0, 6 and 10.5 s). There is no lift or roll motion. Use for a cartridge overview. If tight on the lower third, crop or grade it down.
- **turn_deck:** a 12 s orbit of the deck with both cartridges hanging below. There is no overhead laser unit in this shot. Use for: "the deck holds two cartridges".
- **turn_twin / twin_bins / twin_bins_hero:** both cartridges free-standing without the deck. turn_twin is a 12 s orbit; twin_bins and twin_bins_hero are a slow 6 s push-in and are near-identical to each other. The bin tops are open but show only the rim. Small round connectors at the bottom plates.
- **wiper_dolly:** a dolly up the inside of a section-cut bin (walls, piston plate, legs). Interior for the whole clip, so it is unusable under the current rules.
- **worm_eye:** looking up at the cartridge underside, slowly rotating. It shows the motor plate, the stepper, a black knurled round connector shell (foreground left) and a JST plug. That reads as a round plug, so I'd avoid it.

## Cross-cutting
- No LIFT_OUT, HEATER_LABEL, BRAND, OPTICS (galvo internals or beam between mirrors) or control-board ELECTRONICS in this group, except the ambiguous panel_macro.
- Round panel-mount connectors are modelled on every cartridge's bottom motor plate, so they appear in every cartridge orbit. They are small in the wide shots and the subject of the frame in wire_trace (end), sleeve_macro, worm_eye and motor_macro.
- The two "_hero" variants are re-renders that are visually identical to their base shots; there is no new content in either.
