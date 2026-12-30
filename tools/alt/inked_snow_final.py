"""Final assembly for the inked Lantern short: concat shots + voice(48k) + music + sfx -> final.mp4. usage: inked_lantern_pylori_final.py <workdir>"""
import sys, os, json, subprocess, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from assemble import *
D = sys.argv[1]; vo = json.load(open(f"{D}/vo.json")); W = vo["words"]; total = vo["total"] + .3
def find(w, k=0):
    n = 0
    for x in W:
        if x["w"].lower().strip(".,:!?'\u2019;").startswith(w.lower()):
            if n == k: return x["t0"]
            n += 1
    raise KeyError(w)
cuts = [4.9, 7.1, 11.8, 14.7, 18.7, 23.4, 26.8, 30.9, 33.5, 37.3, 41.4]
ev = [(c - .05, "whoosh", .6) for c in cuts]
for w, s_, g_ in [("Cholera", "sting", .8), ("miasma", "sting", .7), ("map", "tick", .8), ("bar", "tick", .8), ("Broad", "hit", .9), ("five", "hit", .9), ("begs", "sting", .6), ("handle", "clank", .8), ("No", "slap", .9), ("leaking", "sting", .8), ("dirty", "chime", .8), ("epidemiology", "chime", .9)]:
    try: ev.append((find(w), s_, g_))
    except KeyError: print("miss", w)
files = [f"{D}/shots/s{i:02d}.mp4" for i in range(1, 13)]
open(f"{D}/list.txt", "w").write("".join(f"file '{f}'\n" for f in files))
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{D}/list.txt", "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-maxrate", "8M", "-bufsize", "16M", "-pix_fmt", "yuv420p", "-r", "30", f"{D}/cat.mp4"], check=True)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{D}/vo.wav", "-ar", "48000", f"{D}/vo48.wav"], check=True)
mix(f"{D}/vo48.wav", music_lantern(total, 78), sfx_track(ev, total), total, f"{D}/mix.wav", f"{D}/tmp")
mux(f"{D}/cat.mp4", f"{D}/mix.wav", f"{D}/final.mp4"); sheet(f"{D}/final.mp4", f"{D}/sheet.jpg", 8); print("built")
