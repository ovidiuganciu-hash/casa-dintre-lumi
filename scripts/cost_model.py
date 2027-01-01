"""Editable unit economics workbook. Every input is an assumption unless marked VERIFICAT."""
import json, subprocess, sys
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter as L
ROOT = Path(__file__).resolve().parents[1]; OUT = ROOT / "release/business/Model_costuri_Casa_dintre_lumi.xlsx"; OUT.parent.mkdir(parents=True, exist_ok=True)
VOL = [10, 50, 100, 500, 1000]; PRICES = [99, 129, 149, 179, 199, 249]
wb = Workbook(); a = wb.active; a.title = "Ipoteze"; B = Font(bold=True); BL = Font(color="0000FF"); H = PatternFill("solid", fgColor="ECDCB8"); G = PatternFill("solid", fgColor="E2EFDA")
def head(ws, r, vals):
    for i, v in enumerate(vals): c = ws.cell(r, 1 + i, v); c.font = B; c.fill = H; c.alignment = Alignment(wrap_text=True, vertical="top")
a["A1"] = "Ipoteze. Albastru = se editează. Toate costurile fără TVA, în lei. Nu sunt oferte de la furnizori."; a["A1"].font = Font(bold=True, size=13)
head(a, 3, ["Cost variabil pe cutie", *[f"{v} buc." for v in VOL], "Sursă"]); head(a, 4, ["Volum", *VOL, ""])
ROWS = [("Cutie telescopică + capac tipărit", 45, 28, 19, 11, 8.5), ("Tipar planșe și piese", 70, 42, 30, 14, 10), ("Plicuri B5 (9)", 12, 10, 9, 7, 6), ("Etichete și sigilii", 14, 9, 7, 3.5, 2.8), ("Accesorii (jeton, pungi)", 3, 2.5, 2, 1.2, 1), ("Ștanțare / tăiere", 30, 18, 12, 5, 3.5), ("Minute de montaj", 45, 35, 28, 20, 18), ("Minute de control", 6, 5, 4, 3, 3), ("Ambalaj de transport", 5, 4.5, 4, 3.2, 3)]
for i, r in enumerate(ROWS): 
    for j, v in enumerate(r): c = a.cell(5 + i, 1 + j, v); c.font = BL if j else Font()
    a.cell(5 + i, 7, "Ipoteză, de înlocuit cu ofertă")
FX = [("Manoperă, lei/oră", 40, "Ipoteză"), ("TVA standard", .21, "VERIFICAT: 21% de la 1 aug. 2025, vezi analiza comercială"), ("Livrare la locker, fără TVA", 16.5, "Ipoteză; reper public 17,99 lei cu TVA (S), plus index carburant"), ("Comision card, %", .015, "VERIFICAT: Stripe, carduri SEE standard"), ("Comision card, lei fix", 1, "VERIFICAT: Stripe, carduri SEE standard"), ("Marketing pe comandă (CAC)", 45, "Ipoteză"), ("Retururi și înlocuiri, % din cost + livrare", .04, "Ipoteză"), ("Găzduire și domeniu, lei/an", 400, "Ipoteză"), ("Dezvoltare de conținut de amortizat", 25000, "Ipoteză"), ("Ștanțe și pornire, la 100+ buc.", 2500, "Ipoteză"), ("Verificare juridică și de siguranță", 6000, "Ipoteză")]
head(a, 16, ["Parametru", "Valoare", "Sursă"]); K = {}
for i, (n, v, s) in enumerate(FX): r = 17 + i; a.cell(r, 1, n); c = a.cell(r, 2, v); c.font = BL; a.cell(r, 3, s); K[i] = f"Ipoteze!$B${r}"
LAB, VAT, SHIP, CP, CF, CAC, RET, HOST, DEV, TOOL, LEGAL = (K[i] for i in range(11))
u = wb.create_sheet("Cost pe cutie"); head(u, 1, ["Lei, fără TVA", *VOL])
names = [r[0] for r in ROWS]
for i, n in enumerate(names):
    u.cell(2 + i, 1, n.replace("Minute de montaj", "Manoperă montaj").replace("Minute de control", "Manoperă control"))
    for j in range(5): ref = f"Ipoteze!{L(2+j)}{5+i}"; u.cell(2 + i, 2 + j, f"={ref}/60*{LAB}" if n.startswith("Minute") else f"={ref}")
u.cell(11, 1, "COST DE PRODUCȚIE").font = B; u.cell(12, 1, "Livrare"); u.cell(13, 1, "Retururi și înlocuiri"); u.cell(14, 1, "Marketing"); u.cell(15, 1, "COST VARIABIL (fără comision card)").font = B; u.cell(16, 1, "Costuri fixe totale"); u.cell(17, 1, "Cost fix pe cutie")
for j in range(5):
    c = L(2 + j); u[f"{c}11"] = f"=SUM({c}2:{c}10)"; u[f"{c}12"] = f"={SHIP}"; u[f"{c}13"] = f"={RET}*({c}11+{c}12)"; u[f"{c}14"] = f"={CAC}"; u[f"{c}15"] = f"=SUM({c}11:{c}14)"; u[f"{c}16"] = f"={DEV}+{HOST}+{LEGAL}+IF({c}1>=100,{TOOL},0)"; u[f"{c}17"] = f"={c}16/{c}1"
m = wb.create_sheet("Prețuri"); row = 1
def block(t, fn, fmt):
    global row
    m.cell(row, 1, t).font = B; row += 1; head(m, row, ["Preț cu TVA", *[f"{v} buc." for v in VOL]]); row += 1
    for p in PRICES:
        m.cell(row, 1, p)
        for j in range(5): c = m.cell(row, 2 + j, "=" + fn(f"$A{row}", L(2 + j))); c.number_format = fmt
        row += 1
    row += 1
net = lambda p: f"{p}/(1+{VAT})"; fee = lambda p: f"({p}*{CP}+{CF})"; contrib = lambda p, c: f"{net(p)}-{fee(p)}-'Cost pe cutie'!{c}15"
block("Contribuție pe cutie după livrare și marketing (lei)", contrib, "0.0"); block("Marjă brută (preț net minus cost de producție)", lambda p, c: f"({net(p)}-'Cost pe cutie'!{c}11)/({net(p)})", "0%")
block("Rezultat total după costurile fixe (lei)", lambda p, c: f"({contrib(p,c)})*'Cost pe cutie'!{c}1-'Cost pe cutie'!{c}16", "#,##0"); block("Prag de rentabilitate, cutii, la costurile volumului respectiv", lambda p, c: f"IF(({contrib(p,c)})<=0,\"niciodată\",ROUNDUP('Cost pe cutie'!{c}16/({contrib(p,c)}),0))", "0")
s = wb.create_sheet("Sensibilitate"); s["A1"] = "Contribuție pe cutie la prețul și volumul alese"; s["A1"].font = B; s["A2"] = "Preț cu TVA"; s["B2"] = 199; s["A3"] = "Coloana de volum (1=10 … 5=1000)"; s["B3"] = 4; s["B2"].font = s["B3"].font = BL
cacs = [0, 25, 45, 70, 100]; ships = [12, 16.5, 20, 25, 30]; head(s, 5, ["Marketing ↓ / Livrare →", *ships])
for i, x in enumerate(cacs):
    s.cell(6 + i, 1, x)
    for j in range(5): s.cell(6 + i, 2 + j, f"=$B$2/(1+{VAT})-($B$2*{CP}+{CF})-INDEX('Cost pe cutie'!$B$11:$F$11,$B$3)-{L(2+j)}$5-{RET}*(INDEX('Cost pe cutie'!$B$11:$F$11,$B$3)+{L(2+j)}$5)-$A{6+i}").number_format = "0.0"
for ws in wb:
    ws.column_dimensions["A"].width = 46; [setattr(ws.column_dimensions[L(i)], "width", 15) for i in range(2, 8)]
    for r in ws.iter_rows():
        for c in r:
            if ws.title == "Cost pe cutie" and c.column > 1 and c.row > 1: c.number_format = "0.0"
a.column_dimensions["C"].width = 18; u["B1"].number_format = "0"
for j in range(5): u.cell(1, 2 + j).number_format = "0"
wb.save(OUT); subprocess.run(["soffice", "--headless", "--convert-to", "xlsx", "--outdir", "/tmp/calc", str(OUT)], check=True, capture_output=True)
from openpyxl import load_workbook
v = load_workbook(f"/tmp/calc/{OUT.name}", data_only=True); bad = [(w.title, c.coordinate) for w in v for r in w.iter_rows() for c in r if isinstance(c.value, str) and c.value.startswith("#")]; assert not bad, bad
import shutil; shutil.copy(f"/tmp/calc/{OUT.name}", OUT)           # keep cached values so viewers show numbers
for w in ("Cost pe cutie", "Prețuri", "Sensibilitate"):
    print("##", w)
    for r in v[w].iter_rows(values_only=True): print([round(x, 2) if isinstance(x, float) else x for x in r[:6]])
