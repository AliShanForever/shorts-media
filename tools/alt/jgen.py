"""Generic Jungle episode scene generator. usage (from an episode file): from jgen import make; make(vo_json, outdir, prefix, groups, BODY, EXTRA_JS)
BODY[n] = js (uses D, LINES, LT(i), P(), rst(), act(), tk(), mv(), camKeys, KS, frame(t))"""
import json, os
_d = os.path.dirname(os.path.abspath(__file__))
def make(vo_path, out, prefix, groups, BODY, extra="", whomap=None):
    vo = json.load(open(vo_path)); os.makedirs(out, exist_ok=True); S = vo["sents"]
    lib = open(os.path.join(_d, "clay_lib.js")).read() + open(os.path.join(_d, "jlib2.js")).read() + extra
    for n, (a, b) in enumerate(groups, 1):
        t0 = 0.0 if n == 1 else S[a]["t0"] - 0.15
        t1 = (S[groups[n][0]]["t0"] - 0.15) if n < len(groups) else vo["total"]
        lines = [[round(S[i]["t0"] - t0, 3), round(S[i]["t1"] - t0, 3), S[i]["who"]] for i in range(a, b + 1)]
        html = f"""<!doctype html><html><head><meta charset="utf-8"><title>{prefix}{n}</title></head><body>
<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script><script>
window.DURATION = {t1 - t0:.3f}; const LINES = {json.dumps(lines)};
{lib}
{BODY[n]}
window.seek(0);
</script></body></html>"""
        open(f"{out}/{prefix}{n}.html", "w").write(html); print(n, round(t0, 2), round(t1 - t0, 2))
