"""Export shared vector art and glyph data to the app, so print and screen match."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from components import *
out = ROOT / "frontend/src/art"; out.mkdir(parents=True, exist_ok=True)
W = lambda n, b, w, h, x=0, y=0: (out / n).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}">{b}</svg>', "utf8")
W("cover.svg", cover_scene(190, 200), 190, 200)
W("window.svg", final_picture(), 150, 150)
W("symbol.svg", order_symbol(0, 0, 20, PALE), 21, 21, -10.5, -10.5)
(out / "glyphs.json").write_text(json.dumps(art._G), "utf8")
(out / "constellations.json").write_text(json.dumps({k: [[list(map(float, p.split(","))) for p in v[1].replace("|", " ").split()], [list(map(int, e.split("-"))) for e in v[2].split()]] for k, v in art._A.items()}), "utf8")
pub = ROOT / "frontend/public"; pub.mkdir(exist_ok=True)
(pub / "icon.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-12 -12 24 24">{R(-12,-12,24,24,NIGHT)}{order_symbol(0,0,19,PALE)}</svg>', "utf8")
lg = ROOT / "design/logo"; lg.mkdir(parents=True, exist_ok=True)
(lg / "logo.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-5 -5 140 66">{R(-5,-5,140,66,NIGHT)}{logo(65,33,120)}</svg>', "utf8")
(lg / "ordinul-gardienilor.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-11 -11 22 22">{order_symbol(0,0,20)}</svg>', "utf8")
