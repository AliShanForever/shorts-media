"""usage: build_videos.py jungle|nazm|lantern  -> /home/claude/work/<x>/final.mp4"""
import sys, os, json, numpy as np, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from assemble import *
W = "/home/claude/work"
def find(words, w, k=0):
    n = 0
    for x in words:
        if x["w"].lower().strip(".,:!?'\u2019;").startswith(w.lower()):
            if n == k: return x["t0"]
            n += 1
    raise KeyError(w)
def durs(files): return [float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).strip()) for f in files]
which = sys.argv[1]
if which == "jungle":
    D = f"{W}/jungle"; vo = json.load(open(f"{D}/vo.json")); files = [f"{W}/jd/j{i}.mp4" for i in range(1, 6)]
    ds = durs(files); cuts = list(np.cumsum(ds)[:-1]); total = vo["total"]
    concat(files, f"{D}/cat.mp4"); blur_whips(f"{D}/cat.mp4", cuts, f"{D}/whip.mp4", 14, .09)
    GOLD = {"sau", "rupaye", "lakh", "crore", "muft", "izzat", "sheru", "bhai", "kaagaz", "paani", "kuan", "dadaji"}
    items = [(a, b, cap_img(ws, GOLD, 112, (255, 255, 255), (255, 201, 51)), True) for a, b, ws in chunks(vo["words"], 3)]
    burn(f"{D}/whip.mp4", items, f"{D}/cap.mp4")
    ev = [(c - .05, "whoosh", .8) for c in cuts] + [(find(vo["words"], "Sheru", 0) - .1, "boom", 1.0), (find(vo["words"], "kaagaz") - .05, "hit", .9), (find(vo["words"], "rang") + .1, "wah", .6),
         (find(vo["words"], "muft") + .2, "chime", .8), (find(vo["words"], "jhoom") - .1, "crowd", .7), (find(vo["words"], "sau") + .2, "coin", .8), (find(vo["words"], "paise"), "coin", .7), (find(vo["words"], "dhool") - .2, "whoosh", .8)]
    mix(f"{D}/vo.wav", music_desi(total, 96), sfx_track(ev, total), total, f"{D}/mix.wav", f"{D}/tmp"); mux(f"{D}/cap.mp4", f"{D}/mix.wav", f"{D}/final.mp4")
elif which == "nazm":
    D = f"{W}/nazm"; vo = json.load(open(f"{D}/song_vo.json")); files = [f"{W}/nd/n{i}.mp4" for i in range(1, 7)]
    ds = durs(files); cuts = list(np.cumsum(ds)[:-1]); total = vo["total"]
    concat(files, f"{D}/cat.mp4"); blur_whips(f"{D}/cat.mp4", cuts, f"{D}/whip.mp4", 7, .16)
    items = [(s["t0"] - .1, s["t1"] + .5, urdu_img(s["urdu"], s["roman"]), False) for s in vo["sents"]]
    burn(f"{D}/whip.mp4", items, f"{D}/cap0.mp4", 1380)
    t = urdu_img("نیم کا جھولا", "Neem Ka Jhoola"); burn(f"{D}/cap0.mp4", [(total - 2.7, total, t, False)], f"{D}/cap.mp4", 880)
    mus, _ = sf.read(f"{D}/music.wav"); mix(f"{D}/song_vo.wav", mus.astype(np.float32), np.zeros(int(total * SR)), total, f"{D}/mix.wav", f"{D}/tmp"); mux(f"{D}/cap.mp4", f"{D}/mix.wav", f"{D}/final.mp4")
elif which == "lantern":
    D = f"{W}/lantern"; vo = json.load(open(f"{D}/vo.json")); files = [f"{D}/shots/s{i:02d}.mp4" for i in range(1, 15)]
    ds = durs(files); cuts = list(np.cumsum(ds)[:-1]); total = vo["total"] + .25
    concat(files, f"{D}/cat.mp4")
    items = [(a, b, cap_img(ws, set(), 104, (255, 226, 26), (255, 226, 26)), True) for a, b, ws in chunks(vo["words"], 3)]
    burn(f"{D}/cat.mp4", items, f"{D}/cap.mp4", 1480)
    ev = [(c - .05, "whoosh", .7) for c in cuts] + [(find(vo["words"], "ten") + .1, "sting", .8), (find(vo["words"], "scalpel") + .1, "clank", .8), (find(vo["words"], "hands") - .3, "sting", .6), (find(vo["words"], "chlorinated"), "chime", .6),
         (find(vo["words"], "percent"), "tick", .7), (find(vo["words"], "laughed") , "wah", .5), (find(vo["words"], "Ridiculous") - .2, "hit", .7), (find(vo["words"], "Today"), "chime", .7), (find(vo["words"], "Keep"), "chime", .8)]
    mix(f"{D}/vo.wav", music_lantern(total), sfx_track(ev, total), total, f"{D}/mix.wav", f"{D}/tmp"); mux(f"{D}/cap.mp4", f"{D}/mix.wav", f"{D}/final.mp4")
print("built", which)
