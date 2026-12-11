#!/usr/bin/env python3
"""2D explainer diagrams for things the CAD renders don't show yet, in the Tenth design system.

diag_contacts: side view of one cartridge. It rolls in on its rollers (lever down, 5 mm low), the lever lifts it 5 mm,
and the copper pads on its top tab press up into the spring pins on the machine. Then lever down, roll out.
Based on bin_prints/spring_contacts.py (2026-11-25): pins point down from a board fixed to the machine, pads face up on
the cartridge, 5 mm cam lift, no plug and no cable to undo. Drawn as a diagram (labelled DIAGRAM), not a render.

Timeline (s), matched to the cartridges post's voice lines: 0-3.2 roll in | 3.6-6.4 lever up + 5 mm lift, pads meet pins |
7-22.4 pressed, connections labelled | 22.4-23.6 lever down | 23.8-26 roll out | 26.3-28.4 the next one rolls in.

    python3 make_diagrams.py          -> .build/clips/diag_contacts_<fmt>.mp4 (9x16, 4x5, 1x1, 16x9), 29 s, 30 fps
"""
import os, sys, math, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_posts import FF, FPS, GROUND, INK, MUTED, LASER, LASER_TXT, LABEL, font, tracked, tracked_len
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, ".build", "clips"); os.makedirs(OUT, exist_ok=True)
GRAPHITE = (38, 41, 48); HAIR = (30, 33, 40); POWDER = (226, 221, 208); STEEL = (120, 126, 138)
DUR = 29.0
# diagram box per format (x0, y0, x1, y1): above the super band, inside the platform safe zones
BOX = {"9x16": (1080, 1920, (100, 300, 980, 1060)), "4x5": (1080, 1350, (90, 110, 990, 790)),
       "1x1": (1080, 1080, (110, 80, 970, 690)), "16x9": (1920, 1080, (330, 70, 1590, 700))}

def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)

def state(t):
    """cartridge x (0 = parked under the pins, 1 = fully out at the front), lever 0 (down) .. 1 (up), roller turns.
    Timed to Holden's lines C2 (0-8.5 s), C3 (8.45-19.7 s) and C4 (19.7-28.4 s) in make_ready.py's cartridges post."""
    if t < 3.2: xo = 1 - ease(t / 3.2)
    elif t < 23.8: xo = 0.0
    elif t < 26.0: xo = ease((t - 23.8) / 2.2)
    elif t < 26.3: xo = 1.0
    else: xo = 1 - ease((t - 26.3) / 2.1)          # the next cartridge rolls in
    if t < 3.6: lev = 0.0
    elif t < 6.4: lev = ease((t - 3.6) / 2.8)
    elif t < 22.4: lev = 1.0
    elif t < 23.6: lev = 1 - ease((t - 22.4) / 1.2)
    else: lev = 0.0
    if t < 23.8: roll = 1 - xo
    elif t < 26.3: roll = 1 + xo
    else: roll = 2 + (1 - xo)
    return xo, lev, roll

def frame(fmt, t):
    W, H, (x0, y0, x1, y1) = BOX[fmt]
    im = Image.new("RGB", (W, H), GROUND); d = ImageDraw.Draw(im)
    bw, bh = x1 - x0, y1 - y0; u = bw / 900 * {"9x16": 1.27, "4x5": 1.15, "1x1": 1.0, "16x9": 1.0}[fmt]
    below = fmt in ("9x16", "4x5")          # phase labels under the floor line (vertical) or in a right-hand column
    # hairline layer grid, low contrast
    step = int(40 * u)
    for gx in range(x0, x1 + 1, step): d.line([(gx, y0), (gx, y1)], fill=HAIR, width=1)
    for gy in range(y0, y1 + 1, step): d.line([(x0, gy), (x1, gy)], fill=HAIR, width=1)
    fl = font(LABEL, max(14, int(23 * u))); tr = fl.size * 0.14
    fb = font(LABEL, max(18, int(31 * u)))
    def label(x, y, text, col=MUTED, anchor="l", f=None):
        f = f or fl; trk = f.size * 0.14
        w = tracked_len(d, text, f, trk)
        xx = x - w / 2 if anchor == "c" else (x - w if anchor == "r" else x)
        tracked(d, (xx, y), text, f, col, trk)
    xo, lev, roll = state(t)
    cx = x0 + bw * (0.5 if below else 0.36)   # parked centre of the cartridge
    # machine: deck slab + pin board bracket
    deck_y = y0 + bh * 0.12
    d.rectangle((x0, deck_y, x1, deck_y + 34 * u), fill=GRAPHITE)
    label(x0 + 14 * u, deck_y - 30 * u, "MACHINE")
    pb_w = 230 * u; pb_x0 = cx - pb_w / 2; pb_y0 = deck_y + 34 * u; pb_y1 = pb_y0 + 14 * u
    d.rectangle((cx - 10 * u, deck_y + 34 * u, cx + 10 * u, pb_y0), fill=GRAPHITE)
    d.rectangle((pb_x0, pb_y0, pb_x0 + pb_w, pb_y1), fill=STEEL)
    # cartridge geometry: lever down leaves CLEAR between pin tips and pads; the 5 mm cam lift (LIFT) closes it and
    # pushes the pins in by LIFT - CLEAR
    LIFT = 40 * u; CLEAR = 26 * u
    lift = LIFT * lev
    cw, ch = 330 * u, bh * 0.40; r = 17 * u; TAB = 18 * u
    PIN_L = 40 * u
    pin_rest_tip = pb_y1 + PIN_L
    tab_y0 = pin_rest_tip + CLEAR
    floor_y = tab_y0 + TAB + ch + 8 * u + 2 * r
    d.line([(x0, floor_y), (x1, floor_y)], fill=MUTED, width=max(2, int(3 * u)))
    ccx = cx - xo * (cx - x0 + cw * 0.75)     # rolls out of the front (left, lever side)
    tab_y = tab_y0 - lift; ct = tab_y + TAB; cb = ct + ch
    under = xo < 0.02
    comp = max(0.0, pin_rest_tip - tab_y) if under else 0.0
    n = 6; pitch = pb_w / (n + 1)
    glow = under and comp > (LIFT - CLEAR) * 0.5
    for k in range(n):
        px = pb_x0 + pitch * (k + 1)
        tip = pin_rest_tip - comp
        z0, z1 = pb_y1, tip - 10 * u
        pts = [(px, z0)]
        for sg in range(1, 6):
            pts.append((px + (6 * u if sg % 2 else -6 * u), z0 + (z1 - z0) * sg / 6))
        pts.append((px, z1))
        d.line(pts, fill=INK, width=max(1, int(2 * u)))
        d.rectangle((px - 3 * u, z1, px + 3 * u, tip), fill=(LASER if glow else INK))
    bx0, bx1 = ccx - cw / 2, ccx + cw / 2
    # pad board tab on top
    d.rectangle((ccx - pb_w / 2 - 10 * u, tab_y + 6 * u, ccx + pb_w / 2 + 10 * u, ct), fill=STEEL)
    for k in range(n):
        px = ccx - pb_w / 2 + pitch * (k + 1)
        d.rectangle((px - 13 * u, tab_y, px + 13 * u, tab_y + 6 * u), fill=POWDER)
    d.rounded_rectangle((bx0, ct, bx1, cb), radius=int(10 * u), fill=GRAPHITE, outline=STEEL, width=max(1, int(2 * u)))
    label(ccx, ct + ch * 0.45, "CARTRIDGE", MUTED, "c")
    # rollers stay on the rail; the cam lifts the body off them
    for rx in (bx0 + 55 * u, bx1 - 55 * u):
        ry = floor_y - r
        d.line([(rx, ry), (rx, cb)], fill=STEEL, width=max(1, int(3 * u)))
        d.ellipse((rx - r, ry - r, rx + r, ry + r), fill=GROUND, outline=INK, width=max(1, int(2 * u)))
        a = roll * 9.0
        d.line([(rx, ry), (rx + r * 0.8 * math.cos(a), ry + r * 0.8 * math.sin(a))], fill=INK, width=max(1, int(2 * u)))
    # cam lever on the front (left) face: points down-left when down, up-left when up
    pvx, pvy = bx0, cb - 34 * u
    ang = math.radians(160 + 75 * lev)
    L = 120 * u
    ex, ey = pvx + L * math.cos(ang), pvy + L * math.sin(ang)
    d.line([(pvx, pvy), (ex, ey)], fill=INK, width=max(3, int(7 * u)))
    d.ellipse((ex - 9 * u, ey - 9 * u, ex + 9 * u, ey + 9 * u), fill=INK)
    d.ellipse((pvx - 12 * u, pvy - 12 * u, pvx + 12 * u, pvy + 12 * u), fill=STEEL)
    # labels by phase: (main lines in ink, detail lines in muted)
    if t < 3.4: main, det = ["ROLLS IN"], ["LEVER DOWN"]
    elif t < 7.0: main, det = ["LEVER UP"], ["CAM LIFTS 5 MM"]
    elif t < 22.4:
        main = ["PADS PRESS INTO", "SPRING PINS"]
        det = [w for w, t0 in (("HEATERS", 15.2), ("MOTOR", 15.9), ("SENSORS", 16.6), ("NO PLUGS", 19.8)) if t > t0]
    elif t < 26.2: main, det = ["LEVER DOWN"], ["ROLLS OUT"]
    else: main, det = ["NEXT ONE"], ["ROLLS IN"]
    if below:
        yy = floor_y + 70 * u
        if t >= 7.0 and t < 22.4: main = [" ".join(main)]; det = [" · ".join(det)] if det else []
        for ln in main: label(x0 + bw / 2, yy, ln, INK, "c", fb); yy += fb.size * 1.35
        for ln in det: label(x0 + bw / 2, yy, ln, MUTED, "c"); yy += fl.size * 1.5
    else:
        lx, yy = x1 - 10 * u, y0 + bh * 0.32
        for ln in main: label(lx, yy, ln, INK, "r", fb); yy += fb.size * 1.35
        yy += 10 * u
        for ln in det: label(lx, yy, ln, MUTED, "r"); yy += fl.size * 1.6
    # 5 mm dimension between body and rollers while lifted
    if 3.6 < t < 23.6 and under and lift > 6 * u:
        dx = bx1 + 26 * u
        d.line([(dx - 8 * u, cb), (dx + 8 * u, cb)], fill=MUTED, width=1)
        d.line([(dx - 8 * u, cb + lift), (dx + 8 * u, cb + lift)], fill=MUTED, width=1)
        d.line([(dx, cb), (dx, cb + lift)], fill=MUTED, width=1)
        label(dx + 14 * u, cb + lift / 2 - fl.size / 2, "5 MM", MUTED)
    label(x1 - 10 * u, deck_y - 30 * u, "DIAGRAM · NOT TO SCALE", MUTED, "r")
    return im

def render(fmt):
    W, H, _ = BOX[fmt]
    out = os.path.join(OUT, f"diag_contacts_{fmt}.mp4")
    p = subprocess.Popen([FF, "-nostdin", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "12", "-pix_fmt", "yuv420p", out],
                         stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)):
        p.stdin.write(frame(fmt, i / FPS).tobytes())
    p.stdin.close(); p.wait(); print(" ", os.path.relpath(out, HERE))

if __name__ == "__main__":
    for f in (sys.argv[1:] or list(BOX)): render(f)
