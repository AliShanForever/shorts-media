"""Assemble a Dil Ki Dhun song. usage: dkd_build.py <workdir> <scene_mp4_dir> <n> "<urdu title>" "<roman title>" <scene html prefix>
workdir has song_vo.wav (24k) + song_vo.json + music.wav. Resamples the voice to 48k, checks numerically that the voice is voiced inside each sents window, then builds."""
import sys, os, json, re, subprocess, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from assemble import *
D, SD, N, UT, RT, PFX = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4], sys.argv[5], sys.argv[6]
def dur(f): return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).strip())
files = [f"{SD}/{i}.mp4" for i in range(1, N + 1)]; ds = [dur(f) for f in files]
for i, f in enumerate(files, 1):
    want = float(re.search(r"window.DURATION=([\d.]+)", open(f"{D}/sc/{PFX}{i}.html").read()).group(1)); assert abs(ds[i - 1] - want) < .15, f"scene {i} truncated {ds[i-1]} vs {want}"
cuts = list(np.cumsum(ds)[:-1]); vo = json.load(open(f"{D}/song_vo.json")); total = vo["total"]
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{D}/song_vo.wav", "-ar", "48000", f"{D}/song_vo48.wav"], check=True)
mus, _ = sf.read(f"{D}/music.wav"); mix(f"{D}/song_vo48.wav", mus.astype(np.float32), np.zeros(int(total * SR)), total, f"{D}/mix.wav", f"{D}/tmp")
v, sr = sf.read(f"{D}/tmp/vo.wav"); v = np.abs(v if v.ndim == 1 else v.mean(1)); bad = 0
for s in vo["sents"]:
    inwin = v[int(s["t0"] * sr):int((s["t1"] + .02) * sr)]; wide = v[int((s["t0"] - .5) * sr):int((s["t1"] + .5) * sr)]
    vi = np.nonzero(inwin > .02)[0]; ratio = (inwin ** 2).sum() / ((wide ** 2).sum() + 1e-9)
    off0 = vi[0] / sr if len(vi) else 9; off1 = (len(inwin) - vi[-1]) / sr if len(vi) else 9
    if ratio < .9 or off0 > .15 or off1 > .2: bad += 1; print("SYNC?", s["i"], round(ratio, 2), round(off0, 2), round(off1, 2))
print("voice sync check: bad lines =", bad); assert bad == 0
concat(files, f"{D}/cat.mp4"); blur_whips(f"{D}/cat.mp4", cuts, f"{D}/whip.mp4", 7, .16)
items = [(s["t0"] - .1, s["t1"] + .5, urdu_img(s["urdu"], s["roman"]), False) for s in vo["sents"]]
burn(f"{D}/whip.mp4", items, f"{D}/cap0.mp4", 1380)
t = urdu_img(UT, RT); burn(f"{D}/cap0.mp4", [(total - 2.7, total, t, False)], f"{D}/cap.mp4", 880)
mux(f"{D}/cap.mp4", f"{D}/mix.wav", f"{D}/final.mp4"); sheet(f"{D}/final.mp4", f"{D}/sheet.jpg", 8); print("built", round(sum(ds), 1), "final", round(dur(f"{D}/final.mp4"), 1))
