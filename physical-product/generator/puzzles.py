"""Single source of truth for the physical puzzles of episode 1.

Run directly to (re)generate episodes/episode-01/physical/puzzles.json.
Everything is seeded, so two runs give identical kits.
"""
import itertools, json, random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "episodes/episode-01/physical/puzzles.json"

FONT = {  # 5x7 matrix letters
 "A": "01110 10001 10001 11111 10001 10001 10001", "C": "01111 10000 10000 10000 10000 10000 01111",
 "E": "11111 10000 10000 11110 10000 10000 11111", "M": "10001 11011 10101 10101 10001 10001 10001",
 "N": "10001 11001 11001 10101 10011 10011 10001", "R": "11110 10001 10001 11110 10100 10010 10001",
 "S": "01111 10000 10000 01110 00001 00001 11110", "T": "11111 00100 00100 00100 00100 00100 00100",
 "U": "10001 10001 10001 10001 10001 10001 01110",
}
FONT = {k: [[int(x) for x in r] for r in v.split()] for k, v in FONT.items()}

def raster(word, width, height, top):
    g = [[0] * width for _ in range(height)]
    x0 = (width - (6 * len(word) - 1)) // 2
    for i, ch in enumerate(word):
        for r in range(7):
            for c in range(5):
                g[top + r][x0 + 6 * i + c] = FONT[ch][r][c]
    return g

# ---------------------------------------------------------------- M1 reflection
# 3 rows x 5 columns. Ornament above every window; lit / curtain state.
def reflection():
    sym = [["stea", "cheie", "pana", "clopot", "ancora"],
           ["luna", "spirala", "nor", "val", "soare"],
           ["scoica", "peste", "felinar", "coroana", "pasare"]]
    lit = [[1, 0, 1, 1, 0], [1, 1, 1, 0, 1], [0, 1, 0, 1, 1]]
    curtain = [[1, 0, 0, 1, 1], [0, 0, 1, 1, 0], [1, 0, 1, 0, 0]]
    walled = [[0, 2], [1, 1], [2, 3]]  # present only in the water
    return dict(symbols=sym, lit=lit, curtain=curtain, walled=walled,
                clue=["fara perdele", "intre doua ferestre luminate"], answer="spirala")

def solve_reflection(p):
    out = []
    for r, c in p["walled"]:
        sides = 0 < c < 4 and p["lit"][r][c - 1] and p["lit"][r][c + 1]
        if not p["curtain"][r][c] and sides:
            out.append(p["symbols"][r][c])
    return out

# ---------------------------------------------------------------- M2 laws
OBJ = ["cana", "carte", "fruct", "lingura", "cheie"]
def solve_laws():
    res = []
    for o in itertools.permutations(OBJ):
        p = {k: i for i, k in enumerate(o)}
        if p["fruct"] != 2: continue
        if {p["lingura"], p["cheie"]} != {3, 4}: continue
        if abs(p["cana"] - p["fruct"]) == 1: continue
        d = {k: abs(p[k] - p["carte"]) for k in OBJ}
        if d["cheie"] != max(d.values()): continue
        res.append(list(o))
    return res

# ---------------------------------------------------------------- M3 corridor
DIRS = {"sus": (-1, 0), "jos": (1, 0), "dreapta": (0, 1), "stanga": (0, -1)}
TRUE = {"soare": "dreapta", "luna": "stanga", "stea": "sus", "nor": "jos"}
N = 6
def edge(a, b): return tuple(sorted([tuple(a), tuple(b)]))

def walk(cmds, dic, start, echo, walls, use_echo=True):
    """returns (ok, path, echo_cells)"""
    pos, path, hits = tuple(start), [tuple(start)], []
    def step(pos, d):
        q = (pos[0] + d[0], pos[1] + d[1])
        if not (0 <= q[0] < N and 0 <= q[1] < N) or edge(pos, q) in walls: return None
        return q
    for s in cmds:
        d = DIRS[dic[s]]
        pos = step(pos, d)
        if pos is None: return False, path, hits
        path.append(pos)
        if use_echo and pos in echo:
            pos = step(pos, d)
            if pos is None: return False, path, hits
            path.append(pos); hits.append(pos)
    return True, path, hits

def corridor(word="PRAG"):
    rnd = random.Random(17)
    while True:
        n = 9
        idx = sorted(rnd.sample(range(1, n), 4))
        cmds = ["stea"] + [rnd.choice(list(TRUE)) for _ in range(n - 1)]
        if set(cmds) != set(TRUE) or cmds[-1] in ("stea",): continue
        pos, seen, echo, ok = (5, 0), [(5, 0)], [], True
        for i, s in enumerate(cmds):
            for k in range(2 if i in idx else 1):
                d = DIRS[TRUE[s]]; pos = (pos[0] + d[0], pos[1] + d[1])
                if not (0 <= pos[0] < N and 0 <= pos[1] < N) or pos in seen: ok = False
                seen.append(pos)
                if i in idx and k == 0: echo.append(pos)
            if not ok: break
        if not ok: continue
        used = {edge(a, b) for a, b in zip(seen, seen[1:])}
        walls = set()
        for r in range(N):
            for c in range(N):
                for q in ((r + 1, c), (r, c + 1)):
                    if q[0] < N and q[1] < N and edge((r, c), q) not in used and rnd.random() < .5:
                        walls.add(edge((r, c), q))
        if edge((5, 0), (5, 1)) not in walls and edge((5, 0), (5, 1)) not in used: walls.add(edge((5, 0), (5, 1)))
        alt = dict(TRUE, stea="jos", nor="sus")
        if walk(cmds, alt, (5, 0), echo, walls)[0] or walk(cmds, TRUE, (5, 0), echo, walls, False)[0]: continue
        good, path, hits = walk(cmds, TRUE, (5, 0), echo, walls)
        assert good
        if path[-1] in hits: continue
        pool = list("ELOMNTISUCDVBE")
        L = [[rnd.choice(pool) for _ in range(N)] for _ in range(N)]
        for w, (r, c) in zip(word, hits): L[r][c] = w
        L[5][0] = ""; L[path[-1][0]][path[-1][1]] = ""
        for r, c in echo: L[r][c] = ""
        return dict(size=N, start=[5, 0], exit=list(path[-1]), echo=[list(e) for e in echo],
                    walls=sorted([list(map(list, w)) for w in walls]), letters=L, commands=cmds,
                    dictionary=TRUE, path=[list(p) for p in path], echo_hits=[list(h) for h in hits], answer=word)

# ---------------------------------------------------------------- M5 bridge
def bridge():
    rnd = random.Random(5)
    W, H, nx, ny = 200, 130, 4, 3
    xs = [W * i / nx for i in range(nx + 1)]; ys = [H * i / ny for i in range(ny + 1)]
    pts = [[[xs[i] + (rnd.uniform(-9, 9) if 0 < i < nx else 0), ys[j] + (rnd.uniform(-8, 8) if 0 < j < ny else 0)]
            for i in range(nx + 1)] for j in range(ny + 1)]
    g = raster("ACASA", 31, 11, 3)
    x0 = (31 - 29) // 2 + 24                       # breve over the last A
    for c, r in ((0, 0), (4, 0), (1, 1), (2, 1), (3, 1)): g[r][x0 + c] = 1
    pcs = []
    for j in range(ny):
        for i in range(nx):
            pcs.append([pts[j][i], pts[j][i + 1], pts[j + 1][i + 1], pts[j + 1][i]])
    order = list(range(12)); rnd.shuffle(order)
    rot = [rnd.choice([0, 90, 180, 270]) for _ in order]
    return dict(width=W, height=H, pieces=[[[round(a, 2) for a in p] for p in q] for q in pcs],
                mosaic=g, sheet_order=order, sheet_rotation=rot, answer="ACASĂ")

# ---------------------------------------------------------------- M6 mirror words
WORDS = ["BEC", "CIOC", "CHEIE", "OCHI", "IED", "COD", "BOB", "DECI", "COC", "OBOI", "BICI", "DOI"]  # hours 1..12
def mirror():
    assert all(ch in "BCDEHIKOX" for w in WORDS for ch in w)
    return dict(words=WORDS, moons=4, long_hand=12, short_hand=4, answer=f"{WORDS[11]} {WORDS[3]}")

# ---------------------------------------------------------------- M7 stairs
def stairs():
    steps, knocks = 11, [2, 5, 9]
    hidden = sorted(k + d for k in knocks for d in (0, 1))
    visible = [i for i in range(1, steps + 1) if i not in hidden]
    return dict(steps=steps, step_mm=18, width_mm=120, knocks=knocks, hidden=hidden, visible=visible, answer="TEI")

# ---------------------------------------------------------------- M8 three sheets
BITMAP = {"S": ["###", "#..", "###", "..#", "###"], "U": ["#.#", "#.#", "#.#", "#.#", "###"], "N": ["#..#", "##.#", "#.##", "#..#", "#..#"],
          "T": ["###", ".#.", ".#.", ".#.", ".#."], "C": ["###", "#..", "#..", "#..", "###"], "A": [".#.", "#.#", "###", "#.#", "#.#"],
          "M": ["#...#", "##.##", "#.#.#", "#...#", "#...#"], "E": ["###", "#..", "##.", "#..", "###"], "R": ["##.", "#.#", "##.", "#.#", "#.#"]}
def line(word, width):
    rows = [".".join(BITMAP[ch][r] for ch in word) for r in range(5)]; left = (width - len(rows[0])) // 2
    return [[int(x == "#") for x in ("." * left + r).ljust(width, ".")] for r in rows]
def sheets():
    """Each false letter carries a third of the squares that make up the words. Stacked, they
    complete each other. Solid squares of 6.6 x 7.8 mm keep the words readable when hands shake."""
    rnd = random.Random(88); W = 27; gap = [[0] * W]; keys = ["ancora", "clopot", "pana"]
    msg = gap + line("SUNT", W) + gap + line("CAMERA", W) + gap; H = len(msg)
    sh = {k: [[0] * W for _ in range(H)] for k in keys + ["felinar"]}
    starts = []                                                     # letters, as lists of cells
    for top, word in ((1, "SUNT"), (7, "CAMERA")):
        w = [len(BITMAP[c][0]) for c in word]; x = (W - sum(w) - len(w) + 1) // 2
        for c, n in zip(word, w): starts.append([(top + r, x + q) for r in range(5) for q in range(n) if BITMAP[c][r][q] == "#"]); x += n + 1
    for cells in starts:                                            # every letter is shared out evenly
        rnd.shuffle(cells); order = rnd.sample(keys, 3)
        for n, (r, c) in enumerate(cells): sh[order[n % 3]][r][c] = 1
    total = sum(map(sum, msg)); free = [(r, c) for r in range(1, H - 1) for c in range(W)]
    for r, c in rnd.sample(free, total // 3): sh["felinar"][r][c] = 1
    return dict(cols=W, rows=H, cell_mm=6.6, row_mm=7.8, message=msg, sheets=sh, authentic="felinar",
                false=keys, answer="SUNT CAMERA")

# ---------------------------------------------------------------- M9 core
def rotcell(r, c, k):
    for _ in range(k % 4): r, c = c, 5 - r
    return r, c
SIDES = ["reflexie", "materie", "ecou", "memorie"]           # top, right, bottom, left
MESSAGE = {"memorie": ["CITIȚI", "LITERELE", "MARI"], "reflexie": ["CARE", "ÎNCEP", "RÂNDURILE"],
           "materie": ["PRIMEI", "MELE", "SCRISORI"], "ecou": ["DAȚI-MI", "UN", "NUME"]}
def core():
    rnd = random.Random(3)
    holes = [(0, 1), (2, 4), (5, 2)]
    cells = {}
    for side, words in MESSAGE.items():
        k = SIDES.index(side)
        for h, w in zip(holes, words):
            p = rotcell(*h, k); assert p not in cells
            cells[p] = dict(word=w, turn=k)
    decoy = ["PLOAIE", "NOAPTE", "UMBRĂ", "AER", "DRUM", "VÂNT", "ZID", "TĂCERE", "PERVAZ", "PRAF", "FIR", "SCARĂ",
             "VISE", "LUMINĂ", "PIATRĂ", "FUM", "IARNĂ", "PAȘI", "GLAS", "CEAȚĂ", "NICIODATĂ", "ALTUL", "DEPARTE", "IERI"]
    rnd.shuffle(decoy)
    grid = [[None] * 6 for _ in range(6)]
    for r in range(6):
        for c in range(6):
            grid[r][c] = cells.get((r, c)) or dict(word=decoy.pop(), turn=rnd.randrange(4), decoy=True)
    order = list(range(9)); rnd.shuffle(order)
    rot = [rnd.randrange(4) for _ in order]
    while rot.count(0) > 2: rot = [rnd.randrange(4) for _ in order]
    return dict(tile_mm=50, holes=holes, sides=SIDES, order=["memorie", "reflexie", "materie"], grid=grid,
                sheet_order=order, sheet_rotation=rot, acrostic="SUNTCASA", answer="CASA")

def build():
    return dict(reflection=reflection(), laws=dict(answer=solve_laws()[0]), corridor=corridor(), bridge=bridge(),
                mirror=mirror(), stairs=stairs(), sheets=sheets(), core=core())

if __name__ == "__main__":
    d = build()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf8")
    print("reflection", solve_reflection(d["reflection"]), "laws", solve_laws())
    c = d["corridor"]; print("corridor", c["commands"], c["path"], c["echo_hits"], c["exit"])
    for r in c["letters"]: print(" ".join(x or "." for x in r))
