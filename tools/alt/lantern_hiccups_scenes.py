"""Lantern Tales director scenes (clay x-ray look): 'Why do you get hiccups?'. usage: lantern_hiccups_scenes.py vo.json outdir
Reuses the knuckles scene library (Person, Hand, Glow, tag, Tick, studio, camKeys...)."""
import json, sys, os
_d = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_d, "lantern_knuckles_scenes.py")).read().split("BODY = {}")[0])
S = vo["sents"]; W = vo["words"]; GROUPS = [(0, 1), (2, 3), (4, 4), (5, 6), (7, 7)]
def wt(word, k=0, exact=False):
    norm = lambda x: x.lower().strip(".,!?'")
    hits = [w["t0"] for w in W if (norm(w["w"]) == word.lower() if exact else norm(w["w"]).startswith(word.lower()))]
    return hits[min(k, len(hits) - 1)] if hits else 0.0
EXTRA += r"""
function Chest() { const g = new THREE.Group(), U = g.userData;
  const body = sph(1.6, '#1d9a8f', 1, 1.25, .75); ghost(body, XRAY, .16); body.castShadow = false; g.add(body);
  const lL = sph(.55, '#f29aa8', 1, 1.4, .8), lR = sph(.55, '#f29aa8', 1, 1.4, .8); at(lL, -.62, .55, 0); at(lR, .62, .55, 0); g.add(lL, lR);
  const dia = sph(1.15, '#e0533f', 1, .35, .85); at(dia, 0, -.4, 0); g.add(dia);
  const sto = sph(.5, '#f0a040', 1.25, .8, .8); at(sto, .35, -1.15, .1); g.add(sto);
  const pipe = cyl(.13, .13, 1.3, '#f4ead0'); at(pipe, 0, 1.6, 0); g.add(pipe);
  const vcL = box(.13, .06, .24, '#c0392b'), vcR = box(.13, .06, .24, '#c0392b'); at(vcL, -.07, 2.1, 0); at(vcR, .07, 2.1, 0); g.add(vcL, vcR);
  const fizz = [], air = []; const rr = mulberry32(7);
  for (let i = 0; i < 16; i++) { const b = sph(.05, '#ffffff'); b.userData = { x: (rr() - .5) * .6, z: (rr() - .5) * .35, s: rr() }; b.castShadow = false; b.visible = false; g.add(b); fizz.push(b); }
  for (let i = 0; i < 10; i++) { const b = sph(.055, '#dff9ff'); b.userData = { s: rr() }; b.castShadow = false; b.visible = false; g.add(b); air.push(b); }
  Object.assign(U, { body, lL, lR, dia, sto, pipe, vcL, vcR, fizz, air });
  U.breathe = (k) => { dia.position.y = -.4 - k * .28; dia.scale.y = .35 * (1 - k * .3); [lL, lR].forEach(l => l.scale.set(1 + k * .12, 1.4 + k * .22, .8)); };
  U.cords = (k) => { vcL.position.x = -.07 - .07 * (1 - k); vcR.position.x = .07 + .07 * (1 - k); };
  U.fizzAt = (t, on) => fizz.forEach(b => { b.visible = on; const y = ((t * (.5 + b.userData.s * .5) + b.userData.s) % 1); b.position.set(.35 + b.userData.x * .8, -1.45 + y * .65, .1 + b.userData.z); });
  U.airAt = (k) => air.forEach((b, i) => { const y = 2.3 - ((k * 1.6 + i / air.length) % 1) * 1.6; b.visible = k > 0 && k < 1; b.position.set(Math.sin(i * 2.1) * .05, y, .12); });
  return g; }
function Counter(w = 3.2, h = 1.25, bg = '#ffffff', fg = '#136a73') { const c = document.createElement('canvas'); c.width = 512; c.height = 200; const x = c.getContext('2d');
  const tx = new THREE.CanvasTexture(c); tx.encoding = THREE.sRGBEncoding; const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: tx, transparent: true })); let last = null;
  m.userData.set = (s) => { if (s === last) return; last = s; x.clearRect(0, 0, 512, 200); x.fillStyle = bg; x.beginPath(); x.roundRect(8, 8, 496, 184, 40); x.fill(); x.fillStyle = fg; x.font = 'bold 118px sans-serif'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(s, 256, 108); tx.needsUpdate = true; };
  return m; }
function jolt(t, t0) { return t < t0 ? 0 : sstep(t0, t0 + .07, t) * (1 - sstep(t0 + .12, t0 + .55, t)); }
function hicTrain(t, t0, every) { if (t < t0) return 0; const k = (t - t0) % every; return sstep(0, .07, k) * (1 - sstep(.12, .5, k)); }
"""
BODY = {}
BODY[1] = r"""
const D = window.DURATION; studio(); const P = Person(); at(P, -1.9, -.4, 0); P.rotation.y = .3; scene.add(P); const U = P.userData;
const CH = Chest(); at(CH, 2.0, .9, 0); CH.scale.setScalar(.95); scene.add(CH); const CU = CH.userData;
const q = tag('hic?', '#ffffff', '#136a73', 1.8, .75); at(q, -1.9, 2.75, .4); scene.add(q); const lab = tag('diaphragm', '#ff6a4a', '#ffffff', 1.5, .56); at(lab, 2.0, -.02, 1.7); scene.add(lab);
function frame(t) {
  const u = t / D; U.talk(talking('N', t)); P.position.y = -.4 + Math.sin(t * 2) * .02; U.head.rotation.y = Math.sin(t * 1.3) * .12 + .25 * sstep(.3, .5, u);
  U.armR.rotation.z = -.4 - .5 * sstep(.25, .4, u); q.visible = u < .35; q.position.y = 2.75 + Math.sin(t * 3) * .05; q.rotation.z = Math.sin(t * 4) * .05;
  CU.breathe(.5 + .5 * Math.sin(t * 1.9)); CU.cords(0); CH.rotation.y = Math.sin(t * .7) * .15;
  const lk = sstep(T.dia - .1, T.dia + .3, t); lab.visible = lk > 0; lab.scale.setScalar(.001 + lk); CU.dia.material.emissive && CU.dia.material.emissive.setRGB(.25 * lk * (.5 + .5 * Math.sin(t * 6)), 0, 0);
  camKeys(t, KS([[0, [-1.9, 1.4, 9], [-1.9, 1.0, 0], 38], [.33, [-1.7, 1.4, 9.2], [-1.7, 1.0, 0], 38], [.58, [2.0, .8, 8.2], [2.0, .3, 0], 36], [1, [2.0, .6, 7.6], [2.0, .2, 0], 34]]));
}
"""
BODY[2] = r"""
const D = window.DURATION; studio(); const CH = Chest(); at(CH, 0, .3, 0); CH.scale.setScalar(1.15); scene.add(CH); const CU = CH.userData;
const can = cyl(.32, .32, 1.0, '#e83b3b'); at(can, -2.4, -1.6, .5); scene.add(can); const tp = cyl(.3, .3, .04, '#c9c9cf'); at(tp, -2.4, -1.08, .5); scene.add(tp);
const gl = Glow(3); const rg = ring(.5, '#ff4a3a'); rg.visible = false; scene.add(rg);
function frame(t) {
  const u = t / D; const j = jolt(t, T.tw); CU.breathe(t < T.tw ? .4 + .2 * Math.sin(t * 1.8) : .6 + j * .9);
  CU.fizzAt(t, t < T.tw + 1.2); CU.sto.scale.set(1.25 + .08 * Math.sin(t * 5) * (t < T.tw ? 1 : 0), .8, .8); can.rotation.z = -.3 * sstep(0, 1, t); can.position.y = -1.6 + Math.sin(t * 2) * .04;
  CU.dia.position.x = Math.sin(t * 40) * .03 * j; CU.airAt(t > T.air && t < T.snap ? (t - T.air) / Math.max(.3, T.snap - T.air) : 0);
  const sh = sstep(T.snap - .05, T.snap + .05, t); CU.cords(sh);
  gl.visible = sh > 0 && t < T.snap + .5; gl.position.set(0, .3 + 2.1 * 1.15, .6); gl.material.opacity = 1 - sstep(T.snap, T.snap + .5, t);
  rg.visible = t > T.snap && t < T.snap + .7; const rk = sstep(T.snap, T.snap + .7, t); rg.scale.setScalar(.3 + rk * 2.2); rg.material.opacity = 1 - rk; rg.position.set(0, .3 + 2.1 * 1.15, .3);
  camKeys(t, KS([[0, [0, .2, 9.5], [0, -.3, 0], 36], [.45, [.6, -.2, 7.5], [.2, -.6, 0], 34], [.62, [0, 1.6, 6.5], [0, 1.6, 0], 34], [1, [0, 2.4, 4.4], [0, 2.6, 0], 32]]));
}
"""
BODY[3] = r"""
const D = window.DURATION; studio(); const P = Person(); at(P, 0, -.5, 0); P.scale.setScalar(1.25); scene.add(P); const U = P.userData;
const hic = tag('HIC!', '#ff6a4a', '#ffffff', 2.0, .85); at(hic, 0, 3.35, .8); scene.add(hic); const gl = Glow(4);
const rgs = [0, 1].map(() => { const r = ring(.6, '#ff8a5a'); r.visible = false; scene.add(r); return r; });
function frame(t) {
  const u = t / D; U.talk(talking('N', t)); const h = hicTrain(t, T.hic, 1.5); const k = (t - T.hic) % 1.5;
  P.position.y = -.5 + h * .35; U.head.rotation.x = -h * .25; U.armL.rotation.z = .3 + h * .6; U.armR.rotation.z = -.3 - h * .6; P.scale.set(1.25 + h * .05, 1.25 - h * .05, 1.25);
  hic.visible = t > T.hic; hic.scale.setScalar(.001 + (t > T.hic ? (.8 + .4 * h) : 0)); hic.rotation.z = Math.sin(t * 7) * .06;
  rgs.forEach((r, i) => { const kk = clamp((k - i * .12) / .8); r.visible = t > T.hic && kk < 1; r.scale.setScalar(.4 + kk * 3); r.material.opacity = 1 - kk; r.position.set(0, 2.0, .2); });
  gl.visible = h > .05; gl.position.set(0, 2.1, .7); gl.material.opacity = h;
  camKeys(t, KS([[0, [0, 1.6, 9.5], [0, 1.2, 0], 36], [1, [.5, 1.9, 7.4], [0, 1.4, 0], 34]]));
}
"""
BODY[4] = r"""
const D = window.DURATION; studio(); const P = Person(); at(P, 0, -.5, 0); scene.add(P); const U = P.userData;
const brim = cyl(.85, .85, .05, '#d9b46a'); at(brim, 0, .42, 0); const crown = cyl(.42, .48, .42, '#d9b46a'); at(crown, 0, .63, 0); const band = cyl(.49, .49, .08, '#8a3b22'); at(band, 0, .48, 0); U.head.add(brim, crown, band);
const clk = Counter(2.4, .95); at(clk, 0, 3.3, .5); scene.add(clk); const yr = Counter(2.4, .95, '#ffffff', '#b3261e'); at(yr, 0, 3.3, .5); scene.add(yr);
const big = tag('68 years', '#f2b632', '#3a2400', 2.2, .85); at(big, 0, 3.3, .8); scene.add(big); const ok = Tick(); ok.scale.setScalar(.45); at(ok, 1.15, 2.2, .5); scene.add(ok);
const hic = tag('hic!', '#ff6a4a', '#ffffff', 1.4, .6); scene.add(hic);
function frame(t) {
  const u = t / D; U.talk(talking('N', t)); const farm = t > T.farm; const h = farm ? hicTrain(t, T.farm, 1.1) : 0;
  P.position.y = -.5 + h * .25 + Math.sin(t * 2) * .02; U.head.rotation.x = -h * .2; brim.visible = crown.visible = band.visible = farm;
  clk.visible = !farm; const m = Math.min(5, Math.floor(sstep(.3, T.farm - .4, t) * 5)); clk.userData.set(m + ' min'); ok.visible = !farm && t > T.farm - 1.2; ok.scale.setScalar(.45 * sstep(T.farm - 1.2, T.farm - .9, t) + .001);
  yr.visible = farm && t < T.yrs - .1; const y = Math.round(lerp(1922, 1990, sstep(T.farm + .8, T.yrs, t))); yr.userData.set('' + y);
  big.visible = t > T.yrs - .1; big.scale.setScalar(.001 + sstep(T.yrs - .1, T.yrs + .2, t)); big.rotation.z = Math.sin(t * 3) * .04;
  hic.visible = h > .05; at(hic, .75 + Math.sin(t) * .05, 1.5, .9); hic.scale.setScalar(.5 + h * .6);
  camKeys(t, KS([[0, [0, 1.6, 9], [0, 1.4, 0], 36], [1, [-.3, 1.7, 8], [-.2, 1.5, 0], 36]]));
}
"""
BODY[5] = r"""
const D = window.DURATION; studio(); const P = Person(); at(P, -.85, -.4, 0); P.rotation.y = .25; P.scale.setScalar(.85); scene.add(P); const U = P.userData;
const CH = Chest(); at(CH, .95, .7, 0); CH.scale.setScalar(.55); scene.add(CH); const CU = CH.userData;
const hi = tag('hello!', '#ffffff', '#e0533f', 1.3, .55); at(hi, .7, -.35, 1.1); scene.add(hi); const ok = Tick(); ok.scale.setScalar(.5); at(ok, -.85, 2.6, .4); scene.add(ok);
function frame(t) {
  const u = t / D; U.talk(talking('N', t)); P.position.y = -.4 + Math.sin(t * 1.5) * .03; U.armR.rotation.z = -1.9 + Math.sin(t * 6) * .35 * sstep(.15, .3, u);
  U.head.rotation.z = Math.sin(t * 1.2) * .08; CU.breathe(.5 + .5 * Math.sin(t * 1.6)); CU.dia.rotation.z = Math.sin(t * 5) * .12 * sstep(.45, .6, u);
  const hk = sstep(T.hello - .3, T.hello, t); hi.visible = hk > 0; hi.scale.setScalar(.001 + hk); hi.rotation.z = Math.sin(t * 4) * .06;
  const k = sstep(.1, .25, u); ok.visible = k > 0; ok.scale.setScalar(.5 * k + .001); ok.rotation.y = Math.sin(t * 2) * .4;
  camKeys(t, KS([[0, [.05, 1.1, 9.5], [.05, .8, 0], 36], [1, [.05, 1.0, 8.6], [.05, .7, 0], 35]]));
}
"""
for n, (a, b) in enumerate(GROUPS, 1):
    t0 = 0.0 if n == 1 else S[a]["t0"] - 0.15
    t1 = (S[GROUPS[n][0]]["t0"] - 0.15) if n < len(GROUPS) else vo["total"]
    lines = [[round(S[i]["t0"] - t0, 3), round(S[i]["t1"] - t0, 3), "N"] for i in range(a, b + 1)]
    T = dict(dia=wt("diaphragm"), tw=wt("twitches"), air=wt("air"), snap=wt("snap"), hic=wt("hic", exact=True), farm=wt("but"), yrs=wt("sixty"), hello=wt("hello"))
    T = {k: round(v - t0, 3) for k, v in T.items()}
    html = f"""<!doctype html><html><head><meta charset="utf-8"><title>hiccups {n}</title></head><body>
<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script><script>
window.DURATION = {t1 - t0:.3f}; const LINES = {json.dumps(lines)}; const T = {json.dumps(T)};
{lib}
{EXTRA}
{BODY[n]}
window.seek(0);
</script></body></html>"""
    open(f"{out}/hscene{n}.html", "w").write(html); print(n, round(t0, 2), round(t1 - t0, 2))
