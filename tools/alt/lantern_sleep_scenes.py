"""Lantern Tales director scenes (clay x-ray look): 'Randy Gardner 11 days awake'. usage: lantern_hiccups_scenes.py vo.json outdir
Reuses the knuckles scene library (Person, Hand, Glow, tag, Tick, studio, camKeys...)."""
import json, sys, os
_d = os.path.dirname(os.path.abspath(__file__))
AVATAR = sys.argv[3] if len(sys.argv) > 3 else 'girl'
exec(open(os.path.join(_d, "lantern_knuckles_scenes.py")).read().split("BODY = {}")[0])
S = vo["sents"]; W = vo["words"]; GROUPS = [(0, 1), (2, 2), (3, 3), (4, 4), (5, 6)]
def wt(word, k=0, exact=False):
    norm = lambda x: x.lower().strip(".,!?'")
    hits = [w["t0"] for w in W if (norm(w["w"]) == word.lower() if exact else norm(w["w"]).startswith(word.lower()))]
    return hits[min(k, len(hits) - 1)] if hits else 0.0

EXTRA += open(os.path.join(_d, "lantern_avatars.js")).read()
EXTRA += r"""
function Counter(w = 3.2, h = 1.25, bg = '#ffffff', fg = '#136a73') { const c = document.createElement('canvas'); c.width = 512; c.height = 200; const x = c.getContext('2d');
  const tx = new THREE.CanvasTexture(c); tx.encoding = THREE.sRGBEncoding; const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: tx, transparent: true })); let last = null;
  m.userData.set = (s) => { if (s === last) return; last = s; x.clearRect(0, 0, 512, 200); x.fillStyle = bg; x.beginPath(); x.roundRect(8, 8, 496, 184, 40); x.fill(); x.fillStyle = fg; x.font = 'bold 118px sans-serif'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(s, 256, 108); tx.needsUpdate = true; };
  return m; }

"""
BODY = {}
BODY[1] = r"""
const D = window.DURATION; studio(); const P = Avatar(AV); at(P, 0, -.3, 0); scene.add(P); const U = P.userData;
const z = tag('Zzz', '#ffffff', '#136a73', 1.6, .7); at(z, 0, 2.7, .6); scene.add(z); const no = tag('never', '#e0533f', '#ffffff', 2.0, .8); at(no, 0, -1.1, .8); scene.add(no);
const yr = Counter(2.4, .95, '#ffffff', '#b3261e'); at(yr, 0, 3.55, .5); scene.add(yr); yr.userData.set('1963'); const rn = tag('Randy, 17', '#f2b632', '#3a2400', 2.6, .85); at(rn, 0, -1.1, 1.0); scene.add(rn);
function frame(t) { U.talk(talking('N', t)); Gesture(U, 'wave', t, 1 - sstep(1.6, 2.2, t)); P.position.y = -.3 + Math.sin(t * 2) * .02; U.head.rotation.y = Math.sin(t * 1.3) * .15;
  const a = sstep(T.never - .1, T.never + .2, t); no.visible = a > 0 && t < T.dec; no.scale.setScalar(.001 + a); z.visible = t < T.dec; z.position.y = 2.7 + Math.sin(t * 3) * .08; z.rotation.z = Math.sin(t * 2) * .08;
  yr.visible = t > T.dec - .1; const r = sstep(T.randy - .1, T.randy + .2, t); rn.visible = r > 0; rn.scale.setScalar(.001 + r);
  camKeys(t, KS([[0, [0, 1.1, 10], [0, .9, 0], 36], [1, [0, 1.2, 9.5], [0, 1.0, 0], 35]])); }
"""
BODY[2] = r"""
const D = window.DURATION; studio(); const P = Avatar(AV); at(P, 0, -.3, 0); scene.add(P); const U = P.userData;
const ck = Counter(2.4, .95); at(ck, 0, 3.55, .5); scene.add(ck); const sick = tag('queasy', '#7bbf4a', '#173a00', 2.2, .8); at(sick, 0, 2.6, .9); scene.add(sick);
const mem = tag('memory?', '#ffffff', '#136a73', 2.3, .8); at(mem, 0, -1.1, .9); scene.add(mem);
function frame(t) { U.talk(talking('N', t)); Gesture(U, 'shrug', t, sstep(T.mem - .1, T.mem + .3, t)); const d = 1 + Math.min(2, Math.floor(sstep(.2, T.three + .1, t) * 2.999)); ck.userData.set('Day ' + d);
  P.position.y = -.3 + Math.sin(t * 2) * .02; U.head.rotation.z = Math.sin(t * 1.7) * .1 * (1 + d * .4); U.head.rotation.x = .06 * d;
  const s = sstep(T.sick - .1, T.sick + .2, t); sick.visible = s > 0; sick.scale.setScalar(.001 + s); sick.rotation.z = Math.sin(t * 5) * .05;
  const m = sstep(T.mem - .1, T.mem + .2, t); mem.visible = m > 0; mem.scale.setScalar(.001 + m);
  camKeys(t, KS([[0, [0, 1.1, 10], [0, .9, 0], 36], [1, [0, 1.2, 9.5], [0, 1.0, 0], 35]])); }
"""
BODY[3] = r"""
const D = window.DURATION; studio(); const P = Avatar(AV); at(P, 0, -.3, 0); scene.add(P); const U = P.userData;
const W3 = [tag('mood swings', '#f2b632', '#3a2400', 2.8, .85), tag('paranoia', '#e0533f', '#ffffff', 2.4, .85), tag("can't focus", '#ffffff', '#136a73', 2.6, .85)];
W3.forEach(w => { at(w, 0, 2.65, .8); w.visible = false; scene.add(w); }); const dr = tag('navy doctor notes', '#136a73', '#ffffff', 3.0, .8); at(dr, 0, -1.1, .9); scene.add(dr);
const ks = [T.mood, T.para, T.focus, 99];
function frame(t) { U.talk(talking('N', t)); P.position.y = -.3 + Math.sin(t * 2) * .02;
  W3.forEach((w, i) => { const on = t >= ks[i] - .1 && t < ks[i + 1] - .1; const k = sstep(ks[i] - .1, ks[i] + .2, t); w.visible = on; w.scale.setScalar(.001 + k); w.rotation.z = Math.sin(t * 5 + i) * .05; });
  U.head.rotation.z = Math.sin(t * 3) * .12 * (t > T.mood ? 1 : .3); U.head.rotation.y = Math.sin(t * 4) * .2 * (t > T.para ? 1 : 0); Gesture(U, 'think', t, sstep(T.focus - .2, T.focus + .2, t));
  camKeys(t, KS([[0, [0, 1.1, 10], [0, .9, 0], 36], [1, [0, 1.2, 9.5], [0, 1.0, 0], 35]])); }
"""
BODY[4] = r"""
const D = window.DURATION; studio(); const face = cyl(1.5, 1.5, .2, '#fff6e0', 40); face.rotation.x = Math.PI / 2; const back = cyl(1.68, 1.68, .15, '#136a73', 40); back.rotation.x = Math.PI / 2; at(back, 0, 1.0, -.1); at(face, 0, 1.0, 0); scene.add(back, face);
const hH = new THREE.Group(), mH = new THREE.Group(); at(hH, 0, 1.0, .15); at(mH, 0, 1.0, .2); const hb = box(.12, .8, .06, '#222'); at(hb, 0, .4, 0); hH.add(hb); const mb = box(.08, 1.2, .06, '#b3261e'); at(mb, 0, .6, 0); mH.add(mb); scene.add(hH, mH);
const hrs = Counter(3.2, 1.25, '#ffffff', '#b3261e'); at(hrs, 0, 3.15, .5); scene.add(hrs); const dys = tag('11 days', '#f2b632', '#3a2400', 2.6, .9); at(dys, 0, -.75, .8); scene.add(dys); const gl = Glow(3.4);
function frame(t) { const h = Math.round(264 * Math.min(1, Math.max(0, (t - .1) / (T.two2 + .9 - .1)))); hrs.userData.set(h + ' hrs');
  mH.rotation.z = -t * 9; hH.rotation.z = -t * .75; const e = sstep(T.eleven - .1, T.eleven + .2, t); dys.visible = e > 0; dys.scale.setScalar(.001 + e); dys.rotation.z = Math.sin(t * 4) * .04;
  gl.visible = e > 0; gl.position.set(0, -.75, .9); gl.material.opacity = .5 + .3 * Math.sin(t * 5); face.scale.setScalar(1 + .015 * Math.sin(t * 6));
  camKeys(t, KS([[0, [0, 1.1, 10], [0, .9, 0], 36], [1, [0, 1.5, 8.8], [0, 1.3, 0], 35]])); }
"""
BODY[5] = r"""
const D = window.DURATION; studio(); const bed = box(3.1, .3, 1.4, '#c9742e'); at(bed, 0, -1.1, 0); const mat = box(2.9, .28, 1.3, '#f3ead8'); at(mat, 0, -.85, 0); const pil = sph(.5, '#ffffff', 1.3, .5, .9); at(pil, -1.1, -.55, .2); scene.add(bed, mat, pil);
const P = Avatar(AV); P.scale.setScalar(.72); P.rotation.z = Math.PI / 2; at(P, .45, -.05, .3); scene.add(P); const U = P.userData;
const bl = box(1.7, .22, 1.1, '#2a7fc0'); at(bl, .8, .15, .3); scene.add(bl);
const zz = tag('Zzz', '#ffffff', '#136a73', 1.6, .7); at(zz, -.9, 1.3, .8); scene.add(zz); const hr = tag('14 hours', '#f2b632', '#3a2400', 2.6, .9); at(hr, 0, 2.5, .8); scene.add(hr);
const rs = tag('brain reset', '#2fcf6a', '#06330f', 2.8, .9); at(rs, 0, -1.3, .9); scene.add(rs); const ok = Tick(); ok.scale.setScalar(.4); at(ok, 1.0, 1.7, .6); scene.add(ok);
function frame(t) { U.talk(0); U.head.rotation.z = Math.sin(t * 1.2) * .03; P.position.y = -.05 + Math.sin(t * 1.5) * .03;
  zz.position.y = 1.3 + ((t * .5) % 1) * .6; zz.scale.setScalar(.6 + .4 * Math.sin(t * 2) ** 2);
  const a = sstep(T.hours - .2, T.hours + .1, t); hr.visible = a > 0; hr.scale.setScalar(.001 + a); const b = sstep(T.reset - .5, T.reset - .2, t); rs.visible = b > 0; rs.scale.setScalar(.001 + b); ok.visible = b > 0; ok.scale.setScalar(.4 * b + .001); ok.rotation.y = Math.sin(t * 2) * .4;
  camKeys(t, KS([[0, [0, .7, 10.4], [0, .5, 0], 36], [1, [0, .8, 9.8], [0, .6, 0], 35]])); }
"""
for n, (a, b) in enumerate(GROUPS, 1):
    t0 = 0.0 if n == 1 else S[a]["t0"] - 0.15
    t1 = (S[GROUPS[n][0]]["t0"] - 0.15) if n < len(GROUPS) else vo["total"]
    lines = [[round(S[i]["t0"] - t0, 3), round(S[i]["t1"] - t0, 3), "N"] for i in range(a, b + 1)]
    T = dict(never=wt("never"), dec=wt("December"), randy=wt("Randy"), three=wt("three"), sick=wt("sick"), mem=wt("memory"), mood=wt("mood"), para=wt("paranoia"), focus=wt("focusing"), two2=wt("four"), eleven=wt("eleven"), hours=wt("fourteen"), reset=wt("resets"))
    T = {k: round(v - t0, 3) for k, v in T.items()}
    html = f"""<!doctype html><html><head><meta charset="utf-8"><title>sleep {n}</title></head><body>
<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script><script>
window.DURATION = {t1 - t0:.3f}; const AV = '{AVATAR}'; const LINES = {json.dumps(lines)}; const T = {json.dumps(T)};
{lib}
{EXTRA}
{BODY[n]}
window.seek(0);
</script></body></html>"""
    open(f"{out}/sscene{n}.html", "w").write(html); print(n, round(t0, 2), round(t1 - t0, 2))
