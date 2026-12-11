#!/usr/bin/env python3
"""Instagram story frames (1080x1920) for the Dec 2026 posting calendar, plus SCHEDULE.md beside them.

Each frame: a full-bleed render frame, a dark band, one laser-blue kicker, one line or question in ink,
and an empty area where the interactive sticker goes (stickers have to be added in the Instagram app;
the API posts plain images only).  Story safe area: keep clear of the top 250 px and bottom 340 px.
    python3 make_stories.py   -> ready/instagram/stories/*.jpg
"""
import os, sys, shutil, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_posts import FF, probe, font, DISPLAY, LABEL, GROUND, INK, MUTED, LASER_TXT, tracked, tracked_len, wrap
from make_ready import clip_path
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "ready", "instagram", "stories"); os.makedirs(OUT, exist_ok=True)
REELS = os.path.join(HERE, "ready", "instagram", "reels")
TMP = os.path.join(HERE, ".build"); os.makedirs(TMP, exist_ok=True)
W, H = 1080, 1920

# (file, render clip, time, kicker, line, sticker note)  sticker sits in the clear area y 1430-1600
FRAMES = [
    ("S00_intro", "machine_hero", 3.0, "tenth studio", "Hardware, designed and built in the open.\nFirst project: a desktop SLS 3D printer.", "countdown"),
    ("S01_poll", "hatch_outline_macro", 4.0, "poll", "Have you ever used an SLS printer?", "poll"),
    ("S02_fact", "deck_recoat", 2.0, "0.1 mm", "Every layer is 0.1 mm of nylon powder.\nA 50 mm part is 500 layers.", "countdown"),
    ("S03_question", "machine_hero", 6.0, "your turn", "What would you print first?", "question"),
    ("S04_fact", "recoat_macro", 2.0, "no supports", "The loose powder holds the part up while it prints.", None),
    ("S05_quiz", "deck_recoat", 5.0, "quiz", "What holds an SLS part up while it prints?", "quiz"),
    ("S07_poll", "machine_turntable", 10.5, "the laser", "The laser doesn't move.\nTwo mirrors steer the beam.", "poll"),
    ("S08_fact", "heat_up", 3.0, "next", "Why the powder starts at 150-180 °C.", "countdown"),
    ("S09_quiz", "heat_up", 6.0, "quiz", "How hot is the powder before the laser fires?", "quiz"),
    ("S10_poll", "diag:contacts", 12.0, "cartridges", "You swap the cartridge 50 times.\nPlugs or spring contacts?", "poll"),
    ("S11_fact", "screw_macro", 2.0, "the drive", "One stepper, one lead screw, two guide rods per cartridge.", None),
    ("S12_question", "screw_macro", 5.0, "your turn", "What should the first test print be?", "question"),
    ("S13_countdown", "recoat_macro", 4.0, "last part of the tour", "The recoater. Monday, 5 pm.", "countdown"),
    ("S14_slider", "recoat_macro", 6.0, "the recoater", "How satisfying is a fresh 0.1 mm layer?", "slider"),
]
# reel day: the reel's cover goes up first (add the post sticker in the app so it links to the reel)
COVERS = {"S01_reel": "IG-Reel_01_teaser", "S03_reel": "IG-Reel_02_reveal-trailer", "S05_reel": "IG-Reel_03_how-it-works",
          "S07_reel": "IG-Reel_04_the-machine", "S09_reel": "IG-Reel_05_heat", "S10_reel": "IG-Reel_06_cartridges",
          "S12_reel": "IG-Reel_07_the-drive", "S14_reel": "IG-Reel_08_recoater"}

def frame(name, tag, t, kicker, line, sticker):
    fr = os.path.join(TMP, f"story_{name}.png"); t = min(t, probe(clip_path(tag, "9x16")) - 0.4)
    subprocess.run([FF, "-nostdin", "-y", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", clip_path(tag, "9x16"), "-frames:v", "1", fr], check=True)
    im = Image.open(fr).convert("RGB").resize((W, H))
    # dark band behind the text and sticker area (y ~1040-1640), soft edges
    band = Image.new("L", (W, H), 0); ImageDraw.Draw(band).rectangle((0, 1060, W, 1640 if sticker else 1420), fill=215)
    band = band.filter(ImageFilter.GaussianBlur(70))
    im = Image.composite(Image.new("RGB", (W, H), GROUND), im, band)
    d = ImageDraw.Draw(im)
    fk = font(LABEL, 32); fl = font(DISPLAY, 66)
    ft = font(LABEL, 24); tw = tracked_len(d, "RENDERED FROM THE CAD", ft, 3)
    tag = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(tag).rounded_rectangle((76, 280, 104 + tw, 324), 8, fill=(*GROUND, 190))
    im = Image.alpha_composite(im.convert("RGBA"), tag).convert("RGB"); d = ImageDraw.Draw(im)
    tracked(d, (90, 290), "RENDERED FROM THE CAD", ft, MUTED, 3)
    x0, x1 = 90, W - 90
    lines = [l for part in line.split("\n") for l in wrap(d, part, fl, x1 - x0)]
    lh = int(fl.size * 1.16); top = 1130
    tracked(d, (x0, top), kicker.upper(), fk, LASER_TXT, fk.size * 0.14)
    for i, ln in enumerate(lines):
        d.text((x0, top + 62 + i * lh), ln, font=fl, fill=INK)
    out = os.path.join(OUT, f"{name}.jpg"); im.save(out, quality=92)
    return out

if __name__ == "__main__":
    for f in FRAMES: print(frame(*f))
    for name, reel in COVERS.items():
        shutil.copy2(os.path.join(REELS, f"{reel}_cover.jpg"), os.path.join(OUT, f"{name}.jpg")); print(name)
