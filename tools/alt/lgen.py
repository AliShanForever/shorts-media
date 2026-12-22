"""Generic Lantern Style-1 scene generator on top of the clay x-ray lib.
usage in an episode file (argv: vo.json outdir [avatar]): from lgen import make; make(prefix, groups, BODY, WORDS, extra)
WORDS = {name:(word, k)}  -> T.<name> = time of that word relative to the scene start (None if missing)"""
import json, sys, os
_d = os.path.dirname(os.path.abspath(__file__))
def make(prefix, groups, BODY, WORDS, extra=""):
    ns = {"__file__": os.path.join(_d, "lantern_knuckles_scenes.py")}; exec(open(os.path.join(_d, "lantern_knuckles_scenes.py")).read().split("BODY = {}")[0], ns)
    vo, out, S, W = ns["vo"], ns["out"], ns["S"], ns["vo"]["words"]; AV = sys.argv[3] if len(sys.argv) > 3 else "kid"
    lib = ns["lib"]; EX = ns["EXTRA"] + open(os.path.join(_d, "lantern_avatars.js")).read() + open(os.path.join(_d, "llib2.js")).read() + extra
    def wt(word, k=0):
        norm = lambda x: x.lower().strip(".,!?'\"")
        hits = [w["t0"] for w in W if norm(w["w"]).startswith(word.lower())]
        return hits[k] if k < len(hits) else None
    for n, (a, b) in enumerate(groups, 1):
        t0 = 0.0 if n == 1 else S[a]["t0"] - 0.15
        t1 = (S[groups[n][0]]["t0"] - 0.15) if n < len(groups) else vo["total"]
        lines = [[round(S[i]["t0"] - t0, 3), round(S[i]["t1"] - t0, 3), "N"] for i in range(a, b + 1)]
        T = {}
        for k, (w, kk) in WORDS.items():
            v = wt(w, kk); T[k] = round(v - t0, 3) if v is not None and t0 - .2 <= v <= t1 + .2 else 99
        html = f"""<!doctype html><html><head><meta charset="utf-8"><title>{prefix}{n}</title></head><body>
<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script><script>
window.DURATION = {t1 - t0:.3f}; const AV = '{AV}'; const LINES = {json.dumps(lines)}; const T = {json.dumps(T)};
{lib}
{EX}
{BODY[n]}
window.seek(0);
</script></body></html>"""
        os.makedirs(out, exist_ok=True); open(f"{out}/{prefix}{n}.html", "w").write(html); print(n, round(t0, 2), round(t1 - t0, 2))
