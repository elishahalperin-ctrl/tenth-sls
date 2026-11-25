#!/usr/bin/env python3
"""QC every launch post: specs per format, platform length limits, and a review sheet with safe zones drawn on."""
import os, re, subprocess, glob, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_posts import FF, POSTS
HERE = os.path.dirname(os.path.abspath(__file__)); POSTS_DIR = os.path.join(HERE, "posts"); QC = os.path.join(HERE, "qc"); os.makedirs(QC, exist_ok=True)
SPEC = {"9x16": (1080, 1920, 60), "4x5": (1080, 1350, 60), "1x1": (1080, 1080, 140), "16x9": (1920, 1080, 140)}
bad = 0
for f in sorted(glob.glob(os.path.join(POSTS_DIR, "*", "*.mp4"))):
    fmt = re.search(r"_(9x16|4x5|1x1|16x9)\.mp4$", f).group(1)
    err = subprocess.run([FF, "-nostdin", "-i", f], capture_output=True, text=True).stderr
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", err); dur = int(m[2]) * 60 + float(m[3])
    v = re.search(r"Video: h264 \((\w+)\).*?, (yuv420p)[^,]*.*?, (\d+)x(\d+).*?, ([\d.]+) fps", err)
    a = re.search(r"Audio: aac.*?48000 Hz, stereo", err)
    W, H, lim = SPEC[fmt]
    probs = []
    if not v: probs.append("video stream not h264/yuv420p")
    else:
        if (int(v[3]), int(v[4])) != (W, H): probs.append(f"size {v[3]}x{v[4]}")
        if abs(float(v[5]) - 30) > 0.01: probs.append(f"fps {v[5]}")
    if not a: probs.append("no AAC stereo 48k audio")
    if dur > lim: probs.append(f"{dur:.1f}s over {lim}s")
    if os.path.getsize(f) > 250e6: probs.append("over 250 MB")
    print(f"{'OK  ' if not probs else 'FAIL'} {os.path.basename(f):42s} {dur:5.1f}s {os.path.getsize(f) / 1e6:5.1f} MB {' '.join(probs)}")
    bad += bool(probs)
# review sheets: 9:16 of every post, a frame at each super's midpoint + the end card, with the Reels/TikTok UI zones
for p in POSTS:
    f = glob.glob(os.path.join(POSTS_DIR, p["id"], f"{p['id']}_*_9x16.mp4"))
    if not f: continue
    f = f[0]; times = [(a + b) / 2 for a, b, *_ in p["supers"]] or [2, 6]
    err = subprocess.run([FF, "-nostdin", "-i", f], capture_output=True, text=True).stderr
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", err); dur = int(m[2]) * 60 + float(m[3])
    if p.get("endcard", True): times.append(dur - 0.6)
    ins, fl = [], []
    for i, t in enumerate(times):
        ins += ["-ss", f"{t:.2f}", "-i", f]
        fl.append(f"[{i}:v]drawbox=x=0:y=0:w=iw:h=220:color=red@0.25:t=fill,drawbox=x=0:y=1440:w=iw:h=480:color=red@0.25:t=fill,"
                  f"drawbox=x=950:y=900:w=130:h=540:color=red@0.25:t=fill,scale=360:640[f{i}]")
    fl.append("".join(f"[f{i}]" for i in range(len(times))) + f"hstack=inputs={len(times)}[o]" if len(times) > 1 else "[f0]copy[o]")
    subprocess.run([FF, "-nostdin", "-y", "-loglevel", "error"] + ins + ["-filter_complex", ";".join(fl), "-map", "[o]", "-frames:v", "1",
                    os.path.join(QC, f"{p['id']}_9x16_safezones.jpg")])
print(f"\n{bad} file(s) with problems; review sheets in {QC}")
