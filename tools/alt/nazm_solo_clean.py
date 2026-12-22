"""Clean SOLO nazm/lori (one voice, set "voice" in lyrics.json, default hf_beta). Based on the duet script: Clean duet nazm (Ali-approved voice rules): male hm_psi on even half-lines, female hf_alpha on odd, whole-line Kokoro,
NO pitch shift, NO time-stretch, NO echo/EQ. The bar length is chosen so the longest line fits (music follows the bar).
usage: nazm_duet_clean.py lyrics.json outdir   lyrics: {"lines":[{"hi":"devanagari","ur":"urdu","ro":"roman"}], "speed":0.85}
out: song_vo.wav (24 kHz), song_vo.json {bpm,bar,intro,total,words,sents}"""
import soundfile as sf, numpy as np, json, sys, os
from kokoro_onnx import Kokoro
spec = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
kd = os.environ.get("KOKORO_DIR", os.path.expanduser("~/.cache/story-shorts")); k = Kokoro(f"{kd}/kokoro.onnx", f"{kd}/voices.bin")
V = [spec.get("voice", "hf_beta")]*2; SR = 24000; sp = spec.get("speed", .8); L = spec["lines"]; clips = []
for i, ln in enumerate(L):
    a, _ = k.create(ln["hi"], voice=V[i % 2], speed=sp, lang="hi"); a = a.astype(np.float32)
    env = np.abs(a) > .01; i0 = np.argmax(env); i1 = len(a) - np.argmax(env[::-1]); clips.append(a[max(0, i0 - 240):i1 + 600])
BAR = max(len(a) for a in clips) / SR / .8; BPM = round(240 / BAR, 2); BAR = 240 / BPM; INTRO = 2 * BAR
total = INTRO + len(L) * BAR + BAR; y = np.zeros(int(total * SR) + SR, np.float32); words = []; sents = []
for i, (ln, a) in enumerate(zip(L, clips)):
    t0 = INTRO + i * BAR + .12; d = len(a) / SR; y[int(t0 * SR):int(t0 * SR) + len(a)] += a
    toks = ln["ro"].split(); w = np.array([len(x.strip(".,")) + 1.5 for x in toks]); w /= w.sum(); c = t0
    for tok, f in zip(toks, w): words.append(dict(w=tok, t0=round(c, 3), t1=round(c + f * d, 3))); c += f * d
    sents.append(dict(i=i, roman=ln["ro"], urdu=ln["ur"], t0=round(t0, 3), t1=round(t0 + d, 3)))
y = y[:int(total * SR)]; y = y / np.abs(y).max() * .85; sf.write(f"{out}/song_vo.wav", y, SR)
json.dump(dict(bpm=BPM, bar=round(BAR, 4), intro=round(INTRO, 4), total=round(total, 3), words=words, sents=sents), open(f"{out}/song_vo.json", "w"), ensure_ascii=False)
print("bpm", BPM, "bar", round(BAR, 2), "total", round(total, 2))
