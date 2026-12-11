#!/usr/bin/env python3
"""QC for the v2 masters: specs, length vs platform, loudness, and a review sheet per video.

Each sheet shows a frame at the middle of every voice line with that line printed under it, so you can check that the
picture matches the words. On 9:16 the Reels/TikTok/Shorts UI zones are shaded red (top 220, bottom 480, right buttons).
    python3 qc_ready.py            -> qc/ready/<post>_<fmt>.jpg + qc/ready/REPORT.md
"""
import os, re, sys, json, glob, subprocess, textwrap
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_posts import FF, font, DISPLAY, LABEL
from make_ready import VO, MAST
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "qc", "ready"); os.makedirs(OUT, exist_ok=True)
SPEC = {"9x16": (1080, 1920), "4x5": (1080, 1350), "1x1": (1080, 1080), "16x9": (1920, 1080)}
LIMIT = {"9x16": 90, "4x5": 90, "1x1": 140, "16x9": 600}     # strictest platform each shape goes to (Reels sweet spot / X 2:20 / YouTube)

def info(f):
    err = subprocess.run([FF, "-nostdin", "-i", f], capture_output=True, text=True).stderr
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", err); d = int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3])
    v = re.search(r"Video: h264 \((\w+)\).*?, (yuv420p)[^,]*.*?, (\d+)x(\d+).*?, ([\d.]+) fps", err)
    a = re.search(r"Audio: aac.*?48000 Hz, stereo", err)
    return d, v, a

def loud(f):
    e = subprocess.run([FF, "-nostdin", "-hide_banner", "-i", f, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    i = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1]); p = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", e)[-1])
    return i, p

def sheet(f, meta):
    fmt = meta["fmt"]; W, H = SPEC[fmt]
    times = [((a + b) / 2, tag) for a, b, tag in meta["lines"]]
    tw = 300 if fmt != "16x9" else 480; th = int(tw * H / W)
    cells = []
    for t, tag in times:
        png = os.path.join(OUT, "_f.png")
        subprocess.run([FF, "-nostdin", "-y", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", f, "-frames:v", "1", png])
        im = Image.open(png).convert("RGBA")
        if fmt == "9x16":
            ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
            for box in ((0, 0, W, 220), (0, 1440, W, H), (950, 900, W, 1440)): d.rectangle(box, fill=(255, 0, 0, 60))
            im = Image.alpha_composite(im, ov)
        im = im.convert("RGB").resize((tw, th))
        cap = Image.new("RGB", (tw, 150), (20, 20, 24)); d = ImageDraw.Draw(cap)
        d.text((8, 6), f"{t:5.1f}s  {tag}", font=font(LABEL, 15), fill=(141, 151, 255))
        for k, ln in enumerate(textwrap.wrap(VO[tag], 36 if fmt != "16x9" else 58)[:6]):
            d.text((8, 28 + k * 19), ln, font=font(DISPLAY, 15), fill=(230, 230, 230))
        c = Image.new("RGB", (tw, th + 150)); c.paste(im, (0, 0)); c.paste(cap, (0, th)); cells.append(c)
    per = 8 if fmt != "16x9" else 5
    rows = [cells[i:i + per] for i in range(0, len(cells), per)]
    S = Image.new("RGB", (per * tw, len(rows) * (th + 150)), (0, 0, 0))
    for r, row in enumerate(rows):
        for k, c in enumerate(row): S.paste(c, (k * tw, r * (th + 150)))
    out = os.path.join(OUT, os.path.basename(f)[:-4] + ".jpg"); S.save(out, quality=85)
    try: os.remove(os.path.join(OUT, "_f.png"))
    except OSError: pass
    return out

if __name__ == "__main__":
    rows, bad = [], 0
    for f in sorted(glob.glob(os.path.join(MAST, "*.mp4"))):
        if not os.path.exists(f[:-4] + ".json"): continue
        meta = json.load(open(f[:-4] + ".json")); fmt = meta["fmt"]
        d, v, a = info(f); i, p = loud(f); probs = []
        if not v: probs.append("not h264 yuv420p")
        else:
            if (int(v[3]), int(v[4])) != SPEC[fmt]: probs.append(f"size {v[3]}x{v[4]}")
            if abs(float(v[5]) - 30) > 0.01: probs.append(f"fps {v[5]}")
        if not a: probs.append("no AAC 48k stereo")
        if d > LIMIT[fmt]: probs.append(f"{d:.0f}s over {LIMIT[fmt]}s")
        if fmt == "9x16" and d < 15: probs.append("under 15 s")
        if abs(i + 14) > 1.0: probs.append(f"loudness {i:.1f} LUFS")
        if p > -1.0: probs.append(f"peak {p:.1f} dBFS")
        if not os.path.exists(f[:-4] + ".srt"): probs.append("no .srt")
        sh = sheet(f, meta)
        bad += bool(probs)
        rows.append(f"| {'OK' if not probs else 'FIX'} | `{os.path.basename(f)}` | {d:.1f} s | {os.path.getsize(f) / 1e6:.1f} MB | {i:.1f} LUFS | {p:.1f} dBFS | {', '.join(probs) or '-'} | `{os.path.relpath(sh, HERE)}` |")
        print(rows[-1])
    with open(os.path.join(OUT, "REPORT.md"), "w") as fh:
        fh.write("# QC, v2 masters\n\n| | File | Length | Size | Loudness | Peak | Problems | Sheet |\n|---|---|---|---|---|---|---|---|\n" + "\n".join(rows) + f"\n\n{bad} file(s) with problems.\n")
