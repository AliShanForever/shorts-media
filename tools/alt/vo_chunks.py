"""Per-chunk Kokoro TTS with exact timing. usage: vo_chunks.py spec.json outdir
spec: {"lang","voices":{"N":[voice,speed,pitch]},"lead","tail","inner_gap","lines":[{"who","text","gap"}]}
Each caption chunk (same grouping as assemble.chunks) is its own clip; vo.json has words (exact chunk spans) and sents (line spans) and chunks."""
import sys, os, json, subprocess, numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kokoro_onnx import Kokoro
from assemble import chunks as mkchunks
spec = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
kd = os.environ.get("KOKORO_DIR", os.path.expanduser("~/.cache/story-shorts")); k = Kokoro(f"{kd}/kokoro.onnx", f"{kd}/voices.bin"); SR = 24000
lead = spec.get("lead", .3); ig = spec.get("inner_gap", .12); t = lead; parts = [np.zeros(int(SR * lead), np.float32)]
words = []; sents = []; chs = []
for li, L in enumerate(spec["lines"]):
    v, sp, pitch = spec["voices"][L["who"]]
    toks = [dict(w=w, t0=0, t1=0) for w in L["text"].replace("...", ",").split()]
    cl = mkchunks(toks); s0 = None
    for ci, (_, _, ws) in enumerate(cl):
        txt = " ".join(ws)
        a, sr = k.create(txt, voice=v, speed=sp, lang=spec["lang"]); sf.write(f"{out}/_a.wav", a, sr)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{out}/_a.wav", "-af", f"asetrate={int(SR*pitch)},aresample={SR},atempo={1/pitch:.4f}", f"{out}/_b.wav"], check=True)
        a, _ = sf.read(f"{out}/_b.wav"); a = a.astype(np.float32); env = np.abs(a) > .012
        i0 = np.argmax(env); i1 = len(a) - np.argmax(env[::-1]); a = a[max(0, i0 - 120):min(len(a), i1 + 400)]  # onset ~5 ms before speech
        d = len(a) / SR; on = t + .005; w = np.array([len(x.strip(".,!?;:")) + 1.5 for x in ws]); w /= w.sum(); c = on
        for tok, f in zip(ws, w): words.append(dict(w=tok, t0=round(c, 3), t1=round(c + f * d, 3), who=L["who"])); c += f * d
        chs.append(dict(t0=round(on, 3), t1=round(on + d, 3), text=txt, who=L["who"]))
        if s0 is None: s0 = on
        last = ci == len(cl) - 1; g = L.get("gap", .4) if last else ig
        parts += [a, np.zeros(int(SR * g), np.float32)]; t += d + g
    sents.append(dict(who=L["who"], cap=L["text"], t0=round(s0, 3), t1=round(t - L.get("gap", .4), 3)))
tail = spec.get("tail", .6); parts.append(np.zeros(int(SR * tail), np.float32)); t += tail
y = np.concatenate(parts); y = y / np.abs(y).max() * .89; sf.write(f"{out}/vo.wav", y, SR)
json.dump(dict(words=words, sents=sents, chunks=chs, total=round(t, 3)), open(f"{out}/vo.json", "w"), ensure_ascii=False)
print(round(t, 2), len(chs))
