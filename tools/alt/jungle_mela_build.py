"""assemble Jungle pul episode: jungle_pul_build.py WORKDIR  (expects vo/vo48.wav, vo/vo.json, r/1..5.mp4)"""
import sys, os, json, subprocess, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from assemble import *
def find(words, w, k=0):
    n = 0
    for x in words:
        if x["w"].lower().strip(".,:!?'\u2019;").startswith(w.lower()):
            if n == k: return x["t0"]
            n += 1
    raise KeyError(w)
def durs(files): return [float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).strip()) for f in files]
D = sys.argv[1]; vo = json.load(open(f"{D}/vo/vo.json")); files = [f"{D}/r/{i}.mp4" for i in range(1, 6)]
ds = durs(files); cuts = list(np.cumsum(ds)[:-1]); total = vo["total"] + .1
concat(files, f"{D}/cat.mp4"); blur_whips(f"{D}/cat.mp4", cuts, f"{D}/whip.mp4", 14, .09)
GOLD = {"sau", "rupaye", "bees", "ticket", "muft", "sheru", "bhai", "rassi", "mazboot", "jhoola", "bachche", "bachchon", "khushiyaan"}
items = [(a, b, cap_img(ws, GOLD, 112, (255, 255, 255), (255, 201, 51)), True) for a, b, ws in chunks(vo["words"], 3)]
burn(f"{D}/whip.mp4", items, f"{D}/cap.mp4")
W = vo["words"]; ev = [(c - .05, "whoosh", .8) for c in cuts]
for w, s_, g_, k in [("sau", "coin", .8, 0), ("Hato", "hit", .9, 0), ("dhol", "boom", .8, 0), ("Sheru", "boom", 1.0, 0), ("mazboot", "coin", .8, 0), ("atak", "crash", 1.0, 0), ("Manzoor", "chime", .8, 0), ("muft", "chime", .9, 0), ("chala", "whoosh", .8, 0), ("jhoom", "chime", .8, 0), ("badhti", "chime", .7, 0)]:
    try: ev.append((find(W, w, k), s_, g_))
    except KeyError: print("miss", w)
mix(f"{D}/vo/vo48.wav", music_desi(total, 96), sfx_track(ev, total), total, f"{D}/mix.wav", f"{D}/tmp"); mux(f"{D}/cap.mp4", f"{D}/mix.wav", f"{D}/final.mp4")
sheet(f"{D}/final.mp4", f"{D}/sheet.jpg", 10); print("built", round(sum(ds), 1))
