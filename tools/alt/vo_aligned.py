"""Kokoro TTS per sentence, with chunk (caption) boundaries snapped to energy valleys -> exact-ish sync.
usage: vo_aligned.py spec.json outdir ; spec like vo_chunks.py (voices {who:[voice,speed,pitch]}, lines [{who,text,gap}]).
vo.json: words (t0,t1), sents (line spans), chunks, total."""
import sys, os, re, json, subprocess, numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kokoro_onnx import Kokoro
from assemble import chunks as mkchunks
spec = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
kd = os.environ.get("KOKORO_DIR", os.path.expanduser("~/.cache/story-shorts")); k = Kokoro(f"{kd}/kokoro.onnx", f"{kd}/voices.bin"); SR = 24000
lead = spec.get("lead", .3); sg = spec.get("sent_gap", .22); t = lead; parts = [np.zeros(int(SR * lead), np.float32)]; words = []; sents = []; chs = []
H = int(SR * .01)
def env(a): return np.sqrt(np.convolve(a * a, np.ones(H * 2) / (H * 2), "same"))[::H]
for L in spec["lines"]:
    v, sp, pitch = spec["voices"][L["who"]]; s0 = None
    ss = [L["text"]]  # whole line in one TTS call keeps natural pace (short clips come out slow)
    for si, st in enumerate(ss):
        a, sr = k.create(L.get("tts", st).strip(), voice=v, speed=sp, lang=spec["lang"]); sf.write(f"{out}/_a.wav", a, sr)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{out}/_a.wav", "-af", f"asetrate={int(SR*pitch)},aresample={SR},atempo={1/pitch:.4f}", f"{out}/_b.wav"], check=True)
        a, _ = sf.read(f"{out}/_b.wav"); a = a.astype(np.float32); m = np.abs(a) > .012
        i0 = np.argmax(m); i1 = len(a) - np.argmax(m[::-1]); a = a[max(0, i0 - 120):min(len(a), i1 + 400)]; d = len(a) / SR; e = env(a)
        toks = st.replace("...", ",").split(); cl = mkchunks([dict(w=w, t0=0, t1=0) for w in toks])
        wl = np.array([len(x.strip(".,!?;:")) + 1.5 for x in toks]); cum = np.concatenate([[0], np.cumsum(wl) / wl.sum()]) * d
        # chunk boundaries (word index) snapped to energy valleys
        bidx = []; n = 0
        for _, _, ws in cl[:-1]: n += len(ws); bidx.append(n)
        bt = []
        for b in bidx:
            c = cum[b]; lo, hi = max(0, int((c - .2) / .01)), min(len(e) - 1, int((c + .2) / .01)); j = lo + int(np.argmin(e[lo:hi + 1])); bt.append(j * .01 + .02)
        bt = [0.0] + bt + [d]; wi = 0
        for ci, (_, _, ws) in enumerate(cl):
            c0, c1 = bt[ci], bt[ci + 1]; w = np.array([len(x.strip(".,!?;:")) + 1.5 for x in ws]); w /= w.sum(); c = c0
            for tok, f in zip(ws, w): words.append(dict(w=tok, t0=round(t + c, 3), t1=round(t + c + f * (c1 - c0), 3), who=L["who"])); c += f * (c1 - c0)
            chs.append(dict(t0=round(t + c0, 3), t1=round(t + c1, 3), text=" ".join(ws), who=L["who"]))
        if s0 is None: s0 = t
        last = si == len(ss) - 1; g = L.get("gap", .4) if last else sg
        parts += [a, np.zeros(int(SR * g), np.float32)]; t += d + g
    sents.append(dict(who=L["who"], cap=L["text"], t0=round(s0, 3), t1=round(t - L.get("gap", .4), 3)))
tail = spec.get("tail", .6); parts.append(np.zeros(int(SR * tail), np.float32)); t += tail
y = np.concatenate(parts); y = y / np.abs(y).max() * .89; sf.write(f"{out}/vo.wav", y, SR)
json.dump(dict(words=words, sents=sents, chunks=chs, total=round(t, 3)), open(f"{out}/vo.json", "w"), ensure_ascii=False); print(round(t, 2), len(chs))
