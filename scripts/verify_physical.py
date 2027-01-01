"""Mechanical proof of every paper puzzle: unique solutions, geometry, leaks. pytest scripts/verify_physical.py"""
import itertools, json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "physical-product/generator"))
import puzzles as Z, components as K
D = json.loads(Z.OUT.read_text("utf8"))

def test_json_is_current(): assert D == json.loads(json.dumps(Z.build()))
def test_reflection_unique(): assert Z.solve_reflection(D["reflection"]) == ["spirala"]
def test_laws_unique(): assert Z.solve_laws() == [["cana", "carte", "fruct", "lingura", "cheie"]]
def test_corridor():
    c = D["corridor"]; walls = {tuple(map(tuple, w)) for w in c["walls"]}; echo = {tuple(e) for e in c["echo"]}; ok = []
    for perm in itertools.permutations(Z.DIRS):                       # all 24 readings of the dictionary
        dic = dict(zip(("soare", "luna", "stea", "nor"), perm)); good, path, hits = Z.walk(c["commands"], dic, c["start"], echo, walls)
        if good: ok.append((dic, "".join(c["letters"][r][k] for r, k in hits), list(path[-1])))
    assert ok == [(c["dictionary"], "PRAG", c["exit"])]
    assert not Z.walk(c["commands"], c["dictionary"], c["start"], echo, walls, use_echo=False)[0]
    first = [d for d, v in Z.DIRS.items() if Z.walk(["x"], {"x": d}, c["start"], set(), walls)[0]]; assert first == ["sus"]   # the star is forced
def test_bridge_geometry():
    b = D["bridge"]; area = lambda q: abs(sum(q[i][0] * q[i - 1][1] - q[i - 1][0] * q[i][1] for i in range(4))) / 2
    assert abs(sum(map(area, b["pieces"])) - 200 * 130) < 1 and len(b["pieces"]) == 12
    def sig(q):                                                        # edge lengths and diagonal: congruent pieces would be ambiguous
        e = [round(((q[i][0] - q[i - 1][0]) ** 2 + (q[i][1] - q[i - 1][1]) ** 2) ** .5) for i in range(4)]; return tuple(e)
    s = [min(sig(q)[i:] + sig(q)[:i] for i in range(4)) for q in b["pieces"]]; assert len(set(s)) == 12
    assert min(map(area, b["pieces"])) > 900 and b["sheet_order"] != sorted(b["sheet_order"])
def test_mirror():
    m = D["mirror"]; assert len(set(m["words"])) == 12 and all(set(w) <= set("BCDEHIKOX") for w in m["words"]); assert (m["words"][11], m["words"][3]) == ("DOI", "OCHI")
    for w in m["words"]: assert K.half_word(w, 0, 14)[1] < 45          # cell is 46.5 mm wide
def test_stairs_only_one_fold():
    s = D["stairs"]; n = s["steps"]; full = []
    for ks in itertools.combinations(range(2, n), 3):
        hid = {k + d for k in ks for d in (0, 1)}
        if len(hid) != 6: continue
        if [i for i in range(1, n + 1) if i not in hid] == s["visible"]: full.append(list(ks))
    assert full == [s["knocks"]] and s["visible"] == [1, 4, 7, 8, 11]
def stack(keys):
    s = D["sheets"]; return [[int(any(s["sheets"][k][r][c] for k in keys)) for c in range(s["cols"])] for r in range(s["rows"])]
def test_sheets():
    s = D["sheets"]; total = sum(map(sum, s["message"])); assert stack(s["false"]) == s["message"]
    assert sum(sum(map(sum, s["sheets"][k])) for k in s["false"]) == total                  # no square is printed twice
    for k in s["false"]: assert sum(map(sum, s["sheets"][k])) / total < .4                 # one letter shows about a third
    for pair in itertools.combinations(s["false"], 2):                                        # the true letter in the stack leaves holes and adds stains
        g = stack(pair + (s["authentic"],)); cells = [(r, c) for r in range(s["rows"]) for c in range(s["cols"])]
        assert sum(s["message"][r][c] and not g[r][c] for r, c in cells) > 8 and sum(g[r][c] and not s["message"][r][c] for r, c in cells) > 8
def test_grille():
    c = D["core"]; seen = set()
    for side, words in Z.MESSAGE.items():
        k = c["sides"].index(side); got = []
        for h in c["holes"]:
            p = Z.rotcell(*h, k); assert p not in seen; seen.add(p); g = c["grid"][p[0]][p[1]]; assert g["turn"] == k; got.append(g["word"])
        assert got == words
    assert [h[0] for h in c["holes"]] == sorted(h[0] for h in c["holes"]); words = [g["word"] for r in c["grid"] for g in r]; assert len(set(words)) == 36
    assert " ".join(w for s in c["order"] for w in Z.MESSAGE[s]) == "CITIȚI LITERELE MARI CARE ÎNCEP RÂNDURILE PRIMEI MELE SCRISORI"
def test_frame_openings_show_whole_labels():
    b = 7.5
    for r, c in D["core"]["holes"]: x0, y0, x1, y1 = b + c * 25 + 1.5, b + r * 25 + 5, b + c * 25 + 23.5, b + r * 25 + 20; cx, cy = b + c * 25 + 12.5, b + r * 25 + 12.5; assert x0 <= cx - 10.6 and x1 >= cx + 10.6 and y0 <= cy - 3.6 and y1 >= cy + 3.6
def test_letter_acrostic(): assert "".join(a for a, _ in K.LETTER) == "SUNTCASA"
def test_each_false_letter_breaks_one_rule():
    def broken(k):
        t, pr = K.MSG[k]; t = " ".join(t); return [n for n, bad in (("semnatura", pr != (1, 1, .62)), ("copac", "tei" not in t.lower().split() and "Teiul" not in t), ("promisiune", "pentru toți" in t)) if bad]
    assert broken("felinar") == [] and sorted(broken(k)[0] for k in D["sheets"]["false"]) == ["copac", "promisiune", "semnatura"] and all(len(broken(k)) == 1 for k in D["sheets"]["false"])
def test_everything_fits_b5_envelope_and_a4():
    for c in K.C_:
        if c.env in ("ambalaj", "ambalaj-acasa", "etichete", "cutie") or c.home_pieces: continue
        w, h = sorted((c.w, c.h)); assert w <= 194 and h <= 281, c.id
        fw, fh = (c.w, c.h / 2) if c.fold and "H" in c.fold and "V" not in c.fold.split("M")[1] else (c.w / 2, c.h) if "V" in c.fold else (c.w, c.h)
        if c.id == "scara": fw, fh = c.w, c.h
        assert sorted((fw, fh))[0] <= 172 and sorted((fw, fh))[1] <= 246, c.id
def test_preparation_has_no_spoilers():
    # the mirror is listed on purpose, as an everyday item to have at hand
    secrets = ["spiral", "prag", "acas", "tei ", "castan", "suntcasa", "nera este", "camera este", "grilă"]
    for i in ("start", "amplasare"):
        t = " ".join(b["html"].lower() for b in K.BY[i].boxes); assert not [s for s in secrets if s in t], i
def test_sheets_survive_hand_alignment():
    """Simulated, not physical: the three sheets are pulled apart by 1.5 mm in different directions."""
    import numpy as np
    s = D["sheets"]; q = 10; w, h = round(s["cell_mm"] * q), round(s["row_mm"] * q); big = lambda g: np.kron(np.array(g), np.ones((h, w))) > 0
    def contrast(mm):
        d = round(mm * q); a = big(s["sheets"]["ancora"]) | np.roll(big(s["sheets"]["clopot"]), (d, d), (0, 1)) | np.roll(big(s["sheets"]["pana"]), (-d, -d), (0, 1)); m = big(s["message"])
        return a[m].mean() - a[~m].mean()
    assert contrast(0) == 1 and contrast(1.5) > .6, contrast(1.5)
