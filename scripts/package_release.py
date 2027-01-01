"""Builds release/offline-app, release/customer-kit and the six archives. Run after build-all.sh and after a commit."""
import shutil, subprocess, sys, zipfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; REL = ROOT / "release"; OUT = REL / "archives"; HTML = REL / "offline-app/Casa_dintre_lumi.html"
V = "Casa_Dintre_Lumi_V3_"; WARN = "SPOILERE — NU SE INCLUDE ÎN CUTIA CLIENTULUI\n"
def sh(*a): return subprocess.run(a, cwd=ROOT, check=True, capture_output=True, text=True).stdout
def tree(src, dst): return [(f, f"{dst}/{f.relative_to(src)}") for f in sorted(src.rglob("*")) if f.is_file()]
HTML.parent.mkdir(exist_ok=True); shutil.copy(ROOT / "frontend/dist-standalone/index.html", HTML)
OUT.mkdir(exist_ok=True); [f.unlink() for f in OUT.glob("*.zip")]
if sh("git", "status", "--porcelain"): print("ATENȚIE: modificări necomise. Arhiva de cod conține numai ultimul commit.")
app = [(HTML, "Aplicatia/Casa_dintre_lumi.html")]; home = REL / "print-at-home"
CUSTOMER = """Casa dintre lumi · Fereastra dispărută

ATENȚIE: paginile PDF arată conținutul plicurilor. Dacă vreți să jucați, rugați pe altcineva să le
imprime și să le sigileze. În cutia finală familia primește plicurile gata închise.

Aplicatia/            jocul, se deschide în browser pe laptop
Cutia/                ce se vede la deschiderea cutiei, fără răspunsuri
Plicuri_sigilate/     conținutul celor nouă plicuri
Etichete_si_ambalaj/  etichetele plicurilor, sigiliile și cutia
"""
PRINT = """Casa dintre lumi · varianta de imprimat acasă

1. Cine imprimă și montează vede probele. Alegeți pe cineva care nu joacă.
2. Deschideți CITESTE_INTAI_Montaj.pdf.
3. Imprimați Casa_dintre_lumi_TOT_SETUL_A4.pdf: 30 de coli A4, o singură față, la 100%.
   Cele patru scrisori din plicul Ursul se imprimă pe hârtie obișnuită de 80 g/m².
4. Deschideți Aplicatia/Casa_dintre_lumi.html în browser, pe laptop.
"""
parts = sorted((home / "Plicuri_si_piese").glob("*.pdf"))
def bucket(f): return "Cutia" if f.name.startswith("00") else "Etichete_si_ambalaj" if f.name[:2] in ("10", "11") else "Plicuri_sigilate"
docs = ROOT / "docs"
sets = {
    "Customer": app + [(f, f"{bucket(f)}/{f.name}") for f in parts] + [(CUSTOMER, "CITESTE.txt")],
    "Print_At_Home": app + tree(home, ".") + [(PRINT, "CITESTE.txt")],
    "Production": tree(REL / "production-kit", ".") + tree(REL / "business", "Costuri") + tree(REL / "playtest", "Teste_cu_familii") + [(docs / f"{n}.md", f"Documente/{n}.md") for n in ("manufacturing", "commercial-analysis", "playtesting", "launch-checklist", "backlog", "product-vision")]
        + tree(ROOT / "physical-product/html", "Surse_editabile/html") + [(f, f"Surse_editabile/generator/{f.name}") for f in sorted((ROOT / "physical-product/generator").glob("*.py"))] + tree(ROOT / "design", "Surse_editabile/design") + [(WARN, "CITESTE_SPOILERE.txt")],
    "Solutions_SPOILERS": tree(REL / "solutions-SPOILERS", ".") + tree(ROOT / "solutions/puzzle-verification", "Verificare_probe") + [(docs / f"{n}.md", f"Documente/{n}.md") for n in ("puzzle-specifications", "mission-dependencies", "narrative-bible", "game-design-document")] + [(ROOT / "audio/scripts/scenariu-voce.md", "Documente/scenariu-voce.md"), (WARN, "CITESTE_SPOILERE.txt")],
}
def write(z, src, name):
    name = name.removeprefix("./")
    z.writestr(name, src.encode("utf-8-sig")) if isinstance(src, str) else z.write(src, name)
for k, items in sets.items():
    assert items and all(isinstance(s, str) or s.exists() for s, _ in items), k
    with zipfile.ZipFile(OUT / f"{V}{k}.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for s, n in items: write(z, s, n)
src = OUT / f"{V}Source_Code.zip"
sh("git", "archive", "--format=zip", "--prefix=casa-dintre-lumi/", "-o", str(src), "HEAD", "--", ".", ":!release", ":!references")
with zipfile.ZipFile(src, "a", zipfile.ZIP_DEFLATED) as z:                          # ready to upload build
    for s, n in tree(ROOT / "frontend/dist", "casa-dintre-lumi/frontend/dist"): z.write(s, n)
with zipfile.ZipFile(OUT / f"{V}Complete.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for k, d in (("Customer", "1_Client"), ("Print_At_Home", "2_De_imprimat_acasa"), ("Production", "3_Productie_SPOILERE"), ("Solutions_SPOILERS", "4_Solutii_SPOILERE"), ("Source_Code", "5_Cod_sursa_SPOILERE")):
        with zipfile.ZipFile(OUT / f"{V}{k}.zip") as q:
            for n in q.namelist():
                if not n.endswith("/"): z.writestr(f"{d}/{n}", q.read(n))
for f in sorted(OUT.glob("*.zip")):
    with zipfile.ZipFile(f) as z: assert z.testzip() is None; print(f"{f.name}: {len(z.namelist())} fișiere, {f.stat().st_size/1e6:.1f} MB")
with zipfile.ZipFile(OUT / f"{V}Customer.zip") as z: assert not [n for n in z.namelist() if "SPOIL" in n or "Solut" in n]
