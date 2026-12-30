"""Assemble Dil Ki Dhun 'Tera Darwaza'. usage: build_kinare.py <workdir> <scene_mp4_dir> <n>"""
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
D, SD, N = sys.argv[1], sys.argv[2], int(sys.argv[3])
files = [f"{SD}/{i}.mp4" for i in range(1, N + 1)]; ds = durs(files); cuts = list(np.cumsum(ds)[:-1])
concat(files, f"{D}/cat.mp4")
vo = json.load(open(f"{D}/song_vo.json")); total = vo["total"]
blur_whips(f"{D}/cat.mp4", cuts, f"{D}/whip.mp4", 7, .16)
items = [(s["t0"] - .1, s["t1"] + .5, urdu_img(s["urdu"], s["roman"]), False) for s in vo["sents"]]
burn(f"{D}/whip.mp4", items, f"{D}/cap0.mp4", 1380)
t = urdu_img("تیرا دروازہ", "Tera Darwaza"); burn(f"{D}/cap0.mp4", [(total - 2.7, total, t, False)], f"{D}/cap1.mp4", 880)
t2 = urdu_img("Solo nazm, AI voice.", ""); burn(f"{D}/cap1.mp4", [(total - 2.7, total, t2, False)], f"{D}/cap.mp4", 1010)
mus, _ = sf.read(f"{D}/music.wav"); subprocess.run(["ffmpeg","-y","-loglevel","error","-i",f"{D}/song_vo.wav","-ar","48000",f"{D}/song_vo48.wav"],check=True); mix(f"{D}/song_vo48.wav", mus.astype(np.float32), np.zeros(int(total * SR)), total, f"{D}/mix.wav", f"{D}/tmp")
mux(f"{D}/cap.mp4", f"{D}/mix.wav", f"{D}/final.mp4"); sheet(f"{D}/final.mp4", f"{D}/sheet.jpg", 8); print("built", round(sum(ds), 1))
