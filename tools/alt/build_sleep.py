"""Assemble the Lantern 'sleep' video. usage: build_sleep.py <workdir with vo.json, vo.wav(48k)> <scene_mp4_dir> <n>"""
import sys, json, numpy as np
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from assemble import *
import subprocess
D, SD, N = sys.argv[1], sys.argv[2], int(sys.argv[3])
files = [f"{SD}/{i}.mp4" for i in range(1, N + 1)]
ds = [float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).strip()) for f in files]
cuts = list(np.cumsum(ds)[:-1]); concat(files, f"{D}/cat.mp4")
vo = json.load(open(f"{D}/vo.json")); W = vo["words"]; total = vo["total"] + .25
def find(w, k=0, exact=False):
    n = lambda x: x.lower().strip(".,!?'")
    h = [x["t0"] for x in W if (n(x["w"]) == w if exact else n(x["w"]).startswith(w))]; return h[min(k, len(h) - 1)] if h else None
items = [(a, b, cap_img(ws, {"1963", "264", "eleven", "days.", "hours.", "fourteen", "sleep", "sleep?", "resets."}, 104, (255, 255, 255), (255, 214, 64)), True) for a, b, ws in chunks(W, 3)]
burn(f"{D}/cat.mp4", items, f"{D}/cap.mp4", 1250)
ev = [(c - .05, "whoosh", .6) for c in cuts]
for w, s_, g, ex in [("never", "sting", .6, False), ("randy", "chime", .7, False), ("three", "tick", .7, False), ("sick", "wah", .5, False), ("paranoia", "sting", .6, False), ("sixty", "hit", .8, False), ("eleven", "chime", .9, False), ("fourteen", "chime", .8, False), ("slept", "tick", .6, False), ("resets", "chime", .8, False)]:
    t = find(w, exact=ex)
    if t is not None: ev.append((t, s_, g))
mix(f"{D}/vo.wav", music_lantern(total, 78), sfx_track(ev, total), total, f"{D}/mix.wav", f"{D}/tmp")
mux(f"{D}/cap.mp4", f"{D}/mix.wav", f"{D}/final.mp4"); sheet(f"{D}/final.mp4", f"{D}/sheet.jpg", 8); print("built", round(sum(ds), 1))
