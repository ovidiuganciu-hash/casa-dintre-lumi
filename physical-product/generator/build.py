"""Build HTML sources for every printable: home sheets (A4) and production sheets.
The PDFs themselves are rendered by scripts/render-pdf.cjs."""
import base64, html, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from components import *

SRC = ROOT / "physical-product/html"; SRC.mkdir(parents=True, exist_ok=True)
TY = ROOT / "design/typography"
def face(fam, file, wt, st="normal"):
    o = ""
    for s, rng in (("latin-ext", "U+0100-02BA,U+1E00-1E9F,U+20A0-20C0"), ("latin", "U+0000-00FF,U+2000-206F,U+2190-2193,U+00B7,U+2212")):
        b = base64.b64encode((TY / f"{file}-{s}-{wt}-{st}.woff2").read_bytes()).decode()
        o += f"@font-face{{font-family:'{fam}';font-weight:{wt};font-style:{st};src:url(data:font/woff2;base64,{b});unicode-range:{rng}}}"
    return o
FONTS = face("Alegreya", "alegreya", 400) + face("Alegreya", "alegreya", 400, "italic") + face("Alegreya", "alegreya", 700) + face("Cormorant Garamond", "cormorant-garamond", 600) + face("Alegreya Sans", "alegreya-sans", 700)
CSS = """*{box-sizing:border-box;margin:0;padding:0}body{background:#fff}.pg{position:relative;overflow:hidden;break-after:page}
.cp{position:absolute}.cl{position:absolute;overflow:hidden}.cl svg,.ov{position:absolute;overflow:visible}.tx{position:absolute}.tx p{margin:0 0 .62em}.tx p:last-child{margin:0}.b{font-weight:600}.mid{display:flex;align-items:center}
.cp svg text{font-variant-ligatures:none}.hd{position:absolute;font:3mm Alegreya;color:#666}"""
def svg(body, w, h, x=0, y=0, cls=""): return f'<svg class="{cls}" style="left:{x}mm;top:{y}mm;width:{w}mm;height:{h}mm" viewBox="0 0 {w} {h}">{body}</svg>'
def texts(c):
    o = ""
    for b in c.boxes:
        o += f'<div class="tx {b["cls"]}" data-c="{c.id}" style="left:{b["x"]:.2f}mm;top:{b["y"]:.2f}mm;width:{b["w"]:.2f}mm;height:{b["h"]:.2f}mm;font:{"600" if b["cls"]=="b" else "400"} {b["size"]}mm/{b["lh"]} {b["font"]!r};color:{b["color"]};text-align:{b["align"]}">{b["html"]}</div>'
    return o
CUT, FOLD = "#555", "#2b7c8a"
uid = [0]
def uniq(s):
    """svg ids must be unique per document"""
    import re
    uid[0] += 1; n = uid[0]
    return re.sub(r'(id="|url\(#)([\w-]+)', lambda m: f"{m[1]}{m[2]}_{n}", s)
def outline_d(c): return f"M0 0H{c.w}V{c.h}H0Z" if c.outline == "rect" else "" if c.outline == "none" else c.outline
def place(c, x, y, rot=0, home=True):
    """home: clip at trim and draw cut guides. production: keep 3 mm bleed."""
    b = 0 if home else 3
    clip = ""
    if home and c.outline not in ("rect", "none"): clip = f'clip-path:path("{scale_path(c.outline)}");'
    inner = f'<div class="cl" style="left:{-b}mm;top:{-b}mm;width:{c.w+2*b}mm;height:{c.h+2*b}mm;{clip}">{svg(uniq(c.art), c.w, c.h, b, b)}<div style="position:absolute;left:{b}mm;top:{b}mm;width:{c.w}mm;height:{c.h}mm">{texts(c)}</div></div>'
    g = ""
    if home:
        holes = c.cut if c.home_pieces is None else ""
        if c.id == "rama": g += P(holes, "#fff", None)
        g += P(outline_d(c) + holes, "none", CUT, .25, 'stroke-dasharray="2 1.2"')
        if c.fold: g += P(c.fold if c.id == "scara" or c.id.startswith("sigiliu-") else ticks(c), "none", FOLD, .25, 'stroke-dasharray=".6 1.2"')
    tr = f"transform:rotate({rot}deg);transform-origin:0 0;" if rot else ""
    return f'<div class="cp" data-id="{c.id}" style="left:{x}mm;top:{y}mm;width:{c.w}mm;height:{c.h}mm;{tr}">{inner}{svg(g, c.w, c.h, cls="ov")}</div>'
def ticks(c):
    """fold marks only at the paper edge, so they never cross text"""
    import re
    m = re.match(r"M(\S+) (\S+)([HV])(\S+)", c.fold); x, y = float(m[1]), float(m[2])
    return f"M0 {y}h6M{c.w} {y}h-6" if m[3] == "H" else f"M{x} 0v6M{x} {c.h}v-6"
def scale_path(d):
    import re
    k = 96 / 25.4; out = []
    for cmd, args in re.findall(r"([A-Za-z])([^A-Za-z]*)", d):
        v = [float(z) for z in re.findall(r"-?\d*\.?\d+", args)]
        if cmd == "A": v = [z * k if i % 7 in (0, 1, 5, 6) else z for i, z in enumerate(v)]
        else: v = [z * k for z in v]
        out.append(cmd + " ".join(f"{z:g}" for z in v))
    return "".join(out)
def piece(c, pc, cx, cy):
    """one scrambled piece with its centre at cx, cy"""
    xs = [p[0] for p in pc["poly"]]; ys = [p[1] for p in pc["poly"]]; mx, my = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    uid[0] += 1; i = f"pc{uid[0]}"; d = "M" + "L".join(f"{a} {b}" for a, b in pc["poly"]) + "Z"
    return G(f'<clipPath id="{i}"><path d="{d}"/></clipPath>' + G(uniq(c.art), "", f'clip-path="url(#{i})"') + P(d, "none", CUT, .25, 'stroke-dasharray="2 1.2"'), f"translate({cx} {cy}) rotate({pc['rot']}) translate({-mx} {-my})")
def page(body, name, w=210, h=297, header=True):
    hd = ""
    if header:
        hd = f'<div class="hd" style="left:10mm;top:4.6mm">{html.escape(name)} · imprimați la 100%</div>' + svg(L(150, 7, 200, 7, "#222", .3) + L(150, 5.5, 150, 8.5, "#222", .3) + L(200, 5.5, 200, 8.5, "#222", .3) + T(148, 8, "50 mm", 3, "#666", anchor="end"), 210, 297, cls="ov")
    return f'<section class="pg" style="width:{w}mm;height:{h-.05}mm">{hd}{body}</section>'
def doc(name, pages, w=210, h=297):
    s = f'<!DOCTYPE html><html lang="ro"><meta charset="utf-8"><title>{html.escape(name)}</title><style>@page{{size:{w}mm {h}mm;margin:0}}{FONTS}{CSS}</style><body>{"".join(pages)}</body></html>'
    return s

def sheets_for(name, layout):
    """layout: list of pages; page = list of (id, x, y[, rot]) or ('pieces', id, cols, rows, cellw, cellh)"""
    out = []
    for n, pg in enumerate(layout):
        b = ""
        for it in pg:
            if it[0] == "pieces":
                _, id_, cols, cw, ch, a, z, y0 = it; c = BY[id_]; s = ""
                for q, pc in enumerate(c.home_pieces[a:z]): s += piece(c, pc, 10 + cw * (q % cols + .5), y0 + ch * (q // cols + .5))
                b += svg(s, 210, 297, cls="ov")
            else: b += place(BY[it[0]], *it[1:])
        out.append(page(b, f"{name} · foaia {n+1} din {len(layout)}"))
    return out
X = 10; Y = 12
HOME = {
 "00_Cutie": ("În cutie", [[("scrisoare", X, Y)], [("start", X, Y)], [("amplasare", X, Y)], [("capac", X, Y)]]),
 "01_Plic_Bufnita": ("Plicul Bufnița", [[("casa-lac", X, Y)], [("rama", 22, 20)]]),
 "02_Plic_Vulpea": ("Plicul Vulpea", [[("masa", 200, Y, 90)], [("obiect-cana", 12, 14), ("obiect-carte", 70, 14), ("obiect-cheie", 128, 14), ("obiect-fruct", 12, 94), ("obiect-lingura", 70, 94), ("legi", 12, 150 + 24)][:5] + [("sigiliu-materie", 128, 94)], [("legi", 12, 14)]]),
 "03_Plic_Ariciul": ("Plicul Ariciul", [[("harta", X, Y), ("pasi", 12, 208)], [("dictionar", 12, 14), ("calator", 112, 14)]]),
 "04_Plic_Cerbul": ("Plicul Cerbul", [[("camera-pranz", 15, 14), ("camera-seara", 15, 144)], [("camera-dimineata", 15, 14), ("nota-memorie", 15, 144), ("sigiliu-memorie", 125, 144)]]),
 "05_Plic_Pisica": ("Plicul Pisica", [[("pieces", "pod", 3, 63, 66, 0, 9, 14)], [("pieces", "pod", 3, 63, 66, 9, 12, 14), ("nota-pod", 15, 90)]]),
 "06_Plic_Broasca": ("Plicul Broasca", [[("ghicitori", 12, 14), ("sigiliu-reflexie", 136, 14), ("fasie-2", 12, 158), ("fasie-3", 12, 196), ("fasie-1", 12, 234)], [("martori", 12, 14)]]),
 "07_Plic_Liliacul": ("Plicul Liliacul", [[("scara", 10, 14), ("nota-scara", 134, 14)]]),
 "08_Plic_Ursul": ("Plicul Ursul", [[("mesaj-" + k, X, Y)] for k in ("pana", "felinar", "ancora", "clopot")]),
 "09_Plic_Iepurele": ("Plicul Iepurele", [[("pieces", "nucleu", 3, 63, 60, 0, 9, 14)], [("nota-nucleu", 12, 14), ("samanta", 122, 14)], [("certificat", X, Y)]]),
 "10_Etichete": ("Etichete pentru plicuri", [[("eticheta-" + k, 12 + (i % 2) * 96, 14 + (i // 2) * 134) for i, k in enumerate(ENV[a:a + 4])] for a in (0, 4)] + [[("eticheta-iepurele", 12, 14)] + [("sigiliu-plic", 112 + (i % 2) * 42, 14 + (i // 2) * 42) for i in range(4)] + [("sigiliu-plic", 12 + (i % 4) * 44, 150 + (i // 4) * 42) for i in range(9)]]),
 "11_Cutie_prototip": ("Ambalaj de acasă", [[("coperta-fata", X, Y)], [("coperta-spate", X, Y), ("cotor", X, 218), ("cotor", X, 256)]]),
}
def production():
    for c in C_:
        if c.env == "ambalaj-acasa": continue
        m = 10; W, H = c.w + 2 * m, c.h + 2 * m; marks = ""
        for x in (m, m + c.w):
            marks += L(x, 1, x, 5.5, "#000", .1) + L(x, H - 5.5, x, H - 1, "#000", .1)
        for y in (m, m + c.h): marks += L(1, y, 5.5, y, "#000", .1) + L(W - 5.5, y, W - 1, y, "#000", .1)
        p1 = page(place(c, m, m, home=False) + svg(marks, W, H, cls="ov"), "", W, H, False)
        tech = P(outline_d(c) + c.cut, "none", "#e6007e", .25) + (P(c.fold, "none", "#009fe3", .25, 'stroke-dasharray="2 1"') if c.fold else "")
        p2 = page(svg(G(tech, f"translate({m} {m})") + marks + T(W / 2, H - 2, f"CUT magenta / FOLD cyan · {c.id} · {c.w:g} x {c.h:g} mm", 2.4, "#000"), W, H, cls="ov"), "", W, H, False)
        yield c.id, doc(c.title, [p1, p2], W, H), W, H

if __name__ == "__main__":
    jobs = []
    allp = []
    for k, (n, lay) in HOME.items():
        pg = sheets_for(n, lay); allp += pg
        (SRC / f"home_{k}.html").write_text(doc(n, pg), "utf8"); jobs.append(dict(html=f"home_{k}.html", pdf=f"release/print-at-home/Plicuri_si_piese/{k}.pdf", pages=len(pg)))
    (SRC / "home_TOATE.html").write_text(doc("Casa dintre lumi, set complet", allp), "utf8"); jobs.append(dict(html="home_TOATE.html", pdf="release/print-at-home/Casa_dintre_lumi_TOT_SETUL_A4.pdf", pages=len(allp)))
    for id_, s, w, h in production():
        (SRC / f"prod_{id_}.html").write_text(s, "utf8"); jobs.append(dict(html=f"prod_{id_}.html", pdf=f"release/production-kit/print-files/{id_}.pdf", pages=2))
    (SRC / "jobs.json").write_text(json.dumps(jobs, indent=1)); print(len(allp), "home sheets,", len(jobs), "documents")
