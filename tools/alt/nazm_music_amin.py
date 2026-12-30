"""Slow nazm music in D minor from song_vo.json; hook bars swell. usage: nazm_music.py song_vo.json out.wav hook_bars(e.g. 6,7)"""
import sys, json
sys.path.insert(0, '/home/claude/shorts-media/tools/alt')
import numpy as np, soundfile as sf
import sfx as X
SR = X.SR; rng = np.random.default_rng(8)
J = json.load(open(sys.argv[1])); BAR = J["bar"]; TOT = J["total"]; N = int(TOT * SR); HOOK = [int(x) for x in sys.argv[3].split(",")]
mix = {k: np.zeros(N) for k in ("piano", "pad", "drum", "flute", "amb")}
def add(k, t0, x, g=1.0):
    i = max(0, int(t0 * SR)); x = x[:max(0, N - i)]; mix[k][i:i + len(x)] += x * g
def mtof(m): return 440 * 2 ** ((m + 7 - 69) / 12)
def tt(d): return np.arange(int(d * SR)) / SR
def piano(m, d=2.2, v=1.0):
    f = mtof(m); t = tt(d); y = np.zeros_like(t)
    for h in range(1, 8):
        y += (1 / h ** 1.3) * np.sin(2 * np.pi * f * h * (1 + .0004 * h * h) * t) * np.exp(-t * (1.2 + .9 * h + f / 900))
    y += .05 * X.hp(X.noise(d), 2000) * np.exp(-t * 80)
    return y * np.minimum(1, t / .004) * v * .25
def pad(ms, d):
    t = tt(d); y = sum(2 * ((t * mtof(m) * r) % 1) - 1 for m in ms for r in (1.003, .997)) / (2 * len(ms))
    y = X.onepole_lp(y, 1100); n = len(y); e = np.ones(n); a = int(min(n / 3, .8 * SR)); e[:a] = np.linspace(0, 1, a); e[-a:] = np.linspace(1, 0, a)
    return y * e
def flute(notes, beat):
    out = []
    for m, b in notes:
        d = b * beat; t = tt(d); f = mtof(m) if m else 0
        vib = 1 + .007 * np.sin(2 * np.pi * 5 * t) * np.clip((t - .15) / .3, 0, 1)
        y = (np.sin(2 * np.pi * np.cumsum(f * vib) / SR) + .12 * np.sin(4 * np.pi * np.cumsum(f * vib) / SR)) if m else np.zeros_like(t)
        y = y + (.05 * X.onepole_lp(X.noise(d), 2500) if m else 0)
        out.append(y * np.minimum(1, t / .07) * np.minimum(1, (d - t) / .1))
    return np.concatenate(out)
Dm = [50, 53, 57]; Bb = [46, 50, 53]; F = [41, 45, 48]; C = [48, 52, 55]; Gm = [43, 46, 50]; A = [45, 49, 52]
plan = [Dm, Bb, Dm, Bb, F, C, Gm, Dm, Bb, F, C, A, Dm]
beat = BAR / 4; eighth = beat / 2
for b, ch in enumerate(plan):
    t0 = b * BAR; lo = ch[0] - 12 if ch[0] > 45 else ch[0]
    add("piano", t0, piano(lo, 3.2, .9))
    arp = [ch[0] + 12, ch[1] + 12, ch[2] + 12, ch[1] + 24, ch[2] + 12, ch[1] + 12, ch[0] + 24, ch[2] + 12]
    for k, m in enumerate(arp):
        if b == len(plan) - 1 and k > 2: break
        add("piano", t0 + k * eighth + rng.normal(0, .006), piano(m, 2.0, .55 + .15 * (k % 4 == 0)))
    if b in HOOK or b == len(plan) - 1:
        add("pad", t0, pad([m + 12 for m in ch] + [ch[0] + 24], BAR + .6), 1.0 if b in HOOK else .6)
    if b in HOOK:
        for k in (0, 2):
            tk = t0 + k * beat; t_ = tt(.4)
            add("drum", tk, np.sin(2 * np.pi * (55 * t_ + 30 * (1 - np.exp(-t_ * 25)) / 25)) * np.exp(-t_ * 9), .5)
        for k in range(8): add("drum", t0 + k * eighth, X.hp(X.noise(.06), 5000) * np.exp(-tt(.06) * 60), .05 + .04 * (k % 2))
add("flute", .05, flute([(62, 1), (65, 1), (69, 1.5), (67, .5), (65, 1), (64, .5), (62, 2.5)], beat), .5)
add("flute", TOT - 2 * BAR - .3, flute([(62, 1), (65, 1), (69, 3)], beat), .4)
wind = X.onepole_lp(X.noise(TOT), 700) * (.6 + .4 * np.sin(2 * np.pi * .09 * np.arange(N) / SR)); add("amb", 0, wind, .10)
for k in range(220):  # crickets
    td = rng.uniform(1, TOT - 1); f0 = rng.uniform(4200, 4800); d = tt(.05)
    for j in range(3): add("amb", td + j * .07, np.sin(2 * np.pi * f0 * d) * np.exp(-d * 60), .012)
out = mix["piano"] * .9 + mix["pad"] * .18 + mix["drum"] * .6 + mix["flute"] * .55 + mix["amb"] * .9
sf.write(sys.argv[2], (out / np.abs(out).max() * .7).astype(np.float32), SR); print("ok", TOT)
