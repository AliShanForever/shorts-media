"""Generic Style-1 assembler (jungle|lantern). usage: gbuild.py jungle|lantern <workdir> <voicedir> <scenehtml_prefix> <spec.json>
workdir has d/1.mp4..N.mp4 (scene renders) and sc/<prefix>N.html; voicedir has vo.wav (24k) + vo.json.
spec: {"gold":[words], "events":[[word,sfx,gain,k],...], "title":..., "bpm":96, "capy":1450 }  -> workdir/final.mp4 + sheet.jpg"""
import sys, os, json, re, subprocess, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from assemble import *
kind, D, VD, PFX, SP = sys.argv[1:6]; spec = json.load(open(SP)); vo = json.load(open(f"{VD}/vo.json")); W = vo["words"]
for i in range(len(W) - 1): W[i]["t1"] = round(min(W[i]["t1"], W[i + 1]["t0"] - .02), 3) if W[i + 1]["t0"] - .02 > W[i]["t0"] else W[i]["t1"]
def find(w, k=0):
    n = 0
    for x in W:
        if x["w"].lower().strip(".,:!?'\u2019;").startswith(w.lower()):
            if n == k: return x["t0"]
            n += 1
    raise KeyError(w)
N = len([f for f in os.listdir(f"{D}/d") if f.endswith(".mp4")]); files = [f"{D}/d/{i}.mp4" for i in range(1, N + 1)]
def dur(f): return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).strip())
ds = [dur(f) for f in files]
for i, f in enumerate(files, 1):
    want = float(re.search(r"window.DURATION = ([\d.]+)", open(f"{D}/sc/{PFX}{i}.html").read()).group(1))
    assert abs(ds[i - 1] - want) < .15, f"scene {i} truncated: {ds[i-1]} vs {want}"
cuts = list(np.cumsum(ds)[:-1]); total = vo["total"] + .1
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{VD}/vo.wav", "-ar", "48000", f"{D}/vo48.wav"], check=True)
concat(files, f"{D}/cat.mp4")
gold = {g.lower() for g in spec["gold"]}
if kind == "jungle":
    blur_whips(f"{D}/cat.mp4", cuts, f"{D}/whip.mp4", 14, .09); src = "whip.mp4"
    items = [(a, b, cap_img(ws, gold, 112, (255, 255, 255), (255, 201, 51)), True) for a, b, ws in chunks(W, 3)]
    burn(f"{D}/{src}", items, f"{D}/cap.mp4", spec.get("capy", 1450)); music = music_desi(total, spec.get("bpm", 96)); wg = .8
else:
    items = [(a, b, cap_img(ws, gold, 104, (255, 255, 255), (255, 214, 64)), True) for a, b, ws in chunks(W, 3)]
    burn(f"{D}/cat.mp4", items, f"{D}/cap.mp4", spec.get("capy", 1250)); music = music_lantern(total, spec.get("bpm", 78)); wg = .6
ev = [(c - .05, "whoosh", wg) for c in cuts]
for w, s_, g_, k in spec["events"]:
    try: ev.append((find(w, k) + spec.get("shift", {}).get(w, 0), s_, g_))
    except KeyError: print("no word", w)
mix(f"{D}/vo48.wav", music, sfx_track(ev, total), total, f"{D}/mix.wav", f"{D}/tmp")
mux(f"{D}/cap.mp4", f"{D}/mix.wav", f"{D}/final.mp4"); sheet(f"{D}/final.mp4", f"{D}/sheet.jpg", 8); print("built", round(sum(ds), 1), "audio", round(dur(f"{D}/mix.wav"), 1), "final", round(dur(f"{D}/final.mp4"), 1))
