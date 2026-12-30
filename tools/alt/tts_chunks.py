"""Chunk-exact Kokoro narration: each caption chunk (1-3 words, assemble.chunks rules) is its OWN clip, times are real.
usage: tts_chunks.py spec.json outdir ; spec {voice,speed,lang,lead,tail,cgap,lines:[{cap,say:{word:spoken},gap}]}"""
import sys, os, json, subprocess, numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kokoro_onnx import Kokoro
spec = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
k = Kokoro("/home/claude/tts/kokoro.onnx", "/home/claude/tts/voices.bin"); SR = 24000
def chunk(ws, maxw=3, maxlen=22):
    o, cur = [], []
    for w in ws:
        cur.append(w)
        if w[-1] in ".?!,;:" or len(cur) >= maxw or sum(map(len, cur)) > maxlen: o.append(cur); cur = []
    if cur: o.append(cur)
    return o
t = spec.get("lead", .3); y = [np.zeros(int(SR * t), np.float32)]; words = []; sents = []
for li, L in enumerate(spec["lines"]):
    say = L.get("say", {}); t_start = None
    for ci, ch in enumerate(chunk(L["cap"].split())):
        txt = " ".join(say.get(w.strip(".,!?;:"), w) for w in ch)
        a, sr = k.create(txt, voice=spec["voice"], speed=spec["speed"], lang=spec["lang"])
        a = a.astype(np.float32); env = np.abs(a) > .012; i0 = np.argmax(env); i1 = len(a) - np.argmax(env[::-1]); a = a[max(0, i0 - 120):min(len(a), i1 + 500)]
        d = len(a) / SR; t_start = t if t_start is None else t_start
        wt = np.array([len(x.strip(".,!?;:")) + 1.5 for x in ch]); wt /= wt.sum(); c = t
        for w, f in zip(ch, wt): words.append(dict(w=w, t0=round(c, 3), t1=round(c + f * d, 3), who="N")); c += f * d
        y.append(a); g = spec.get("cgap", .05); y.append(np.zeros(int(SR * g), np.float32)); t += d + g
    gap = L.get("gap", .45) - spec.get("cgap", .05); y.append(np.zeros(int(SR * gap), np.float32)); sents.append(dict(who="N", cap=L["cap"], t0=round(t_start, 3), t1=round(t - spec.get("cgap", .05), 3))); t += gap
tail = spec.get("tail", .6); y.append(np.zeros(int(SR * tail), np.float32)); t += tail
y = np.concatenate(y); y = y / np.abs(y).max() * .89; sf.write(f"{out}/vo.wav", y, SR)
json.dump(dict(words=words, sents=sents, total=round(t, 3)), open(f"{out}/vo.json", "w"), ensure_ascii=False)
print(round(t, 2)); [print(s["t0"], s["t1"], s["cap"][:40]) for s in sents]
