"""Synthesise every non-verbal sound. Original, deterministic, no samples used."""
import json, subprocess, sys
import numpy as np
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; OUT = ROOT / "audio/effects"; OUT.mkdir(parents=True, exist_ok=True)
SR = 32000; rng = np.random.default_rng(7)
def T(s): return np.arange(int(s * SR)) / SR
def lp(x, k): return np.convolve(x, np.ones(k) / k, "same")
def place(parts, total):
    o = np.zeros(int(total * SR))
    for t, x in parts:
        i = int(t * SR); n = min(len(x), len(o) - i); o[i:i + n] += x[:n]
    return o
def knock(v=1.0, f=170):
    t = T(.28); b = sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t * d) for m, a, d in ((1, 1, 24), (1.58, .6, 32), (2.7, .35, 50), (4.3, .18, 80)))
    return v * (b + .5 * lp(rng.standard_normal(len(t)), 6) * np.exp(-t * 130))
def bell(f, d=3, v=1.0):
    t = T(d); return v * sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t * k) for m, a, k in ((.5, .35, 1), (1, 1, 1.5), (1.19, .4, 2), (1.5, .3, 2.4), (2, .5, 3), (2.74, .22, 5), (3.76, .12, 7)))
def room(x, wet=.3):
    n = int(1.6 * SR); ir = rng.standard_normal(n) * np.exp(-np.arange(n) / SR * 4.2); ir = lp(ir, 5); ir /= np.sqrt((ir ** 2).sum())
    y = np.fft.irfft(np.fft.rfft(x, len(x) + n) * np.fft.rfft(ir, len(x) + n), len(x) + n); return np.concatenate([x, np.zeros(n)]) + wet * y
def wind(d, v=.1):
    n = lp(rng.standard_normal(int(d * SR)), 60); t = T(d); return v * n / n.std() * (.5 + .5 * np.sin(2 * np.pi * .23 * t + 1)) * np.sin(np.pi * t / d) ** .5
def rain(d):
    t = T(d); base = np.diff(lp(rng.standard_normal(len(t) + 1), 3)); base *= .035 / base.std()
    drops = np.zeros(len(t))
    for _ in range(int(d * 26)):
        i = rng.integers(0, len(t) - 1400); q = T(.04); drops[i:i + len(q)] += rng.uniform(.02, .09) * np.sin(2 * np.pi * rng.uniform(900, 2600) * q * (1 + 3 * q)) * np.exp(-q * 130)
    return (base + drops) * np.minimum(1, np.minimum(t / .8, (d - t) / 1.2))
m7 = json.loads((ROOT / "episodes/episode-01/missions/m7.json").read_text("utf8"))["sound"]["pattern"]
def groups(g, step=.42, gap=1.9):
    p, t, marks = [], .4, []
    for n in g:
        for i in range(n): p.append((t, knock(.85))); marks.append(round(t, 3)); t += step
        t += gap
    return place(p, t - gap + .8), marks
k7, marks = groups(m7)
S = {
 "semnal": room(place([(.1, knock(1)), (.6, knock(1)), (1.1, knock(.42, 230))], 1.8), .35),
 "deschis": room(place([(0, bell(392, 2, .4)), (.16, bell(523.3, 2, .4)), (.34, bell(659.3, 2.6, .45))], 3), .4),
 "gresit": room(place([(0, knock(.5, 95)), (.17, knock(.35, 85))], .6), .3),
 "ecou": room(wind(4, .12) + place([(.5 + i * .55, bell(311 * (1 if i % 2 else .944), 1.6, .32 * .62 ** i)) for i in range(6)], 4), .7),
 "ploaie": room(rain(11.5) * 2.2 + place([(2.4 + i * 1.9, bell(262, 3, .5)) for i in range(4)], 11.5), .25),
 "batai": room(k7 + wind(len(k7) / SR, .05)[:len(k7)], .22),
 "semnaturi": room(place([(.2, knock(1)), (.75, knock(1)), (1.3, knock(.38, 235)), (3.4, knock(1)), (3.95, knock(1)), (4.5, knock(1)), (4.85, knock(.42)), (5.15, knock(.2))], 5.9), .3),
 "revelatie": room(wind(7, .09) + place([(.2, bell(196, 4, .4)), (1.5, bell(293.7, 4, .36)), (2.8, bell(392, 4, .4)), (4.1, bell(493.9, 4, .36)), (4.15, bell(587.3, 3, .28))], 7), .5),
 "acasa": room(place([(i * .42, bell(f, 3, .34)) for i, f in enumerate((392, 440, 523.3, 659.3, 587.3, 523.3))], 5), .45),
 "drum": room(wind(6, .14) + place([(i * .5, bell(f, 3, .32)) for i, f in enumerate((329.6, 392, 493.9, 587.3, 659.3, 784))], 6), .6),
}
for k, x in S.items():
    x = np.tanh(x / max(1e-9, np.abs(x).max()) * 1.1) * .82; x[-int(.25 * SR):] *= np.linspace(1, 0, int(.25 * SR))
    raw = (x * 32767).astype("<i2").tobytes()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", "-b:a", "64k", str(OUT / f"{k}.mp3")], input=raw, check=True)
tail = 0.0
(OUT / "timing.json").write_text(json.dumps({"batai": marks, "ploaie": [2.4 + i * 1.9 for i in range(4)], "semnaturi": [.2, .75, 1.3, 3.4, 3.95, 4.5, 4.85]}))
print({k: round(len(x) / SR, 1) for k, x in S.items()})
