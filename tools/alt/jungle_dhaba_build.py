"""assemble Jungle dhaba episode: usage jungle_dhaba_build.py /home/claude/work/jungle"""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from assemble import *
from build_videos import find, durs
D = sys.argv[1]; VD = sys.argv[2] if len(sys.argv) > 2 else "vo"; SD = sys.argv[3] if len(sys.argv) > 3 else "d"; OUT = sys.argv[4] if len(sys.argv) > 4 else "final"
vo = json.load(open(f"{D}/{VD}/vo.json")); files = [f"{D}/{SD}/j{i}.mp4" for i in range(1, 6)]
ds = durs(files); cuts = list(np.cumsum(ds)[:-1]); total = vo["total"] + .1
concat(files, f"{D}/cat_{OUT}.mp4"); blur_whips(f"{D}/cat_{OUT}.mp4", cuts, f"{D}/whip_{OUT}.mp4", 14, .09)
GOLD = {"hazaar", "lakh", "rupaye", "muft", "chaabi", "izzat", "sheru", "bhai", "dhaba", "chai", "5000"}
items = [(a, b, cap_img(ws, GOLD, 112, (255, 255, 255), (255, 201, 51)), True) for a, b, ws in chunks(vo["words"], 3)]
burn(f"{D}/whip_{OUT}.mp4", items, f"{D}/cap_{OUT}.mp4")
ev = [(c - .05, "whoosh", .8) for c in cuts] + [(find(vo["words"], "Lomdi") - .1, "sting", .7), (find(vo["words"], "Hat") + .2, "wah", .7), (find(vo["words"], "Sheru") - .1, "boom", 1.0),
     (find(vo["words"], "Ji") + .9, "tick", .6), (find(vo["words"], "huzoor") + .6, "wah", .5), (find(vo["words"], "Mera") + .2, "hit", .8), (find(vo["words"], "lakh") + .1, "coin", .9), (find(vo["words"], "chaabi"), "chime", .7),
     (find(vo["words"], "Lomdi", 1) + .3, "wah", .7), (find(vo["words"], "muft") + .2, "chime", .8), (find(vo["words"], "garam") , "crowd", .7), (find(vo["words"], "izzat") - .3, "chime", .7)]
mix(f"{D}/{VD}/vo.wav", music_desi(total, 96), sfx_track(ev, total), total, f"{D}/mix_{OUT}.wav", f"{D}/tmp_{OUT}"); mux(f"{D}/cap_{OUT}.mp4", f"{D}/mix_{OUT}.wav", f"{D}/{OUT}.mp4")
print("built")
