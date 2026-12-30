"""True word timings by forced alignment (pocketsphinx, offline). usage: align_words.py vo.wav vo.json [lead_offset_s]
Reads sents (cap, t0, t1) from vo.json; for each sentence aligns its words against the audio; rewrites vo.json["words"] with measured t0/t1
(falls back to letter-spread for a sentence that fails). Fixes caption/voice drift from letter-count timing."""
import sys, re, json, subprocess, numpy as np, soundfile as sf
from pocketsphinx import Decoder, get_model_path
wav, jp = sys.argv[1], sys.argv[2]; off = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0
mp = get_model_path(); v = json.load(open(jp)); a, sr = sf.read(wav); a = a if a.ndim == 1 else a.mean(1)
d = Decoder(hmm=mp + "/en-us/en-us", dict=mp + "/en-us/cmudict-en-us.dict", loglevel="FATAL")
DICT = set(l.split()[0].split("(")[0] for l in open(mp + "/en-us/cmudict-en-us.dict"))
def parts(t):  # token -> list of dictionary words (split an unknown word in two); [] if hopeless
    t = re.sub(r"[^a-z' ]", "", t.lower())
    if t in DICT or not t: return [t]
    for i in range(2, len(t) - 1):
        if t[:i] in DICT and t[i:] in DICT: return [t[:i], t[i:]]
    return []
words = []; bad = 0
for s in v["sents"]:
    toks = s["cap"].split(); pad = .15; b0 = max(0, s["t0"] - pad + off); seg = a[int(b0 * sr):int((s["t1"] + pad + off) * sr)]
    res = None
    try:
        raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-", "-ar", "16000", "-f", "s16le", "-"], input=seg.astype(np.float32).tobytes(), capture_output=True, check=True).stdout
        pp = [parts(t) for t in toks]
        if all(pp):
            d.set_align_text(" ".join(" ".join(x) for x in pp)); d.start_utt(); d.process_raw(raw, full_utt=True); d.end_utt()
            sg = [(g.word, g.start_frame / 100 + b0 - off, (g.end_frame + 1) / 100 + b0 - off) for g in d.seg() if not g.word.startswith("<") and not g.word.startswith("[")]
            if len(sg) == sum(len(x) for x in pp):
                res = []; k = 0
                for x in pp: res.append((toks[len(res)], sg[k][1], sg[k + len(x) - 1][2])); k += len(x)
    except Exception as e: pass
    if res:
        for i, (tok, (_, t0, t1)) in enumerate(zip(toks, res)):  # caption holds until next word starts
            words.append(dict(w=tok, t0=round(t0, 3), t1=round(res[i + 1][1] if i + 1 < len(res) else t1, 3), who=s.get("who", "N")))
    else:
        bad += 1; w = np.array([len(x.strip(".,!?'")) + 1.5 for x in toks]); w /= w.sum(); c = s["t0"]; dd = s["t1"] - s["t0"]
        for tok, f in zip(toks, w): words.append(dict(w=tok, t0=round(c, 3), t1=round(c + f * dd, 3), who=s.get("who", "N"))); c += f * dd
v["words"] = words; json.dump(v, open(jp, "w"), ensure_ascii=False); print("aligned", len(words), "words;", bad, "sentences fell back")
