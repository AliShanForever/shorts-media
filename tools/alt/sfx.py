"""Synthesised sound effects, placed on the event frames, mixed under the voice."""
import sys, json, math
sys.path.insert(0, '/home/claude/kit')
import numpy as np, soundfile as sf

SR = 48000
rng = np.random.default_rng(11)
def t_(d): return np.arange(int(d * SR)) / SR
def noise(d): return rng.normal(0, 1, int(d * SR))
def onepole_lp(x, fc):
    fc = np.broadcast_to(np.asarray(fc, float), x.shape)
    a = np.exp(-2 * np.pi * fc / SR); y = np.zeros_like(x); s = 0.0
    for i in range(len(x)):
        s = (1 - a[i]) * x[i] + a[i] * s; y[i] = s
    return y
def hp(x, fc): return x - onepole_lp(x, fc)
def env(n, a, d):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-np.maximum(0, t - a) / d)
def norm(x, p=1.0): return x / (np.abs(x).max() + 1e-9) * p

def whoosh(d=0.35, strong=True):
    n = int(d * SR); x = noise(d)
    u = np.linspace(0, 1, n)
    fc = 300 + 3500 * np.sin(np.pi * u) ** 2
    y = onepole_lp(x, fc); y = hp(y, 150)
    return norm(y * np.sin(np.pi * u) ** 2, 0.55 if strong else 0.22)
def sting(base=138.6, d=1.2, dark=False):
    t = t_(d); y = np.zeros_like(t)
    chord = [1, 1.189, 1.414, 2, 2.378] if not dark else [1, 1.059, 1.5, 2.12]
    for k, r in enumerate(chord):
        f = base * r
        saw = 2 * ((t * f * (1 + 0.003 * k)) % 1) - 1
        y += saw
    y = onepole_lp(y, 2400) * env(len(t), 0.01, 0.45)
    boom = np.sin(2 * np.pi * (55 * t + 40 * (1 - np.exp(-t * 8)) / 8)) * env(len(t), 0.005, 0.35)
    return norm(y + 1.6 * boom, 0.8)
def hit(d=0.45, f0=90):
    t = t_(d)
    y = np.sin(2 * np.pi * (f0 * t + 60 * (1 - np.exp(-t * 20)) / 20)) * env(len(t), 0.002, 0.12)
    y += 0.4 * hp(noise(d), 1500) * env(len(t), 0.001, 0.02)
    return norm(y, 0.8)
def chime(f=1320, d=1.4):
    t = t_(d); y = sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * dc) for r, a, dc in [(1, 1, 2.5), (2.76, .5, 4), (5.4, .3, 7), (8.9, .15, 10)])
    return norm(y * env(len(t), 0.002, 5), 0.45)
def church_bell(f=196, d=4.0):
    t = t_(d)
    parts = [(0.5, .5, .7), (1, 1, 1.0), (1.19, .6, 1.4), (1.5, .45, 1.8), (2.0, .5, 2.2), (2.52, .3, 3), (3.0, .25, 3.6), (4.2, .15, 5)]
    y = sum(a * np.sin(2 * np.pi * f * r * t + r) * np.exp(-t * dc) for r, a, dc in parts)
    y *= 1 + 0.15 * np.sin(2 * np.pi * 3 * t)
    y += 0.3 * hp(noise(d), 2000) * env(len(t), 0.001, 0.015)
    return norm(y, 0.95)
def coin(d=0.5):
    t = t_(d); f = rng.uniform(3000, 4200)
    y = sum(np.sin(2 * np.pi * f * r * t) * np.exp(-t * (14 + 6 * i)) for i, r in enumerate([1, 1.47, 2.09, 2.56]))
    return norm(y, 0.3)
def paper_slap(d=0.18):
    x = hp(noise(d), 900) * env(int(d * SR), 0.001, 0.03); x += 0.6 * hit(d, 120)[:len(x)]
    return norm(x, 0.6)
def rattle(d):
    t = t_(d); x = hp(noise(d), 1500) * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 13 * t))) ** 3
    return norm(onepole_lp(x, 5000), 0.12)
def tick(d=0.12):
    t = t_(d); y = np.sin(2 * np.pi * 2300 * t) * np.exp(-t * 90) + 0.4 * hp(noise(d), 3000) * np.exp(-t * 200)
    return norm(y, 0.5)
def clank(d=0.6):
    t = t_(d); y = sum(np.sin(2 * np.pi * f * t) * np.exp(-t * dc) for f, dc in [(420, 9), (1130, 14), (1870, 18), (2950, 25)])
    y += hit(d, 70)[:len(y)] * 1.5 + 0.5 * hp(noise(d), 2500) * np.exp(-t * 60)
    return norm(y, 0.75)
def crash(d=2.4):
    t = t_(d); n = len(t)
    y = hp(noise(d), 300) * env(n, 0.002, 0.35)
    y += 2.0 * np.sin(2 * np.pi * (45 * t + 50 * (1 - np.exp(-t * 6)) / 6)) * env(n, 0.003, 0.5)
    for f in rng.uniform(80, 1400, 22):  # piano strings
        y += 0.35 * sum(np.sin(2 * np.pi * f * h * t + h) / h for h in (1, 2, 3)) * np.exp(-t * rng.uniform(1.2, 3))
    return norm(y, 1.0)
def fall_whistle(d=0.45):
    t = t_(d); f = 1600 * np.exp(-t * 3.5) + 250
    return norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(t), 0.02, 1.0), 0.35)
def snap(d=0.5):
    t = t_(d); y = hp(noise(d), 1200) * np.exp(-t * 80) * 1.5
    y += np.sin(2 * np.pi * np.cumsum(180 * np.exp(-t * 4) + 60) / SR) * np.exp(-t * 6) * 0.5
    return norm(y, 0.8)
def creak(d=1.2):
    t = t_(d); f = 95 + 25 * np.sin(2 * np.pi * 0.9 * t)
    saw = 2 * ((np.cumsum(f) / SR) % 1) - 1
    y = hp(onepole_lp(saw, 900), 200) * (0.6 + 0.4 * np.sin(2 * np.pi * 11 * t)) * np.sin(np.pi * t / d)
    return norm(y, 0.3)
def hooves(d=1.6):
    n = int(d * SR); y = np.zeros(n)
    for k in range(int(d / 0.42) + 1):
        for off in (0, .07, .16, .22):
            i = int((k * 0.42 + off) * SR)
            if i < n - 4000:
                y[i:i + 4000] += hit(4000 / SR, 70 + rng.uniform(-10, 20))[:4000]
    return norm(y, 0.55)
def crowd(d=2.0):
    t = t_(d); x = onepole_lp(hp(noise(d), 300), 1800) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.7 * t)) * np.sin(np.pi * t / d) ** 0.5
    return norm(x, 0.3)
def crackle(d):
    n = int(d * SR); y = onepole_lp(noise(d), 600) * 0.2
    for i in rng.integers(0, n - 600, int(d * 30)):
        y[i:i + 600] += hp(noise(600 / SR), 2000) * np.exp(-np.arange(600) / 80) * rng.uniform(.3, 1)
    return norm(y, 0.18)
def heartbeat(d=1.2):
    y = np.zeros(int(d * SR)); a = hit(0.3, 55)
    for o in (0, 0.22, 0.8):
        i = int(o * SR); y[i:i + len(a)] += a[:len(y) - i]
    return norm(y, 0.5)
def wahwah():
    out = []
    for f, d in ((233, .35), (220, .35), (208, .35), (196, .9)):
        t = t_(d); vib = 1 + 0.01 * np.sin(2 * np.pi * 6 * t) * (t > .3)
        saw = 2 * ((np.cumsum(f * vib) / SR) % 1) - 1
        w = 0.5 + 0.5 * np.sin(2 * np.pi * 2.5 * t)
        out.append(onepole_lp(saw, 500 + 1500 * w) * env(len(t), .03, d))
    return norm(np.concatenate(out), 0.3)
def scrape(d=1.6):
    t = t_(d); x = onepole_lp(noise(d), 500) * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 7 * t))) * np.sin(np.pi * t / d)
    return norm(x, 0.35)
def quill(d=1.4):
    t = t_(d); x = hp(noise(d), 3000) * (np.sin(2 * np.pi * 5 * t) > 0.3)
    return norm(onepole_lp(x, 7000), 0.08)


