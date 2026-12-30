"""Kokoro TTS for a list of lines -> vo.wav + vo.json (word times spread by letter count).
usage: python tts_lines.py spec.json outdir
spec: {"lang":"hi"|"en-gb","voices":{"N":["hm_psi",speed,pitch,tempo]},"lead":0.4,"tail":0.5,
       "lines":[{"who":"N","tts":"...","cap":"Roman text for captions","gap":0.3}]}"""
import sys, os, json, subprocess, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
spec = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
k = Kokoro("/home/claude/tts/kokoro.onnx", "/home/claude/tts/voices.bin")
SR = 24000; lead = spec.get("lead", .4)
y = [np.zeros(int(SR * lead), np.float32)]; t = lead; words = []; sents = []
for i, L in enumerate(spec["lines"]):
    v, sp, pitch, tempo = spec["voices"][L["who"]]
    a, sr = k.create(L["tts"], voice=v, speed=sp, lang=spec["lang"])
    sf.write(f"{out}/_l.wav", a, sr)
    af = f"asetrate={int(SR*pitch)},aresample={SR},atempo={tempo/pitch:.4f}" if (pitch != 1 or tempo != 1) else f"aresample={SR}"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{out}/_l.wav", "-af", af, f"{out}/_l2.wav"], check=True)
    a, _ = sf.read(f"{out}/_l2.wav"); a = a.astype(np.float32)
    env = np.abs(a) > .01; i0 = np.argmax(env); i1 = len(a) - np.argmax(env[::-1]); a = a[max(0, i0 - 240):min(len(a), i1 + 600)]
    d = len(a) / SR
    toks = L["cap"].replace("...", " ").split()
    w = np.array([len(x.strip('.,!?;:')) + 1.5 for x in toks]); w /= w.sum(); c = t + .02
    for tok, f in zip(toks, w):
        words.append(dict(w=tok, t0=round(c, 3), t1=round(c + f * (d - .04), 3), who=L["who"], line=i)); c += f * (d - .04)
    sents.append(dict(i=i, s=L["cap"], who=L["who"], t0=round(t, 3), t1=round(t + d, 3)))
    y.append(a); t += d; g = L.get("gap", .25); y.append(np.zeros(int(SR * g), np.float32)); t += g
t += spec.get("tail", .5); y.append(np.zeros(int(SR * spec.get("tail", .5)), np.float32))
y = np.concatenate(y); y = y / np.abs(y).max() * .89
sf.write(f"{out}/vo.wav", y, SR)
json.dump(dict(words=words, sents=sents, total=round(t, 3)), open(f"{out}/vo.json", "w"), ensure_ascii=False)
print(round(t, 2)); [print(s["i"], s["t0"], s["t1"], s["s"][:50]) for s in sents]
