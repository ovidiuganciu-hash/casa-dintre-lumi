"""Solved diagrams and the internal walkthrough. SPOILERS."""
import html, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from build import *
import components as K
SP = json.loads((ROOT / "episodes/episode-01/physical/specs.json").read_text("utf8"))
MS = [json.loads((ROOT / f"episodes/episode-01/missions/m{i}.json").read_text("utf8")) for i in range(1, 10)]
RED = "#d1122b"
def ring(x, y, r, n=None): return C(x, y, r, "none", RED, 1.3) + (T(x + r + 3, y + 2, str(n), 7, RED, weight=700) if n else "")
def d1():
    o = lake_scene(D["reflection"]); sx = [20, 47.5, 75, 102.5, 130]; ys = [57, 90.5, 124]; k = (277 - 152) / 139
    for r, c in D["reflection"]["walled"]:
        ok = (r, c) == (1, 1); y = 153.5 + k * (128 - (ys[r] - 10)); o += C(20 + sx[c], y, 13 if ok else 11, "none", RED if ok else "#fff", 1.6, "" if ok else 'stroke-dasharray="2 2"')
    return o, 190, 277
def d2():
    o = BY["masa"].art
    for i, k in enumerate(D["laws"]["answer"]): o += glyph(k, 34 + i * 52.2, 98, 30, "#fff", 1.3)
    return o, 277, 190
def d3():
    p = D["corridor"]; m, c = 14, 27; q = [(m + b * c + c / 2, m + a * c + c / 2) for a, b in p["path"]]
    o = BY["harta"].art + P("M" + "L".join(f"{x} {y}" for x, y in q), "none", RED, 1.6, 'opacity=".8"')
    for a, b in p["echo_hits"]: o += ring(m + b * c + c / 2, m + a * c + c / 2, 8)
    return o, 190, 190
def d4():
    o = ""
    for i, (k, x, y, r) in enumerate((("dimineata", 31, 27, 19), ("pranz", 92, 106, 14), ("seara", 140, 67, 11))): o += G(room(k) + ring(x, y, r), f"translate({i*186} 0)")
    return o, 552, 122
def d5(): return bridge_art(), 200, 130
def d6():
    o = R(0, 0, 186, 96, "#fff")
    for n in range(3):
        for i in range(4):
            hr = n * 4 + i + 1; s, _ = half_word(D["mirror"]["words"][hr - 1], 23 + i * 46.5, 14); y = 18 + n * 30
            cid = f"h{hr}"; o += f'<clipPath id="{cid}"><rect x="0" y="-20" width="186" height="20"/></clipPath>'
            g = G(s, "", f'clip-path="url(#{cid})"'); o += G(g, f"translate(0 {y})") + G(g, f"translate(0 {y}) scale(1 -1)", 'opacity=".55"') + T(23 + i * 46.5, y - 9.5, str(hr), 5, RED if hr in (4, 12) else "#777", weight=700)
            if hr in (4, 12): o += R(1 + i * 46.5, y - 16, 44, 27, "none", RED, 1, 3)
    return o, 186, 96
def d7():
    v = D["stairs"]["visible"]; o = stairs_art(v)
    o = G(o, "translate(0 6)"); x0 = 150; s = 11; y = 8; pts = [(x0, y)]; lab = ""; yy = y; x = x0
    hid = D["stairs"]["hidden"]
    for k in range(1, 12):                       # side profile: each hidden pair doubles back behind
        if k in D["stairs"]["knocks"]: x += 5; pts.append((x, yy)); yy -= s; x += 0; pts.append((x, yy)); lab += T(x + 5, yy + s * .62, str(k), 4.4, RED, weight=700)
        elif k in hid: x += 3; pts += [(x, yy)]; yy += s; pts += [(x, yy)]; lab += T(x + 5, yy - s * .2, str(k), 4.4, RED, weight=700); x = x0; pts.append((x, yy))
        else: yy += s; pts.append((x, yy)); lab += T(x - 5, yy - s * .4, str(k), 4.4, INK, weight=700)
    o += P("M" + "L".join(f"{a} {b}" for a, b in pts), "none", NIGHT, .9) + lab + T(155, 78, "profil, văzut din lateral", 4.2, "#666")
    return o, 190, 100
def d8():
    o = R(0, 0, 178.2, 101.4, "#fff")
    for k in D["sheets"]["false"]: o += G(K.mosaic(k, 0, 0, bg=False), "", 'opacity=".72"')
    return o, 178.2, 101.4
def frame_over(k):
    """frame laid over the finished core with the spiral pointing at side k; result turned so the spiral is up."""
    b = core_art(); m = R(-7.5, -7.5, 165, 165, "#8f6140", extra='fill-opacity=".93"'); uid[0] += 1; i = f"mk{uid[0]}"
    holes = "".join(R(cc * 25 + 1.5, rr * 25 + 5, 22, 15, "#000") for rr, cc in D["core"]["holes"])
    fr = f'<mask id="{i}"><rect x="-12" y="-12" width="174" height="174" fill="#fff"/>{holes}</mask>' + G(m + glyph("ochi", 75, -3.6, 5.6, "#f3dfae", 1.9), "", f'mask="url(#{i})"')
    return uniq(G(b, f"rotate({-90*k} 75 75)")) + fr
def d9():
    o = G(BY["capac"].art + G(core_art(), "translate(20 20)"), "")
    for n, s in enumerate(D["core"]["order"] + ["ecou"]):
        x, y = 200 + (n % 2) * 96, 2 + (n // 2) * 96
        o += G(frame_over(K.puzzles.SIDES.index(s)), f"translate({x+5} {y+5}) scale(.5)") + glyph(s, x + 84, y + 10, 10, RED, 2) + T(x + 84, y + 24, str(n + 1) if n < 3 else "opț.", 6, RED, weight=700)
    return o, 392, 192
DIA = [d1, d2, d3, d4, d5, d6, d7, d8, d9]
def answer(st):
    a = st["answer"]; lab = {o["id"]: o["label"] for o in a.get("options", [])}
    if a["type"] == "text": return a["accept"][0].upper()
    if a["type"] == "choice": return lab[a["value"]].upper()
    if a["type"] in ("sequence", "choices"): return " · ".join(lab[v] for v in a["value"]).upper()
    if a["type"] == "texts": return " · ".join(x["accept"][0] for x in a["fields"]).upper()
ANS = {"m1": "SPIRALĂ", "m5": "ACASĂ", "m7": "TEI"}
BAN = "SPOILERE — NU SE INCLUDE ÎN CUTIA CLIENTULUI"
S_CSS = ".sp{position:absolute;left:14mm;top:12mm;width:182mm;font:3.75mm/1.34 Alegreya;color:#22283a}.sp h1{font:600 9mm/1.1 'Cormorant Garamond';color:#14233d;margin:1mm 0 2mm}.sp h2{font:600 5.4mm/1.2 'Cormorant Garamond';color:#1f5560;margin:3mm 0 1mm}.sp ol,.sp ul{padding-left:5mm}.sp .ban{font:700 3.2mm 'Alegreya Sans';color:#d1122b;letter-spacing:.2mm}.sp .ans{background:#14233d;color:#f0dca6;padding:2mm 3mm;font-weight:700;margin:2mm 0}.sp table{width:100%;border-collapse:collapse;font-size:3.6mm}.sp td,.sp th{border-bottom:.2mm solid #c9ad74;padding:1.1mm;text-align:left;vertical-align:top}.sp .dia{text-align:center;margin:2mm 0}.sp .dia svg{position:static;overflow:hidden}"
def spage(body): return f'<section class="pg" style="width:210mm;height:296.95mm"><div class="sp tx" data-c="solutii" style="height:278mm"><div class="ban">{BAN}</div>{body}</div></section>'
def walkthrough():
    graph = "<table><tr><th>Misiune</th><th>Plic (sigiliu)</th><th>Se deschide după</th><th>Răspuns</th><th>Durată estimată</th></tr>"
    for m in MS:
        e = EP["envelopes"][m["envelope"]]; a = ANS.get(m["id"]) or "<br>".join(answer(s) for s in m["stages"])
        graph += f"<tr><td>{m['id'].upper()} {m['title']}</td><td>{e['name']} ({e['seal']})</td><td>{' și '.join(x.upper() for x in m['requires']) or 'start'}</td><td>{a}</td><td>{SP[m['id']]['duration']}</td></tr>"
    pages = [spage(f"<h1>Cheia Gardienilor</h1><p>Ghid intern pentru Casa dintre lumi, Episodul 1, versiunea 3.0.</p><h2>Povestea adevărată</h2><p>Nera este casa. O cameră a fost uitată după ce copilul care dormea acolo a crescut. Într-o cameră goală orice vorbă se întoarce, așa că această cameră a devenit Ecoul: vorbește repetând vocea Nerei, singura pe care o cunoaște. Nu a furat nimeni nimic. Ecoul a șters frunzele de pe geam ca să arate că la el e iarnă, apoi le-a pus la loc pe tablou, covor și ceainic.</p><h2>Traseul și dependențele</h2>{graph}</table><p>M4 și M5 sunt active simultan. M6 și M7 sunt active simultan, după ce ambele misiuni anterioare sunt rezolvate.</p><h2>Finaluri</h2><p><b>Camera de acasă:</b> Ecoul tace, camera se întoarce. <b>Fereastra deschisă:</b> camera călătorește, Ecoul primește o voce a lui. Ambele cer trei confirmări. Răspunsul dat Ecoului după M8 și numele dat opțional schimbă textul finalului și al raportului.</p><h2>Obiecte refolosite</h2><ul><li>Prima scrisoare: M8 (semnătura, promisiunea) și M9 (inițialele).</li><li>Rama din M1: M9. Panoul din capac: M9.</li><li>Cele trei imagini din M4: perna, la M6. TEI din M7: M8.</li><li>Sigiliile MATERIE, MEMORIE, REFLEXIE: M9.</li></ul>")]
    for m, d in zip(MS, DIA):
        s = SP[m["id"]]; art_, w, h = d(); mw, mh = 182, 122 if m["id"] != "m4" else 60; k = min(mw / w, mh / h)
        dia = f'<div class="dia"><svg style="width:{w*k:.1f}mm;height:{h*k:.1f}mm" viewBox="0 0 {w} {h}">{uniq(art_)}</svg></div>'
        a = ANS.get(m["id"]) or " / ".join(answer(x) for x in m["stages"])
        hints = "".join(f"<h2>Indicii{' · etapa '+str(i+1) if len(m['stages'])>1 else ''}</h2><ol>{''.join('<li>'+x+'</li>' for x in st['hints'])}</ol>" for i, st in enumerate(m["stages"]))
        pages.append(spage(f"<h1>{m['id'].upper()} · {m['title']}</h1><div class='ans'>{a}</div>{dia}<h2>Pașii</h2><ol>{''.join('<li>'+x+'</li>' for x in s['steps'])}</ol>{hints}<h2>Recuperare</h2><p>{s['recovery']}</p>"))
    return doc("Cheia Gardienilor, SPOILERE", pages).replace(CSS, CSS + S_CSS)
if __name__ == "__main__":
    (SRC / "sol_walkthrough.html").write_text(walkthrough(), "utf8")
    (SRC / "jobs-solutions.json").write_text(json.dumps([dict(html="sol_walkthrough.html", pdf="release/solutions-SPOILERS/Solutii_complete_SPOILERE.pdf", pages=10)]))
    vd = ROOT / "solutions/puzzle-verification"; vd.mkdir(parents=True, exist_ok=True)
    for i, d in enumerate(DIA):
        a, w, h = d(); (vd / f"m{i+1}-solved.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}mm" height="{h}mm" viewBox="0 0 {w} {h}">{uniq(a)}</svg>', "utf8")
