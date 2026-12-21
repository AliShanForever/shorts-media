"""Small numpy synth kit shared by all brands. import audio as A"""
import numpy as np, soundfile as sf, subprocess
SR = 24000
rng = np.random.default_rng(5)
def tt(d): return np.arange(int(d * SR)) / SR
def mtof(m): return 440 * 2 ** ((m - 69) / 12)
def noise(d): return rng.standard_normal(int(d * SR)).astype(np.float64)
def lp(x, fc):
    a = np.exp(-2 * np.pi * fc / SR); y = np.zeros_like(x); s = 0.0
    for i in range(len(x)): s = (1 - a) * x[i] + a * s; y[i] = s
    return y
def lp_fast(x, fc):
    from scipy.signal import lfilter
    a = np.exp(-2 * np.pi * fc / SR); return lfilter([1 - a], [1, -a], x)
def hp(x, fc): return x - lp_fast(x, fc)
class Mix:
    def __init__(s, total): s.N = int(total * SR); s.t = {}
    def add(s, trk, t0, x, g=1.0):
        s.t.setdefault(trk, np.zeros(s.N)); i = int(max(0, t0) * SR); x = x[:max(0, s.N - i)]; s.t[trk][i:i + len(x)] += x * g
    def get(s, trk): return s.t.get(trk, np.zeros(s.N))
def piano(m, d=2.0, v=1.0):
    f = mtof(m); t = tt(d); y = np.zeros_like(t)
    for h in range(1, 7): y += (1 / h ** 1.3) * np.sin(2 * np.pi * f * h * (1 + .0004 * h * h) * t) * np.exp(-t * (1.2 + .9 * h + f / 900))
    return y * np.minimum(1, t / .004) * v * .25
def marimba(m, d=.6, v=1.0):
    f = mtof(m); t = tt(d); return (np.sin(2 * np.pi * f * t) + .3 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t * 30)) * np.exp(-t * 7) * v * .3
def pad(ms, d):
    t = tt(d); y = sum(2 * ((t * mtof(m) * r) % 1) - 1 for m in ms for r in (1.003, .997)) / (2 * len(ms)); y = lp_fast(y, 1100)
    n = len(y); e = np.ones(n); a = int(min(n / 3, .8 * SR)); e[:a] = np.linspace(0, 1, a); e[-a:] = np.linspace(1, 0, a); return y * e
def flute(notes, beat):
    out = []
    for m, b in notes:
        d = b * beat; t = tt(d); f = mtof(m) if m else 0
        vib = 1 + .007 * np.sin(2 * np.pi * 5 * t) * np.clip((t - .15) / .3, 0, 1)
        ph = np.cumsum(f * vib) / SR; y = (np.sin(2 * np.pi * ph) + .12 * np.sin(4 * np.pi * ph)) if m else np.zeros_like(t)
        if m: y = y + .05 * lp_fast(noise(d), 2500)
        out.append(y * np.minimum(1, t / .07) * np.minimum(1, np.maximum(d - t, 0) / .1))
    return np.concatenate(out)
def kick(g=1): t = tt(.4); return np.sin(2 * np.pi * (55 * t + 30 * (1 - np.exp(-t * 25)) / 25)) * np.exp(-t * 9) * g
def dhol(g=1): t = tt(.35); return np.sin(2 * np.pi * (70 * t + 40 * (1 - np.exp(-t * 30)) / 30)) * np.exp(-t * 8) * g + .3 * hp(noise(.35), 1500) * np.exp(-t * 40)
def tabla(m=0, g=1):
    t = tt(.5); f = [180, 240, 130][m % 3]; return np.sin(2 * np.pi * f * (1 + .3 * np.exp(-t * 20)) * t) * np.exp(-t * (10 + 6 * (m % 3 == 0))) * g * .6
def shaker(d=.06): return hp(noise(d), 5000) * np.exp(-tt(d) * 60)
def rim(): return hp(noise(.25), 1500) * np.exp(-tt(.25) * 18)
def whoosh(d=.5, up=True):
    n = noise(d); t = tt(d); e = np.sin(np.pi * t / d) ** 2; y = lp_fast(n, 400) * 0 + hp(lp_fast(n, 3000), 300)
    return y * e * .5
def pop(f=600): t = tt(.15); return np.sin(2 * np.pi * f * (1 + 2 * np.exp(-t * 40)) * t) * np.exp(-t * 25) * .6
def boom(): t = tt(1.2); return (np.sin(2 * np.pi * 45 * t) * np.exp(-t * 3) + .4 * lp_fast(noise(1.2), 200) * np.exp(-t * 4)) * .9
def gavel(): t = tt(.3); return (np.sin(2 * np.pi * 300 * t) * np.exp(-t * 30) + .5 * hp(noise(.3), 800) * np.exp(-t * 45)) * .9
def ding(f=1200): t = tt(1.0); return np.sin(2 * np.pi * f * t) * np.exp(-t * 5) * .4
def gasp(): t = tt(.5); return hp(lp_fast(noise(.5), 3500), 500) * np.sin(np.pi * t / .5) * .4
def boing(): t = tt(.45); return np.sin(2 * np.pi * (300 + 200 * np.sin(2 * np.pi * 9 * t)) * t) * np.exp(-t * 6) * .4
def clap(): return hp(noise(.12), 1200) * np.exp(-tt(.12) * 40) * .6
def splash(): t = tt(.9); return lp_fast(hp(noise(.9), 500), 4000) * np.exp(-t * 4) * .8
def finish(vo_wav, music, out, vo_gain=1.0, total=None):
    """voice + music (ducked) -> loudnorm -16 / TP -1.5. music: numpy mono at SR (or None)"""
    v, sr = sf.read(vo_wav); v = v.astype(np.float32)
    n = len(v) if total is None else int(total * SR)
    sf.write(out + '.v.wav', np.pad(v, (0, max(0, n - len(v))))[:n], SR)
    if music is not None:
        m = np.pad(music, (0, max(0, n - len(music))))[:n]; m = m / (np.abs(m).max() + 1e-9) * .7
        sf.write(out + '.m.wav', m.astype(np.float32), SR)
        fc = '[0:a]asplit=2[v1][v2];[1:a][v1]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=350[d];[v2][d]amix=inputs=2:weights=1.5 .75:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=9[o]'
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', out + '.v.wav', '-i', out + '.m.wav', '-filter_complex', fc, '-map', '[o]', '-ar', '44100', out], check=True)
    else:
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', out + '.v.wav', '-af', 'loudnorm=I=-16:TP=-1.5:LRA=9', '-ar', '44100', out], check=True)
