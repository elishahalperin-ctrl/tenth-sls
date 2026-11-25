"""Build-bin piston top, airflow version: the 50 x 50 heater pad stays centred, the air holes go in a ring around it.

    python3 piston_top_airflow.py   -> CUT_build_piston_top_airflow.dxf, build_piston_top_airflow_template.pdf,
                                       build_piston_top_airflow.svg   (plain Python, no libraries)

Plate: 1/4 in (6.35 mm) aluminium, 88.9 x 88.9 mm, origin at the plate centre, +Y = heater-lead side
(the side over the piston-base wire hole at 0, +22). The feed piston is unchanged: it never gets airflow.

Why a ring: the underside of the top is taken by the wiper + clamp bars (outer 12.7 mm band) and the heater pad
(centre 50 x 50). The only free underside is the 6.75 mm band between them, so the holes go there. Air from the
centre of the cake reaches them sideways through a coarse drainage screen laid under the felt.
"""
import math, os

HERE = os.path.dirname(os.path.abspath(__file__))

PLATE = 88.9            # build piston top, square
PAD = 50.0              # 24 V 15 W silicone pad, centred on the underside
BAR_IN = PLATE / 2 - 12.7   # inner edge of clamp bars / wiper opening = 31.75
HOLE_D = 3.0
RING = (PAD / 2 + BAR_IN) / 2   # 28.375: hole centres midway between pad edge and bar edge
N_SIDE = 9                       # holes per side including the corners
SKIP_LEAD = 3                    # holes left out at the middle of the +Y side, where the pad leads exit
M4 = [(sx * 38.1, sy * 38.1) for sx in (-1, 1) for sy in (-1, 1)] + [(38.1, 0), (-38.1, 0), (0, 38.1), (0, -38.1)]
SCREEN = 80.0           # drainage screen + 400-mesh, cut smaller than the plate so their edges are buried under felt
FELT = PLATE            # PTFE felt, full plate size, RTV-sealed to the solid border
BLANKET = 46.0          # ceramic blanket under the pad only, wrapped in foil tape


def holes():
    pitch = 2 * RING / (N_SIDE - 1)
    pts = set()
    for i in range(N_SIDE):
        t = -RING + i * pitch
        for p in ((t, -RING), (t, RING), (-RING, t), (RING, t)):
            pts.add((round(p[0], 3), round(p[1], 3)))
    mid = N_SIDE // 2
    lead = {round(-RING + (mid + k) * pitch, 3) for k in range(-(SKIP_LEAD // 2), SKIP_LEAD // 2 + 1)}
    pts = {p for p in pts if not (abs(p[1] - RING) < 1e-6 and p[0] in lead)}
    return sorted(pts), pitch


HOLES, PITCH = holes()


def check():
    r = HOLE_D / 2
    m_pad = (RING - r) - PAD / 2
    m_bar = BAR_IN - (RING + r)
    m_screen = SCREEN / 2 - (RING + r)
    area = len(HOLES) * math.pi * r * r
    return dict(holes=len(HOLES), pitch=PITCH, margin_pad=m_pad, margin_bar=m_bar, margin_screen=m_screen, open_mm2=area)


# ---------- DXF (R12 ASCII, mm) ----------
def dxf():
    out = ["0", "SECTION", "2", "HEADER", "9", "$INSUNITS", "70", "4", "0", "ENDSEC",
           "0", "SECTION", "2", "ENTITIES"]
    def line(a, b, layer):
        out.extend(["0", "LINE", "8", layer, "10", f"{a[0]:.4f}", "20", f"{a[1]:.4f}", "11", f"{b[0]:.4f}", "21", f"{b[1]:.4f}"])
    def circle(c, r, layer):
        out.extend(["0", "CIRCLE", "8", layer, "10", f"{c[0]:.4f}", "20", f"{c[1]:.4f}", "40", f"{r:.4f}"])
    def rect(s, layer):
        h = s / 2; p = [(-h, -h), (h, -h), (h, h), (-h, h)]
        for i in range(4): line(p[i], p[(i + 1) % 4], layer)
    rect(PLATE, "OUTLINE")
    for c in HOLES: circle(c, HOLE_D / 2, "DRILL_3MM_AIR")
    for c in M4: circle(c, 2.25, "REF_M4_UNCHANGED")
    rect(PAD, "REF_PAD_UNDERSIDE")
    rect(2 * BAR_IN, "REF_BAR_INNER_EDGE")
    rect(SCREEN, "REF_SCREEN_CUT")
    out.extend(["0", "ENDSEC", "0", "EOF"])
    with open(os.path.join(HERE, "CUT_build_piston_top_airflow.dxf"), "w") as f:
        f.write("\n".join(out) + "\n")


# ---------- 1:1 drilling template (PDF, US Letter) ----------
PT = 72 / 25.4
def pdf():
    W, H = 612, 792
    cx, cy = W / 2, 430
    ops = []
    def P(x, y): return cx + x * PT, cy + y * PT
    def stroke(w=0.6, dash=None, gray=0):
        ops.append(f"{w:.2f} w {gray:.2f} G " + (f"[{dash[0]} {dash[1]}] 0 d" if dash else "[] 0 d"))
    def rect(s, **k):
        stroke(**k); x, y = P(-s / 2, -s / 2); ops.append(f"{x:.2f} {y:.2f} {s*PT:.2f} {s*PT:.2f} re S")
    def circ(c, r, fill=False, **k):
        stroke(**k); x, y = P(*c); r *= PT; kk = 0.5523 * r
        ops.append(f"{x+r:.2f} {y:.2f} m {x+r:.2f} {y+kk:.2f} {x+kk:.2f} {y+r:.2f} {x:.2f} {y+r:.2f} c "
                   f"{x-kk:.2f} {y+r:.2f} {x-r:.2f} {y+kk:.2f} {x-r:.2f} {y:.2f} c "
                   f"{x-r:.2f} {y-kk:.2f} {x-kk:.2f} {y-r:.2f} {x:.2f} {y-r:.2f} c "
                   f"{x+kk:.2f} {y-r:.2f} {x+r:.2f} {y-kk:.2f} {x+r:.2f} {y:.2f} c " + ("B" if fill else "S"))
    def seg(a, b, **k):
        stroke(**k); x1, y1 = P(*a); x2, y2 = P(*b); ops.append(f"{x1:.2f} {y1:.2f} m {x2:.2f} {y2:.2f} l S")
    def text(x, y, s, size=9, absolute=False):
        if not absolute: x, y = P(x, y)
        s = s.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
        ops.append(f"BT /F1 {size} Tf {x:.2f} {y:.2f} Td ({s}) Tj ET")

    rect(PLATE, w=0.8)
    rect(PAD, w=0.4, dash=(3, 2), gray=0.5)
    rect(2 * BAR_IN, w=0.4, dash=(1, 2), gray=0.5)
    rect(SCREEN, w=0.4, dash=(6, 2), gray=0.6)
    for c in HOLES:
        circ(c, HOLE_D / 2, w=0.5)
        seg((c[0] - 2.2, c[1]), (c[0] + 2.2, c[1]), w=0.25)
        seg((c[0], c[1] - 2.2), (c[0], c[1] + 2.2), w=0.25)
    for c in M4: circ(c, 2.25, w=0.4, dash=(1.5, 1.5), gray=0.4)
    ops.append("0 g")
    text(-PLATE / 2, PLATE / 2 + 3, "+Y  HEATER-LEAD SIDE (scribe this edge; it goes over the piston-base wire hole)", 7)
    text(-PAD / 2 + 2, PAD / 2 - 5, "heater pad 50 x 50 on the UNDERSIDE (dashed)", 6)
    text(PLATE / 2 - 30, -PLATE / 2 + 1.5, "solid border: RTV the felt here", 5.5)
    text(-PAD / 2 + 2, -PAD / 2 + 2, "no holes inside the ring", 6)
    text(-BAR_IN + 1, -BAR_IN - 4.5, "dotted: clamp-bar / wiper inner edge", 5.5)
    text(-SCREEN / 2 + 1, -SCREEN / 2 + 1.5, "long dash: screen + 400-mesh cut 80 x 80", 5.5)

    y0 = 120
    stroke(w=1.0); ops.append(f"{cx - 25*PT:.2f} {y0:.2f} m {cx + 25*PT:.2f} {y0:.2f} l S")
    for x in (-25, 25): ops.append(f"{cx + x*PT:.2f} {y0-5:.2f} m {cx + x*PT:.2f} {y0+5:.2f} l S")
    text(cx - 95, y0 - 18, "Print at 100 % / Actual size. This bar must measure 50.0 mm.", 9, absolute=True)
    k = check()
    lines = [
        "Tenth rev2 - BUILD piston top, airflow version (1/4 in aluminium, 88.9 x 88.9). Feed piston: unchanged.",
        f"Drill {k['holes']} x 3.0 mm through at the crosshairs (ring {2*RING:.2f} mm square, pitch {PITCH:.2f} mm). "
        f"Grey dashed circles = existing M4, unchanged.",
        "Glue the template to the top face, centre-punch every crosshair, drill on a drill press, deburr both faces flat.",
    ]
    for i, s in enumerate(lines): text(40, 750 - i * 13, s, 8.5 if i else 10, absolute=True)

    content = "\n".join(ops).encode()
    objs = [b"<< /Type /Catalog /Pages 2 0 R >>",
            b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
            f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {W} {H}] /Contents 4 0 R /Resources << /Font << /F1 5 0 R >> >> >>".encode(),
            b"<< /Length " + str(len(content)).encode() + b" >>\nstream\n" + content + b"\nendstream",
            b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>"]
    buf = bytearray(b"%PDF-1.4\n"); offs = []
    for i, o in enumerate(objs, 1):
        offs.append(len(buf)); buf += f"{i} 0 obj\n".encode() + o + b"\nendobj\n"
    xref = len(buf)
    buf += f"xref\n0 {len(objs)+1}\n0000000000 65535 f \n".encode()
    for o in offs: buf += f"{o:010d} 00000 n \n".encode()
    buf += f"trailer\n<< /Size {len(objs)+1} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode()
    with open(os.path.join(HERE, "build_piston_top_airflow_template.pdf"), "wb") as f:
        f.write(buf)


# ---------- preview: plan + stack section (SVG) ----------
def svg():
    S = 3.2  # px per mm in the plan
    W, Hh = 1180, 560
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{Hh}" viewBox="0 0 {W} {Hh}" '
         'font-family="Helvetica,Arial,sans-serif" font-size="13">',
         f'<rect width="{W}" height="{Hh}" fill="#fff"/>']
    cx, cy = 200, 290
    def sq(s, **a):
        h = s / 2 * S
        attrs = " ".join(f'{k.replace("_", "-")}="{v}"' for k, v in a.items())
        o.append(f'<rect x="{cx-h:.1f}" y="{cy-h:.1f}" width="{2*h:.1f}" height="{2*h:.1f}" {attrs}/>')
    o.append('<text x="20" y="30" font-size="17" font-weight="bold">Build piston top: plan (top face)</text>')
    sq(PLATE, fill="#c9ccd1", stroke="#333", stroke_width=1.5)
    sq(2 * BAR_IN, fill="none", stroke="#888", stroke_dasharray="2 3")
    sq(PAD, fill="#e8b49a", fill_opacity=0.55, stroke="#b5552b", stroke_dasharray="6 3")
    for x, y in HOLES:
        o.append(f'<circle cx="{cx+x*S:.1f}" cy="{cy-y*S:.1f}" r="{HOLE_D/2*S:.1f}" fill="#222"/>')
    for x, y in M4:
        o.append(f'<circle cx="{cx+x*S:.1f}" cy="{cy-y*S:.1f}" r="{2.25*S:.1f}" fill="none" stroke="#555" stroke-dasharray="2 2"/>')
    o.append(f'<text x="{cx}" y="{cy+4}" text-anchor="middle" fill="#7a2f10">heater pad 50 x 50</text>')
    o.append(f'<text x="{cx}" y="{cy+20}" text-anchor="middle" fill="#7a2f10" font-size="11">(underside, unchanged)</text>')
    o.append(f'<text x="{cx}" y="{cy-PLATE/2*S-10}" text-anchor="middle" font-size="12">+Y: lead side, 3 holes left out</text>')
    k = check()
    o.append(f'<text x="20" y="{Hh-40}" font-size="12">{k["holes"]} x 3 mm holes, ring {2*RING:.1f} mm square, '
             f'pitch {PITCH:.1f} mm; {k["margin_pad"]:.1f} mm clear of the pad, {k["margin_bar"]:.1f} mm clear of the bars</text>')
    o.append(f'<text x="20" y="{Hh-22}" font-size="12">Open area {k["open_mm2"]:.0f} mm2. Dashed circles: existing M4, unchanged.</text>')

    # section (not to scale vertically)
    x0, x1 = 470, 1150
    o.append(f'<text x="{x0}" y="30" font-size="17" font-weight="bold">Stack, top to bottom (thickness exaggerated)</text>')
    rows = [
        ("Powder cake", "#efe6d2", 34, 100.0, "air moves straight down"),
        ("PTFE felt, full 88.9 sq. THE filter", "#f4f4f4", 16, PLATE, "border RTV-sealed to the solid aluminium"),
        ("400-mesh, 80 x 80", "#b9bec6", 6, SCREEN, "support only"),
        ("NEW: drainage screen, 80 x 80", "#8d96a3", 12, SCREEN, "aluminium window screen x2 or 16-20 mesh SS"),
        ("Aluminium top 6.35, ring of 3 mm holes", "#c9ccd1", 26, PLATE, "solid centre and solid border"),
        ("Heater pad 50 x 50 (centre)  |  holes open", "#e8b49a", 12, PAD, "pad unchanged"),
        ("Blanket 46 x 46, foil-wrapped, under pad only", "#e9e3c5", 22, BLANKET, "was 62 x 62: now clear of the holes"),
        ("Open gap under clamp bars, then G10 base (solid)", "#ffffff", 22, PLATE, "air exits sideways into the sealed plenum"),
    ]
    y = 60
    for name, col, h, wmm, note in rows:
        bw = 300 * min(wmm, 100.0) / 100.0; bx = x0 + 150 - bw / 2
        o.append(f'<rect x="{bx:.1f}" y="{y}" width="{bw:.1f}" height="{h}" fill="{col}" stroke="#666" stroke-width="0.8"/>')
        o.append(f'<text x="{x0+310}" y="{y+h/2+4}" font-size="12"><tspan font-weight="bold">{name}</tspan></text>')
        o.append(f'<text x="{x0+310}" y="{y+h/2+18}" font-size="11" fill="#555">{note}</text>')
        y += h + 20
    # flow arrows
    xr = 300 * RING / 100.0; ys = 186
    for ax, ay, bx, by in ((x0 + 150, 64, x0 + 150, ys - 4), (x0 + 150, ys, x0 + 150 - xr, ys), (x0 + 150, ys, x0 + 150 + xr, ys),
                           (x0 + 150 - xr, ys, x0 + 150 - xr, 330), (x0 + 150 + xr, ys, x0 + 150 + xr, 330)):
        o.append(f'<line x1="{ax:.1f}" y1="{ay}" x2="{bx:.1f}" y2="{by}" stroke="#1f6fd1" stroke-width="2.5" marker-end="url(#a)"/>')
    o.insert(2, '<defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">'
                '<path d="M0,0 L10,5 L0,10 z" fill="#1f6fd1"/></marker></defs>')
    o.append(f'<text x="{x0}" y="{Hh-22}" font-size="12" fill="#1f6fd1">Blue: air goes down through the felt, sideways in the screen, down the ring holes.</text>')
    o.append("</svg>")
    with open(os.path.join(HERE, "build_piston_top_airflow.svg"), "w") as f:
        f.write("\n".join(o))


def lateral_dp(q_lpm=15.0, k_screen=1e-9, h=0.0008, mu=1.9e-5, bore=0.09525):
    """pressure to push the air from over the pad sideways through the screen (disc model, conservative k)"""
    u = q_lpm / 60000 / bore ** 2       # superficial velocity through the cake
    a = PAD / 2000
    return mu * u * a * a / (4 * k_screen * h)


if __name__ == "__main__":
    dxf(); pdf(); svg()
    k = check()
    print(f"{k['holes']} holes, pitch {k['pitch']:.2f} mm, open {k['open_mm2']:.0f} mm2")
    print(f"clearance: pad {k['margin_pad']:.2f} mm, bars {k['margin_bar']:.2f} mm, screen edge {k['margin_screen']:.2f} mm")
    for q in (15, 41):
        print(f"screen side-flow pressure at {q} L/min: {lateral_dp(q):.0f} Pa (k=1e-9, conservative)")
