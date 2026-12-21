"""assemble Lantern 'molasses' short: shots -> final2.mp4 (captions, music, sfx). usage: build_lantern_molasses.py"""
import sys, os, json, numpy as np, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from assemble import *
D = "/home/claude/work/lantern"; vo = json.load(open(f"{D}/vo.json")); files = [f"{D}/shots/s{i:02d}.mp4" for i in range(1, 13)]
def find(w, k=0):
    n = 0
    for x in vo["words"]:
        if x["w"].lower().strip(".,:!?'\u2019;").startswith(w.lower()):
            if n == k: return x["t0"]
            n += 1
    raise KeyError(w)
ds = [float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).strip()) for f in files]
cuts = list(np.cumsum(ds)[:-1]); total = vo["total"] + .25
concat(files, f"{D}/cat.mp4")
items = [(a, b, cap_img(ws, {"molasses", "21", "35"}, 104, (255, 226, 26), (255, 201, 51)), True) for a, b, ws in chunks(vo["words"], 3)]
burn(f"{D}/cat.mp4", items, f"{D}/cap.mp4", 1400)
ev = [(c - .05, "whoosh", .6) for c in cuts] + [(find("groans") , "creak" if "creak" in SFX else "tick", .6), (find("bursts") + .05, "boom", 1.0), (find("bursts") + .1, "crash", .6), (find("crashes"), "whoosh", .8),
     (find("races"), "whoosh", .8), (find("swept"), "crash", .7), (find("Twenty-one"), "chime", .7), (find("anarchists"), "sting", .7), (find("thin"), "hit", .7), (find("pay"), "hit", .9), (find("pay") + .3, "coin", .8), (find("pay") + .5, "coin", .7),
     (find("sign"), "slap", .9), (find("Fix") , "clank", .8), (find("Fix") + .5, "chime", .8)]
mix(f"{D}/vo.wav", music_lantern(total, 78), sfx_track(ev, total), total, f"{D}/mix.wav", f"{D}/tmp"); mux(f"{D}/cap.mp4", f"{D}/mix.wav", f"{D}/final2.mp4")
sheet(f"{D}/final2.mp4", f"{D}/sheet2.jpg", 8); print("built", total)
