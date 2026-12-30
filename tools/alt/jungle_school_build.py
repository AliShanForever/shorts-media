"""assemble Jungle school episode: usage jungle_school_build.py /home/claude/work/jungle"""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from assemble import *
from build_videos import find, durs
D = sys.argv[1]; VD = sys.argv[2] if len(sys.argv) > 2 else "vo"; SD = sys.argv[3] if len(sys.argv) > 3 else "d"; OUT = sys.argv[4] if len(sys.argv) > 4 else "final"
vo = json.load(open(f"{D}/{VD}/vo.json")); files = [f"{D}/{SD}/{i}.mp4" for i in range(1, 6)]
ds = durs(files); cuts = list(np.cumsum(ds)[:-1]); total = vo["total"] + .1
concat(files, f"{D}/cat_{OUT}.mp4"); blur_whips(f"{D}/cat_{OUT}.mp4", cuts, f"{D}/whip_{OUT}.mp4", 14, .09)
GOLD = {"hazaar", "paanch", "rupaye", "fees", "daulat", "paisa", "izzat", "sheru", "bhai", "wazeefa", "pachaas", "topper", "maaf"}
items = [(a, b, cap_img(ws, GOLD, 112, (255, 255, 255), (255, 201, 51)), True) for a, b, ws in chunks(vo["words"], 3)]
burn(f"{D}/whip_{OUT}.mp4", items, f"{D}/cap_{OUT}.mp4")
W = vo["words"]
ev = [(c - .05, "whoosh", .8) for c in cuts]
for w, s_, g_, k in [("hukum", "sting", .7, 0), ("paanch", "hit", .8, 0), ("Jao", "wah", .7, 0), ("Sheru", "boom", 1.0, 0), ("imtihaan", "tick", .7, 0), ("Paisa", "coin", .9, 0), ("Izzat", "chime", .8, 0), ("fail", "wah", .9, 0), ("maaf", "chime", .8, 0), ("wazeefa", "coin", .9, 0), ("Shukriya", "chime", .7, 0), ("dil", "chime", .7, 0)]:
    try: ev.append((find(W, w, k), s_, g_))
    except KeyError: pass
mix(f"{D}/{VD}/vo.wav", music_desi(total, 96), sfx_track(ev, total), total, f"{D}/mix_{OUT}.wav", f"{D}/tmp_{OUT}"); mux(f"{D}/cap_{OUT}.mp4", f"{D}/mix_{OUT}.wav", f"{D}/{OUT}.mp4")
sheet(f"{D}/{OUT}.mp4", f"{D}/sheet.jpg", 8); print("built", round(sum(ds), 1))
