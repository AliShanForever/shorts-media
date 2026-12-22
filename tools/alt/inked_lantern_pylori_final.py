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
cuts = [3.8, 7.2, 10.4, 13.8, 16.5, 20.8, 23.1, 25.5, 29.9, 32.9, 35.8, 38.3, 42.8, 46.5]
ev = [(c - .05, "whoosh", .6) for c in cuts]
for w, s_, g_ in [("drinks", "tick", .8), ("1984", "hit", .8), ("laughed", "sting", .7), ("test", "chime", .7), ("swallowed", "hit", 1.0), ("awful", "sting", .8), ("better", "chime", .8), ("cured", "chime", .8), ("Nobel", "chime", .9), ("Never", "slap", .8)]:
    try: ev.append((find(w), s_, g_))
    except KeyError: print("miss", w)
files = [f"{D}/shots/s{i:02d}.mp4" for i in range(1, 16)]
open(f"{D}/list.txt", "w").write("".join(f"file '{f}'\n" for f in files))
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{D}/list.txt", "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-maxrate", "8M", "-bufsize", "16M", "-pix_fmt", "yuv420p", "-r", "30", f"{D}/cat.mp4"], check=True)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{D}/vo.wav", "-ar", "48000", f"{D}/vo48.wav"], check=True)
mix(f"{D}/vo48.wav", music_lantern(total, 78), sfx_track(ev, total), total, f"{D}/mix.wav", f"{D}/tmp")
mux(f"{D}/cat.mp4", f"{D}/mix.wav", f"{D}/final.mp4"); sheet(f"{D}/final.mp4", f"{D}/sheet.jpg", 8); print("built")
