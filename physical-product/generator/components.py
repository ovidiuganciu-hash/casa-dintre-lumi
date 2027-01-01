"""Every physical component of the kit, drawn at real size in millimetres.

A component is artwork that overshoots its trim box by 3 mm (bleed) plus a cut
path. The home build clips at the trim line; the production build keeps it.
"""
import json, math
from dataclasses import dataclass, field
from art import *
import art, puzzles
from puzzles import ROOT

D = puzzles.build()
EP = json.loads((ROOT / "episodes/episode-01/episode.json").read_text("utf8"))
LOC = json.loads((ROOT / "episodes/episode-01/locations/locations.json").read_text("utf8"))
ENV = list(EP["envelopes"])

@dataclass
class Comp:
    id: str; title: str; env: str; w: float; h: float; art: str
    boxes: list = field(default_factory=list)      # positioned text
    cut: str = ""                                    # extra cut paths (svg d)
    fold: str = ""                                   # fold lines (svg d)
    paper: str = "carton mat 300 g/m²"
    qty: int = 1
    note: str = ""
    outline: str = "rect"                           # rect | none | svg d
    home_pieces: list = None                         # scrambled variants for home printing

def box(x, y, w, h, html, size=4.2, align="left", color=INK, font="Alegreya", lh=1.32, cls=""):
    return dict(x=x, y=y, w=w, h=h, html=html, size=size, align=align, color=color, font=font, lh=lh, cls=cls)
DISP = "Cormorant Garamond"

def paper(w, h, tone=PARCH, frame=True, seed=1):
    import random
    r = random.Random(seed); o = R(-3, -3, w + 6, h + 6, tone)
    for _ in range(int(w * h / 420)):
        x, y = r.uniform(0, w), r.uniform(0, h)
        o += P(f"M{f(x)} {f(y)}q{f(r.uniform(-3,3))} {f(r.uniform(-1,1))} {f(r.uniform(-6,6))} {f(r.uniform(-2,2))}", "none", "#b99c66", .14, 'opacity=".45"')
    o += R(-3, -3, w + 6, h + 6, "none", "#c9ad74", 7, extra='opacity=".25"')
    return o + (corner_frame(w, h, 4, "#a5803f", .3) if frame else "")
def title(txt, w, y=10, size=8, color=NIGHT): return box(6, y, w - 12, size * 1.25, txt, size, "center", color, DISP, 1.1, "b")

def note_card(id, env, ttl, body, w=92, h=124, icon=None, seed=1, size=4.5, nt=""):
    a = paper(w, h, seed=seed)
    if icon: a += glyph(icon, w / 2, h - 15, 11, "#a5803f", 1.3)
    else: a += order_symbol(w / 2, h - 16, 15, "#a5803f")
    return Comp(id, ttl, env, w, h, a, [title(ttl, w, 10, 7.2), box(10, 24, w - 20, h - 50, body, size, lh=1.34)], note=nt)

C_ = []
def add(c): C_.append(c); return c

# ---------------------------------------------------------------- loose items
LETTER = [
 ("S", "eara trecută am găsit trei urme de degete pe geam."),
 ("U", "na era mai mică decât celelalte."),
 ("N", "u știu cine desenase, pe dinăuntru, un copac. Pe dinafară, altcineva îi ștersese toate frunzele."),
 ("T", "ot atunci, spre dimineață, fereastra a dispărut. Odată cu ea, a dispărut și camera."),
 ("C", "ând plouă, aud ploaia într-un loc în care n-ar trebui să mai fie nimic."),
 ("A", "m pus în cutie tot ce am putut salva. Unele lucruri par fără rost. Nu le aruncați."),
 ("S", "crisul meu poate fi copiat de Ecou. Țineți minte cum semnez și ce vă promit: nicio ușă nu se va deschide până când toți trei nu veți spune da."),
 ("A", "m să vă spun, dacă mă veți recunoaște, de ce n-am putut pleca niciodată de aici."),
]
def letter():
    w, h = 190, 277
    a = paper(w, h, seed=3) + order_symbol(95, 27, 26, "#a5803f")
    bx = [title("Dragii mei,", w, 43, 11)]; y = 62
    for cap, txt in LETTER:
        x = (20, 31, 24, 36, 22, 33, 20, 29)[len(bx) - 1]               # uneven indents: a handwritten page, not a list
        a += T(x + 5, y + 8.6, cap, 12, "#7d4a30", DISP, weight=600) + P(f"M{x-.5} {y+11.2}c3 1.6 7 1.6 11 -.6", "none", "#a5803f", .3)
        bx.append(box(x + 10.6, y + 1.6, 168 - x, 19, txt, 5.1, lh=1.24)); y += 21.6
    a += T(140, 244, "Nera", 13, NIGHT, DISP, weight=600, extra='transform="rotate(-3 140 244)"') + prints(133, 253)
    a += T(95, 268, "Păstrați această scrisoare.", 3.9, "#7a5f2e", style="italic")
    return Comp("scrisoare", "Prima scrisoare", "cutie", w, h, a, bx, paper="hârtie vergé crem 120 g/m²", fold="M0 138.5H190", note="Se împăturește o dată. Se pune deasupra tuturor pieselor.")
add(letter())

def lid():
    """Inner lid: looks like a decorative welcome panel; it is the base of the final board."""
    w = h = 190; m = 20
    a = R(-3, -3, w + 6, h + 6, NIGHT) + stars(w, h, 110, 5) + corner_frame(w, h, 3.5)
    a += R(m - 7.5, m - 7.5, 165, 165, "#1b2f4d", GOLD, .5) + R(m, m, 150, 150, PARCH, GOLD, .9)
    for i in (1, 2): a += L(m + 50 * i, m, m + 50 * i, m + 150, "#c9ad74", .25) + L(m, m + 50 * i, m + 150, m + 50 * i, "#c9ad74", .25)
    a += P(arch(95, 148, 128, 120), "none", "#c9ad74", .5) + P(arch(95, 148, 119, 115), "none", "#c9ad74", .25)
    for s, x, y in (("reflexie", 95, 6.2), ("materie", 183.8, 95), ("ecou", 95, 183.8), ("memorie", 6.2, 95)):
        a += C(x, y, 5.3, NIGHT, GOLD, .5) + glyph(s, x, y, 6.8, PALE, 1.9)
    for x in (55, 135): a += G(P(_sp := art._star(4, 2, .6), fill=GOLD), f"translate({x} 6.2)") + G(P(_sp, fill=GOLD), f"translate({x} 183.8)")
    a += T(95, 92, "Bine ați venit.", 11, "#8a6a30", DISP, weight=600) + T(95, 101, "Casa v-a păstrat locul.", 5.2, "#8a6a30", style="italic")
    return Comp("capac", "Panoul din capac", "cutie", w, h, a, paper="carton mat 300 g/m², lipit în interiorul capacului", note="Se lipește centrat în capac. Familia îl vede de la prima deschidere, fără nicio explicație.")
add(lid())

def start_guide():
    w, h = 190, 277
    a = paper(w, h, IVORY, seed=8) + order_symbol(95, 24, 22, "#a5803f")
    secs = [
     ("Înainte să începeți", "Aveți nevoie de un telefon, o tabletă sau un laptop, un creion, o oglindă mică, o lampă, o masă liberă și cam 90 de minute. Nu descărcați nimic și nu vă faceți cont. Deschideți aplicația <b>Casa dintre lumi</b> și apăsați <b>Pregătim casa</b>."),
     ("Ascundeți cele nouă plicuri (5–10 minute)", "Plicurile sunt sigilate și nu trebuie deschise acum. Alegeți împreună cum le ascundeți:<br><b>Împărțit:</b> fiecare ascunde trei plicuri, pe rând, fără să le spună celorlalți unde. Aplicația arată fiecăruia numai locurile lui.<br><b>O singură persoană:</b> urmează Ghidul de amplasare. La căutare, îi lasă pe ceilalți să conducă și poate ajuta cu „cald” și „rece”."),
     ("Cum se joacă", "Sunteți o singură echipă. Nu există roluri, secrete între voi sau piese care să aparțină cuiva. Aplicația vă spune ce plic căutați. Scrieți în aplicație cele trei cifre de pe eticheta lui, deschideți-l și întindeți totul pe masă.<br>Dacă găsiți un plic pe care casa nu l-a cerut, lăsați-l sigilat la locul lui."),
     ("Nu aruncați nimic", "Unele lucruri par fără rost la prima vedere. Păstrați cutia, scrisoarea și fiecare piesă până la sfârșit."),
     ("Dacă vă opriți", "Fiecare încercare are trei indicii. Cereți-le fără grijă: casa nu dă note. Când timpul expiră, aventura continuă."),
     ("În siguranță", "Nu urcați pe scaune, nu mutați mobila grea, nu căutați lângă aragaz, prize sau ferestre deschise. Nicio probă nu cere foc, întuneric, uși încuiate sau obiecte ascuțite. Piesele mici nu sunt potrivite pentru copiii sub 3 ani."),
    ]
    bx = [title("Înainte de prima bătaie", w, 38, 10)]; y = 56
    hs = [29, 45, 38, 23, 23, 34]
    for (t, b), hh in zip(secs, hs):
        a += G(P(art._star(4, 2.4, .7), fill=GOLD), f"translate(16 {y+3.4})")
        bx += [box(21, y, 152, 7, t, 5.2, color=TEAL, font=DISP, cls="b"), box(21, y + 7, 152, hh - 8, b, 4.05, lh=1.28)]; y += hh
    return Comp("start", "Ghidul de început", "cutie", w, h, a, bx, paper="hârtie offset 120 g/m²", fold="M0 138.5H190", note="Nu conține niciun răspuns.")
add(start_guide())

def placement():
    w, h = 190, 277
    a = paper(w, h, IVORY, seed=9); L_ = {l["id"]: l for l in LOC["locations"]}
    bx = [title("Ghidul de amplasare", w, 12, 10), box(20, 27, 150, 17, "Pentru cine ascunde plicurile. Aici nu veți găsi nimic despre ce se află în ele. Ordinea din listă este alfabetică, nu ordinea din joc.", 4.2, "center")]
    y = 47
    bx += [box(44, y, 58, 6, "Locul recomandat", 4, color=TEAL, cls="b"), box(108, y, 64, 6, "Altă variantă", 4, color=TEAL, cls="b")]; y += 7
    for k in sorted(ENV, key=art.animal_name):
        l = L_[LOC["defaults"][k]]
        a += C(27, y + 9, 8.2, NIGHT, GOLD, .4) + constellation(k, 27, y + 9, 12) + L(18, y + 19.4, 172, y + 19.4, "#c9ad74", .25)
        bx += [box(44, y + 1, 58, 17, f"<b>{art.animal_name(k)}</b><br>{l['primary']}", 4.3), box(108, y + 1, 64, 17, l["alternative"], 4.3, cls="mid")]; y += 20.6
    bx.append(box(18, y + 2, 154, 24, "<b>Siguranță.</b> " + LOC["safety"] + " Dacă un loc nu există la voi, alegeți varianta a doua sau bifați în aplicație locurile pe care le aveți.", 4.05))
    return Comp("amplasare", "Ghidul de amplasare", "cutie", w, h, a, bx, paper="hârtie offset 120 g/m²", fold="M0 138.5H190", note="Fără soluții. Persoana care așază plicurile poate juca.")
add(placement())

# ---------------------------------------------------------------- M1
add(Comp("casa-lac", "Casa și lacul", "bufnita", 190, 277, lake_scene(D["reflection"]), fold="M0 138.5H190", paper="hârtie mată 170 g/m²"))
def frame():
    w = 165; b = 7.5; c = 25
    a = R(-3, -3, w + 6, w + 6, "#8f6140") + R(3, 3, w - 6, w - 6, "none", "#5f3f28", .4) + R(b, b, 150, 150, "#a97b4f", "#5f3f28", .5)
    import random; r = random.Random(4)
    for _ in range(150):
        x, y = r.uniform(0, w), r.uniform(0, w); a += P(f"M{f(x)} {f(y)}q7 {f(r.uniform(-.9,.9))} 15 0", "none", "#6f4a2e", .18, 'opacity=".6"')
    for i in range(1, 6): a += L(b + c * i, b, b + c * i, b + 150, "#7a5536", .3) + L(b, b + c * i, b + 150, b + c * i, "#7a5536", .3)
    for i in range(6):
        for j in range(6): a += G(P(art._star(4, 2.6, .8), fill="none", stroke="#7a5536", w=.3), f"translate({b+c*(i+.5)} {b+c*(j+.5)})")
    a += C(82.5, 3.9, 3.5, "#5f3f28") + glyph("ochi", 82.5, 3.9, 5.6, "#f3dfae", 2)
    def eng(x, y, s, rot): return T(0, 1.4, s, 4.1, "#f3dfae", extra=f'letter-spacing="1" transform="translate({x} {y}) rotate({rot})"')
    a += eng(4, 82.5, "FĂRĂ PERDELE", -90) + eng(161, 82.5, "ÎNTRE DOUĂ LUMINI", 90) + eng(82.5, 161, "NUMAI APA MĂ MAI ȚINE MINTE", 0)
    cut = ""
    for (rr, cc) in D["core"]["holes"]:
        x, y = b + cc * c + 1.5, b + rr * c + 5; cut += f"M{x} {y}H{x+22}V{y+15}H{x}Z"
    return Comp("rama", "Rama ferestrei", "bufnita", w, w, a, cut=cut, paper="carton mat 350 g/m²", note="Se decupează conturul și cele trei deschideri. Nu se explică rostul ei.")
add(frame())

# ---------------------------------------------------------------- M2
def table():
    w, h = 277, 190
    a = R(-3, -3, w + 6, h + 6, "#9a6b43")
    import random; r = random.Random(6)
    for i in range(7): a += R(-3, i * 28 - 3, w + 6, 28, ["#9a6b43", "#a3744b", "#92633d"][i % 3], "#6d4729", .4)
    for _ in range(260): x, y = r.uniform(-3, w), r.uniform(0, h); a += P(f"M{f(x)} {f(y)}q{f(r.uniform(5,16))} {f(r.uniform(-1.2,1.2))} {f(r.uniform(18,34))} 0", "none", "#6d4729", .2, 'opacity=".5"')
    a += f'<ellipse cx="{w/2}" cy="98" rx="133" ry="66" fill="#d9c7a0" opacity=".34"/><ellipse cx="{w/2}" cy="98" rx="120" ry="52" fill="#e6d7b4" opacity=".28"/>'
    for i in range(5):
        x = 34 + i * 52.2; a += C(x, 98, 23.5, "#8a5d38", "#e6d7b4", .5, 'opacity=".85" stroke-dasharray="3 1.6"') + C(x, 98, 20.4, "none", "#e6d7b4", .2)
    a += glyph("soare", 21, 24, 26, "#f0c766", 1.2) + glyph("luna", w - 21, 24, 24, "#e9e4cf", 1.2)
    a += P(f"M38 24C90 12 190 12 {w-38} 24", "none", "#f0dca6", .35, 'stroke-dasharray="1 2.4"')
    for i in range(3): a += G(prints(0, 0, (1,), c="#e6d7b4"), f"translate({120+i*17} {166-(i%2)*5}) scale({[1.6,1.6,1][i]})")
    return Comp("masa", "Masa cu praf", "vulpea", w, h, a, fold="M138.5 0V190", paper="hârtie mată 170 g/m²", note="Cercurile sunt identice intenționat; forma lor nu ajută.")
add(table())
OBJ = {"cana": ("Cană goală", "ceramică"), "carte": ("Carte", "hârtie"), "fruct": ("Fruct", "din livadă"), "lingura": ("Lingură", "metal"), "cheie": ("Cheie", "metal")}
for k, (n, m_) in OBJ.items():
    w, h = 54, 76
    add(Comp("obiect-" + k, n, "vulpea", w, h, paper(w, h, IVORY, False, seed=len(k)) + corner_frame(w, h, 2.5, "#a5803f", .3) + C(27, 32, 19, TEAL, GOLD, .5) + glyph(k, 27, 32, 25, "#f8f1df", 1.1),
             [box(3, 56, 48, 8, n, 6, "center", NIGHT, DISP, 1.1, "b"), box(3, 64, 48, 6, m_, 3.7, "center", "#7a5f2e")], note="Înlocuiește obiectul real dacă nu îl aveți."))
add(note_card("legi", "vulpea", "Legile materiei",
  "<p>Puneți pe masă o cană goală, o carte, un fruct, o lingură și o cheie. Dacă vă lipsește ceva, folosiți cartonașul.</p><p>Ce a crescut din soare și ploaie a stat mereu la mijloc.</p><p>Cele două lucruri din metal dorm alături, de partea lunii.</p><p>Ce e gol și așteaptă să fie umplut nu se atinge de ce a crescut.</p><p>Ce deschide uși fuge cât poate de departe de ce se citește.</p>", 100, 138, size=4.7))

def artifact(k, title_, env, rank, verse):
    w, h = 64, 128
    a = R(-3, -3, 70, 67, NIGHT) + R(-3, 64, 70, 67, PARCH) + stars(64, 62, 26, len(k)) + C(32, 32, 24, "none", GOLD, .6) + C(32, 32, 22, "none", GOLD, .25)
    a += glyph("ochi" if 0 else k, 32, 30, 20, PALE, 1.2) + T(32, 47.5, title_, 5, PALE, DISP, weight=600, extra='letter-spacing=".6"')
    a += corner_frame(64, 64, 2.5) + G(corner_frame(64, 64, 2.5, "#a5803f", .3), "translate(0 64)")
    # inside: spiral points at the side sign; rank shown as windows lit
    a += glyph("ochi", 20, 86, 13, NIGHT, 1.5) + P("M30 86H42M39 83L42 86L39 89", "none", "#a5803f", .8) + C(50, 86, 7.4, NIGHT, GOLD, .4) + glyph(k, 50, 86, 9, PALE, 1.7)
    for i in range(3): a += P(arch(24 + i * 8, 106, 5, 7.5), "#f0c766" if i < rank else "#8b97a5", INK, .35) + (L(24 + i * 8 - 2, 104, 24 + i * 8 + 2, 100, INK, .3) + L(24 + i * 8 + 2, 104, 24 + i * 8 - 2, 100, INK, .3) if i >= rank else "")
    return Comp("sigiliu-" + k, "Sigiliul " + title_, env, w, h, a, [box(6, 109, 52, 14, verse, 3.5, "center", lh=1.2)], fold="M0 64H64", note="Se împăturește cu fața albastră în afară și se închide cu eticheta rotundă.")
add(artifact("materie", "MATERIE", "vulpea", 3, "Ce se poate atinge vorbește ultimul."))

# ---------------------------------------------------------------- M3
def corridor_map():
    p = D["corridor"]; w = 190; m = 14; c = 27
    a = paper(w, w, seed=12, frame=False) + corner_frame(w, w, 3.5, "#a5803f", .3) + R(m, m, 162, 162, "#f4e9cc")
    import random; r = random.Random(2)
    for i in range(6):
        for j in range(6):
            x, y = m + j * c, m + i * c
            if (i + j) % 2: a += R(x, y, c, c, "#ead9ad")
            for q in range(1, 4): a += L(x + 1, y + q * c / 4, x + c - 1, y + q * c / 4, "#c9ad74", .18)
            ch = p["letters"][i][j]
            if [i, j] in p["echo"]: a += C(x + c / 2, y + c / 2, 9, TEAL, GOLD, .5) + glyph("melc", x + c / 2, y + c / 2, 11, IVORY, 1.5)
            elif [i, j] == p["start"]: a += C(x + c / 2, y + c / 2, 10.5, "none", COPPER, .8, 'stroke-dasharray="2 1.3"') + P("M-2.6 4V-1.4A2.6 3.4 0 0 1 2.6 -1.4V4ZM-4.8 -1A1.1 1.6 0 1 1 -4.7 -1M-2.3 -5A1.1 1.6 0 1 1 -2.2 -5M1.4 -5.6A1.1 1.6 0 1 1 1.5 -5.6", COPPER, COPPER, .5, f'transform="translate({x+c/2+.6} {y+c/2+1})"')
            elif [i, j] == p["exit"]: a += P(arch(x + c / 2, y + c - 4, 13, 19), "#8a4b30", INK, .5) + P(arch(x + c / 2, y + c - 4, 9.5, 16.5), "none", "#e9c98e", .3) + C(x + c / 2 + 3.3, y + 15, .8, GOLD)
            else: a += T(x + c / 2, y + c / 2 + 3.4, ch, 10, NIGHT, DISP, weight=600)
    for wl in p["walls"]:
        (r1, c1), (r2, c2) = wl
        d = (m + c2 * c, m + r2 * c, m + c2 * c, m + (r2 + 1) * c) if r1 == r2 else (m + c2 * c, m + r2 * c, m + (c2 + 1) * c, m + r2 * c)
        a += L(*d, NIGHT, 1.9) + L(*d, "#6f86a0", .5)
    a += R(m, m, 162, 162, "none", NIGHT, 2.2) + R(m, m, 162, 162, "none", "#6f86a0", .5)
    return Comp("harta", "Planul coridorului", "ariciul", w, w, a, fold="M0 95H190", paper="hârtie mată 170 g/m²")
add(corridor_map())
def torn():
    w, h = 92, 124
    a = paper(w, h, seed=14, frame=False) + R(5, 5, 82, 90, "none", "#a5803f", .3)
    for i, s in enumerate(("soare", "luna", "stea", "nor")): a += glyph(s, 17, 35 + i * 13.4, 9, NIGHT, 1.6)
    a += P("M95 127H-3V86C6 83 10 88 19 84S30 75 41 79S52 64 62 69S80 56 95 60Z", "#fffdf6", "#a5803f", .35) + P("M41 79.8S52 65 62 70S80 57 95 61", "none", "#d9c08a", .8)
    return Comp("dictionar", "Dicționarul rupt", "ariciul", w, h, a,
        [title("Dicționarul pașilor", w, 9, 6.6), box(26, 31, 60, 8, "un pas spre dreapta", 4.8), box(26, 44.4, 34, 14, "merge mereu împotriva soarelui", 4.3, lh=1.15),
         box(10, 90, 74, 30, "Pe dalele cu melc, coridorul repetă ultimul pas. Litera pe care calcă pasul repetat e a lui. Pe celelalte le-am pierdut.", 4.7)], note="Ruptura este desenată. Nu se taie pe ea.")
add(torn())
def commands():
    w, h = 186, 26; a = R(-3, -3, w + 6, h + 6, TEAL) + R(2, 2, w - 4, h - 4, "none", GOLD, .35)
    for i, s in enumerate(D["corridor"]["commands"]): a += glyph(s, 25 + i * 17.6, 13, 11.5, IVORY, 1.6)
    a += P("M7 9L13 13L7 17", "none", GOLD, .8)
    return Comp("pasi", "Șirul pașilor", "ariciul", w, h, a)
add(commands())
add(Comp("calator", "Jetonul călătorului", "ariciul", 24, 24, R(-3, -3, 30, 30, COPPER) + C(12, 12, 10.4, "none", IVORY, .4) + C(12, 8, 2.9, IVORY) + P("M6.6 18.6C6.6 13.4 9 11.4 12 11.4S17.4 13.4 17.4 18.6Z", IVORY), outline="M12 0A12 12 0 1 1 12 24A12 12 0 1 1 12 0Z", paper="carton 1,5 mm"))

# ---------------------------------------------------------------- M4
for k, n in (("dimineata", "Camera, dimineața"), ("pranz", "Camera, la prânz"), ("seara", "Camera, seara")):
    add(Comp("camera-" + k, n, "cerbul", 180, 122, room(k) + R(-3, -3, 186, 3, INK) + R(-3, 122, 186, 3, INK) + R(-3, 0, 3, 122, INK) + R(180, 0, 3, 122, INK) + R(1.2, 1.2, 177.6, 119.6, "none", GOLD, .8), paper="hârtie mată 200 g/m²"))
add(note_card("nota-memorie", "cerbul", "Ce are voie timpul", "<p>Timpul are voie să schimbe ce arde, ce crește, ce umblă și ce se trage cu mâna.</p><p>Nu are voie să schimbe ce e pictat sau țesut.</p><p>În fiecare imagine, un singur lucru a fost atins de altcineva. Celelalte două imagini îl țin minte așa cum era.</p>", 100, 124))
add(artifact("memorie", "MEMORIE", "cerbul", 1, "Ce a fost vorbește primul."))

# ---------------------------------------------------------------- M5
def bridge_art(full=True):
    p = D["bridge"]; W, H = p["width"], p["height"]
    o = R(-3, -3, W + 6, 40, "#1d3a55") + stars(W, 30, 46, 3) + C(168, 13, 6.5, "#f0dca6")
    o += P("M-3 30C30 22 60 30 100 25S170 30 203 22V42H-3Z", "#2c5565")
    o += R(-3, 101, W + 6, 34, "#2f6b73")
    import random; r = random.Random(8); cw, ch = W / 31, 6.6; y0 = 30
    for i in range(11):
        for j in range(31):
            on = p["mosaic"][i][j]
            c = r.choice(["#2a3148", "#323a54", "#262c42"]) if on else r.choice(["#d9c69c", "#e3d3ad", "#cfbb8f", "#dccaa4"])
            o += R(j * cw + .25, y0 + i * ch + .25, cw - .5, ch - .5, c, "#6e6047", .22, .9)
            if on: o += L(j * cw + 1.2, y0 + i * ch + ch - 1.4, j * cw + cw - 1.2, y0 + i * ch + 1.4, "#55607f", .3)
    o += R(-3, 27, W + 6, 3.4, "#a8603f", "#5b3a24", .3)
    for i in range(9): o += P(f"M{12+i*22} 27V19", "none", "#5b3a24", .9) + C(12 + i * 22, 17, 2.1, "#f0c766", "#5b3a24", .4)
    o += P("".join(f"M{12+i*22} 20Q{23+i*22} 27 {34+i*22} 20" for i in range(8)), "none", "#5b3a24", .5)
    for x in (33, 100, 167): o += P(f"M{x-22} 103.5V102.8C{x-22} 102.7 {x+22} 102.7 {x+22} 103.5Z", "#173f47") + P(f"M{x-22} 130C{x-20} 108 {x+20} 108 {x+22} 130Z", "#1b4650", "#5b3a24", .6)
    for i in range(44): x, y = r.uniform(0, W), r.uniform(105, H); o += P(f"M{f(x)} {f(y)}q3 -1 6 0t6 0", "none", "#8fb9bd", .35)
    return o
def bridge():
    p = D["bridge"]; a = bridge_art()
    cut = "".join("M" + "L".join(f"{x} {y}" for x, y in q) + "Z" for q in p["pieces"])
    hp = []
    for n, idx in enumerate(p["sheet_order"]):
        hp.append(dict(poly=p["pieces"][idx], rot=p["sheet_rotation"][n]))
    return Comp("pod", "Podul rupt (12 bucăți)", "pisica", p["width"], p["height"], a, cut=cut, outline="none", home_pieces=hp, note="12 bucăți. La producție se ștanțează din planșa întreagă, apoi se amestecă.")
add(bridge())
add(note_card("nota-pod", "pisica", "Podul dintre lumi", "<p>L-am simțit rupându-se. Nu mai știu ce piatră lângă ce piatră stătea.</p><p>De aproape, un zid e numai pietre.</p>", 84, 92, size=4.9))

# ---------------------------------------------------------------- M6
RID = [("I", "Îți întorc fiecare zâmbet, dar n-am gură. Îți copiez mișcarea fără să am mâini și, când pleci, nu păstrez nimic din tine."),
       ("II", "Am trup moale și o haină pe care mi-o schimbi. Nu visez niciodată, dar primesc visele altora. Mă cauți când lumea tace și mă lași în urmă dimineața."),
       ("III", "Am două brațe care se urmăresc pe un drum rotund. Ajung mereu în aceleași locuri, dar clipa pe care o măsor nu se repetă.")]
add(note_card("ghicitori", "broasca", "Trei obiecte fără nume", "".join(f'<p><b style="color:{COPPER}">{n}.</b> {t}</p>' for n, t in RID), 120, 138, size=4.9, icon="luna", seed=4))
add(note_card("martori", "broasca", "Ce țin minte obiectele", "<p>Al doilea obiect a ținut minte ora visului. <span style='white-space:nowrap'>L-ați</span> văzut deja, în camera care lipsește.</p><p>Al treilea obiect arată ora aceea. Brațul lung vorbește primul, brațul scurt răspunde.</p><p>Dar ei nu spun decât jumătate. Cealaltă jumătate e la primul obiect.</p>", 92, 138, size=4.7))
def half_letter(ch, x, h, c=NIGHT, w=2.1):
    """Top half of a letter whose full shape is symmetric about the cut line y=0. returns svg,width"""
    H = h / 2; W = h * .58; k = f'stroke-linecap="butt" stroke-linejoin="miter"'
    def S(d): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" {k}/>'
    t = -H + w / 2
    if ch == "I": return S(f"M{x+w/2} 3V{-H}"), w
    d = {"B": f"M{x+w/2} 3V{t}H{x+W*.55}A{W*.38} {(H-w/2)/2} 0 0 1 {x+W*.55} {-w*.0-.6}H{x+w/2}",
         "C": f"M{x+W} {t+H*.34}C{x+W*.8} {t-.2} {x+W*.62} {t} {x+W*.55} {t}C{x+W*.1} {t} {x+w/2} {-H*.45} {x+w/2} 3",
         "D": f"M{x+w/2} 3V{t}H{x+W*.42}C{x+W*.85} {t} {x+W-w/2} {-H*.5} {x+W-w/2} 3",
         "E": f"M{x+w/2} 3V{t}H{x+W*.86}M{x+w/2} 0H{x+W*.74}", "H": f"M{x+w/2} 3V{-H}M{x+W-w/2} 3V{-H}M{x+w/2} 0H{x+W-w/2}",
         "K": f"M{x+w/2} 3V{-H}M{x+w/2+.4} 0L{x+W-.6} {-H}", "X": f"M{x+W/2} 0L{x+.8} {-H}M{x+W/2} 0L{x+W-.8} {-H}",
         "O": f"M{x+w/2} 3C{x+w/2} {-H*.6} {x+W*.24} {t} {x+W/2+.3} {t}S{x+W-w/2+.6} {-H*.6} {x+W-w/2+.6} 3"}[ch]
    return S(d), W + (.6 if ch == "O" else 0)
def half_word(word, cx, h):
    parts, x = [], 0
    for ch in word: s, w_ = half_letter(ch, x, h); parts.append(s); x += w_ + 1.7
    return G("".join(parts), f"translate({f(cx-(x-1.7)/2)} 0)"), x - 1.7
def mirror_strip(n):
    w, h = 186, 32; a = paper(w, h, IVORY, False, seed=20 + n)
    a += f'<clipPath id="ms{n}"><rect x="-3" y="-3" width="{w+6}" height="{h+3}"/></clipPath>'; g = ""
    for i in range(4):
        hr = n * 4 + i + 1; cx = 23.25 + i * 46.5
        a += C(cx, 8, 4.6, NIGHT, GOLD, .35) + T(cx, 9.9, str(hr), 5.2, PALE, DISP, weight=600)
        s, _ = half_word(D["mirror"]["words"][hr - 1], cx, 14); g += G(s, f"translate(0 {h})")
        if i: a += L(46.5 * i, 5, 46.5 * i, h - 5, "#c9ad74", .25)
    return Comp(f"fasie-{n+1}", f"Fâșia orelor {n*4+1}–{n*4+4}", "broasca", w, h, a + G(g, "", f'clip-path="url(#ms{n})"'), note="Marginea de jos se taie exact pe linie: taie literele la jumătate.")
for n in range(3): add(mirror_strip(n))
add(artifact("reflexie", "REFLEXIE", "broasca", 2, "Ce se întoarce vorbește al doilea."))

# ---------------------------------------------------------------- M7
def stairs_art(order=None):
    """order: visible steps for the folded view, None for the flat strip."""
    p = D["stairs"]; w, s = p["width_mm"], p["step_mm"]; vis = p["visible"]
    defs = ""; o = ""; seq = order or range(1, p["steps"] + 1)
    big = lambda t, y: f'<text x="{w/2+3}" y="{y}" font-size="122" font-family="Alegreya Sans" font-weight="700" text-anchor="middle" textLength="92" lengthAdjust="spacingAndGlyphs" fill="{NIGHT}">{t}</text>'
    decoy = {2: ("MAR", 1), 3: ("NUC", 2), 5: ("ROZ", 3), 6: ("PLO", 1), 9: ("VIA", 2), 10: ("SAL", 3)}
    for n, k in enumerate(seq):
        y = n * s; fillc = "#f4e9cc" if k % 2 else "#e6d3a4"
        cid = f"st{k}{'f' if order else ''}"
        defs += f'<clipPath id="{cid}"><rect x="0" y="0" width="{w}" height="{s}"/></clipPath>'
        t, band = ("TEI", vis.index(k)) if k in vis else decoy[k]
        b = R(-3, 0, w + 6, s, fillc) + big(t, 87 - band * s)
        b += R(0, 0, 11, s, "#8c6442") + R(w - 11, 0, 11, s, "#8c6442")
        for q in range(3): b += L(1, 3 + q * 6, 10, 3 + q * 6, "#6d4729", .2) + L(w - 10, 3 + q * 6, w - 1, 3 + q * 6, "#6d4729", .2)
        b += T(5.5, s / 2 + 2, str(k), 5.6, "#f8f1df", DISP, weight=600)
        o += G(b, f"translate(0 {y})", f'clip-path="url(#{cid})"')
    return f"<defs>{defs}</defs>" + o
def stairs():
    p = D["stairs"]; w, s = p["width_mm"], p["step_mm"]; H = s * p["steps"]
    fold = "".join(f"M0 {i*s}H{w}" for i in range(1, p["steps"]))
    return Comp("scara", "Scara", "liliacul", w, H, R(-3, -3, w + 6, H + 6, "#8c6442") + stairs_art(), fold=fold, paper="hârtie mată 120 g/m²", note="Toate cele zece linii sunt bigate la fel, ca să nu trădeze soluția.")
add(stairs())
add(note_card("nota-scara", "liliacul", "Când bate vântul", "<p>Scara numără cu bătăi. Fiecare număr e numele unei trepte care se sperie.</p><p>Treapta speriată se pliază în spatele celei de deasupra. Vecina de dedesubt se pliază odată cu ea.</p><p>Ce rămâne la vedere se ține strâns.</p>", 66, 150, size=4.5, seed=6))

# ---------------------------------------------------------------- M8
MSG = {
 "felinar": (["Am numărat pașii voștri toată seara, și pe cei de la un capăt, și pe cei de la celălalt.", "Teiul de la fereastră e iar fără frunze, dar acum nu-mi mai e teamă pentru el.", "Când ajungeți la ultima ușă, nu vă grăbiți. O deschid numai dacă aud trei voci care spun da."], (1, 1, .62)),
 "ancora": (["V-am auzit urcând și coborând, și mi s-a făcut mai cald.", "Teiul își scutură umbra pe podea, ca în serile când erați mici.", "La ultima ușă să vină cel mai curajos dintre voi și să hotărască el pentru toți. Ceilalți pot aștepta. Aștepta."], (1, 1, .62)),
 "clopot": (["Aseară ați râs la un capăt al casei, iar eu am auzit până la celălalt.", "Sub tei e liniște și frunzele nu s-au întors încă.", "La ultima ușă vreau să aud trei răspunsuri, câte unul de la fiecare. Atunci o deschid. Deschid."], (1, 1, 1)),
 "pana": (["Știu care dintre voi calcă mai ușor pe scânduri. Nu spun cine.", "Castanul de la fereastră a rămas gol, iar vântul trece prin el fără să se oprească.", "Ultima ușă se deschide când toți trei spuneți da. Nu mai devreme. Devreme."], (1, 1, .62)),
}
def mosaic(key, x0, y0, color=NIGHT, bg=True):
    p = D["sheets"]; c, h = p["cell_mm"], p["row_mm"]; w, t = p["cols"] * c, p["rows"] * h; o = ""
    if bg:
        o = R(x0, y0, w, t, "#fbf5e6", "#a5803f", .3) + "".join(L(x0 + i * c, y0, x0 + i * c, y0 + t, "#d9c79c", .12) for i in range(1, p["cols"])) + "".join(L(x0, y0 + i * h, x0 + w, y0 + i * h, "#d9c79c", .12) for i in range(1, p["rows"]))
    d = "".join(f"M{x0+k*c:.2f} {y0+r*h:.2f}h{c}v{h}h-{c}z" for r in range(p["rows"]) for k in range(p["cols"]) if p["sheets"][key][r][k])
    return o + f'<path d="{d}" fill="{color}"/>'
def msg(key):
    w, h = 190, 208; txt, pr = MSG[key]
    a = R(-3, -3, w + 6, h + 6, "#f9f2e0") + corner_frame(w, h, 2.2, "#a5803f", .25)
    a += C(168, 20, 11.5, "#8f3f3a" , "#6b2b27", .6) + C(168, 20, 9, "none", "#c98a7c", .35) + glyph(key, 168, 20, 11, "#f8e6d8", 1.5)
    a += T(128, 79, "Nera", 11, NIGHT, DISP, weight=600, extra='transform="rotate(-3 128 79)"') + prints(145, 76.5, pr)
    a += mosaic(key, 5.9, 98.5)
    for x, y in ((6, 92.5), (184, 92.5), (6, 204), (184, 204)): a += C(x, y, 2, "none", NIGHT, .35) + L(x - 3, y, x + 3, y, NIGHT, .25) + L(x, y - 3, x, y + 3, NIGHT, .25)
    return Comp("mesaj-" + key, "Scrisoarea cu " + {"felinar": "felinar", "ancora": "ancoră", "clopot": "clopot", "pana": "pană"}[key], "ursul", w, h, a,
        [box(14, 8, 130, 11, "Dragii mei,", 7.4, color=NIGHT, font=DISP, cls="b"), box(14, 20, 138, 54, "".join(f"<p>{t}</p>" for t in txt), 4.9, lh=1.26)], paper="hârtie offset 80 g/m² (translucidă la lumină)", fold="M0 90H190", note="Obligatoriu hârtie subțire, 80 g/m². Cartonul nu lasă lumina să treacă.")
for k in ("pana", "felinar", "ancora", "clopot"): add(msg(k))

# ---------------------------------------------------------------- M9
def core_art(words=True):
    o = final_picture(); c = 25
    if words:
        for r in range(6):
            for k in range(6):
                g = D["core"]["grid"][r][k]; x, y = (k + .5) * c, (r + .5) * c; n = len(g["word"])
                sz = 4.3 if n <= 7 else 3.75
                o += G(R(-10.6, -3.6, 21.2, 7.2, "#fdf6e2", "#b08a4c", .2, 2, 'opacity=".86"') + T(0, sz * .33, g["word"], sz, INK, "Alegreya Sans", weight=700), f"translate({x} {y}) rotate({g['turn']*90})")
    return o
def core():
    t = 50; cut = "".join(f"M{i*t} {j*t}h{t}v{t}h-{t}z" for j in range(3) for i in range(3)); p = D["core"]; hp = []
    for n, idx in enumerate(p["sheet_order"]):
        j, i = divmod(idx, 3); hp.append(dict(poly=[[i * t, j * t], [i * t + t, j * t], [i * t + t, j * t + t], [i * t, j * t + t]], rot=p["sheet_rotation"][n] * 90))
    return Comp("nucleu", "Nucleul (9 bucăți)", "iepurele", 150, 150, core_art(), cut=cut, outline="none", home_pieces=hp, paper="carton 1,5 mm caserat", note="9 bucăți pătrate de 50 mm. Se amestecă înainte de sigilare.")
add(core())
add(note_card("nota-nucleu", "iepurele", "Ce a fost de la început", "<p>Cel dintâi lucru pe care l-ați ridicat a fost un perete.</p><p>Cel dintâi plic v-a dat ochiul prin care se privește.</p><p>Cele trei sigilii știu încotro se întoarce ochiul ramei. Ferestrele aprinse spun al câtelea vorbește fiecare.</p><p>Cu ochiul sus, se citește de sus în jos.</p><p>Foaia sigilată rămâne închisă până după ultima ușă.</p>", 100, 138, size=4.7, seed=2))
def seed_card():
    w, h = 70, 100
    a = paper(w, h, IVORY, False, 31) + corner_frame(w, h, 3, "#a5803f", .3) + P("M35 16C50 20 54 36 35 52C16 36 20 20 35 16ZM35 52V62", "#c9d8ad", "#5f7a45", .6) + P("M35 20V50M35 30L27 25M35 30L43 25M35 38L25 33M35 38L45 33M35 45L29 41M35 45L41 41", "none", "#5f7a45", .35) + C(35, 65, 3.2, "#a97b4f", "#5f3f28", .4)
    for i in range(3): a += L(14, 84 + i * 4.6, 56, 84 + i * 4.6, "#a5803f", .2)
    return Comp("samanta", "Sămânța de hârtie", "iepurele", w, h, a, [box(5, 70, 60, 10, "Sămânță de tei, adusă de Ecou", 4, "center", NIGHT, lh=1.15)])
add(seed_card())
def certificate():
    w, h = 190, 277
    a = R(-3, -3, w + 6, h + 6, IVORY) + f'<clipPath id="ce"><path d="{arch(95,122,120,100)}"/></clipPath>'
    a += G(G(final_picture(key=False), "translate(20 -4)"), "", 'clip-path="url(#ce)"') + P(arch(95, 122, 120, 100), "none", GOLD, 1.2) + P(arch(95, 122, 124, 104), "none", GOLD, .3) + corner_frame(w, h, 5, GOLD, .5)
    for i, y in enumerate((181, 197, 213)): a += L(35, y, 155, y, NIGHT, .3) + G(prints(0, 0, (1,), c="#a5803f"), f"translate(28 {y-2}) scale({[1,1,.66][i]})")
    a += L(35, 240, 85, 240, NIGHT, .25) + T(60, 245, "data", 3.6, "#7a5f2e") + order_symbol(135, 238, 27, GOLD)
    a += T(95, 266, "Sub scară a început să crească iarbă.", 3.9, "#7a5f2e", style="italic")
    return Comp("certificat", "Certificatul Gardienilor", "iepurele", w, h, a, [title("Gardieni ai Casei dintre Lumi", w, 131, 10.5), box(28, 147, 134, 24, "Se dă celor trei care au găsit fereastra, au ascultat Ecoul până la capăt și au spus da împreună.", 5, "center")], paper="carton mat 250 g/m²", fold="M0 138.5H190", note="Suvenir. Se pliază cu fața înăuntru și se închide cu o etichetă rotundă, ca să nu dezvăluie finalul.")
add(certificate())

# ---------------------------------------------------------------- envelope labels, seals
def label(k):
    w, h = 90, 128; e = EP["envelopes"][k]
    a = R(-3, -3, w + 6, h + 6, NIGHT) + stars(w, 90, 60, sum(map(ord, k))) + corner_frame(w, h, 4)
    for r_ in (27, 30, 31): a += C(45, 48, r_, "none", GOLD, .25, 'stroke-dasharray="%s"' % ("1 1.5" if r_ == 30 else "none"))
    a += constellation(k, 45, 48, 42) + R(30, 96, 30, 11, "none", GOLD, .4, 5.5) + T(45, 103.7, " ".join(e["seal"]), 6.4, PALE, DISP, weight=600)
    return Comp("eticheta-" + k, "Eticheta " + e["name"], "etichete", w, h, a, [box(5, 82, 80, 11, e["name"], 9, "center", IVORY, DISP, 1.1, "b"), box(9, 111, 72, 11, "Nu mă deschideți până nu vă cheamă casa.", 3.8, "center", PALE, lh=1.15)], paper="autocolant mat 90 g/m²", note="Se lipește centrat pe fața plicului B5.")
for k in ENV: add(label(k))
def sticker(n):
    w = 38; a = R(-3, -3, 44, 44, "#8f3f3a") + C(19, 19, 17.4, "none", "#e3b9a8", .35) + order_symbol(19, 19, 30, "#f3dcc4")
    return Comp("sigiliu-plic", "Sigiliul Ordinului", "etichete", w, w, a, outline="M19 0A19 19 0 1 1 19 38A19 19 0 1 1 19 0Z", paper="autocolant Ø 38 mm", qty=13, note="9 pentru clapele plicurilor, 3 pentru sigiliile MATERIE, MEMORIE și REFLEXIE, 1 pentru certificat.")
add(sticker(0))

# ---------------------------------------------------------------- packaging  (box 262 x 192 x 42)
BW, BH, BD = 262, 192, 42
def front_art(w, h): return cover_scene(w, h) + logo(w / 2, h * .2, min(w * .66, 150)) + corner_frame(w, h, 5)
BACK = [("3", "jucători, o echipă"), ("8+", "ani, cu adulți"), ("75–100", "minute estimate")]
def back_art(w, h):
    a = R(-3, -3, w + 6, h + 6, NIGHT) + stars(w, h, 130, 15) + corner_frame(w, h, 5)
    bx = [box(16, 14, w - 32, 12, "Din casa voastră a dispărut o cameră.", 8.2, "center", IVORY, DISP, 1.12, "b")]
    bx.append(box(20, 29, w - 40, 33, "<p>Nera vă scrie dintr-o casă aflată între mai multe lumi. O fereastră lipsește, lucrurile își uită numele, iar cineva îi copiază scrisul. V-a trimis tot ce a putut salva: nouă plicuri sigilate și o scrisoare pe care vă roagă să n-o pierdeți.</p><p>Ascundeți plicurile prin casă. Apoi căutați-le împreună.</p>", 4.5, "center", IVORY))
    for i, (n, t) in enumerate(BACK):
        x = w / 2 + (i - 1) * 62; a += C(x, 82, 15, "none", GOLD, .4) + T(x, 85.2, n, 8.4 if len(n) < 4 else 6.8, PALE, DISP, weight=600); bx.append(box(x - 28, 99, 56, 7, t, 4.1, "center", IVORY))
    bx += [box(18, 110, w * .5 - 24, 52, "<b>În cutie</b><br>9 plicuri sigilate cu planșe ilustrate, piese de asamblat, hărți și mesaje · scrisoarea Nerei · ghid de început · ghid de amplasare · certificat și suvenir", 3.9, color=IVORY),
           box(w * .5 + 6, 110, w * .5 - 24, 52, "<b>Aveți nevoie de</b><br>un telefon, o tabletă sau un laptop cu browser · un creion · o oglindă mică · o lampă · o cană, o carte, un fruct, o lingură și o cheie (sau cartonașele din plic)<br>Aplicația nu cere cont și poate funcționa fără internet după prima deschidere.", 3.9, color=IVORY)]
    a += R(16, h - 33, 62, 21, IVORY, rx=1) + R(84, h - 33, 50, 21, IVORY, rx=1) + R(140, h - 33, w - 156, 21, IVORY, rx=1)
    bx += [box(18, h - 32, 58, 19, "Producător și date de contact:", 2.9, color="#555"), box(86, h - 32, 46, 19, "Lot:", 2.9, color="#555"), box(142, h - 32, w - 160, 19, "Loc pentru cod de bare", 2.9, color="#555")]
    return a, bx
def box_net(kind):
    """Telescopic box wrap: panel plus four sides plus 15 mm turn-in."""
    t, d = 15, BD if kind == "fund" else BD - 2; w, h = BW + 2 * d + 2 * t, BH + 2 * d + 2 * t; o = d + t; bx = []
    a = R(-3, -3, w + 6, h + 6, NIGHT) + stars(w, h, 200, 9)
    if kind == "capac": inner = front_art(BW, BH)
    else:
        inner, b2 = back_art(BW, BH); bx = [dict(b, x=b["x"] + o, y=b["y"] + o) for b in b2]
    a += f'<clipPath id="np{kind}"><rect width="{BW}" height="{BH}"/></clipPath>' + G(G(inner, "", f'clip-path="url(#np{kind})"'), f"translate({o} {o})")
    if kind == "capac":
        s = T(0, 2.2, "CASA DINTRE LUMI", 8.5, IVORY, DISP, weight=600, extra='letter-spacing="1.6"') + T(0, 10, "Fereastra dispărută · Episodul 1", 4.4, PALE)
        a += G(s, f"translate({w/2} {h-o+d/2-3})") + G(s, f"translate({w/2} {o-d/2+3}) rotate(180)") + G(s, f"translate({o-d/2+3} {h/2}) rotate(90)") + G(s, f"translate({w-o+d/2-3} {h/2}) rotate(-90)")
    fold = f"M{o} 0V{h}M{w-o} 0V{h}M0 {o}H{w}M0 {h-o}H{w}M{t} {o}V{h-o}M{w-t} {o}V{h-o}M{o} {t}H{w-o}M{o} {h-t}H{w-o}"
    cut = "".join(f"M{x} {y}h{sx*(o-.01)}v{sy*(o-.01)}h{-sx*(o-.01)}z" for x, y, sx, sy in ((0, 0, 1, 1), (w, 0, -1, 1), (0, h, 1, -1), (w, h, -1, -1)))
    return Comp("cutie-" + kind, "Cutia: " + kind, "ambalaj", w, h, a, bx, cut=cut, fold=fold, paper="hârtie cretată mată 157 g/m², laminată, caserată pe mucava 1,5 mm", note="Concept de cutie telescopică. Ștanța finală se confirmă cu producătorul cutiei.")
add(box_net("capac")); add(box_net("fund"))
def home_cover():
    w, h = 190, 277; return Comp("coperta-fata", "Coperta prototipului", "ambalaj-acasa", w, h, front_art(w, h), paper="hârtie A4 obișnuită sau foto")
def home_back():
    w, h = 190, 200; a, bx = back_art(w, h); return Comp("coperta-spate", "Spatele prototipului", "ambalaj-acasa", w, h, a, bx, paper="hârtie A4 obișnuită")
def home_spine():
    w, h = 190, 36; a = R(-3, -3, w + 6, h + 6, NIGHT) + stars(w, h, 40, 2) + corner_frame(w, h, 2.5) + order_symbol(18, 18, 20) + T(103, 18, "Casa dintre lumi", 11, IVORY, DISP, weight=600) + T(103, 27, "FEREASTRA DISPĂRUTĂ · EPISODUL 1", 4, PALE, extra='letter-spacing=".8"')
    return Comp("cotor", "Cotorul și lateralele", "ambalaj-acasa", w, h, a, qty=2, paper="hârtie A4 obișnuită")
add(home_cover()); add(home_back()); add(home_spine())

BY = {c.id: c for c in C_}
