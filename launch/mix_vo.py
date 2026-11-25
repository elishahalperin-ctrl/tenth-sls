#!/usr/bin/env python3
"""Lay the voiceover lines in vo/ onto the finished posts, timed to each cue.

Each line has its ends trimmed, long pauses inside it shortened to 0.35 s, and is sped up slightly (TEMPO).
A line starts at its cue, or 0.3 s after the previous line ends if that is later.
The video stream is copied untouched; the new files are named *_vo_<fmt>.mp4 next to the originals.
Usage: python3 mix_vo.py [P03 P04 P10]
"""
import os, re, subprocess, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_posts import FF

HERE = os.path.dirname(os.path.abspath(__file__))
VO, POSTS, TMP = os.path.join(HERE, "vo"), os.path.join(HERE, "posts"), os.path.join(HERE, "vo", "_tmp")
os.makedirs(TMP, exist_ok=True)
TEMPO, GAP, SR = 1.08, 0.3, 48000

# post id -> [(cue seconds, line file)], matching VO_SCRIPTS.md
CUES = {
    "P03": [(0.5, "L00"), (5.5, "L01"), (14.5, "L02"), (19.0, "L03"), (27.0, "L04"), (34.2, "L05"), (42.6, "L06")],
    "P04": [(0.4, "L10"), (5.8, "L11"), (12.2, "L12"), (17.6, "L13"), (23.0, "L14")],
    "P10": [(0.4, "L20"), (5.0, "L21"), (10.6, "L22"), (17.4, "L23")],
}

def dur(f):
    err = subprocess.run([FF, "-nostdin", "-i", f], capture_output=True, text=True).stderr
    h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", err).groups()
    return int(h) * 3600 + int(m) * 60 + float(s)

def clean(tag):
    src, out = os.path.join(VO, tag + ".wav"), os.path.join(TMP, tag + ".wav")
    trim = "silenceremove=start_periods=1:start_threshold=-45dB"
    af = (f"{trim},areverse,{trim},areverse,"
          "silenceremove=stop_periods=-1:stop_duration=0.5:stop_threshold=-45dB:stop_silence=0.35,"
          f"atempo={TEMPO},aresample={SR}")
    subprocess.run([FF, "-nostdin", "-y", "-loglevel", "error", "-i", src, "-af", af, "-ac", "2", out], check=True)
    return out

def vo_track(pid, length):
    ins, fl, t, report = [], [], 0.0, []
    for i, (cue, tag) in enumerate(CUES[pid]):
        f = clean(tag); d = dur(f)
        start = max(cue, t + GAP if i else cue); t = start + d
        report.append(f"  {tag} cue {cue:5.1f}  plays {start:5.1f}–{t:5.1f}" + ("  (late)" if start > cue + 0.05 else ""))
        ins += ["-i", f]; fl.append(f"[{i}:a]adelay={int(start * 1000)}:all=1[a{i}]")
    if t > length - 0.4: report.append(f"  !! ends at {t:.1f}s, video is {length:.1f}s")
    n = len(CUES[pid])
    fl.append("".join(f"[a{i}]" for i in range(n)) + f"amix=inputs={n}:normalize=0,apad,atrim=0:{length},"
              "loudnorm=I=-16:TP=-1.5:LRA=11," + f"aresample={SR}[o]")
    out = os.path.join(TMP, f"{pid}_vo.wav")
    subprocess.run([FF, "-nostdin", "-y", "-loglevel", "error"] + ins + ["-filter_complex", ";".join(fl), "-map", "[o]", "-ac", "2", out], check=True)
    return out, report

for pid in sys.argv[1:] or list(CUES):
    vids = sorted(f for f in glob.glob(os.path.join(POSTS, pid, f"{pid}_*.mp4")) if "_vo_" not in f)
    length = dur(vids[0])
    track, report = vo_track(pid, length)
    print(f"{pid} ({length:.1f}s)\n" + "\n".join(report))
    for v in vids:
        out = re.sub(r"_(9x16|4x5|1x1|16x9)\.mp4$", r"_vo_\1.mp4", v)
        subprocess.run([FF, "-nostdin", "-y", "-loglevel", "error", "-i", v, "-i", track, "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-shortest", "-movflags", "+faststart", out], check=True)
        print("  wrote", os.path.relpath(out, HERE))
