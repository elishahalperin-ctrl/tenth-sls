#!/usr/bin/env python3
"""Tenth launch, v2: voiced posts built beat by beat, exported per platform into launch/ready/.

Each post is a list of BEATS. A beat is one or more Holden voice lines (vo/<tag>.wav), the clips that show exactly what
those lines say, and one on-screen headline. The beat lasts as long as its lines (+ a short lead and tail), and its
clips share that time, so the picture always matches the words. Clip choices follow the 2026-11-25 audit
(qc/audit/group*.md): no shots with the old round GX plugs, no optics bench, nothing inside the bins, and the
cartridge connection is the spring-contact diagram (make_diagrams.py), because no render of it exists yet.

    python3 make_ready.py                  every post, every format, then exports to ready/
    python3 make_ready.py heat cartridges  just these posts
    python3 make_ready.py --list           print the plan (beats, lines, lengths) without rendering

Masters: .build/masters/<post>_<fmt>.mp4 (+ .srt). Exports: ready/<platform>/... (see export()).
Audio: VO only, two-pass loudnorm to -14 LUFS integrated, -1.5 dBTP, AAC 48 kHz stereo.
"""
import os, re, sys, json, shutil, subprocess, textwrap
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_posts import (FF, FPS, FORMATS, CLIPS, super_png, endcard_pngs, probe, font, tracked, tracked_len,
                        GROUND, INK, MUTED, LASER_TXT, LABEL, DISPLAY)
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(HERE, ".build"); MAST = os.path.join(B, "masters"); SEG = os.path.join(B, "seg2"); VOT = os.path.join(B, "vo2")
DIAG = os.path.join(B, "clips"); READY = os.path.join(HERE, "ready")
for p in (MAST, SEG, VOT): os.makedirs(p, exist_ok=True)
X = 0.3            # dissolve between clips
LEAD, GAP, TAIL = 0.35, 0.3, 0.5     # silence before the first line of a beat, between lines, after the last
TEMPO = 1.06       # Holden reads slowly; a touch faster sounds natural

# What each voice file says (exactly; L02 is the retake). Used for subtitles.
VO = {
    "L00": "This is tenth: a 3D printer that makes parts out of nylon powder.",
    "L01": "A laser traces each layer and fuses the powder, a tenth of a millimetre at a time.",
    "L02": "Then the bed drops, fresh powder is spread on top, and it repeats hundreds of times.",
    "L03": "The powder is kept just under its melting point, around a hundred and sixty degrees, so the laser only adds a little heat.",
    "L04": "The loose powder holds the part up, so there are no supports. Shapes other printers can't make come out in one piece.",
    "L05": "Machines that do this cost tens of thousands of dollars. Tenth is being designed from scratch to cost a fraction of that.",
    "L06": "It's being built now, in the open. Follow the build.",
    "L10": "Here's how selective laser sintering works. One: a roller lays down a tenth of a millimetre of powder.",
    "L11": "Two: the laser traces the layer, fusing only where the part is.",
    "L12": "Three: the build piston steps down by one layer.",
    "L13": "Four: repeat, hundreds of times.",
    "L14": "Five: dig the finished part out of the powder. No supports needed.",
    "L20": "This is tenth, a desktop SLS printer.",
    "L21": "Two powder cartridges sit under the laser: one feeds fresh powder, one holds the build.",
    "L22": "An aluminium frame, heated beds, and one laser behind a laser-safe window.",
    "L23": "Every part of it is being designed and built in the open.",
    "T1": "A laser. A bed of nylon powder. Layers a tenth of a millimetre thick.",
    "T2": "A 3D printer small enough for a desk, designed from scratch.",
    "T3": "This is tenth. The real one is being built now.",
    "X1": "Rendered from the CAD. The real one is being built now. Follow the build.",
    "M5": "The laser doesn't move. Two mirrors steer the beam across the powder.",
    "H1": "Before the laser fires, the powder has to be hot.",
    "H2": "Heater pads on the cartridge walls bring it to between a hundred and fifty and a hundred and eighty degrees, just under the melting point of nylon.",
    "H3": "Every heater runs on twenty-four volts, and each cartridge has its own temperature sensors and a thermal cutoff.",
    "H4": "So the laser only adds the last few degrees, and the part doesn't curl as it cools.",
    "C1": "There are two powder cartridges. The feed cartridge holds fresh powder. The build cartridge is where the part grows.",
    "C2": "Each one rolls in on rollers. Lift the lever, and a cam raises it five millimetres into place.",
    "C3": "As it rises, copper pads on the cartridge press into spring pins on the machine. Heaters, motor and sensors connect in one move.",
    "C4": "No plugs, no cables to undo. Lever down, roll it out, roll the next one in.",
    "D1": "Under each cartridge, one stepper motor turns a lead screw.",
    "D2": "Two guide rods keep the piston square as it moves.",
    "D3": "Every layer, the build piston steps down a tenth of a millimetre, and the feed piston rises to push up fresh powder.",
    "D4": "The build area is ninety-five millimetres square.",
    "E1": "This is the recoater: one roller on two rails.",
    "E2": "It spins against its direction of travel, so it rolls the powder forward instead of packing it down.",
    "E3": "One pass carries powder from the feed cartridge and leaves a layer a tenth of a millimetre thick over the build.",
    "E4": "Then it parks out of the way, and the laser draws the next slice.",
    "Y1": "This is tenth, a desktop selective laser sintering printer. Here's how it works, part by part.",
}

# ---- clips: (tag, start or None, weight, opts). opts: crop=bottom fraction to zoom past (hides the old base-plate plugs)
def c(tag, st=None, w=1.0, **o): return (tag, st, w, o)
DIAG_C = "diag:contacts"
# print_cycle phases (audit): recoat 0.8-2.1, beam 2.3-3.9 (+5 s per cycle). Not used: its overhead unit reads as a gantry.

BEATS = {
    # each beat: (lines, clips, (kicker, headline) or None)
    "teaser": [
        (["T1"], [c("laser_ignite", 0.2, 1.1), c("hatch_outline_macro", 0.5, 1.0)], ("selective laser sintering", "0.1 mm at a time.")),
        (["T2"], [c("machine_night", 0.0, 1.0)], ("desktop sls", "Designed from scratch.")),
        (["T3"], [c("machine_hero", 1.0, 1.0)], (None, "Being built now.")),
    ],
    "reveal-trailer": [
        (["L00"], [c("deck_push", 0.0, 1.0), c("top_down_layers", 0.0, 0.8)], (None, "It starts as powder.")),
        (["L01"], [c("laser_ignite", 0.2, 1.0), c("hatch_outline_macro", 0.6, 1.2)], ("selective laser sintering", "Fused by a laser,\n0.1 mm at a time.")),
        (["L02"], [c("deck_recoat", 0.0, 1.0), c("recoat_macro", 0.0, 0.8)], (None, "Layer by layer.")),
        (["L03"], [c("heat_up", 0.0, 1.0), c("thermal_heat_up", 0.5, 1.0)], ("bed temperature", "150–180 °C")),
        (["L04"], [c("part_rise", 0.0, 1.4), c("hatch_outline_macro", 3.0, 0.8)], ("no supports", "The powder\nholds the part.")),
        (["L05"], [c("machine_hero", 0.0, 1.0), c("deck_flyover", 0.0, 1.0)], ("desktop sls", "A fraction of the cost.")),
        (["L06"], [c("machine_night", 0.0, 1.0)], (None, "Built in the open.")),
    ],
    "how-it-works": [
        (["L10"], [c("deck_recoat", 0.0, 1.0), c("recoat_macro", 0.0, 1.0)], ("1 · spread", "A roller lays\n0.1 mm of powder.")),
        (["L11"], [c("hatch_outline_macro", 0.3, 1.0)], ("2 · sinter", "The laser traces the layer.")),
        (["L12"], [c("top_down_layers", 0.0, 1.0)], ("3 · drop", "The build piston\nsteps down 0.1 mm.")),
        (["L13"], [c("deck_recoat", 1.5, 0.5), c("laser_ignite", 1.0, 0.5)], ("4 · repeat", "Hundreds of times.")),
        (["L14"], [c("part_rise", 0.5, 1.0)], ("5 · dig out", "No supports needed.")),
    ],
    "the-machine": [
        (["L20"], [c("machine_hero", 0.0, 1.0)], ("the machine", "A desktop SLS printer.")),
        (["L21"], [c("deck_flyover", 0.0, 1.0), c("twin_bins", 0.0, 1.0, crop=0.22)], ("two cartridges", "Feed and build.")),
        (["L22"], [c("machine_turntable", 6.8, 1.2), c("heat_up", 0.5, 0.8)], ("inside", "Aluminium frame.\nHeated beds. One laser.")),
        (["M5"], [c("laser_ignite", 0.3, 1.0), c("hatch_outline_macro", 2.0, 1.0)], ("galvo", "The laser doesn't move.\nTwo mirrors do.")),
        (["L23"], [c("machine_night", 0.0, 1.0)], (None, "Built in the open.")),
    ],
    "heat": [
        (["H1"], [c("deck_under_heat", 0.0, 1.0, crop=0.22)], ("heat", "The powder starts hot.")),
        (["H2"], [c("heat_up", 0.0, 1.0), c("heater_pad_macro", 0.0, 1.0), c("feed_heat", 0.0, 0.8)], ("bed temperature", "150–180 °C")),
        (["H3"], [c("kapton_macro", 0.0, 1.0), c("thermal_heat_up", 0.0, 1.0)], ("24 v", "Every heater runs on 24 V.\nSensors on every cartridge.")),
        (["H4"], [c("thermal_deck", 0.0, 1.0), c("laser_ignite", 0.8, 0.8)], ("why", "The laser adds\nthe last few degrees.")),
    ],
    "cartridges": [
        (["C1"], [c("deck_flyover", 0.0, 1.0), c("turn_twin", 2.0, 1.0, crop=0.24)], ("two cartridges", "Feed and build.")),
        (["C2"], [c(DIAG_C, 0.0, 1.0)], (None, "Roll in. Lever up.")),
        (["C3"], [c(DIAG_C, 8.45, 1.0)], (None, "Pads press into\nspring pins.")),
        (["C4"], [c(DIAG_C, 19.7, 1.0)], (None, "No plugs. No cables.")),
    ],
    "the-drive": [
        (["D1"], [c("screw_macro", 0.0, 1.0)], ("drive", "One stepper.\nOne lead screw.")),
        (["D2"], [c("guiderod_slide", 0.0, 1.0), c("carriage_macro", 0.0, 0.8)], ("guide rods", "Two per piston.")),
        (["D3"], [c("top_down_layers", 0.0, 1.0), c("piston_rise", 2.5, 0.7)], ("layer", "0.1 mm per step.")),
        (["D4"], [c("deck_push", 0.0, 1.0)], ("build area", "95 mm square.")),
    ],
    "recoater": [
        (["E1"], [c("recoater_explode", 0.0, 1.0)], ("recoater", "One roller. Two rails.")),
        (["E2"], [c("recoat_macro", 0.0, 1.0), c("rail_block_macro", 0.0, 0.8)], ("counter-rotating", "It rolls the powder\nforward.")),
        (["E3"], [c("deck_recoat", 0.0, 1.0), c("deck_recoat_hero", 2.0, 0.6)], ("layer", "0.1 mm per pass.")),
        (["E4"], [c("deck_flyover", 0.0, 0.8), c("hatch_outline_macro", 0.5, 1.0)], (None, "Park. Then the laser.")),
    ],
}
# The YouTube explainer is built from the same beats: intro, then each chapter.
EXPLAINER = [("Intro", [(["Y1"], [c("machine_hero", 0.0, 1.0), c("machine_night", 1.0, 0.8)], ("tenth", "A desktop SLS printer.")),
                        (["L05"], [c("deck_flyover", 0.0, 1.0), c("machine_turntable", 6.8, 1.0)], ("desktop sls", "A fraction of the cost."))]),
             ("How SLS works", BEATS["how-it-works"]),
             ("Heat", BEATS["heat"]),
             ("Two cartridges", BEATS["cartridges"]),
             ("The drive", BEATS["the-drive"][0:1] + BEATS["the-drive"][2:4]),
             ("The recoater", BEATS["recoater"][0:1] + BEATS["recoater"][2:4]),
             ("The laser", BEATS["the-machine"][3:4]),
             ("Built in the open", [(["L06"], [c("machine_night", 0.0, 1.0)], (None, "Built in the open."))])]

POSTS = {   # name: (title for covers, formats, closing VO over the end card)
    "teaser":         ("A laser and a bed of powder", ["9x16", "4x5"], None),
    "reveal-trailer": ("This is tenth", ["9x16", "4x5", "1x1", "16x9"], "X1"),
    "how-it-works":   ("How SLS works, in 5 steps", ["9x16", "4x5", "1x1", "16x9"], "X1"),
    "the-machine":    ("The whole machine", ["9x16", "4x5", "1x1", "16x9"], "X1"),
    "heat":           ("Why the powder starts hot", ["9x16", "4x5", "1x1"], "X1"),
    "cartridges":     ("Cartridges with no plugs", ["9x16", "4x5", "1x1", "16x9"], "X1"),
    "the-drive":      ("0.1 mm per layer", ["9x16", "4x5"], "X1"),
    "recoater":       ("The recoater", ["9x16", "4x5"], "X1"),
    "explainer":      ("tenth, explained", ["16x9"], "X1"),
}
KICKERS = {"teaser": "desktop sls", "reveal-trailer": "desktop sls", "how-it-works": "selective laser sintering", "the-machine": "the machine",
           "heat": "heat", "cartridges": "cartridges", "the-drive": "drive", "recoater": "recoater", "explainer": "tenth"}

ENDCARD_MIN = {"teaser": 4.6}    # the teaser has no closing line; a longer end card brings it to ~20 s

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: raise RuntimeError(" ".join(cmd[:6]) + "...\n" + r.stderr[-900:])
    return r

# ---------------- voice ----------------
_vo_cache = {}
def vo(tag):
    """trim the ends, shorten long pauses, speed up slightly; returns (path, seconds)"""
    if tag in _vo_cache: return _vo_cache[tag]
    src, out = os.path.join(HERE, "vo", tag + ".wav"), os.path.join(VOT, tag + ".wav")
    trim = "silenceremove=start_periods=1:start_threshold=-45dB"
    af = (f"{trim},areverse,{trim},areverse,silenceremove=stop_periods=-1:stop_duration=0.45:stop_threshold=-45dB:stop_silence=0.3,"
          f"atempo={TEMPO},aresample=48000")
    run([FF, "-nostdin", "-y", "-loglevel", "error", "-i", src, "-af", af, "-ac", "2", out])
    _vo_cache[tag] = (out, probe(out)); return _vo_cache[tag]

# ---------------- timeline ----------------
def plan(name):
    """flatten a post into segments [(clip tag, start, dur, opts)], supers [(t0, t1, kicker, line)], lines [(t0, t1, tag)]"""
    beats = [b for _, bs in EXPLAINER for b in bs] if name == "explainer" else BEATS[name]
    segs, sups, lines, chapters, t = [], [], [], [], 0.0
    chapter_at = {}
    if name == "explainer":
        k = 0
        for title, bs in EXPLAINER: chapter_at[k] = title; k += len(bs)
    for bi, (tags, clips, sup) in enumerate(beats):
        if bi in chapter_at: chapters.append((t, chapter_at[bi]))
        lt = t + LEAD
        for tg in tags:
            d = vo(tg)[1]; lines.append((lt, lt + d, tg)); lt += d + GAP
        dur = max(lt - GAP + TAIL - t, 3.0)
        W = sum(w for _, _, w, _ in clips)
        for tag, st, w, o in clips: segs.append((tag, st, dur * w / W, o))
        if sup: sups.append((t + 0.25, t + dur - 0.15, sup[0], sup[1]))
        t += dur
    return segs, sups, lines, chapters, t

def clip_path(tag, fmt):
    if tag.startswith("diag:"): return os.path.join(DIAG, f"diag_{tag[5:]}_{fmt}.mp4")
    return os.path.join(CLIPS, f"bed_{tag}_{fmt}.mp4")

def seg(post, i, tag, st, du, o, fmt):
    """one clip piece at exactly du + X seconds; slows the clip a little if it's too short (never more than 1.6x)"""
    W, H, _ = FORMATS[fmt]; p = clip_path(tag, fmt); L = probe(p)
    need = du + X; st = 0.0 if st is None else st
    slow = 1.0
    if st + need > L - 0.05:
        st = max(0.0, L - 0.05 - need)
        if need > L - 0.05: slow = min(1.6, need / (L - 0.05)); st = 0.0
    if slow > 1.25: print(f"   ! {post} {fmt}: {tag} slowed {slow:.2f}x")
    vf = f"[0:v]setpts={slow:.4f}*(PTS-STARTPTS),fps={FPS}"
    cr = o.get("crop", 0)
    if cr: vf += f",crop=iw*{1 - cr:.3f}:ih*{1 - cr:.3f}:iw*{cr / 2:.3f}:0,scale={W}:{H}:flags=lanczos"
    vf += f",scale={W}:{H}:out_range=tv,setsar=1,format=yuv420p[v]"
    out = os.path.join(SEG, f"{post}_{fmt}_{i:02d}.mp4")
    run([FF, "-nostdin", "-y", "-loglevel", "error", "-ss", f"{st:.3f}", "-i", p, "-filter_complex", vf, "-map", "[v]",
         "-t", f"{need:.3f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "12", "-pix_fmt", "yuv420p", "-r", str(FPS), "-an", out])
    return out

def cad_tag(fmt, path):
    """small 'RENDERED FROM THE CAD' label, top-left inside the safe zone (muted, so the beat's kicker stays the one accent)"""
    W, H, _ = FORMATS[fmt]; S = min(W, H)
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    f = font(LABEL, int(S * 0.022)); tr = f.size * 0.14
    x, y = {"9x16": (100, 250), "4x5": (80, 72), "1x1": (80, 72), "16x9": (110, 80)}[fmt]
    tracked(d, (x + 1, y + 2), "RENDERED FROM THE CAD", f, (0, 0, 0, 140), tr)
    tracked(d, (x, y), "RENDERED FROM THE CAD", f, (*MUTED, 235), tr)
    img.save(path); return path

def endcard(post, fmt, dur):
    W, H, _ = FORMATS[fmt]
    layers = endcard_pngs(fmt, os.path.join(SEG, f"{post}_{fmt}"))
    ins = ["-f", "lavfi", "-i", f"color=c=0x{GROUND[0]:02x}{GROUND[1]:02x}{GROUND[2]:02x}:s={W}x{H}:r={FPS}:d={dur + X}"]
    g, cur = [], "0:v"
    for i, lp in enumerate(layers):
        ins += ["-loop", "1", "-framerate", str(FPS), "-t", f"{dur + X:.2f}", "-i", lp]
        t0 = X + 0.15 + i * 0.12
        g.append(f"[{i + 1}:v]format=rgba,fade=in:st={t0:.2f}:d=0.35:alpha=1[l{i}]")
        g.append(f"[{cur}][l{i}]overlay=x=0:y='18*(1-min(1,max(0,(t-{t0:.2f})/0.35)))':eval=frame[e{i}]"); cur = f"e{i}"
    g.append(f"[{cur}]format=yuv420p[v]")
    out = os.path.join(SEG, f"{post}_{fmt}_end.mp4")
    run([FF, "-nostdin", "-y", "-loglevel", "error"] + ins + ["-filter_complex", ";".join(g), "-map", "[v]", "-t", f"{dur + X:.3f}",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "12", "-pix_fmt", "yuv420p", "-r", str(FPS), out])
    return out

def loudnorm_two_pass(src, out, length):
    m = run([FF, "-nostdin", "-hide_banner", "-i", src, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"]).stderr
    j = json.loads(m[m.rindex("{"):m.rindex("}") + 1])
    af = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:"
          f"measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=48000,apad,atrim=0:{length:.3f}")
    run([FF, "-nostdin", "-y", "-loglevel", "error", "-i", src, "-af", af, "-ac", "2", out])

def srt_time(t):
    h, r = divmod(t, 3600); m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s - int(s)) * 1000)) % 1000:03d}"

def write_srt(lines, path):
    """one cue per sentence or clause, at most 2 lines of 42 characters, timed by character share within its voice line"""
    cues = []
    for t0, t1, tag in lines:
        text = VO[tag]
        parts = [p.strip() for p in re.split(r"(?<=[.:?!])\s+", text) if p.strip()]
        out = []
        for p in parts:   # split very long sentences at a comma
            while len(p) > 84 and "," in p[20:]:
                k = p.index(",", 20) + 1; out.append(p[:k]); p = p[k:].strip()
            out.append(p)
        n = sum(len(p) for p in out); t = t0
        for p in out:
            d = (t1 - t0) * len(p) / n
            cues.append((t, t + d, "\n".join(textwrap.wrap(p, 42))))
            t += d
    with open(path, "w") as f:
        for i, (a, b, s) in enumerate(cues, 1): f.write(f"{i}\n{srt_time(a)} --> {srt_time(b)}\n{s}\n\n")

CHUNK = 12

def chunked(name, fmt, files, durs, sups):
    """join files in groups of CHUNK (dissolves + the supers that fall inside each group) to keep ffmpeg's input count low.
    Each group file is sum(durs) + X long, so the groups dissolve into each other exactly as the single clips would."""
    out_f, out_d, t_acc = [], [], 0.0
    for gi, a in enumerate(range(0, len(files), CHUNK)):
        fs, ds = files[a:a + CHUNK], durs[a:a + CHUNK]
        gdur = sum(ds); glen = gdur + X
        args = [FF, "-nostdin", "-y", "-loglevel", "error"]; fl = []
        for f in fs: args += ["-i", f]
        n = len(fs); cur, t = "0:v", ds[0]
        for i in range(1, n):
            fl.append(f"[{cur}][{i}:v]xfade=transition=fade:duration={X}:offset={t:.3f}[x{i}]"); cur = f"x{i}"; t += ds[i]
        for j, (t0, t1, kick, line) in enumerate(sups):
            if t1 <= t_acc or t0 >= t_acc + glen: continue          # supers that overlap this group (may continue across groups)
            starts, ends = t0 >= t_acc - 0.01, t1 <= t_acc + glen
            l0, l1 = max(0.0, t0 - t_acc), min(t1 - t_acc, glen)
            sp = os.path.join(SEG, f"{name}_{fmt}_s{j}.png"); super_png(sp, fmt, kick, line)
            args += ["-loop", "1", "-framerate", str(FPS), "-t", f"{glen:.2f}", "-i", sp]
            fx = (f",fade=in:st={l0:.2f}:d=0.35:alpha=1" if starts else "") + (f",fade=out:st={l1 - 0.3:.2f}:d=0.3:alpha=1" if ends else "")
            rise = f"24*(1-min(1,max(0,(t-{l0:.2f})/0.35)))" if starts else "0"
            fl.append(f"[{n}:v]format=rgba{fx}[s{j}]")
            fl.append(f"[{cur}][s{j}]overlay=x=0:y='{rise}':eval=frame:enable='between(t,{l0:.2f},{l1:.2f})'[o{j}]")
            cur = f"o{j}"; n += 1
        fl.append(f"[{cur}]format=yuv420p,trim=0:{glen:.3f}[v]")
        g = os.path.join(SEG, f"{name}_{fmt}_group{gi}.mp4")
        run(args + ["-filter_complex", ";".join(fl), "-map", "[v]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "12",
                    "-pix_fmt", "yuv420p", "-r", str(FPS), "-an", g])
        out_f.append(g); out_d.append(gdur); t_acc += gdur
    return out_f, out_d, []

def render(name, fmt):
    title, fmts, close = POSTS[name]
    segs, sups, lines, chapters, body = plan(name)
    W, H, _ = FORMATS[fmt]
    ec = max(ENDCARD_MIN.get(name, 2.6), (vo(close)[1] + 0.9) if close else 2.6)
    if close: lines = lines + [(body + 0.35, body + 0.35 + vo(close)[1], close)]
    files, durs = [], []
    for i, (tag, st, du, o) in enumerate(segs):
        files.append(seg(name, i, tag, st, du, o, fmt)); durs.append(du)
    files.append(endcard(name, fmt, ec)); durs.append(ec)
    total = sum(durs)
    if len(files) > CHUNK:      # long videos (the explainer): pre-join groups of clips with their supers, then join the groups
        files, durs, sups = chunked(name, fmt, files, durs, sups)
    # video graph: dissolves, supers, CAD tag (not over diagram beats or the end card), fade in
    args = [FF, "-nostdin", "-y", "-loglevel", "error"]; fl = []
    for f in files: args += ["-i", f]
    n = len(files); cur, t = "0:v", durs[0]
    for i in range(1, n):
        fl.append(f"[{cur}][{i}:v]xfade=transition=fade:duration={X}:offset={t:.3f}[x{i}]"); cur = f"x{i}"; t += durs[i]
    for j, (t0, t1, kick, line) in enumerate(sups):
        sp = os.path.join(SEG, f"{name}_{fmt}_s{j}.png"); super_png(sp, fmt, kick, line)
        args += ["-loop", "1", "-framerate", str(FPS), "-t", f"{total:.2f}", "-i", sp]
        fl.append(f"[{n}:v]format=rgba,fade=in:st={t0:.2f}:d=0.35:alpha=1,fade=out:st={t1 - 0.3:.2f}:d=0.3:alpha=1[s{j}]")
        fl.append(f"[{cur}][s{j}]overlay=x=0:y='24*(1-min(1,max(0,(t-{t0:.2f})/0.35)))':eval=frame:enable='between(t,{t0:.2f},{t1:.2f})'[o{j}]")
        cur = f"o{j}"; n += 1
    # CAD tag windows: render beats only
    acc, wins = 0.0, []
    for (tag, st, du, o) in segs:
        if not tag.startswith("diag:"): wins.append((acc, acc + du))
        acc += du
    merged = []
    for a, b2 in wins:
        if merged and abs(merged[-1][1] - a) < 1e-6: merged[-1] = (merged[-1][0], b2)
        else: merged.append((a, b2))
    cp = cad_tag(fmt, os.path.join(SEG, f"{name}_{fmt}_cad.png"))
    args += ["-loop", "1", "-framerate", str(FPS), "-t", f"{total:.2f}", "-i", cp]
    en = "+".join(f"between(t,{a:.2f},{b2:.2f})" for a, b2 in merged) or "0"
    fl.append(f"[{cur}][{n}:v]overlay=0:0:enable='{en}'[cad]"); cur = "cad"; n += 1
    fl.append(f"[{cur}]fade=t=in:st=0:d=0.4,format=yuv420p,trim=0:{total:.3f}[vout]")
    # audio: lines at their times, then two-pass loudness
    ains, af = [], []
    for k, (t0, t1, tg) in enumerate(lines):
        ains += ["-i", vo(tg)[0]]; af.append(f"[{k}:a]adelay={int(t0 * 1000)}:all=1[a{k}]")
    raw = os.path.join(SEG, f"{name}_{fmt}_vo_raw.wav"); mix = os.path.join(SEG, f"{name}_{fmt}_vo.wav")
    af.append("".join(f"[a{k}]" for k in range(len(lines))) + f"amix=inputs={len(lines)}:normalize=0,apad,atrim=0:{total:.3f}[o]")
    run([FF, "-nostdin", "-y", "-loglevel", "error"] + ains + ["-filter_complex", ";".join(af), "-map", "[o]", "-ac", "2", "-ar", "48000", raw])
    loudnorm_two_pass(raw, mix, total)
    args += ["-i", mix]
    big = fmt == "16x9" and name == "explainer"
    out = os.path.join(MAST, f"{name}_{fmt}.mp4")
    args += ["-filter_complex", ";".join(fl), "-map", "[vout]", "-map", f"{n}:a",
             "-c:v", "libx264", "-profile:v", "high", "-level", "4.2", "-preset", "slow", "-crf", "16" if big else "18",
             "-maxrate", "16M", "-bufsize", "32M", "-pix_fmt", "yuv420p", "-r", str(FPS), "-g", str(FPS * 2),
             "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
             "-c:a", "aac", "-b:a", "320k" if big else "192k", "-ar", "48000", "-ac", "2", "-movflags", "+faststart", "-t", f"{total:.3f}", out]
    run(args)
    write_srt(lines, out[:-4] + ".srt")
    with open(out[:-4] + ".json", "w") as f:
        json.dump(dict(post=name, fmt=fmt, total=total, lines=lines, supers=sups, chapters=chapters, segments=[(s[0], s[1], s[2]) for s in segs]), f, indent=1)
    print(f"   {os.path.relpath(out, HERE)}  {total:.1f}s")
    return out

def show_plan():
    for name in POSTS:
        segs, sups, lines, ch, body = plan(name)
        close = POSTS[name][2]
        tot = body + max(ENDCARD_MIN.get(name, 2.6), vo(close)[1] + 0.9 if close else 2.6)
        print(f"{name:15s} {tot:6.1f}s  {len(lines)} lines  {len(segs)} clips")
        for t0, t1, tg in lines: print(f"     {t0:6.1f}-{t1:6.1f}  {tg:4s} {VO[tg][:70]}")

if __name__ == "__main__":
    a = sys.argv[1:]
    if "--list" in a: show_plan(); sys.exit()
    for name in [x for x in a if not x.startswith("-")] or list(POSTS):
        print(name)
        for fmt in POSTS[name][1]: render(name, fmt)
