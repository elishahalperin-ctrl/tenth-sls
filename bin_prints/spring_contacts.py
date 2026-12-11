"""Cartridge spring contacts: the pad board (on the cartridge) and the pin board (on the machine).

    python3 spring_contacts.py  -> CUT_spring_contact_boards.dxf, spring_contacts_template.pdf   (plain Python, no libraries)

How it works
  Each cartridge has a small pad board screwed FACE UP on a tab behind its motor plate. A pin board sits right above it,
  fixed to the machine, with spring pins (P75 in R75-2W sockets) pointing DOWN.
  Lever down: the cartridge sits 5 mm low on its rollers, the pin tips are CLEAR above the pads, and it rolls in and out
  touching nothing. Lever up: the cam lifts the cartridge 5 mm, the deck dowels locate it in the first 1 mm, and the last
  part of the lift presses the pads up into the pins. No sliding, no plug, no wires to touch.

Both boards are cut from one 12 x 18 cm single-sided copper-clad FR4 board, 1.6 mm (8 fit, 4 needed).
  Pad board: score the copper into 36 islands along the SCORE lines (utility knife, 2-3 passes, or a Dremel), check every
  island is isolated with a meter, tin the pads lightly. Each wire comes up through its 1.0 mm hole at the island corner
  and is soldered on top there. The pin lands in the island centre (cross), away from the solder.
  Pin board: same islands, plus a 1.35 mm hole in every island centre. Push an R75-2W socket through from the copper side
  until its collar sits on the copper, solder the collar to its island (that holds it), then solder the wire to the socket
  TAIL on the top (non-copper) side, not to the island: the gap between the boards is only ~5.5 mm with the lever up.
  Push a P75 pin into the socket. Its M3 holes are at the MID-EDGES (the pad board's are at the corners), so the two
  boards' screw heads never stack up between the boards.
  The pin board hangs under the printed pin carrier (contacts_cad.py) on 4 x M3 x 6 button heads into heat-set inserts.

Plan view from ABOVE for both boards, rear of the machine at the top of the page, so a pad and the pin over it share a label.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))

PITCH = 5.08            # 0.2 in grid
N = 6                   # 6 x 6 = 36 positions
SCORE_W = 0.8           # isolation cut width -> pads ~4.3 mm square, takes ~+/-1.5 mm misalignment
BOARD = 44.0            # board outline, square
M3_AT = 18.5            # 4 x M3 clearance holes at (+/-M3_AT, +/-M3_AT)
M3_D = 3.4
SOCKET_D = 1.35         # R75-2W body is ~1.32 mm; 1.35-1.40 is the usual R75 mounting hole. Collar soldered, so 1.35 is fine
WIRE_D = 1.0            # pad board wire hole (22 AWG silicone)
WIRE_OFF = 1.35         # wire hole offset from the island centre, towards the island corner

# Pin stroke and height. MEASURE one pin (free length - fully pushed in) and set STROKE, then run this and contacts_cad.py.
STROKE = 2.3            # P75-H2: 16.5 mm free, 14.2 mm compressed (Adafruit P75-H2 data). The AliExpress listing gives none
PIN_TIP = 7.0           # tip below the pin board's copper face, pin free (socket collar on the copper). MEASURE yours:
                        # the carrier's jack screw takes it up, but contacts_cad.py uses it for the nominal height
LIFT = 5.0              # cam lift (eccentric 2.5 mm x 2)
COMPRESS = round(0.65 * STROKE, 2)      # working compression with the lever up
CLEAR = round(LIFT - COMPRESS, 2)       # gap between tips and pads with the lever down

# Row 0 is the rear row (top of the page). Same map on both cartridges.
MAP = [
    ["W+", "W+", "W+", "W+", "P+", "P+"],     # wall heater +24 V (4 pins, up to 5 A), piston heater +24 V (2 pins)
    ["0V", "0V", "0V", "0V", "0V", "PE"],     # heater 0 V return, shared (5 pins, up to 6.3 A); PE = earth bond
    ["A1", "A1", "A2", "A2", "B1", "B1"],     # Z motor, 2 pins per wire
    ["B2", "B2", "HM", "HM", "TW", "TW"],     # HM = home switch, TW = wall thermistor
    ["TP", "TP", "--", "--", "--", "--"],     # TP = piston thermistor, -- = spare (cooling-test probes later)
    ["PE", "--", "--", "--", "--", "--"],
]
LEGEND = [
    ("W+", "Wall heater +24 V (4 pins)", "cartridge KSD301 in series"),
    ("P+", "Piston heater +24 V (2 pins)", ""),
    ("0V", "Heater 0 V, shared (5 pins)", ""),
    ("A1 A2 B1 B2", "Z motor coil wires, 2 pins each", "A1/A2 = one coil"),
    ("HM", "Z home switch (2)", ""),
    ("TW", "Wall thermistor (2)", ""),
    ("TP", "Piston thermistor (2)", ""),
    ("PE", "Earth bond to cartridge metal (2)", "static: nylon powder"),
    ("--", "Spare (9): drill the pin board, leave empty", ""),
]


def m3_holes(kind):
    """pad board: 4 corners. pin board: 4 mid-edges, so screw heads on the two boards never face each other."""
    if kind == "pad":
        return [(sx * M3_AT, sy * M3_AT) for sx in (-1, 1) for sy in (-1, 1)]
    return [(M3_AT, 0.0), (-M3_AT, 0.0), (0.0, M3_AT), (0.0, -M3_AT)]


def centre(row, col):
    """Island centre, mm, origin at the board centre, +y = rear."""
    off = (N - 1) / 2
    return ((col - off) * PITCH, (off - row) * PITCH)


def score_lines():
    """Isolation cuts: lines halfway between islands, running the full grid plus 2 mm."""
    half = N / 2 * PITCH + 2.0
    lines = []
    for k in range(1, N):
        t = (k - N / 2) * PITCH
        lines.append(((t, -half), (t, half)))
        lines.append(((-half, t), (half, t)))
    # the outer ring of the grid: copper outside it is cut away from the islands too
    e = N / 2 * PITCH
    lines += [((-e, -e), (e, -e)), ((e, -e), (e, e)), ((e, e), (-e, e)), ((-e, e), (-e, -e))]
    return lines


def check():
    used = sum(1 for r in MAP for v in r if v != "--")
    pad = PITCH - SCORE_W
    edge = N / 2 * PITCH
    m3_gap = (M3_AT - M3_D / 2) - edge
    assert used == 27, used
    assert m3_gap > 1.5, m3_gap
    assert CLEAR >= 2.5, f"tips only {CLEAR} mm clear with the lever down: use a pin with less stroke or less compression"
    return dict(used=used, pad=pad, m3_gap=m3_gap)


# ---------- DXF (mm) ----------
def dxf():
    out = ["0", "SECTION", "2", "HEADER", "9", "$INSUNITS", "70", "4", "0", "ENDSEC", "0", "SECTION", "2", "ENTITIES"]
    def line(a, b, layer, dx=0.0):
        out.extend(["0", "LINE", "8", layer, "10", f"{a[0]+dx:.4f}", "20", f"{a[1]:.4f}", "11", f"{b[0]+dx:.4f}", "21", f"{b[1]:.4f}"])
    def circle(c, r, layer, dx=0.0):
        out.extend(["0", "CIRCLE", "8", layer, "10", f"{c[0]+dx:.4f}", "20", f"{c[1]:.4f}", "40", f"{r:.4f}"])
    def text(p, s, h, layer, dx=0.0):
        out.extend(["0", "TEXT", "8", layer, "10", f"{p[0]+dx:.4f}", "20", f"{p[1]:.4f}", "40", f"{h:.3f}", "1", s])
    for dx, name in ((0.0, "PAD"), (BOARD + 10.0, "PIN")):
        h = BOARD / 2
        p = [(-h, -h), (h, -h), (h, h), (-h, h)]
        for i in range(4): line(p[i], p[(i + 1) % 4], f"{name}_OUTLINE", dx)
        for c in m3_holes(name.lower()): circle(c, M3_D / 2, f"{name}_DRILL_3.4_M3", dx)
        for a, b in score_lines(): line(a, b, f"{name}_SCORE_COPPER", dx)
        for r in range(N):
            for c in range(N):
                x, y = centre(r, c)
                if name == "PAD":
                    circle((x + WIRE_OFF, y + WIRE_OFF), WIRE_D / 2, "PAD_DRILL_1.0_WIRE", dx)
                else:
                    circle((x, y), SOCKET_D / 2, "PIN_DRILL_1.35_SOCKET", dx)
                text((x - 1.6, y - 2.2), MAP[r][c], 0.9, f"{name}_LABEL", dx)
        text((-h, h + 2), f"{name} BOARD - plan from above, rear edge up", 2.0, f"{name}_LABEL", dx)
    out.extend(["0", "ENDSEC", "0", "EOF"])
    with open(os.path.join(HERE, "CUT_spring_contact_boards.dxf"), "w") as f:
        f.write("\n".join(out) + "\n")


# ---------- 1:1 template (PDF, US Letter) ----------
PT = 72 / 25.4
def pdf():
    W, H = 612, 792
    ops = []
    def stroke(w=0.6, dash=None, gray=0.0):
        ops.append(f"{w:.2f} w {gray:.2f} G " + (f"[{dash[0]} {dash[1]}] 0 d" if dash else "[] 0 d"))
    def seg(P, a, b, **k):
        stroke(**k); x1, y1 = P(*a); x2, y2 = P(*b); ops.append(f"{x1:.2f} {y1:.2f} m {x2:.2f} {y2:.2f} l S")
    def circ(P, c, r, fill=False, **k):
        stroke(**k); x, y = P(*c); r *= PT; kk = 0.5523 * r
        ops.append(f"{x+r:.2f} {y:.2f} m {x+r:.2f} {y+kk:.2f} {x+kk:.2f} {y+r:.2f} {x:.2f} {y+r:.2f} c "
                   f"{x-kk:.2f} {y+r:.2f} {x-r:.2f} {y+kk:.2f} {x-r:.2f} {y:.2f} c "
                   f"{x-r:.2f} {y-kk:.2f} {x-kk:.2f} {y-r:.2f} {x:.2f} {y-r:.2f} c "
                   f"{x+kk:.2f} {y-r:.2f} {x+r:.2f} {y-kk:.2f} {x+r:.2f} {y:.2f} c " + ("B" if fill else "S"))
    def text(x, y, s, size=8):
        s = s.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
        ops.append(f"0 g BT /F1 {size} Tf {x:.2f} {y:.2f} Td ({s}) Tj ET")

    def board(cx, cy, kind):
        P = lambda x, y: (cx + x * PT, cy + y * PT)
        h = BOARD / 2
        for a, b in (((-h, -h), (h, -h)), ((h, -h), (h, h)), ((h, h), (-h, h)), ((-h, h), (-h, -h))):
            seg(P, a, b, w=0.8)
        for a, b in score_lines(): seg(P, a, b, w=0.3, dash=(2, 1.5), gray=0.45)
        for c in m3_holes(kind):
            circ(P, c, M3_D / 2, w=0.5)
            seg(P, (c[0] - 2.5, c[1]), (c[0] + 2.5, c[1]), w=0.25); seg(P, (c[0], c[1] - 2.5), (c[0], c[1] + 2.5), w=0.25)
        for r in range(N):
            for c in range(N):
                x, y = centre(r, c)
                lab = MAP[r][c]
                if kind == "pad":
                    hx, hy = x + WIRE_OFF, y + WIRE_OFF
                    circ(P, (hx, hy), WIRE_D / 2, w=0.4)
                    seg(P, (x - 0.9, y), (x + 0.9, y), w=0.2, gray=0.5); seg(P, (x, y - 0.9), (x, y + 0.9), w=0.2, gray=0.5)
                else:
                    circ(P, (x, y), SOCKET_D / 2, w=0.4, gray=0.0 if lab != "--" else 0.55)
                    seg(P, (x - 1.6, y), (x + 1.6, y), w=0.2); seg(P, (x, y - 1.6), (x, y + 1.6), w=0.2)
                tx, ty = P(x - 1.9, y - 2.25)
                text(tx, ty, lab, 4.2)
        tx, ty = P(-h, h + 3)
        text(tx, ty, "REAR EDGE (towards the back of the machine)", 6.5)
        cap = (["PAD BOARD (on the cartridge, copper UP)", "Score the dashed lines. Drill 1.0 at the circles:",
                "wire up through, solder on top at the hole."]
               if kind == "pad" else
               ["PIN BOARD (on the machine, copper DOWN)", "Drill 1.35 at the crosshairs. Socket in from the",
                "copper side, solder its collar; wire to the TAIL on top."])
        for i, s in enumerate(cap):
            tx, ty = P(-h, -h - 6 - i * 3.6)
            text(tx, ty, s, 7 if i == 0 else 6.5)

    board(W / 2 - 1.9 * BOARD * PT / 2 - 12, 520, "pad")
    board(W / 2 + 1.9 * BOARD * PT / 2 + 12, 520, "pin")

    # 50 mm scale bar
    y0 = 395
    stroke(w=1.0); ops.append(f"{W/2 - 25*PT:.2f} {y0:.2f} m {W/2 + 25*PT:.2f} {y0:.2f} l S")
    for x in (-25, 25): ops.append(f"{W/2 + x*PT:.2f} {y0-5:.2f} m {W/2 + x*PT:.2f} {y0+5:.2f} l S")
    text(W / 2 - 120, y0 - 16, "Print at 100 % / Actual size. This bar must measure 50.0 mm.", 9)

    k = check()
    lines = [
        ("Tenth rev2 - cartridge spring contacts (make 2 of each board: one pair per cartridge, same map on both)", 10),
        (f"Blank PCB, single-sided FR4 1.6 mm, {BOARD:.0f} x {BOARD:.0f} mm. Grid {N} x {N} at {PITCH} mm, pads ~{k['pad']:.1f} mm square "
         f"(takes about +/-1.5 mm misalignment). 4 x M3 at {2*M3_AT:.0f} mm square.", 8),
        ("Both boards drawn in PLAN FROM ABOVE: the pin over a pad has the same label. The pin board's copper faces down onto the pads.", 8),
        (f"Height: with the lever UP set the pins {COMPRESS} mm compressed (about 2/3 of their {STROKE} mm stroke).", 8),
        (f"Lever DOWN the cartridge drops {LIFT:.0f} mm, leaving the tips {CLEAR} mm clear, so it rolls out touching nothing.", 8),
        ("Set the height with the carrier's M4 jack screw (contacts_cad.py): lever up, pins pushed in clearly, never bottomed.", 8),
        ("Lever switch: on the same carrier, pressed by the striker on the tab. It must click OPEN before any pin lets go.", 8),
        ("Before first power: with the lever up, meter every machine-side wire to its cartridge-side wire, and check no two pads short.", 8),
        ("Unload rule: UNLOAD macro first (heaters off, Z motor disabled), THEN lever down. The lever switch also cuts the walls in hardware.", 8),
        ("Do not laser cut FR4: score and snap, Wazer or saw, with a vacuum and a mask (glass dust).", 8),
    ]
    for i, (s, size) in enumerate(lines): text(36, 750 - i * 13, s, size)
    yl = 330
    text(36, yl, "Pin map", 10)
    for i, (code, what, note) in enumerate(LEGEND):
        text(36, yl - 15 - i * 12, code, 8); text(110, yl - 15 - i * 12, what, 8)
        if note: text(330, yl - 15 - i * 12, note, 8)
    text(36, yl - 15 - len(LEGEND) * 12 - 8,
         f"{k['used']} pins used per cartridge, 54 for both. Each P75 pin is counted at 1.5 A: walls 5 A / 4 pins, return 6.3 A / 5 pins.", 8)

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
    with open(os.path.join(HERE, "spring_contacts_template.pdf"), "wb") as f:
        f.write(buf)


if __name__ == "__main__":
    print(check(), f"compress {COMPRESS} mm, clear {CLEAR} mm")
    dxf(); pdf()
    print("wrote CUT_spring_contact_boards.dxf, spring_contacts_template.pdf")
