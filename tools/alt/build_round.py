"""Assemble a round video. usage: build_round.py lantern|jungle|nazm <workdir> <scene_mp4_dir> <n_scenes>   -> <workdir>/final.mp4 + sheet.jpg"""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from assemble import *
import subprocess
def find(words, w, k=0):
    n = 0
    for x in words:
        if x["w"].lower().strip(".,:!?'\u2019;").startswith(w.lower()):
            if n == k: return x["t0"]
            n += 1
    raise KeyError(w)
def durs(files): return [float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).strip()) for f in files]
which, D, SD, N = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
files = [f"{SD}/{i}.mp4" for i in range(1, N + 1)]; ds = durs(files); cuts = list(np.cumsum(ds)[:-1])
concat(files, f"{D}/cat.mp4")
if which == "lantern":
    vo = json.load(open(f"{D}/vo.json")); W = vo["words"]; total = vo["total"] + .25
    items = [(a, b, cap_img(ws, {"20", "50+", "arthritis", "pop!"}, 104, (255, 255, 255), (255, 214, 64)), True) for a, b, ws in chunks(W, 3)]
    burn(f"{D}/cat.mp4", items, f"{D}/cap.mp4", 1420)
    ev = [(c - .05, "whoosh", .6) for c in cuts] + [(find(W, "Pop"), "hit", 1.0), (find(W, "Pop") + .02, "tick", .9), (find(W, "twenty"), "chime", .7), (find(W, "doctor"), "sting", .6),
          (find(W, "Neither"), "chime", .7), (find(W, "Probably"), "chime", .8), (find(W, "bubble") , "tick", .5)]
    mix(f"{D}/vo.wav", music_lantern(total, 78), sfx_track(ev, total), total, f"{D}/mix.wav", f"{D}/tmp")
elif which == "jungle":
    vo = json.load(open(f"{D}/vo.json")); W = vo["words"]; total = vo["total"] + .1
    blur_whips(f"{D}/cat.mp4", cuts, f"{D}/whip.mp4", 14, .09)
    GOLD = {"hazaar", "rupaye", "jurmana", "sheru", "bhai", "izzat", "kanoon", "5000"}
    items = [(a, b, cap_img(ws, GOLD, 112, (255, 255, 255), (255, 201, 51)), True) for a, b, ws in chunks(W, 3)]
    burn(f"{D}/whip.mp4", items, f"{D}/cap.mp4")
    ev = [(c - .05, "whoosh", .8) for c in cuts] + [(find(W, "Ticket") - .05, "sting", .7), (find(W, "jurmana") , "hit", .8), (find(W, "Sheru") - .1, "boom", 1.0), (find(W, "kanoon") + .1, "tick", .6),
          (find(W, "TTE") + .1, "wah", .8), (find(W, "Seedha") , "slap", .8), (find(W, "kaanpte") + .5, "coin", .9), (find(W, "kaanpte") + .8, "coin", .8), (find(W, "Shukriya") , "chime", .8), (find(W, "izzat"), "chime", .7), (find(W, "Achha") , "wah", .5)]
    mix(f"{D}/vo.wav", music_desi(total, 96), sfx_track(ev, total), total, f"{D}/mix.wav", f"{D}/tmp")
else:
    vo = json.load(open(f"{D}/song_vo.json")); total = vo["total"]
    blur_whips(f"{D}/cat.mp4", cuts, f"{D}/whip.mp4", 7, .16)
    items = [(s["t0"] - .1, s["t1"] + .5, urdu_img(s["urdu"], s["roman"]), False) for s in vo["sents"]]
    burn(f"{D}/whip.mp4", items, f"{D}/cap0.mp4", 1380)
    t = urdu_img("ایک چھتری، دو دل", "Ek Chhatri, Do Dil"); burn(f"{D}/cap0.mp4", [(total - 2.7, total, t, False)], f"{D}/cap.mp4", 880)
    mus, _ = sf.read(f"{D}/music.wav"); subprocess.run(["ffmpeg","-y","-loglevel","error","-i",f"{D}/song_vo.wav","-ar","48000",f"{D}/song_vo48.wav"],check=True); mix(f"{D}/song_vo48.wav", mus.astype(np.float32), np.zeros(int(total * SR)), total, f"{D}/mix.wav", f"{D}/tmp")
src = "cap.mp4"; mux(f"{D}/{src}", f"{D}/mix.wav", f"{D}/final.mp4"); sheet(f"{D}/final.mp4", f"{D}/sheet.jpg", 8); print("built", which, round(sum(ds), 1))
