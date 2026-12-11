#!/usr/bin/env python3
"""Profile pictures, banners/headers and thumbnails for every launch platform, in the Tenth design system."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_posts import font, mark, tracked, tracked_len, GROUND, INK, MUTED, LASER, LASER_TXT, DISPLAY, LABEL, WORD, TM
from PIL import Image, ImageDraw, ImageFilter

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "profile_art"); os.makedirs(OUT, exist_ok=True)
STILL = os.path.join(TM, "blender", "out_bed")

def frame(tag, k=0.5):
    d = os.path.join(STILL, f"bed_{tag}")
    fs = sorted(f for f in os.listdir(d) if f.endswith(".jpg"))
    return Image.open(os.path.join(d, fs[int(len(fs) * k)])).convert("RGB")

def cover(img, W, H, cy=0.5):
    s = max(W / img.width, H / img.height); im = img.resize((int(img.width * s + 1), int(img.height * s + 1)), Image.LANCZOS)
    x = (im.width - W) // 2; y = int((im.height - H) * cy)
    return im.crop((x, y, x + W, y + H))

def avatar(size, name):
    im = Image.new("RGBA", (size, size), (*GROUND, 255)); d = ImageDraw.Draw(im)
    s = size / 80 * 0.56
    mark(d, (size - 80 * s) / 2, (size - 80 * s) / 2, s)
    im.convert("RGB").save(os.path.join(OUT, name))

def lockup(d, x, y, S, tag=True):
    s = S / 80
    mark(d, x, y, s)
    fw = font(WORD, int(S * 0.95)); d.text((x + S * 1.25, y - S * 0.22), "tenth", font=fw, fill=(*INK, 255))
    if tag:
        ft = font(LABEL, int(S * 0.17)); tr = ft.size * 0.14
        tracked(d, (x + S * 1.29, y + S * 0.86), "STUDIO · 0.1 MM AT A TIME", ft, (*MUTED, 255), tr)

def banner(W, H, name, tag, safe, k=0.5, cy=0.5, S=None, photo_w=None, zoom=1.0):
    """dark ground, photo on the right feathered into the ground, lockup on clean dark space inside the safe area"""
    im = Image.new("RGBA", (W, H), (*GROUND, 255))
    src = frame(tag, k)
    pw = int(photo_w or H * 1.0); ph = H
    ph_img = cover(src.resize((int(src.width * zoom), int(src.height * zoom))) if zoom != 1 else src, pw, ph, cy).convert("RGBA")
    m = Image.new("L", (pw, ph), 255); md = ImageDraw.Draw(m)
    fe = int(pw * 0.45)
    for x in range(fe): md.line([(x, 0), (x, ph)], fill=int(255 * (x / fe) ** 1.6))
    ph_img.putalpha(m)
    im.alpha_composite(ph_img, (W - pw, 0))
    d = ImageDraw.Draw(im)
    sx0, sy0, sx1, sy1 = safe
    S = S or (sy1 - sy0) * 0.42
    lockup(d, sx0 + (sx1 - sx0) * 0.04, (sy0 + sy1) / 2 - S * 0.45, S)
    im.convert("RGB").save(os.path.join(OUT, name), quality=95)

# ---- 2026-11-28: sources changed. machine_xray / machine_door (door open) show the optics bench and the old base-plate
# plugs, so banners and thumbnails now use machine_hero (closed machine) and hatch_outline_macro (laser on powder).
def thumb(name, tag, k, kicker, line, out_dir=OUT):
    th = cover(frame(tag, k), 1280, 720).convert("RGBA")
    g = Image.new("L", (1280, 720), 0); gd = ImageDraw.Draw(g)
    for y in range(720): gd.line([(0, y), (1280, y)], fill=int(225 * max(0, (y - 330) / 390)))
    sh = Image.new("RGBA", (1280, 720), (*GROUND, 0)); sh.putalpha(g); th = Image.alpha_composite(th, sh); d = ImageDraw.Draw(th)
    fk = font(LABEL, 30); tracked(d, (72, 548), kicker.upper(), fk, (*LASER_TXT, 255), 4)
    d.text((70, 590), line, font=font(DISPLAY, 80), fill=(*INK, 255))
    mark(d, 1280 - 72 - 80 * 0.9, 72, 0.9)
    th.convert("RGB").save(os.path.join(out_dir, name), quality=92)

def save_avatar(size, path):
    im = Image.new("RGBA", (size, size), (*GROUND, 255)); d = ImageDraw.Draw(im)
    s = size / 80 * 0.56; mark(d, (size - 80 * s) / 2, (size - 80 * s) / 2, s)
    os.makedirs(os.path.dirname(path), exist_ok=True); im.convert("RGB").save(path)

def build(out):
    global OUT
    OUT = out; os.makedirs(OUT, exist_ok=True)
    avatar(1080, "avatar_1080.png"); avatar(400, "avatar_400.png")
    banner(2560, 1440, "youtube_banner_2560x1440.jpg", "machine_hero", (507, 508, 2053, 931), k=0.35, cy=0.5, S=150, photo_w=1500)
    banner(1500, 500, "x_header_1500x500.jpg", "hatch_outline_macro", (420, 60, 1300, 440), k=0.62, cy=0.55, S=110, photo_w=760)
    banner(1584, 396, "linkedin_banner_1584x396.jpg", "hatch_outline_macro", (440, 40, 1500, 356), k=0.62, cy=0.55, S=100, photo_w=760)
    banner(1128, 191, "linkedin_page_cover_1128x191.jpg", "hatch_outline_macro", (60, 20, 1100, 171), k=0.62, cy=0.55, S=58, photo_w=520)
    thumb("youtube_thumbnail_reveal_1280x720.jpg", "hatch_outline_macro", 0.62, "desktop sls", "0.1 mm at a time.")
    thumb("youtube_thumbnail_explainer_1280x720.jpg", "machine_hero", 0.35, "desktop sls · explained", "How tenth works.")

if __name__ == "__main__":
    build(os.path.join(os.path.dirname(os.path.abspath(__file__)), "profile_art"))
    print("\n".join(sorted(os.listdir(OUT))))
