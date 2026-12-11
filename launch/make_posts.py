#!/usr/bin/env python3
"""Tenth launch: post-ready social clips, built from the render masters.

Follows the Tenth design system (tenth_media/design_system/project/README.md):
dark ground, one laser-blue accent per frame, mono uppercase labels, display line in a grotesk, 72 px+ safe
margins, "stack" motion (text rises into place), the mark + lowercase wordmark on the end card, no hype copy.
Public posts avoid what the studio keeps off camera: exact optics layout (no head cutaways or mirror macros)
and the inside of the powder bins (no section views).

    python3 make_posts.py            all posts
    python3 make_posts.py P03 P10    just these
Output: ~/Tenth/launch/posts/<post>/<post>_<platform-format>.mp4 + cover PNGs.
"""
import os, re, sys, subprocess, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
TM = os.path.realpath(os.path.join(HERE, "..", "tenth_media"))
CLIPS = os.path.join(TM, "clips", "bed")
OUT = os.path.join(HERE, "posts"); TMP = os.path.join(HERE, ".build")
def _find_ff():
    """ffmpeg: $TENTH_FFMPEG, then launch/.tools/ffmpeg (a static build), then PATH, then the path render_bed.sh names"""
    import shutil
    for c in (os.environ.get("TENTH_FFMPEG"), os.path.join(HERE, ".tools", "ffmpeg"), shutil.which("ffmpeg")):
        if c and os.path.exists(c): return c
    return re.search(r"^FF=(.*)$", open(os.path.join(TM, "blender", "render_bed.sh")).read(), re.M).group(1).strip()
FF = _find_ff()
FPS = 30

# ---- brand tokens (dark theme) ----
GROUND = (11, 12, 15); INK = (242, 239, 232); MUTED = (139, 145, 156); LASER = (67, 83, 255); LASER_TXT = (141, 151, 255)
DISPLAY = ("/System/Library/Fonts/SFNS.ttf", b"Semibold")        # stand-in for Space Grotesk 600
LABEL = ("/System/Library/Fonts/SFNSMono.ttf", b"Medium")        # stand-in for JetBrains Mono
WORD = ("/System/Library/Fonts/SFNS.ttf", b"Bold")

def font(spec, size):
    f = ImageFont.truetype(spec[0], size)
    try: f.set_variation_by_name(spec[1])
    except Exception: pass
    return f

FORMATS = {   # W, H, text box (x0, x1, y_center of the text block), label
    "9x16": (1080, 1920, (100, 900, 1250)),     # Reels/TikTok/Shorts: clear of top 220 px, bottom 480 px, right buttons
    "4x5":  (1080, 1350, (90, 990, 1090)),
    "1x1":  (1080, 1080, (90, 990, 860)),
    "16x9": (1920, 1080, (140, 1780, 870)),
}

def tracked(draw, xy, text, fnt, fill, tracking):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += draw.textlength(ch, font=fnt) + tracking
    return x

def tracked_len(draw, text, fnt, tracking):
    return sum(draw.textlength(ch, font=fnt) + tracking for ch in text) - tracking

def wrap(draw, text, fnt, maxw):
    text = re.sub(r"(\d[\d.,–]*) (mm|°C|cm|m|s|%)", lambda m: m.group(1) + "\u00a0" + m.group(2), text)
    words, lines, cur = text.split(" "), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= maxw or not cur: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

def super_png(path, fmt, kicker, line):
    """full-frame transparent PNG: soft dark band, mono kicker in laser-text, display line in ink"""
    W, H, (x0, x1, yc) = FORMATS[fmt]
    S = min(W, H)
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    fk = font(LABEL, int(S * (0.03 if fmt == "9x16" else 0.026))); fl = font(DISPLAY, int(S * {"9x16": 0.074, "4x5": 0.066, "1x1": 0.062, "16x9": 0.058}[fmt]))
    parts = line.split("\n")
    if len(parts) > 1:                       # deliberate line breaks: shrink until each part fits on one row
        while fl.size > S * 0.045 and any(d.textlength(pt, font=fl) > x1 - x0 for pt in parts):
            fl = font(DISPLAY, int(fl.size * 0.94))
    lines = [l for part in parts for l in wrap(d, part, fl, x1 - x0)]
    lh = int(fl.size * 1.12); kh = int(fk.size * 1.9) if kicker else 0
    block = kh + lh * len(lines); top = yc - block // 2
    # band
    band = Image.new("L", (W, H), 0); bd = ImageDraw.Draw(band)
    bd.rectangle((0, top - int(S * 0.08), W, top + block + int(S * 0.08)), fill=200)
    band = band.filter(ImageFilter.GaussianBlur(S * 0.06))
    shade = Image.new("RGBA", (W, H), (*GROUND, 0)); shade.putalpha(band)
    img = Image.alpha_composite(img, shade); d = ImageDraw.Draw(img)
    cx = (x0 + x1) // 2
    if kicker:
        tr = fk.size * 0.14
        kw = tracked_len(d, kicker.upper(), fk, tr)
        tracked(d, (cx - kw / 2, top), kicker.upper(), fk, (*LASER_TXT, 255), tr)
    for i, ln in enumerate(lines):
        w = d.textlength(ln, font=fl)
        d.text((cx - w / 2 + 1, top + kh + i * lh + 3), ln, font=fl, fill=(0, 0, 0, 120))
        d.text((cx - w / 2, top + kh + i * lh), ln, font=fl, fill=(*INK, 255))
    img.save(path)

def mark(d, x, y, s):
    """the tenth mark: nine ink bars, a shorter laser bar on top with a bright dot (from tenth_mark_dark.svg)"""
    bh, gap, w = 6 * s, 2 * s, 80 * s
    for k in range(9):
        yy = y + (19 - 11) * s + k * (bh + gap)
        d.rounded_rectangle((x, yy, x + w, yy + bh), radius=3 * s, fill=(*INK, 255))
    d.rounded_rectangle((x, y, x + 52 * s, y + bh), radius=3 * s, fill=(*LASER, 255))
    cx, cy = x + 52 * s, y + 3 * s
    d.ellipse((cx - 5.5 * s, cy - 5.5 * s, cx + 5.5 * s, cy + 5.5 * s), fill=(*LASER, 64))
    d.ellipse((cx - 3.2 * s, cy - 3.2 * s, cx + 3.2 * s, cy + 3.2 * s), fill=(255, 255, 255, 255))

def endcard_pngs(fmt, prefix):
    """three layers that stack in: mark, wordmark, tagline"""
    W, H, _ = FORMATS[fmt]; S = min(W, H)
    s = S / 520 * 1.6
    fw = font(WORD, int(S * 0.15)); ft = font(LABEL, int(S * 0.026))
    tmpd = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    word = "tenth"; ww = tmpd.textlength(word, font=fw)
    mw, mh = 80 * s, 80 * s
    total_h = mh + S * 0.05 + fw.size + S * 0.05 + ft.size
    y0 = (H - total_h) / 2
    layers = []
    a = Image.new("RGBA", (W, H), (0, 0, 0, 0)); mark(ImageDraw.Draw(a), (W - mw) / 2, y0, s); layers.append(a)
    b = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(b).text(((W - ww) / 2, y0 + mh + S * 0.03), word, font=fw, fill=(*INK, 255)); layers.append(b)
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dc = ImageDraw.Draw(c)
    tag = "STUDIO · 0.1 MM AT A TIME"; tr = ft.size * 0.14; tw = tracked_len(dc, tag, ft, tr)
    tracked(dc, ((W - tw) / 2, y0 + mh + S * 0.05 + fw.size * 1.15), tag, ft, (*MUTED, 255), tr); layers.append(c)
    paths = []
    for i, L in enumerate(layers):
        p = f"{prefix}_end{i}.png"; L.save(p); paths.append(p)
    return paths

def probe(p):
    err = subprocess.run([FF, "-nostdin", "-i", p], capture_output=True, text=True).stderr
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", err)
    return int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3])

STILLS = os.path.join(TM, "stills")
ZOOM = 1.12      # push-in on stills

def still_path(name, fmt):
    """stills come as a tall and a wide master; pick the one that crops best for the format"""
    tall = fmt in ("9x16", "4x5")
    if "{o}" in name: name = name.replace("{o}", "v" if tall else "h")
    for cand in ([f"{name}_vertical.jpg", f"{name}_v.png"] if tall else []) + [f"{name}_wide.jpg", f"{name}_h.png", name]:
        p = os.path.join(STILLS, cand)
        if os.path.exists(p): return p
    raise FileNotFoundError(name)

X = 0.3          # dissolve
EC = 2.6         # end card length

def enc(args_in, vf, out, dur):
    """normalise one segment to a constant-rate intermediate"""
    cmd = [FF, "-nostdin", "-y", "-loglevel", "error"] + args_in + ["-filter_complex", vf, "-map", "[v]", "-t", f"{dur:.3f}",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "12", "-pix_fmt", "yuv420p", "-r", str(FPS), "-fps_mode", "cfr", "-an", out]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: raise RuntimeError(r.stderr[-500:])
    return out

def render(post, fmt):
    pid, name, cuts, supers, endcard = post["id"], post["name"], post["cuts"], post["supers"], post.get("endcard", True)
    W, H, _ = FORMATS[fmt]
    os.makedirs(os.path.join(OUT, pid), exist_ok=True); os.makedirs(TMP, exist_ok=True)
    out = os.path.join(OUT, pid, f"{pid}_{name}_{fmt}.mp4")
    segs, durs = [], []
    for i, (tag, st, du) in enumerate(cuts):
        if tag.startswith("still:"):   # a still image with a slow push-in (zoom 1.0 -> ZOOM over the cut)
            sp = still_path(tag[6:], fmt); n = int(round((du + X) * FPS))
            vf = (f"[0:v]scale={W * 2}:{H * 2}:force_original_aspect_ratio=increase,crop={W * 2}:{H * 2},"
                  f"zoompan=z='1+{ZOOM - 1}*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS},"
                  "scale=out_range=tv,setsar=1,format=yuv420p[v]")
            segs.append(enc(["-loop", "1", "-framerate", str(FPS), "-t", f"{du + X:.3f}", "-i", sp], vf,
                            os.path.join(TMP, f"{pid}_{fmt}_seg{i}.mp4"), du + X))
            durs.append(du); continue
        p = os.path.join(CLIPS, f"bed_{tag}_{fmt}.mp4")
        if not os.path.exists(p): print(f"   ! {pid} {fmt}: missing {tag}"); continue
        L = probe(p); du = min(du, L - 0.1); st = max(0.0, min(st if st is not None else (L - du) / 2, L - du - X))
        segs.append(enc(["-ss", f"{st:.3f}", "-i", p], f"[0:v]scale={W}:{H}:out_range=tv,setsar=1,format=yuv420p[v]",
                        os.path.join(TMP, f"{pid}_{fmt}_seg{i}.mp4"), du + X))
        durs.append(du)
    if endcard:
        layers = endcard_pngs(fmt, os.path.join(TMP, f"{pid}_{fmt}"))
        ins = ["-f", "lavfi", "-i", f"color=c=0x{GROUND[0]:02x}{GROUND[1]:02x}{GROUND[2]:02x}:s={W}x{H}:r={FPS}:d={EC + X}"]
        g, cur = [], "0:v"
        for i, lp in enumerate(layers):
            ins += ["-loop", "1", "-framerate", str(FPS), "-t", f"{EC + X:.2f}", "-i", lp]
            t0 = X + 0.15 + i * 0.12
            g.append(f"[{i + 1}:v]format=rgba,fade=in:st={t0:.2f}:d=0.35:alpha=1[l{i}]")
            g.append(f"[{cur}][l{i}]overlay=x=0:y='18*(1-min(1,max(0,(t-{t0:.2f})/0.35)))':eval=frame[e{i}]"); cur = f"e{i}"
        g.append(f"[{cur}]format=yuv420p[v]")
        segs.append(enc(ins, ";".join(g), os.path.join(TMP, f"{pid}_{fmt}_end.mp4"), EC + X)); durs.append(EC)
    args = [FF, "-nostdin", "-y", "-loglevel", "error"]; fl = []
    for sp in segs: args += ["-i", sp]
    n = len(segs)
    cur, t = "0:v", durs[0]
    for i in range(1, n):
        fl.append(f"[{cur}][{i}:v]xfade=transition=fade:duration={X}:offset={t:.3f}[x{i}]"); cur = f"x{i}"; t += durs[i]
    total = t
    for j, (t0, t1, kick, line) in enumerate(supers):
        sp = os.path.join(TMP, f"{pid}_{fmt}_s{j}.png"); super_png(sp, fmt, kick, line)
        args += ["-loop", "1", "-framerate", str(FPS), "-t", f"{total:.2f}", "-i", sp]
        fl.append(f"[{n}:v]format=rgba,fade=in:st={t0:.2f}:d=0.35:alpha=1,fade=out:st={t1 - 0.3:.2f}:d=0.3:alpha=1[s{j}]")
        fl.append(f"[{cur}][s{j}]overlay=x=0:y='24*(1-min(1,max(0,(t-{t0:.2f})/0.35)))':eval=frame:enable='between(t,{t0:.2f},{t1:.2f})'[o{j}]")
        cur = f"o{j}"; n += 1
    fl.append(f"[{cur}]fade=t=in:st=0:d=0.4,format=yuv420p,trim=0:{total:.3f}[vout]")
    args += ["-f", "lavfi", "-t", f"{total:.3f}", "-i", "anullsrc=r=48000:cl=stereo"]
    args += ["-filter_complex", ";".join(fl), "-map", "[vout]", "-map", f"{n}:a",
             "-c:v", "libx264", "-profile:v", "high", "-level", "4.2", "-preset", "slow", "-crf", "17",
             "-maxrate", "20M", "-bufsize", "40M", "-pix_fmt", "yuv420p", "-r", str(FPS), "-g", str(FPS * 2),
             "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
             "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-movflags", "+faststart", "-shortest", out]
    r = subprocess.run(args, capture_output=True, text=True)
    if r.returncode: print(f"   FAILED {pid} {fmt}: {r.stderr[-600:]}"); return None
    ct = (supers[0][0] + supers[0][1]) / 2 if supers else total * 0.4
    subprocess.run([FF, "-nostdin", "-y", "-loglevel", "error", "-ss", f"{ct:.2f}", "-i", out, "-frames:v", "1",
                    os.path.join(OUT, pid, f"{pid}_{name}_{fmt}_cover.png")])
    print(f"   {os.path.basename(out)}  {total:.1f}s")
    return out

V = ["9x16", "4x5"]; ALL = ["9x16", "4x5", "16x9", "1x1"]
POSTS = [
    dict(id="P01", name="teaser-glow", formats=V + ["16x9"], cuts=[("machine_night", 1.5, 9.0)],
         supers=[(1.2, 6.4, "desktop sls", "0.1 mm at a time.")]),
    dict(id="P02", name="teaser-laser", formats=V, cuts=[("laser_ignite", 1.2, 5.2), ("hatch_outline_macro", 0.6, 6.5)],
         supers=[(0.8, 4.6, "selective laser sintering", "A laser fuses nylon powder."),
                 (5.6, 10.8, "layer height", "0.1 mm.")]),
    dict(id="P03", name="reveal-trailer", formats=ALL, cuts=[
        ("dust_plate", 0.6, 3.2), ("powder_macro", None, 2.4), ("laser_ignite", 1.4, 3.6), ("hatch_outline_macro", 1.0, 3.2),
        ("deck_recoat_hero", None, 3.0), ("print_cycle", 2.4, 4.0), ("thermal_heat_up", None, 3.2), ("heater_pad_macro", None, 2.2),
        ("wire_trace", None, 2.6), ("bin_assembly", 6.0, 3.2), ("cartridge_out", 3.6, 3.2), ("machine_door", 0.2, 4.6),
        ("part_rise", 2.0, 4.2), ("machine_xray", 2.0, 3.6), ("machine_hero", None, 3.6)],
         supers=[(0.6, 3.0, None, "It starts as powder."),
                 (5.6, 11.4, "selective laser sintering", "Fused by a laser, 0.1 mm at a time."),
                 (14.6, 18.4, None, "Layer by layer."),
                 (18.8, 23.6, "bed temperature", "150–180 °C"),
                 (34.2, 38.6, "desktop sls", "Designed from scratch.\nBeing built now."),
                 (42.6, 46.4, None, "Built in the open.")]),
    dict(id="P04", name="how-it-works", formats=ALL, cuts=[
        ("deck_recoat", None, 5.6), ("hatch_outline_macro", 0.6, 6.4), ("top_down_layers", None, 5.4), ("print_cycle", 6.0, 5.4), ("part_rise", 1.6, 6.0)],
         supers=[(0.4, 5.2, "1 · spread", "A roller lays 0.1 mm of powder."),
                 (5.8, 11.6, "2 · sinter", "The laser traces the layer."),
                 (12.2, 16.8, "3 · drop", "The build piston steps down 0.1 mm."),
                 (17.6, 22.2, "4 · repeat", "Hundreds of times."),
                 (23.0, 28.2, "5 · dig out", "The part comes up out of the powder.")]),
    dict(id="P05", name="heat", formats=V, cuts=[("thermal_heat_up", None, 5.4), ("heater_pad_macro", None, 4.2), ("kapton_macro", None, 3.8), ("deck_under_heat", None, 4.6)],
         supers=[(0.4, 5.0, "heat", "Four heater pads per cartridge."),
                 (9.3, 12.8, "thermistor", "Under kapton, on the bin wall."),
                 (13.4, 17.6, "bed temperature", "150–180 °C")]),
    dict(id="P06", name="two-cartridges", formats=V, cuts=[("twin_bins", None, 5.0), ("cartridge_out", 2.4, 7.4), ("turn_twin", None, 4.6)],
         supers=[(0.4, 4.6, "two cartridges", "Feed on the left.\nBuild on the right."),
                 (6.0, 11.6, "swap", "Unplug, lower, roll out.")]),
    dict(id="P07", name="the-drive", formats=V, cuts=[("bin_orbit", None, 4.4), ("screw_macro", None, 3.6), ("guiderod_slide", None, 3.6), ("worm_eye", None, 4.4)],
         supers=[(0.4, 4.2, "drive", "One stepper per cartridge."),
                 (4.6, 10.8, None, "A lead screw and two guide rods."),
                 (11.6, 15.4, "build area", "95 mm square.")]),
    dict(id="P08", name="recoater", formats=V, cuts=[("deck_recoat_hero", None, 5.0), ("rail_block_macro", None, 3.8), ("recoater_explode", None, 5.6)],
         supers=[(0.4, 4.8, "recoater", "A counter-rotating roller."),
                 (5.2, 12.8, None, "Two rails.\nOne roller.")]),
    dict(id="P09", name="wiring", formats=V, cuts=[("wire_trace", None, 6.4), ("harness_isolate", None, 6.4), ("gx12_macro", None, 3.8)],
         supers=[(0.4, 6.0, "wiring", "Every wire ends in a gland or a plug."),
                 (12.6, 15.8, "per cartridge", "Two connectors.")]),
    dict(id="P10", name="the-machine", formats=ALL, cuts=[("machine_hero", None, 5.0), ("machine_turntable", 0.0, 6.4), ("machine_xray", None, 6.4), ("machine_door", 0.4, 5.6)],
         supers=[(0.4, 4.6, "the machine", "A desktop SLS printer."),
                 (10.6, 16.6, "inside", "Aluminium frame.\nTwo powder cartridges.\nOne laser."),
                 (17.4, 22.0, None, "Built in the open.")]),
    dict(id="P11", name="assembly", formats=V, cuts=[("bin_assembly", None, 10.4), ("pad_apply", None, 7.0), ("recoater_explode", None, 6.4)],
         supers=[(0.4, 5.4, "assembly", "One cartridge, in build order."),
                 (10.2, 16.4, "heaters", "Pads go straight onto the walls."),
                 (17.2, 22.8, "recoater", "Exploded view.")]),
    dict(id="P12", name="machine-loop", formats=ALL, endcard=False, cuts=[("machine_turntable", 0.0, 11.9)], supers=[]),
    # ---- second wave: shots the first 12 posts don't use (optics close-ups and bin cutaways stay out, per the design system)
    dict(id="P13", name="the-deck", formats=V, cuts=[
        ("deck_flyover", None, 5.0), ("deck_push", None, 4.0), ("recoat_macro", None, 5.0), ("roller_headon", None, 4.6),
        ("down_bore", None, 4.0), ("top_spin", None, 4.6)],
         supers=[(0.4, 4.6, "the deck", "Two openings:\nfeed and build."),
                 (9.4, 13.6, "recoater", "The roller crosses both,\nevery layer."),
                 (18.6, 22.4, "layer height", "0.1 mm.")]),
    dict(id="P14", name="one-cartridge", formats=V, cuts=[
        ("light_sweep_hero", None, 5.0), ("turn_build", 0.0, 6.0), ("bin_explode", None, 5.6), ("piston_stack", None, 4.6),
        ("piston_rise", None, 4.6), ("low_crane_hero", None, 4.6)],
         supers=[(0.4, 4.6, "one cartridge", "A heated box\nwith a piston."),
                 (11.2, 15.8, "exploded", "Walls, heaters, piston, drive."),
                 (16.8, 21.0, "piston", "Steps down 0.1 mm per layer."),
                 (21.8, 25.6, "build area", "95 mm square.")]),
    dict(id="P15", name="warm-up", formats=V, cuts=[
        ("heat_up", None, 5.0), ("feed_heat", None, 5.0), ("heat_up_hero", None, 4.6), ("thermal_deck", None, 6.4)],
         supers=[(0.4, 4.6, "warm-up", "Both cartridges\nheat first."),
                 (5.4, 10.2, None, "To just below the powder's\nmelting point."),
                 (15.0, 20.2, "thermal view", "150–180 °C")]),
    dict(id="P16", name="wiring-close-up", formats=V, cuts=[
        ("harness_wall", None, 4.6), ("harness_under", None, 4.6), ("harness_conn", None, 4.6), ("motor_macro", None, 4.6)],
         supers=[(0.4, 4.6, "wiring", "Down the outside\nof each cartridge."),
                 (9.6, 13.6, "per cartridge", "Two connectors."),
                 (14.0, 17.8, "drive", "One stepper motor.")]),
    dict(id="P17", name="one-layer-at-a-time", formats=V, cuts=[
        ("still:3d/scan_{o}_0200_eevee.png", None, 4.0), ("still:tenth_scan", None, 4.0),
        ("still:tenth_layers", None, 4.6), ("still:3d/reveal_{o}_0190_eevee.png", None, 5.0)],
         supers=[(0.4, 3.8, "one layer", "The laser draws\none slice."),
                 (4.4, 7.8, None, "Then the next,\n0.1 mm higher."),
                 (8.4, 12.4, None, "Hundreds of slices\nmake one part."),
                 (12.9, 17.2, "no supports", "The loose powder\nholds it up.")]),
    dict(id="P18", name="details", formats=V, cuts=[
        ("corner_macro", None, 3.6), ("carriage_macro_slow", None, 4.6), ("rod_slide", None, 3.6), ("tierod_macro", None, 3.6),
        ("sleeve_macro", None, 3.6), ("wiper_dolly", None, 4.6), ("hepa_macro", None, 4.4)],
         supers=[(0.4, 3.4, "details", "Close up."),
                 (8.4, 11.6, "guide rods", "Two per piston."),
                 (23.8, 27.6, "exhaust", "HEPA-filtered.")]),
    dict(id="P19", name="the-tour", formats=ALL, cuts=[
        ("machine_night_slow", 3.0, 5.0), ("low_crane_hero", None, 3.6), ("twin_bins_hero", None, 3.6), ("turn_feed", 2.0, 4.0),
        ("deck_flyover", None, 3.6), ("recoat_macro", None, 3.2), ("heat_up", None, 3.2), ("thermal_deck", None, 3.6),
        ("bin_explode", None, 3.6), ("harness_wall", None, 3.0), ("motor_macro", None, 3.0), ("print_cycle_hero", 4.0, 6.0),
        ("machine_hero_cool", None, 4.6)],
         supers=[(0.6, 4.2, None, "A desktop SLS printer."),
                 (8.8, 12.8, "two cartridges", "Feed and build."),
                 (16.4, 19.6, "recoater", "0.1 mm per pass."),
                 (19.8, 25.6, "heat", "150–180 °C"),
                 (38.0, 43.4, "print", "Spread, sinter,\ndrop, repeat."),
                 (44.0, 48.8, None, "Being built now,\nin the open.")]),
]

if __name__ == "__main__":
    want = set(a for a in sys.argv[1:] if a.startswith("P"))
    for p in POSTS:
        if want and p["id"] not in want: continue
        print(p["id"], p["name"])
        for fmt in p["formats"]: render(p, fmt)
