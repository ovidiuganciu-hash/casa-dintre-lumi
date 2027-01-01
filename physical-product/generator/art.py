"""Original vector artwork for Casa dintre lumi. All units are millimetres."""
import math, random

NIGHT, TEAL, GOLD, IVORY, COPPER, PARCH, INK = "#14233d", "#1f5560", "#b98a3c", "#f8f1df", "#a8603f", "#ecdcb8", "#22283a"
PALE = "#d9c08a"

def f(x): return f"{x:.2f}".rstrip("0").rstrip(".")
def P(d, fill="none", stroke=None, w=.4, extra=""):
    s = f' stroke="{stroke}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' if stroke else ""
    return f'<path d="{d}" fill="{fill}"{s} {extra}/>'
def R(x, y, w, h, fill="none", stroke=None, sw=.4, rx=0, extra=""):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{rx}" fill="{fill}"{s} {extra}/>'
def C(x, y, r, fill="none", stroke=None, sw=.4, extra=""):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{fill}"{s} {extra}/>'
def L(x1, y1, x2, y2, c=INK, w=.3, extra=""):
    return f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" {extra}/>'
def T(x, y, s, size=4, fill=INK, font="Alegreya", anchor="middle", weight=400, style="normal", extra=""):
    return (f'<text x="{f(x)}" y="{f(y)}" font-size="{size}" fill="{fill}" font-family="{font}" text-anchor="{anchor}" '
            f'font-weight="{weight}" font-style="{style}" {extra}>{s}</text>')
def G(body, tr="", extra=""): return f'<g transform="{tr}" {extra}>{body}</g>'

# ------------------------------------------------------------------ glyphs, box -10..10
def _star(n, ro, ri, a0=-90):
    pts = []
    for i in range(2 * n):
        r = ro if i % 2 == 0 else ri; a = math.radians(a0 + 180 * i / n)
        pts.append(f"{f(r*math.cos(a))} {f(r*math.sin(a))}")
    return "M" + "L".join(pts) + "Z"
def spiral(turns=2.6, r=9, cw=1):
    pts = []
    for i in range(90):
        t = i / 89; a = t * turns * 2 * math.pi
        pts.append(f"{f(r*t*math.cos(a)*cw)} {f(r*t*math.sin(a))}")
    return "M" + "L".join(pts)
_G = {
 "stea": [("f", _star(5, 9.5, 4))],
 "soare": [("f", "M0 -4.6A4.6 4.6 0 1 0 0 4.6A4.6 4.6 0 1 0 0 -4.6Z")] + [("s", f"M{f(6.3*math.cos(a))} {f(6.3*math.sin(a))}L{f(9.4*math.cos(a))} {f(9.4*math.sin(a))}") for a in [k*math.pi/4 for k in range(8)]],
 "luna": [("f", "M8.6 3.4A9 9 0 1 1 -1.4 -8.9A7.2 7.2 0 0 0 8.6 3.4Z")],
 "nor": [("f", "M-6 6A4 4 0 0 1 -6.5 -1.8A5 5 0 0 1 2 -4.5A4.4 4.4 0 0 1 8 0A3.2 3.2 0 0 1 7 6Z")],
 "cheie": [("s", "M-8 0A4 4 0 1 1 0 0A4 4 0 1 1 -8 0M0 0H9M9 0V4M5.6 0V3.2")],
 "pana": [("s", "M-7 9C-4 2 0 -4 7 -9C8 -3 5 4 -3 5.5M-5 5L4 -5M-2.6 2.2L3.4 1.4M0 -1L5.5 -2")],
 "clopot": [("f", "M0 -9C5 -8 5.5 -3 6 1C6.3 3.4 8 4.2 8 5.6H-8C-8 4.2 -6.3 3.4 -6 1C-5.5 -3 -5 -8 0 -9Z"), ("f", "M-2 7A2 2 0 0 0 2 7Z")],
 "ancora": [("s", "M0 -5V9M-4 -2H4M-8 2C-8 7 -3 9 0 9C3 9 8 7 8 2M-8 2L-9.2 4.4M8 2L9.2 4.4M-2 -7A2 2 0 1 1 2 -7A2 2 0 1 1 -2 -7")],
 "spirala": [("s", spiral())],
 "ochi": [("s", "M-9 0C-5 -6.5 5 -6.5 9 0C5 6.5 -5 6.5 -9 0Z"), ("f", "M0 -3.2A3.2 3.2 0 1 0 0 3.2A3.2 3.2 0 1 0 0 -3.2Z")],
 "val": [("s", "M-9 -3C-6 -8 -3 -8 0 -3C3 2 6 2 9 -3M-9 4C-6 -1 -3 -1 0 4C3 9 6 9 9 4")],
 "scoica": [("s", "M0 8C-10 2 -9 -7 0 -8C9 -7 10 2 0 8ZM0 8L-5 -6M0 8V-8M0 8L5 -6M-3 8H3")],
 "peste": [("s", "M-8 0C-3 -6.5 4 -5 6 0C4 5 -3 6.5 -8 0ZM5.5 0L9.4 -4V4Z"), ("f", "M-4.3 -1.8A1 1 0 1 0 -4.3 .2A1 1 0 1 0 -4.3 -1.8Z")],
 "felinar": [("s", "M-5 -4H5L4 7H-5+0ZM-3 7V9H3V7M-3 -4L0 -7L3 -4M0 -7V-9.4".replace("H-5+0Z", "H-4Z")), ("f", "M0 -1.5C2.4 1 1.7 4.6 0 4.6C-1.7 4.6 -2.4 1 0 -1.5Z")],
 "coroana": [("s", "M-8 6V-4L-4 1L0 -7L4 1L8 -4V6ZM-8 8.6H8")],
 "pasare": [("s", "M-9 -3C-5 -6 -2 -5 0 0C2 -5 5 -6 9 -3M0 0L-2 5M0 0L2 5")],
 "frunza": [("s", "M0 9C-9 4 -7 -4 0 -9C7 -4 9 4 0 9ZM0 9.6V-4M0 4L-4 1M0 4L4 1M0 0L-3 -2.6M0 0L3 -2.6")],
 "melc": [("s", "M-9 7H6C9 7 9.5 3 8.5 0M8.5 0L7 -3M8.5 0L10 -3"), ("s", "M5.5 4.4A6.2 6.2 0 1 1 3 -4.6A4.4 4.4 0 1 1 -3 3A3 3 0 1 1 1 -2")],
 "cana": [("s", "M-7 -6H4V5C4 7.4 2.6 8 1 8H-4C-5.6 8 -7 7.4 -7 5ZM4 -3C9.5 -4 9.5 4 4 3.4")],
 "carte": [("s", "M0 -6C-3 -8 -6 -8 -9 -7V6C-6 5 -3 5 0 7C3 5 6 5 9 6V-7C6 -8 3 -8 0 -6ZM0 -6V7")],
 "fruct": [("s", "M0 -4C-3 -6.4 -8 -5 -8 1C-8 6 -4 9.4 0 7.6C4 9.4 8 6 8 1C8 -5 3 -6.4 0 -4ZM0 -4C0 -7 1 -8 2.4 -9")],
 "lingura": [("s", "M-9 4.6A4 3 -35 1 1 -2.4 0A4 3 -35 1 1 -9 4.6M-2.4 0L9 -8")],
 "materie": [("s", "M-9 7L-2 -7L2 0L4 -3L9 7ZM-4.6 -1.6L-2 1L0 -3")],
 "memorie": [("s", "M-6 -9H6M-6 9H6M-5 -9C-5 -3 5 3 5 9M5 -9C5 -3 -5 3 -5 9"), ("f", "M-3.6 8.2C-2 4 2 4 3.6 8.2Z")],
 "reflexie": [("s", "M0 -9C5 -2 6 1 6 3.4A6 6 0 0 1 -6 3.4C-6 1 -5 -2 0 -9ZM-3 4A3 3 0 0 0 0 7")],
 "ecou": [("s", "M0 -8.6A8.6 8.6 0 1 0 0 8.6A8.6 8.6 0 1 0 0 -8.6Z")],
}
def glyph(name, x=0, y=0, size=10, color=INK, w=1.5, rot=0):
    k = size / 20
    b = "".join(P(d, fill=color if t == "f" else "none", stroke=color, w=w if t == "s" else .5) for t, d in _G[name])
    return G(b, f"translate({f(x)} {f(y)}) rotate({rot}) scale({k:.4f})")

# constellations used as envelope identities
_A = {
 "bufnita": ("Bufnița", "-7,-9 -4,-5 0,-6 4,-5 7,-9 7,2 4,8 0,9 -4,8 -7,2|-3,-2|3,-2|0,1", "0-1 1-2 2-3 3-4 4-5 5-6 6-7 7-8 8-9 9-0 10-12 11-12"),
 "vulpea": ("Vulpea", "-8,-9 -4,-4 4,-4 8,-9 9,0 3,5 0,9 -3,5 -9,0|-3,0|3,0", "0-1 1-2 2-3 3-4 4-5 5-6 6-7 7-8 8-0 9-6 10-6"),
 "ariciul": ("Ariciul", "-9,5 -6,1 -6,-5 -3,-3 -1,-8 2,-4 5,-7 6,-2 9,-1 8,5 0,6|-7,3", "0-1 1-2 2-3 3-4 4-5 5-6 6-7 7-8 8-9 9-10 10-0 11-1"),
 "cerbul": ("Cerbul", "0,9 -3,3 -3,-1 0,-2 3,-1 3,3 -6,-5 -9,-4 -6,-9 6,-5 9,-4 6,-9", "0-1 1-2 2-3 3-4 4-5 5-0 2-6 6-7 6-8 4-9 9-10 9-11"),
 "pisica": ("Pisica", "-3,-9 -1,-6 2,-6 4,-9 4,-3 1,-1 4,5 3,9 -4,9 -3,1 -3,-4 8,7 9,2", "0-1 1-2 2-3 3-4 4-5 5-6 6-7 7-8 8-9 9-10 10-0 7-11 11-12"),
 "broasca": ("Broasca", "-5,-7 0,-5 5,-7 7,0 9,6 4,8 2,4 -2,4 -4,8 -9,6 -7,0", "0-1 1-2 2-3 3-4 4-5 5-6 6-7 7-8 8-9 9-10 10-0"),
 "liliacul": ("Liliacul", "-2,-6 0,-4 2,-6 3,-2 9,-6 8,2 4,1 0,7 -4,1 -8,2 -9,-6 -3,-2", "0-1 1-2 2-3 3-4 4-5 5-6 6-7 7-8 8-9 9-10 10-11 11-0"),
 "ursul": ("Ursul", "-9,0 -7,-5 0,-6 6,-5 9,-2 7,1 6,8 3,8 2,3 -4,3 -5,8 -8,8", "0-1 1-2 2-3 3-4 4-5 5-6 6-7 7-8 8-9 9-10 10-11 11-0"),
 "iepurele": ("Iepurele", "-2,-2 -5,-9 -1,-4 2,-9 2,-3 5,0 2,2 6,7 2,9 -6,9 -8,6 -5,2", "0-1 1-2 2-3 3-4 4-5 5-6 6-7 7-8 8-9 9-10 10-11 11-0"),
}
def animal_name(k): return _A[k][0]
def constellation(k, x=0, y=0, size=40, color=PALE, star=None, w=.45):
    pts = [tuple(map(float, p.split(","))) for p in _A[k][1].replace("|", " ").split()]
    s = size / 20; o = ""
    for e in _A[k][2].split():
        a, b = map(int, e.split("-")); o += L(pts[a][0], pts[a][1], pts[b][0], pts[b][1], color, w / s, 'opacity=".75"')
    for i, (px, py) in enumerate(pts):
        r = .95 if i % 3 == 0 else .62
        o += G(P(_star(4, r * 1.7, r * .55), fill=star or color), f"translate({px} {py})")
    return G(o, f"translate({f(x)} {f(y)}) scale({s:.4f})")

# ------------------------------------------------------------------ identity
def order_symbol(x=0, y=0, size=30, color=GOLD, bg=None):
    """Order of Guardians: a window inside three concentric, broken orbits."""
    o = C(0, 0, 10, bg or "none", color, .35) + C(0, 0, 8.9, "none", color, .2)
    for i in range(24):
        a = i * math.pi / 12; r = 9.45
        o += C(r * math.cos(a), r * math.sin(a), .22 if i % 2 else .38, color)
    o += P("M-3.6 5V-1A3.6 3.6 0 0 1 3.6 -1V5Z", "none", color, .5) + L(0, -4.6, 0, 5, color, .35) + L(-3.6, .6, 3.6, .6, color, .35)
    o += P("M-5.2 6.2H5.2M-4.3 7.2H4.3", "none", color, .35)
    for a, r in ((-150, .55), (-90, .55), (-30, .38)):        # two large prints and a small one
        o += C(6.9 * math.cos(math.radians(a)), 6.9 * math.sin(math.radians(a)), r, color)
    return G(o, f"translate({f(x)} {f(y)}) scale({size/20:.4f})")
def logo(x, y, w=120, color=GOLD, sub=True, light=IVORY):
    k = w / 120
    o = order_symbol(0, -20, 24, color)
    o += T(0, 4, "Casa dintre lumi", 17, light, "Cormorant Garamond", weight=600)
    o += L(-46, 9.5, -5, 9.5, color, .35) + L(5, 9.5, 46, 9.5, color, .35) + G(P(_star(4, 2, .6), fill=color), "translate(0 9.5)")
    if sub: o += T(0, 18.5, "FEREASTRA DISPĂRUTĂ", 5.4, color, "Alegreya", extra='letter-spacing="1.3"')
    return G(o, f"translate({f(x)} {f(y)}) scale({k:.4f})")
def corner_frame(w, h, m=5, c=GOLD, sw=.35):
    o = R(m, m, w - 2 * m, h - 2 * m, "none", c, sw) + R(m + 1.6, m + 1.6, w - 2 * m - 3.2, h - 2 * m - 3.2, "none", c, sw * .5)
    for x, y, sx, sy in ((m, m, 1, 1), (w - m, m, -1, 1), (m, h - m, 1, -1), (w - m, h - m, -1, -1)):
        o += G(P("M0 9C4 9 9 4 9 0M0 5.5C2.6 5.5 5.5 2.6 5.5 0", "none", c, sw) + C(3, 3, .7, c), f"translate({x} {y}) scale({sx} {sy})")
    return o
def stars(w, h, n, seed=1, color=PALE, y0=0):
    r = random.Random(seed); o = ""
    for _ in range(n):
        x, y, s = r.uniform(0, w), r.uniform(y0, h), r.choice([.18, .25, .3, .45])
        o += C(x, y, s, color, extra=f'opacity="{r.uniform(.4,1):.2f}"')
    return o
def prints(x, y, sizes=(1, 1, .62), gap=6, c=INK):
    """Signature marks: three finger prints."""
    o = ""
    for i, s in enumerate(sizes):
        b = "".join(P(f"M{-2.1+j*.55:.2f} {2.6-j*.3:.2f}C{-2.2+j*.55:.2f} {-3.4+j*.75:.2f} {2.2-j*.55:.2f} {-3.4+j*.75:.2f} {2.1-j*.55:.2f} {2.6-j*.3:.2f}", "none", c, .32) for j in range(4))
        o += G(b, f"translate({f(x+i*gap)} {f(y)}) scale({s})")
    return o
def arch(x, y, w, h):  # x centre, y bottom
    r = w / 2
    return f"M{f(x-r)} {f(y)}V{f(y-h+r)}A{f(r)} {f(r)} 0 0 1 {f(x+r)} {f(y-h+r)}V{f(y)}Z"
def tree(x, y, h, seed=4, c="#22314a", leaves=None, w0=None, depth=8):
    """Recursive branching tree growing up from x, y."""
    r = random.Random(seed); segs = []; tips = []
    def go(px, py, a, ln, w, d):
        qx, qy = px + ln * math.cos(a), py + ln * math.sin(a)
        cx, cy = (px + qx) / 2 + r.uniform(-.08, .08) * ln, (py + qy) / 2
        segs.append(P(f"M{f(px)} {f(py)}Q{f(cx)} {f(cy)} {f(qx)} {f(qy)}", "none", c, round(w, 2)))
        if d == 0 or w < .12: tips.append((qx, qy, a)); return
        if d < depth - 2: tips.append((qx, qy, a + r.uniform(-1, 1)))
        for s in (-1, 1): go(qx, qy, a + s * r.uniform(.22, .6), ln * r.uniform(.68, .86), w * .68, d - 1)
    go(x, y, -math.pi / 2, h * .24, w0 or h * .045, depth)
    o = "".join(segs)
    if leaves:
        for (tx, ty, a) in tips:
            o += G(P("M0 0C1 -1.1 2.4 -1 3 0C2.4 1 1 1.1 0 0Z", fill=r.choice(leaves)), f"translate({f(tx)} {f(ty)}) rotate({f(math.degrees(a)+r.uniform(-50,50))}) scale({h/110:.2f})")
    return o
def moon(x, y, r, c="#f0dca6"): 
    return C(x, y, r * 1.5, c, extra='opacity=".10"') + C(x, y, r * 1.22, c, extra='opacity=".16"') + C(x, y, r, c) + \
        C(x - r * .3, y - r * .2, r * .17, "#d9bf80", extra='opacity=".6"') + C(x + r * .32, y + r * .3, r * .24, "#d9bf80", extra='opacity=".5"') + C(x + r * .1, y - r * .5, r * .1, "#d9bf80", extra='opacity=".6"')

# ------------------------------------------------------------------ the house
def window(x, y, w=15, h=21, lit=1, curtain=0, label=None, line="#e9d6a2"):
    glass = "#f0c766" if lit else "#2d4762"
    o = P(arch(x, y, w + 3.4, h + 2), "#6f6a78") + P(arch(x, y, w, h), glass, "#2a2a3c", .5)
    o += L(x, y, x, y - h, "#2a2a3c", .55) + L(x - w / 2, y - h * .52, x + w / 2, y - h * .52, "#2a2a3c", .55)
    if curtain:
        col = "#9a4f3a"
        o += P(f"M{x-w/2+.3} {y-.3}V{y-h+w/2}C{x-w/2+1} {y-h+2} {x-2} {y-h+1} {x-.6} {y-h+.6}C{x-1} {y-h*.5} {x-4} {y-h*.3} {x-w/2+2.4} {y-.3}Z", col, "#5e2d22", .3)
        o += P(f"M{x+w/2-.3} {y-.3}V{y-h+w/2}C{x+w/2-1} {y-h+2} {x+2} {y-h+1} {x+.6} {y-h+.6}C{x+1} {y-h*.5} {x+4} {y-h*.3} {x+w/2-2.4} {y-.3}Z", col, "#5e2d22", .3)
    o += R(x - w / 2 - 2.6, y, w + 5.2, 1.8, "#8d8794", "#2a2a3c", .3)
    if label: o += C(x, y - h - 6.6, 4.1, "#22314a", PALE, .35) + glyph(label, x, y - h - 6.6, 5.4, line, 1.9)
    return o
def house(p, water=False):
    """150 x 128 house, origin top-left of its box, ground line y=128."""
    sx, top, bw = 6, 24, 138
    o = P(f"M{sx-6} {top+4}L{sx+18} 4H{sx+bw-18}L{sx+bw+6} {top+4}Z", "#3b3350", "#1e1c30", .5)
    r = random.Random(9)
    for row in range(5):
        y = 8 + row * 4; off = row * 4.7
        o += L(sx + 15 - off, y, sx + bw - 15 + off, y, "#564c6e", .3)
        for k in range(34):
            x = sx + 15 - off + (bw - 30 + 2 * off) * (k + (.5 if row % 2 else 0)) / 34
            o += L(x, y, x, y + 4, "#564c6e", .22)
    for cx in (30, 112): o += R(cx, -6, 10, 15, "#5a4a58", "#1e1c30", .4) + R(cx - 1.2, -8, 12.4, 3, "#6f5c68", "#1e1c30", .4)
    o += R(sx, top + 4, bw, 100, "#5d6c80", "#1e1c30", .5)
    for _ in range(190):
        x, y = r.uniform(sx + 1, sx + bw - 7), r.uniform(top + 6, 125)
        o += R(round(x), round(y / 3) * 3, r.uniform(3, 6), 2.2, "none", "#4a5769", .25, .4)
    for gy in (60.5, 94): o += R(sx - 1, gy, bw + 2, 1.5, "#76859a", "#1e1c30", .25)
    sx2 = [20, 47.5, 75, 102.5, 130]; ys = [57, 90.5, 124]
    walled = {tuple(a) for a in p["walled"]}
    for i in range(3):
        for j in range(5):
            if (i, j) in walled and not water:
                x, y = sx2[j], ys[i]
                o += P(arch(x, y, 18.4, 23), "#667488", "#4a5769", .3)
                for q in range(6):
                    o += L(x - 7.6, y - 3 - q * 3, x + 7.6, y - 3 - q * 3, "#4a5769", .25)
                    for z in range(3): o += L(x - 5 + z * 5 + (q % 2) * 2, y - 3 - q * 3, x - 5 + z * 5 + (q % 2) * 2, y - q * 3, "#4a5769", .25)
                continue
            o += window(sx2[j], ys[i], lit=p["lit"][i][j], curtain=p["curtain"][i][j], label=p["symbols"][i][j])
    return o
def lake_scene(p, W=190, H=277):
    hor = 152
    o = '<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#14233d"/><stop offset="1" stop-color="#3f6a78"/></linearGradient><linearGradient id="wat" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a5563"/><stop offset="1" stop-color="#10203a"/></linearGradient></defs>'
    o += R(-4, -4, W + 8, hor + 4, "url(#sky)") + stars(W, 90, 110, 7) + moon(160, 20, 9)
    o += P(f"M-4 {hor}V120C20 108 30 118 50 112S120 104 140 112S180 106 {W+4} 118V{hor}Z", "#24455a")
    o += tree(178, hor - 2, 62, 11, "#1a2740") + tree(9, hor - 2, 44, 3, "#1a2740")
    o += G(house(p), "translate(20 24)")
    o += P(f"M-4 {hor+1}V{hor-3}C40 {hor-6} 150 {hor-6} {W+4} {hor-3}V{hor+1}Z", "#1b2c3a")
    o += R(-4, hor, W + 8, H - hor + 4, "url(#wat)")
    k = (H - hor) / 139
    o += G(G(house(p, True), "translate(20 -128)"), f"translate(0 {hor+1.5}) scale(1 {-k:.3f})", 'opacity=".86"')
    r = random.Random(2)
    for _ in range(95):
        y = r.uniform(hor + 3, H); x = r.uniform(0, W); ln = r.uniform(5, 24)
        o += P(f"M{f(x)} {f(y)}q{f(ln/4)} -.8 {f(ln/2)} 0t{f(ln/2)} 0", "none", r.choice(["#8fb9bd", "#16324a"]), .3, 'opacity=".55"')
    return o

def cover_scene(W, H, title=True, seed=6):
    """Night house on a hill; the outline of one glowing window floats where a room should be."""
    o = f'<defs><linearGradient id="cs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f1b33"/><stop offset=".62" stop-color="#1d4453"/><stop offset="1" stop-color="#3d7278"/></linearGradient><radialGradient id="glow"><stop offset="0" stop-color="#f3d78d" stop-opacity=".75"/><stop offset="1" stop-color="#f3d78d" stop-opacity="0"/></radialGradient></defs>'
    o += R(-50, -50, W + 100, H + 100, "url(#cs)") + stars(W, H * .62, int(W * H / 150), seed)
    cx = W / 2; by = H * .83; s = min(W / 190, H / 215)
    for r_ in (46, 58, 70): o += C(cx, by - 62 * s, r_ * s, "none", GOLD, .25, f'opacity=".5" stroke-dasharray="{r_*.4:.1f} 3"')
    o += moon(cx, by - 62 * s, 34 * s)
    o += P(f"M-50 {H+50}V{by+4}C{W*.2} {by-12} {W*.3} {by+2} {cx} {by-3}S{W*.8} {by-12} {W+50} {by+5}V{H+50}Z", "#16293a")
    b = ""
    def tower(x, w, h, roof):
        q = R(x, -h, w, h, "#1d2743", "#0e1730", .4) + P(f"M{x-3} {-h}L{x+w/2} {-h-roof}L{x+w+3} {-h}Z", "#2f2a48", "#0e1730", .4)
        return q + L(x + w / 2, -h - roof, x + w / 2, -h - roof - 5, GOLD, .4)
    b += tower(-38, 18, 52, 24) + tower(20, 17, 44, 20) + R(-24, -36, 48, 36, "#232f4f", "#0e1730", .4) + P("M-28 -36L-14 -56H16L28 -36Z", "#38324f", "#0e1730", .4) + tower(-9, 20, 62, 27)
    for x, y, w, h in ((-29, -34, 6, 9), (-29, -14, 6, 9), (28.5, -27, 5.5, 8), (28.5, -10, 5.5, 8), (1, -46, 6.5, 10), (-16, -18, 6, 9), (1, -22, 6.5, 10), (15, -18, 6, 9)):
        b += P(arch(x, y, w + 1.4, h + 1), "#0e1730") + P(arch(x, y, w, h), "#f0c766") + L(x, y, x, y - h, "#5a3d1c", .35) + L(x - w / 2, y - h * .5, x + w / 2, y - h * .5, "#5a3d1c", .35)
    b += P(arch(1, 0, 9, 13), "#6b3d2a", "#0e1730", .4) + C(3.6, -5, .5, GOLD)
    b += C(58, -38, 26, "url(#glow)") + P(arch(58, -28, 15, 22), "#f6e2a8", GOLD, .7, 'fill-opacity=".35" stroke-dasharray="2 1.4"') + L(58, -28, 58, -50, GOLD, .5, 'stroke-dasharray="2 1.4"') + L(50.5, -39, 65.5, -39, GOLD, .5, 'stroke-dasharray="2 1.4"')
    o += G(b, f"translate({f(cx)} {f(by)}) scale({s:.3f})")
    o += tree(W * .1, by + 8, 74 * s, 12, "#0f1c30") + tree(W * .93, by + 10, 54 * s, 21, "#0f1c30")
    o += P(f"M{cx-3*s} {by-1}C{cx-16*s} {by+14*s} {cx+22*s} {by+18*s} {cx-6*s} {H+50}H{cx+34*s}C{cx+40*s} {by+22*s} {cx+4*s} {by+14*s} {cx+5*s} {by-1}Z", "#a98a5a", extra='opacity=".55"')
    return o

# ------------------------------------------------------------------ the lost room
def clockface(x, y, r, hh, mm=0):
    o = C(x, y, r, "#f3e6c4", "#5b3a24", r * .16) 
    for i in range(12):
        a = math.radians(i * 30); o += L(x + r * .78 * math.sin(a), y - r * .78 * math.cos(a), x + r * .9 * math.sin(a), y - r * .9 * math.cos(a), INK, .3 if i % 3 else .55)
    ah, am = math.radians((hh % 12 + mm / 60) * 30), math.radians(mm * 6)
    return o + L(x, y, x + r * .46 * math.sin(ah), y - r * .46 * math.cos(ah), INK, .9) + L(x, y, x + r * .74 * math.sin(am), y - r * .74 * math.cos(am), INK, .5) + C(x, y, .6, INK)
def room(kind, W=180, H=122):
    """kind: dimineata, pranz, seara. Time may change light, candle, cat, flower,
    clock and curtains. Exactly one detail per picture is an Echo leaf."""
    k = {"dimineata": 0, "pranz": 1, "seara": 2}[kind]
    sky = ["#f3c9a0", "#a9d3dc", "#1c2f50"][k]; wall = ["#e9d9b9", "#efe4c8", "#b9ad9c"][k]; fl = ["#a97c50", "#b98a5b", "#7f6148"][k]
    o = R(0, 0, W, 84, wall) + R(0, 84, W, H - 84, fl)
    for i in range(19): o += P(f"M{i*10} 0V84", "none", "#c9b68d" if k < 2 else "#9f927f", .35)
    for i in range(5): o += L(0, 88 + i * i * 1.9 + i * 3, W, 88 + i * i * 1.9 + i * 3, "#6d4c31", .3)
    for i in range(13): o += L(90 + (i - 6) * 12, 84, 90 + (i - 6) * 26, H, "#6d4c31", .25)
    o += R(0, 81.5, W, 3, "#7a5536", "#4a3220", .3)
    # window, sky
    wx, wy = 90, 66
    o += P(arch(wx, wy, 47, 55), "#7a5536", "#4a3220", .5) + P(arch(wx, wy, 41, 51), sky)
    o += f'<clipPath id="rw{k}"><path d="{arch(wx, wy, 41, 51)}"/></clipPath>'
    inner = [C(76, 54, 6, "#f7e08b"), C(98, 27, 6, "#fff2b0"), C(80, 30, 5, "#f3e6b8") + stars(41, 30, 26, 5).replace('<circle', '<circle transform="translate(70 16)"')][k]
    inner += P("M66 66V58C74 52 82 58 90 55S106 52 114 58V66Z", ["#7d9a6b", "#6f9a63", "#1e3a3e"][k])
    inner += tree(101, 66, 44, 8, ["#4d3a2c", "#4d3a2c", "#0e1a2c"][k], depth=6)
    o += G(inner, "", f'clip-path="url(#rw{k})"') + L(wx, wy, wx, wy - 51, "#7a5536", 1.3) + L(wx - 20.5, wy - 27, wx + 20.5, wy - 27, "#7a5536", 1.3) + R(wx - 26, wy, 52, 3, "#8c6442", "#4a3220", .4)
    cw = [5, 3, 11][k]
    for s in (-1, 1):
        o += P(f"M{wx+s*29} 9L{wx+s*(29-cw-4)} 9C{wx+s*(29-cw-3)} 32 {wx+s*(29-cw/2)} 44 {wx+s*(27-cw/3)} 72H{wx+s*31}Z", "#2f6b73", "#173f47", .4)
        for q in range(3): o += P(f"M{wx+s*(28-q*cw/3)} 10C{wx+s*(28-q*cw/3)} 36 {wx+s*(29-q)} 50 {wx+s*(29-q*.8)} 71", "none", "#173f47", .3)
    o += L(56, 8.5, 124, 8.5, "#5b3a24", 1.3) + C(55, 8.5, 1.5, GOLD) + C(125, 8.5, 1.5, GOLD)
    # painting: boat; morning has a leaf for a sail
    o += R(15, 14, 31, 25, GOLD, "#5b3a24", .6) + R(18, 17, 25, 19, "#cfe0dc", "#5b3a24", .3) + P("M18 30q3 -2 6 0t6 0t6 0t7 0V36H18Z", "#4d8790") + P("M24 29H38L35.6 32.4H26.4Z", "#8a4b30", INK, .3)
    o += L(31, 29, 31, 19.5, INK, .45)
    if k == 0: o += P("M31 28C25 26 25.6 21.6 31 19.4C36.4 21.6 37 26 31 28ZM31 26L28.4 24.4M31 26L33.6 24.4M31 23.6L29.4 22.5M31 23.6L32.6 22.5", "#f8f1df", INK, .3)
    else: o += P("M31.5 20L37.5 28H31.5ZM30.4 21.6L25.6 28H30.4Z", "#f8f1df", INK, .3)
    o += clockface(148, 22, 9, [8, 12, 10][k])
    # shelf with books and lamp
    o += R(133, 41, 36, 2.2, "#7a5536", "#4a3220", .3)
    for i, (w, h, c) in enumerate(((3, 10, "#a8603f"), (2.6, 11.5, TEAL), (3.4, 9, GOLD), (2.6, 10.6, "#5d4a72"), (3, 9.6, "#3f6a4c"))): o += R(136 + i * 3.7, 41 - h, w, h, c, INK, .25) 
    o += P("M158 41V36A3.4 3.4 0 1 1 164.8 36V41Z", "#d8cdb2", INK, .3)
    # bed + pillow with four moons
    o += R(5, 53, 5, 38, "#7a5536", "#4a3220", .4, 1) + C(7.5, 52, 2.4, "#8c6442", "#4a3220", .4) + R(8, 72, 56, 15, "#8c6442", "#4a3220", .4) + R(61, 64, 4.4, 27, "#7a5536", "#4a3220", .4, 1)
    o += P("M9 74V66C14 63 56 64 62 68V77H9Z", "#f2ead6", "#6b6255", .4) + P("M30 66C40 62.6 56 64 62 68V80H30Z", "#8f3f3a", "#56231f", .4)
    for i in range(3): o += P(f"M{36+i*8} 65V80", "none", "#b9655a", .5)
    o += P("M10.5 67.5C10 58 11 56.5 13 57.2C18 58 24 58 30 57C32.4 56.6 33 59 32.4 67C26 68.6 17 68.6 10.5 67.5Z", "#dfe8ea", "#566", .4)
    for i in range(4): o += glyph("luna", 14.6 + i * 4.7, 62.6, 4.2, "#22406a", 1)
    # rug: star medallion; noon has a leaf
    o += f'<ellipse cx="92" cy="106" rx="43" ry="11.5" fill="#2f5f6b" stroke="#173f47" stroke-width=".5"/><ellipse cx="92" cy="106" rx="38.5" ry="9.6" fill="none" stroke="{PALE}" stroke-width=".7" stroke-dasharray="2.2 1.4"/>'
    med = "frunza" if k == 1 else "stea"
    for x, s in ((66, 9), (92, 15), (118, 9)): o += G(glyph(med, 0, 0, s, PALE, 1.7), f"translate({x} 106) scale(1.25 .82)")
    # table, teapot (moon; evening has a leaf), candle, vase
    o += P("M122 74H172L174 77H120Z", "#8c6442", "#4a3220", .4) + P("M126 77L123 104H126L130 77ZM168 77L171 104H168L164 77Z", "#7a5536", "#4a3220", .4)
    o += P("M134 74C130 68 132 62 139 61.6C146 62 148 68 144 74Z", "#c9d9d2", "#3c5552", .4) + P("M146 68C150 68 150 63 153 62.4", "none", "#3c5552", 1.5) + P("M132.6 64.5C127 63.5 127 71 132.4 71", "none", "#3c5552", 1.1) + P("M135.6 62C137 59.4 141 59.4 142.4 62Z", "#c9d9d2", "#3c5552", .4) + C(139, 59.4, .9, "#3c5552")
    o += glyph("frunza" if k == 2 else "luna", 139, 68, 7, "#8f3f3a", 1.8)
    ch = [13, 9, 5][k]
    o += P("M154 74H162L160.6 76H155.4Z", GOLD, INK, .3) + R(156.4, 74 - ch, 3.2, ch, "#f6efdc", "#857", .3) + L(158, 74 - ch, 158, 72.6 - ch, INK, .35)
    if k == 2: o += C(158, 70 - ch, 6, "#f7d77c", extra='opacity=".35"') + P(f"M158 {73-ch}C156 {70.6-ch} 157.6 {69-ch} 158 {67-ch}C158.6 {69-ch} 160 {70.6-ch} 158 {73-ch}Z", "#f2a33c")
    o += P("M164.6 74C163 70 165.4 68 165.4 66H169C169 68 171.4 70 169.8 74Z", "#5d4a72", INK, .3) + P("M167.2 66C167 60 168.4 57 167.4 53.5", "none", "#3f6a4c", .6)
    fy = 52.5
    if k == 0: o += P(f"M167.4 {fy+2}C165.4 {fy-1} 166.6 {fy-3} 167.4 {fy-4}C168.4 {fy-3} 169.4 {fy-1} 167.4 {fy+2}Z", "#c9573f", INK, .25)
    else:
        for a in range(0, 360, 60): o += G(f'<ellipse cx="0" cy="-2.8" rx="1.4" ry="2.5" fill="{"#c9573f" if k==1 else "#9a4a3c"}" stroke="{INK}" stroke-width=".2"/>', f"translate(167.4 {fy}) rotate({a})")
        o += C(167.4, fy, 1.2, "#f2c95c", INK, .2)
    # the cat
    cx, cy, fl2 = [(46, 64, 1), (110, 102, -1), (20, 110, 1)][k]
    cat = P("M-8 0C-9 -6 -3 -7.4 1 -6.4C1.6 -9 2 -10.4 2.6 -12L4.4 -10.2H7L8.8 -12C9.6 -9 9.6 -6.4 7.4 -5.2C8 -3 8 -1.4 8.4 0Z", "#3a3340", "#17131f", .4) + P("M-8 -1C-12 -1 -12 -6 -9.6 -7", "none", "#3a3340", 1.6) + C(4.6, -7.8, .5, "#e9c75f") + C(7.2, -7.8, .5, "#e9c75f")
    o += G(cat, f"translate({cx} {cy}) scale({fl2*.85} .85)")
    if k == 2: o += R(0, 0, W, H, "#1c2f50", extra='opacity=".16"')
    return o

# ------------------------------------------------------------------ final window picture (150 x 150)
def final_picture(key=True):
    S = 150
    o = '<defs><linearGradient id="fs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bcd8d6"/><stop offset=".55" stop-color="#f3e6c3"/><stop offset="1" stop-color="#ecd3a2"/></linearGradient></defs>'
    o += R(-4, -4, S + 8, S + 8, "#e3c795")
    o += f'<clipPath id="fw"><path d="{arch(75,128,128,120)}"/></clipPath>'
    i = R(0, 0, S, S, "url(#fs)")
    for q, c in ((30, "#fff6d8"), (22, "#ffefc0"), (14, "#ffe39a")): i += C(112, 36, q, c, extra='opacity=".55"')
    i += P("M0 112C26 96 50 110 76 102S126 96 150 106V150H0Z", "#b8cda0") + P("M0 122C36 110 80 124 150 114V150H0Z", "#9dbb8c")
    i += tree(70, 128, 112, 15, "#8d6f55", ["#8fb377", "#a5c487", "#79a06a", "#b7cf93"], w0=5, depth=8)
    o += G(i, "", 'clip-path="url(#fw)"')
    o += P(arch(75, 128, 128, 120), "none", "#9a6b43", 4.4) + P(arch(75, 128, 128, 120), "none", "#5f3f28", .5) + P(arch(75, 128, 119, 115), "none", "#5f3f28", .4)
    o += L(75, 128, 75, 10, "#9a6b43", 1.8) + L(13, 76, 137, 76, "#9a6b43", 1.8)
    o += P("M4 127H146L149 135H1Z", "#b07d50", "#5f3f28", .5) + R(4, 135, 142, 4, "#8f6140", "#5f3f28", .4)
    for a in range(7): o += P(f"M{6+a*21} 142c4 -3 8 3 12 0s6 -3 8 0", "none", "#a8865a", .45)
    # curls in the plaster, crossing tile joints
    r = random.Random(1)
    for (x, y, s) in ((9, 50, 1), (141, 50, -1), (9, 100, 1), (141, 100, -1), (50, 3, 1), (100, 3, 1)):
        o += G(P("M-6 8C-7 0 0 -7 5 -3C8 0 4 4 1.4 2", "none", "#8f6140", .6) + C(6.6, 4, .8, "#8f6140"), f"translate({x} {y}) scale({s} 1) rotate({r.randrange(-30,30)})")
    # a key lying on the sill across the centre joint line
    if key: o += G(glyph("cheie", 0, 0, 18, "#5a3a08", 2.1), "translate(100 122.6)")
    return o
