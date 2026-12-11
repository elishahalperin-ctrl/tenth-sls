#!/usr/bin/env python3
"""Copy the masters from make_ready.py into launch/ready/, organised by platform, with covers, subtitles and profile images.

    python3 make_ready.py && python3 make_profile_art.py && python3 export_ready.py

ready/
  instagram/reels  instagram/feed  instagram/profile
  tiktok/videos    tiktok/profile
  youtube/shorts   youtube/main    youtube/profile
  x/videos         x/profile
  linkedin/videos  linkedin/profile
  website/
The same 9:16 master goes to Reels, TikTok and Shorts (hard links, so no extra disk). The safe zones in make_posts.FORMATS
already clear all three apps' UI.
"""
import os, sys, json, shutil, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_posts import FF, FPS, FORMATS, CLIPS, super_png, mark, GROUND
from make_ready import POSTS, KICKERS, BEATS, MAST, clip_path
import make_profile_art as pa
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, "ready"); TMP = os.path.join(HERE, ".build", "export")
os.makedirs(TMP, exist_ok=True)
ORDER = ["teaser", "reveal-trailer", "how-it-works", "the-machine", "heat", "cartridges", "the-drive", "recoater"]
NUM = {p: f"{i + 1:02d}" for i, p in enumerate(ORDER)}

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: raise RuntimeError(r.stderr[-600:])

def place(src, dst):
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if os.path.exists(dst): os.remove(dst)
    try: os.link(src, dst)
    except OSError: shutil.copy2(src, dst)

# cover frame per post: (clip, second), chosen from the audit's clean shots; the cartridges cover is the diagram, pads pressed
COVER = {"teaser": ("hatch_outline_macro", 4.0), "reveal-trailer": ("machine_hero", 3.0), "how-it-works": ("deck_recoat", 2.0),
         "the-machine": ("machine_turntable", 10.5), "heat": ("heat_up", 3.0), "cartridges": ("diag:contacts", 12.0),
         "the-drive": ("screw_macro", 2.0), "recoater": ("recoat_macro", 2.0)}
TITLE = {"teaser": "A laser and\na bed of powder", "how-it-works": "How SLS works,\nin 5 steps", "heat": "Why the powder\nstarts hot",
         "cartridges": "Cartridges\nwith no plugs", "the-machine": "The whole machine"}

def cover(post, fmt, dst):
    """cover: a clean frame with the post title as the one headline (the kicker is the frame's one laser-blue accent).
    9:16 covers keep the title inside the 3:4 crop the Instagram and TikTok grids show."""
    W, H, _ = FORMATS[fmt]
    tag, st = COVER.get(post, ("machine_hero", 3.0))
    fr = os.path.join(TMP, f"{post}_{fmt}_frame.png")
    run([FF, "-nostdin", "-y", "-loglevel", "error", "-ss", f"{st:.2f}", "-i", clip_path(tag, fmt), "-frames:v", "1", fr])
    sp = os.path.join(TMP, f"{post}_{fmt}_title.png"); super_png(sp, fmt, KICKERS[post], TITLE.get(post, POSTS[post][0]))
    im = Image.open(fr).convert("RGBA").resize((W, H)); im.alpha_composite(Image.open(sp))
    os.makedirs(os.path.dirname(dst), exist_ok=True); im.convert("RGB").save(dst, quality=92)

def video_set():
    out = []
    for p in ORDER:
        n = NUM[p]; m = lambda f: os.path.join(MAST, f"{p}_{f}.mp4")
        if not os.path.exists(m("9x16")): print("  missing master", p); continue
        for plat, folder, tagname in (("instagram", "reels", "IG-Reel"), ("tiktok", "videos", "TikTok"), ("youtube", "shorts", "YT-Short")):
            base = os.path.join(R, plat, folder, f"{tagname}_{n}_{p}")
            place(m("9x16"), base + ".mp4"); cover(p, "9x16", base + "_cover.jpg"); out.append(base + ".mp4")
        base = os.path.join(R, "instagram", "feed", f"IG-Feed_{n}_{p}_4x5")
        place(m("4x5"), base + ".mp4"); cover(p, "4x5", base + "_cover.jpg"); out.append(base + ".mp4")
        # X: 16:9 where it exists, else 1:1. LinkedIn: 1:1 (+ captions file, which LinkedIn and X both accept)
        for plat, pref, fmts in (("x", "X", ["16x9", "1x1"]), ("linkedin", "LinkedIn", ["1x1"])):
            if p in ("teaser", "the-drive", "recoater") and plat == "linkedin": continue
            if p == "teaser" and plat == "x": fmts = []
            for f in fmts:
                if os.path.exists(m(f)):
                    base = os.path.join(R, plat, "videos", f"{pref}_{n}_{p}_{f}")
                    place(m(f), base + ".mp4"); shutil.copy2(m(f)[:-4] + ".srt", base + ".srt"); out.append(base + ".mp4"); break
    # YouTube main: the explainer (+ the reveal trailer as the channel trailer)
    yt = os.path.join(R, "youtube", "main")
    for p, nm, th in (("explainer", "YT_tenth-explained_16x9", "youtube_thumbnail_explainer_1280x720.jpg"),
                      ("reveal-trailer", "YT_channel-trailer_16x9", "youtube_thumbnail_reveal_1280x720.jpg")):
        src = os.path.join(MAST, f"{p}_16x9.mp4")
        if not os.path.exists(src): print("  missing master", p); continue
        place(src, os.path.join(yt, nm + ".mp4")); shutil.copy2(src[:-4] + ".srt", os.path.join(yt, nm + ".srt"))
        shutil.copy2(os.path.join(HERE, "profile_art", th), os.path.join(yt, nm + "_thumbnail_1280x720.jpg")); out.append(os.path.join(yt, nm + ".mp4"))
    ex = os.path.join(MAST, "explainer_16x9.mp4")
    if os.path.exists(ex):
        place(ex, os.path.join(R, "linkedin", "videos", "LinkedIn_09_explainer_16x9.mp4"))
        shutil.copy2(ex[:-4] + ".srt", os.path.join(R, "linkedin", "videos", "LinkedIn_09_explainer_16x9.srt"))
        place(ex, os.path.join(R, "website", "tenth-explained_16x9.mp4")); shutil.copy2(ex[:-4] + ".srt", os.path.join(R, "website", "tenth-explained_16x9.srt"))
        shutil.copy2(os.path.join(HERE, "profile_art", "youtube_thumbnail_explainer_1280x720.jpg"), os.path.join(R, "website", "tenth-explained_poster_1280x720.jpg"))
        chapters(ex[:-4] + ".json", os.path.join(yt, "YT_tenth-explained_chapters.txt"))
    return out

def chapters(js, dst):
    ch = json.load(open(js))["chapters"]
    with open(dst, "w") as f:
        for t, title in ch:
            f.write(f"{int(t // 60)}:{int(t % 60):02d} {title}\n")

def website_loops():
    """silent seamless hero loops from machine_hero (closed machine, no plugs or optics): the last second dissolves into the first"""
    os.makedirs(os.path.join(R, "website"), exist_ok=True)
    for fmt, nm in (("16x9", "hero-loop_1920x1080"), ("9x16", "hero-loop_mobile_1080x1920")):
        src = os.path.join(CLIPS, f"bed_machine_hero_{fmt}.mp4"); out = os.path.join(R, "website", nm + ".mp4")
        run([FF, "-nostdin", "-y", "-loglevel", "error", "-i", src, "-filter_complex",
             "[0:v]setsar=1,split[a][b];[a]trim=1:8,setpts=PTS-STARTPTS,fps=30[x];[b]trim=0:1,setpts=PTS-STARTPTS,fps=30[y];"
             "[x][y]xfade=transition=fade:duration=1:offset=6,format=yuv420p[v]", "-map", "[v]", "-an",
             "-c:v", "libx264", "-profile:v", "high", "-crf", "22", "-preset", "slow", "-r", str(FPS), "-movflags", "+faststart", out])
        run([FF, "-nostdin", "-y", "-loglevel", "error", "-ss", "0", "-i", out, "-frames:v", "1", "-q:v", "3", os.path.join(R, "website", nm + "_poster.jpg")])

def profiles():
    art = os.path.join(HERE, "profile_art")
    av = Image.open(os.path.join(art, "avatar_1080.png"))
    def a(size, path):
        os.makedirs(os.path.dirname(path), exist_ok=True); av.resize((size, size), Image.LANCZOS).save(path)
    a(1080, f"{R}/instagram/profile/IG_avatar_1080x1080.png"); a(320, f"{R}/instagram/profile/IG_avatar_320x320.png")
    a(720, f"{R}/tiktok/profile/TikTok_avatar_720x720.png"); a(200, f"{R}/tiktok/profile/TikTok_avatar_200x200.png")
    a(800, f"{R}/youtube/profile/YT_avatar_800x800.png"); a(400, f"{R}/x/profile/X_avatar_400x400.png")
    a(400, f"{R}/linkedin/profile/LinkedIn_page-logo_400x400.png")
    # YouTube video watermark (optional): the mark alone, 150 x 150, transparent
    wm = Image.new("RGBA", (150, 150), (0, 0, 0, 0)); s = 150 / 80 * 0.7; mark(ImageDraw.Draw(wm), (150 - 80 * s) / 2, (150 - 80 * s) / 2, s)
    wm.save(f"{R}/youtube/profile/YT_watermark_150x150.png")
    for src, dst in (("youtube_banner_2560x1440.jpg", "youtube/profile/YT_banner_2560x1440.jpg"),
                     ("x_header_1500x500.jpg", "x/profile/X_header_1500x500.jpg"),
                     ("linkedin_page_cover_1128x191.jpg", "linkedin/profile/LinkedIn_page-cover_1128x191.jpg"),
                     ("linkedin_banner_1584x396.jpg", "linkedin/profile/LinkedIn_personal-banner_1584x396.jpg")):
        os.makedirs(os.path.dirname(os.path.join(R, dst)), exist_ok=True); shutil.copy2(os.path.join(art, src), os.path.join(R, dst))


# ---------------- README ----------------
HONEST = "Rendered from the CAD. The real one is being built now."
CAPTION = {
    "teaser": f"A laser, a bed of nylon powder, and layers 0.1 mm thick. A desktop SLS 3D printer, designed from scratch. {HONEST}",
    "reveal-trailer": f"This is tenth: a desktop SLS 3D printer, designed from scratch and built in the open. A roller spreads 0.1 mm of nylon powder, a laser fuses the layer, the bed drops, repeat. {HONEST} Follow the build.",
    "how-it-works": f"How selective laser sintering works, in 5 steps: spread, sinter, drop, repeat, dig out. No supports: the loose powder holds the part up. {HONEST}",
    "the-machine": f"The whole machine: two powder cartridges, heated beds, an aluminium frame and one laser behind a laser-safe window. The laser doesn't move; two mirrors steer the beam. {HONEST}",
    "heat": f"Before the laser fires, the powder sits at 150–180 °C, just under nylon's melting point. The laser only adds the last few degrees, so the part doesn't curl. Every heater runs on 24 V. {HONEST}",
    "cartridges": f"Two cartridges, no plugs. Each one rolls in, a lever lifts it 5 mm, and copper pads press into spring pins: heaters, motor and sensors connect in one move. The contacts are shown as a diagram; the rest is {HONEST[0].lower() + HONEST[1:]}",
    "the-drive": f"One stepper, one lead screw and two guide rods per cartridge. The build piston steps down 0.1 mm per layer over a 95 mm square build area. {HONEST}",
    "recoater": f"The recoater: one roller on two rails, spinning against its travel so it rolls powder forward instead of packing it down. One pass leaves a 0.1 mm layer. {HONEST}",
}
TAGS = {"instagram": "#3dprinting #sls #engineering #buildinpublic", "tiktok": "#3dprinting #sls #engineering #maker #buildinpublic",
        "youtube": "#3dprinting #sls #engineering", "x": "#3dprinting #buildinpublic", "linkedin": "#additivemanufacturing #engineering #hardware"}
DAY = {"teaser": "−7", "reveal-trailer": "0", "how-it-works": "+1", "the-machine": "+3", "heat": "+5", "cartridges": "+7", "the-drive": "+10", "recoater": "+12"}

def readme():
    import glob, re as _re
    def length(f):
        err = subprocess.run([FF, "-nostdin", "-i", f], capture_output=True, text=True).stderr
        m = _re.search(r"Duration: (\d+):(\d+):([\d.]+)", err); s = int(m[2]) * 60 + float(m[3])
        return f"{int(s // 60)}:{s % 60:04.1f}"
    L = ["# tenth studio: ready to post", "",
         "Account name everywhere: **tenth studio** (handle `tenth.studio`; `tenthstudio` on X and the LinkedIn URL). The printer in the posts is `tenth`.",
         "Every file here is named for where it goes. Post from these folders as they are; nothing needs re-exporting.",
         "Bios and profile images: [BIOS.md](BIOS.md). How the files were made and what was checked: the bottom of this page.", "",
         "**Honesty rule.** Every video is rendered from the CAD (the cartridge contacts are a labelled diagram). Each video says so on screen (\"RENDERED FROM THE CAD\", top left), in the voiceover's last line, and in its caption. Pin this comment on every post: \"Rendered from the CAD. Real build updates every week.\"", "",
         "**Sound.** Every video carries the Holden voiceover at -14 LUFS. If you add a track from the app's music library, keep it at about 10-15 % so the voice stays clear. Don't add commercial music yourself.", "",
         "**Subtitles.** Turn on auto-captions in Instagram and TikTok (or check the app's generated ones against the `.srt`). Upload the `.srt` next to the video on YouTube, X and LinkedIn.", "",
         "## Schedule", "", "| Day | Post | Where |", "|---|---|---|"]
    where = {"teaser": "Reels, TikTok, Shorts, IG feed", "reveal-trailer": "Everywhere. Also set it as the YouTube channel trailer, and premiere the explainer on YouTube the same day",
             "how-it-works": "Reels, TikTok, Shorts, IG feed, X, LinkedIn", "the-machine": "Reels, TikTok, Shorts, IG feed, X, LinkedIn",
             "heat": "Reels, TikTok, Shorts, IG feed, X, LinkedIn", "cartridges": "Reels, TikTok, Shorts, IG feed, X, LinkedIn",
             "the-drive": "Reels, TikTok, Shorts, IG feed", "recoater": "Reels, TikTok, Shorts, IG feed"}
    for p in ORDER: L.append(f"| {DAY[p]} | {NUM[p]} {p} | {where[p]} |")
    L += ["", "Weekdays, early evening in your time zone; the day-0 posts go out on a weekday morning so YouTube and LinkedIn get the whole day. After day +12, alternate renders with real build footage, about 3 posts a week.", ""]
    for plat, title, pats in (("instagram", "Instagram", ["reels/*.mp4", "feed/*.mp4"]), ("tiktok", "TikTok", ["videos/*.mp4"]),
                              ("youtube", "YouTube", ["shorts/*.mp4", "main/*.mp4"]), ("x", "X", ["videos/*.mp4"]),
                              ("linkedin", "LinkedIn", ["videos/*.mp4"])):
        L += [f"## {title}", "", "| File | Length | When | Caption | Hashtags |", "|---|---|---|---|---|"]
        for pat in pats:
            for f in sorted(glob.glob(os.path.join(R, plat, pat))):
                rel = os.path.relpath(f, R); b = os.path.basename(f)
                post = next((p for p in ORDER if f"_{p}" in b), "explainer" if "explained" in b or "explainer" in b else "reveal-trailer")
                cap = CAPTION.get(post, "How tenth works, part by part: SLS in 5 steps, heat, the two cartridges, the drive, the recoater and the laser. " + HONEST)
                when = DAY.get(post, "0")
                extra = []
                if os.path.exists(f[:-4] + "_cover.jpg"): extra.append(f"cover `{os.path.basename(f[:-4])}_cover.jpg`")
                if os.path.exists(f[:-4] + ".srt"): extra.append("`.srt`")
                if os.path.exists(f[:-4] + "_thumbnail_1280x720.jpg"): extra.append("thumbnail `_thumbnail_1280x720.jpg`")
                L.append(f"| [`{rel}`]({rel}){'<br>' + ', '.join(extra) if extra else ''} | {length(f)} | day {when} | {cap} | {TAGS[plat]} |")
        L.append("")
    L += ["YouTube explainer chapters (paste into the description): `youtube/main/YT_tenth-explained_chapters.txt`.", "",
          "## Website", "", "| File | Use |", "|---|---|",
          "| `website/hero-loop_1920x1080.mp4` + `_poster.jpg` | Silent seamless hero banner (autoplay, muted, loop, playsinline) |",
          "| `website/hero-loop_mobile_1080x1920.mp4` + `_poster.jpg` | Same, for phones |",
          "| `website/tenth-explained_16x9.mp4` + `.srt` + `_poster_1280x720.jpg` | The explainer, if you self-host it rather than embedding YouTube |", "",
          "## Specs", "",
          "| Platform | Size | Frame rate / codec | Length here | Platform limit (sweet spot) |", "|---|---|---|---|---|",
          "| Instagram Reels | 1080 × 1920 | 30 fps, H.264 High, AAC 48 kHz | 20-54 s | 3 min (15-60 s) |",
          "| Instagram feed | 1080 × 1350 | same | 20-54 s | posts as a Reel (15-60 s) |",
          "| TikTok | 1080 × 1920 | same | 20-54 s | 10 min upload (20-60 s) |",
          "| YouTube Shorts | 1080 × 1920 | same | 20-54 s | 3 min (under 60 s) |",
          "| YouTube main | 1920 × 1080 | 30 fps, H.264 High CRF 16, AAC 320k | 2:42 explainer, 0:54 trailer | 12 h (1-3 min for this) |",
          "| X | 1920 × 1080 or 1080 × 1080 | 30 fps, H.264, AAC | 32-54 s | 2:20 (under 60 s) |",
          "| LinkedIn | 1080 × 1080 (+ explainer 1920 × 1080) | same | 32 s-2:42 | 10 min (30-90 s) |", "",
          "9:16 safe zones: the headline sits clear of the top 220 px (account name), the bottom 480 px (caption and buttons) and the right-hand buttons, which clears Reels, TikTok and Shorts together. Covers keep the title inside the 3:4 crop the Instagram and TikTok grids show.", ""]
    L += ["## Still needs real footage (or a new render)", "",
          "- **The cartridge rolling in, the cam lever and the spring contacts.** Only the 2D diagram exists. Film it as soon as one cartridge and its pin board are built, and swap it into post 06.",
          "- **Any close-up of the cartridge wiring or connections.** Every render of the drive base still shows the old round GX plugs, so the posts avoid those angles (and crop the bottom of two orbit shots).",
          "- **The machine's side panel** still has the old row of round connectors in the CAD render (only the clean half of the turntable is used), and the open-door and x-ray shots show the optics bench, which stays off camera.",
          "- **A piston visibly stepping down one layer.** No render shows it clearly; \"3 · drop\" uses the top-down layer shot. A dial-indicator close-up of the real 0.1 mm step would be better.",
          "- **A real part coming out of real powder.** The gear in posts 02 and 03 is a false-colour render.",
          "- **The heat-test numbers.** Post 05 says 150–180 °C, the design target. Replace it with a real thermocouple reading when the first heat test runs.",
          "",
          "## How these were made and checked", "",
          "- `make_ready.py` builds every video beat by beat: one Holden voice line (Higgsfield `seed_audio`, preset voice `3c9d6053-6334-592c-8997-4e325286af3f`), the clips that show what it says, and one headline. `make_diagrams.py` draws the spring-contact diagram. `export_ready.py` writes this folder, and `make_profile_art.py` the profile art.",
          "- Clips were audited frame by frame against the 2026-11-25 design (`qc/audit/`). Nothing used shows the GX plugs, the optics bench, the inside of the bins or a moving gantry. Heater labels are blank (no 120 V).",
          "- `qc_ready.py` checked every master for size, 30 fps, H.264/AAC, length, -14 LUFS and peaks ≤ -1.4 dBFS (all pass), and made review sheets with a frame at every voice line beside the words, plus the 9:16 UI zones (`qc/ready/`).",
          "- Not checked by ear: the new voice lines were generated from the exact text in `VO_SCRIPTS.md` and their lengths fit, but listen through each video once before posting.", ""]
    open(os.path.join(R, "README.md"), "w").write("\n".join(L) + "\n")

if __name__ == "__main__":
    profiles(); website_loops(); v = video_set(); readme()
    print(f"{len(v)} videos placed in {os.path.relpath(R, HERE)}/")
