"""Duet nazm v2 (synced): each half-line gets one bar, NO tempo compression, speed ~0.80; caption times = measured clip onset/end.
usage: nazm_duet_vo2.py lyrics.json outdir [bpm=70] [speed=0.80]"""
import soundfile as sf, numpy as np, json, subprocess, sys, os
from kokoro_onnx import Kokoro
spec = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
BPM = float(sys.argv[3]) if len(sys.argv) > 3 else 70; SP = float(sys.argv[4]) if len(sys.argv) > 4 else .80
k = Kokoro("/home/claude/tts/kokoro.onnx", "/home/claude/tts/voices.bin")
V = [("hm_psi", SP, .95), ("hf_alpha", SP + .02, 1.0)]; BAR = 4 * 60 / BPM; INTRO = 2 * BAR; L = spec["lines"]; SR = 24000
total = INTRO + len(L) * BAR + BAR
y = np.zeros(int(total * SR) + SR, np.float32); sents = []; words = []
for i, ln in enumerate(L):
    v = V[i % 2]; a, sr = k.create(ln["hi"], voice=v[0], speed=v[1], lang="hi"); sf.write(f"{out}/_s.wav", a, sr)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{out}/_s.wav", "-af", f"asetrate={int(SR*v[2])},aresample={SR},atempo={1/v[2]:.4f},equalizer=f=3200:t=q:w=1:g=3,lowpass=f=7500", f"{out}/_s2.wav"], check=True)
    a, _ = sf.read(f"{out}/_s2.wav"); a = a.astype(np.float32)
    env = np.abs(a) > .02; i0 = np.argmax(env); i1 = len(a) - np.argmax(env[::-1]); a = a[i0:i1 + 300]
    d = len(a) / SR; t0 = INTRO + i * BAR + .15
    if d > BAR - .35: print("WARN long clip", i, round(d, 2), "bar", round(BAR, 2))
    y[int(t0 * SR):int(t0 * SR) + len(a)] += a
    toks = ln["ro"].replace("...", " ").split(); w = np.array([len(x.strip(".,")) + 1.5 for x in toks]); w /= w.sum(); c = t0
    for tok, f in zip(toks, w): words.append(dict(w=tok, t0=round(c, 3), t1=round(c + f * d, 3))); c += f * d
    sents.append(dict(i=i, roman=ln["ro"], urdu=ln["ur"], t0=round(t0, 3), t1=round(t0 + d, 3)))
y = y / np.abs(y).max() * .85; sf.write(f"{out}/song_vo_dry.wav", y, SR)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{out}/song_vo_dry.wav", "-af", "aecho=0.8:0.6:70|140|260:0.28|0.18|0.1", f"{out}/song_vo.wav"], check=True)
json.dump(dict(bpm=BPM, bar=BAR, intro=INTRO, total=round(total, 3), words=words, sents=sents), open(f"{out}/song_vo.json", "w"), ensure_ascii=False)
print(round(total, 2), round(BAR, 3)); [print(s["i"], s["t0"], s["t1"], round(s["t1"]-s["t0"],2)) for s in sents]
