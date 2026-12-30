"""Lantern Tales director scenes (zack-d-films clay x-ray look): 'What happens when you crack your knuckles'. usage: lantern_knuckles_scenes.py vo.json outdir"""
import json, sys, os
vo = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
lib = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "clay_lib.js")).read()
S = vo["sents"]; GROUPS = [(0, 1), (2, 3), (4, 4), (5, 6), (7, 7)]
EXTRA = r"""
function KS(K) { return K.map(k => [k[0] * D, k[1], k[2], k[3]]); }
function camKeys(t, K) { let a = K[0], b = K[K.length - 1]; for (let i = 0; i < K.length - 1; i++) if (t >= K[i][0] && t < K[i + 1][0]) { a = K[i]; b = K[i + 1]; break; }
  const k = t <= K[0][0] ? 0 : (t >= K[K.length - 1][0] ? 1 : sstep(a[0], b[0], t)); const L = (p, q) => p.map((v, i) => lerp(v, q[i], k));
  setCam(L(a[1], b[1]), L(a[2], b[2]), lerp(a[3] || 36, b[3] || 36, k)); }
function studio() { scene.background = skyTex([[0, '#1fa6b8'], [0.6, '#46c6cf'], [1, '#8ae0dc']]); scene.fog = new THREE.Fog(C('#46c6cf'), 22, 60); lights('#d8fbff', '#2a8f9c', '#fff6e6', [-5, 10, 8], 1.15);
  const fl = mk(new THREE.PlaneGeometry(120, 120), '#5fd0d3', .9, false); fl.rotation.x = -Math.PI / 2; fl.position.y = -2.6; scene.add(fl); }
function glowTex() { const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d'); const gr = g.createRadialGradient(64, 64, 0, 64, 64, 64); gr.addColorStop(0, 'rgba(255,240,200,1)'); gr.addColorStop(.35, 'rgba(255,170,90,.55)'); gr.addColorStop(1, 'rgba(255,120,60,0)'); g.fillStyle = gr; g.fillRect(0, 0, 128, 128); return new THREE.CanvasTexture(c); }
function Glow(sz) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex(), blending: THREE.AdditiveBlending, transparent: true, depthWrite: false, depthTest: false })); s.scale.set(sz, sz, 1); s.visible = false; scene.add(s); return s; }
function ghost(m, col, op) { m.material.transparent = true; m.material.opacity = op; m.material.depthWrite = false; if (col) setColor(m, col); return m; }
const SKIN = '#f0a878', XRAY = '#4fd6e0';
function Hand() { // clay hand, palm to camera, fingers up. bones + skin so skin can go see-through
  const g = new THREE.Group(), U = g.userData; U.skin = []; U.bones = []; U.fing = [];
  const palm = sph(.5, SKIN, 1.1, 1.05, .5); g.add(palm); U.skin.push(palm);
  const bp = sph(.2, '#f4ead0', 1, 1.3, .3); bp.visible = false; g.add(bp); U.bones.push(bp);
  const lens = [.7, .85, .78, .62], xs = [-.4, -.14, .12, .36];
  for (let i = 0; i < 4; i++) { const L = lens[i]; const f = new THREE.Group(); at(f, xs[i], .5, 0); const segs = []; let par = f;
    for (let s = 0; s < 3; s++) { const sl = L * [.42, .32, .26][s]; const j = new THREE.Group(); if (s) at(j, 0, L * [.42, .32][s - 1], 0); par.add(j);
      const sk = cyl(.1 - s * .008, .1 - s * .008, sl, SKIN); at(sk, 0, sl / 2, 0); const kn = sph(.1, SKIN); at(kn, 0, sl, 0); j.add(sk, kn); U.skin.push(sk, kn);
      const bo = cyl(.04, .04, sl, '#f4ead0'); at(bo, 0, sl / 2, 0); bo.visible = false; const bk = sph(.065, '#f4ead0'); at(bk, 0, sl, 0); bk.visible = false; j.add(bo, bk); U.bones.push(bo, bk); segs.push(j); par = j; }
    g.add(f); U.fing.push(segs); }
  const th = new THREE.Group(); at(th, -.56, -.1, .05); th.rotation.z = .9; const tsk = cyl(.12, .1, .5, SKIN); at(tsk, 0, .25, 0); const tk = sph(.12, SKIN); at(tk, 0, .52, 0); th.add(tsk, tk); U.skin.push(tsk, tk); g.add(th); U.thumb = th;
  U.curl = (k, kk = 1) => U.fing.forEach((s, i) => { s[0].rotation.x = k * 1.35 * kk; s[1].rotation.x = k * 1.55 * kk; s[2].rotation.x = k * .9 * kk; });
  U.xray = (k) => { U.skin.forEach(m => { m.material.transparent = true; m.material.opacity = lerp(1, .2, k); m.material.depthWrite = k < .05; setColor(m, k > .02 ? (k > .5 ? XRAY : SKIN) : SKIN); });
    U.bones.forEach(b => { b.visible = k > .3; }); };
  return g; }
function Person() { const g = new THREE.Group(), U = g.userData;
  const torso = sph(.85, '#1d9a8f', 1, 1.15, .7); at(torso, 0, 0, 0); const head = new THREE.Group(); at(head, 0, 1.55, 0); head.add(sph(.55, SKIN, 1, 1.05, .95));
  const nose = cyl(.07, .07, .22, SKIN); nose.rotation.x = Math.PI / 2; at(nose, 0, -.02, .55); head.add(nose);
  [-.2, .2].forEach(x => { const e = sph(.1, '#ffffff', 1, 1.2, .5); at(e, x, .12, .46); const p = sph(.05, '#1b1b1b'); at(p, x, .12, .52); head.add(e, p); });
  const jaw = sph(.14, '#4a1410', 1.6, .5, .5); at(jaw, 0, -.27, .46); head.add(jaw); const hair = sph(.5, '#2a1a12', 1.05, .55, 1); at(hair, 0, .34, -.08); head.add(hair);
  const armL = new THREE.Group(); at(armL, -.95, .55, 0); armL.add(at(limb(.17, .9, '#1d9a8f'), 0, 0, 0)); const armR = new THREE.Group(); at(armR, .95, .55, 0); armR.add(limb(.17, .9, '#1d9a8f'));
  const fl = sph(.2, SKIN); at(fl, 0, -.95, 0); armL.add(fl); const fr = sph(.2, SKIN); at(fr, 0, -.95, 0); armR.add(fr);
  g.add(torso, head, armL, armR); Object.assign(U, { head, jaw, armL, armR, talk(a) { jaw.scale.y = .5 + a * 1.2; } }); return g; }
function bubbleMesh(r) { const m = sph(r, '#ffffff', 1, 1, 1, .1); ghost(m, null, .55); m.castShadow = false; return m; }
function ring(r, col) { const m = mk(new THREE.TorusGeometry(r, .035, 8, 40), col, .5, false); m.material.transparent = true; return m; }
function tag(txt, bg, fg, w = 2.6, h = 1.0) { const c = document.createElement('canvas'); c.width = 512; c.height = 200; const g = c.getContext('2d'); g.fillStyle = bg; g.beginPath(); g.roundRect(8, 8, 496, 184, 40); g.fill(); g.fillStyle = fg; let fs = 120; g.font = 'bold ' + fs + 'px sans-serif'; while (g.measureText(txt).width > 450) { fs -= 6; g.font = 'bold ' + fs + 'px sans-serif'; } g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, 256, 104);
  const t = new THREE.CanvasTexture(c); t.encoding = THREE.sRGBEncoding; const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: t, transparent: true })); return m; }
function Tick(col = '#2fcf6a') { const g = new THREE.Group(); const a = box(.28, .9, .22, col), b = box(.28, 1.6, .22, col); at(a, -.45, -.15, 0); a.rotation.z = .8; at(b, .32, .2, 0); b.rotation.z = -.7; g.add(a, b); return g; }
function JointView() { const g = new THREE.Group(), U = g.userData;
  const A = new THREE.Group(), B = new THREE.Group(); g.add(A, B);
  A.add(at(cyl(.3, .3, 2.2, '#f4ead0', 24), 0, 1.4, 0), at(sph(.46, '#f4ead0'), 0, .3, 0)); B.add(at(cyl(.3, .3, 2.2, '#f4ead0', 24), 0, -1.4, 0), at(sph(.4, '#f4ead0', 1.1, .8, 1), 0, -.28, 0));
  const cap = sph(1.05, XRAY, 1.1, 1.0, .9); ghost(cap, null, .33); cap.castShadow = false; g.add(cap);
  const dots = []; const rr = mulberry32(31); for (let i = 0; i < 22; i++) { const d = sph(.06, '#ffffff'); d.userData = { a: rr() * 6.28, r: .25 + rr() * .55, y: (rr() - .5) * .8, s: .6 + rr() }; d.castShadow = false; g.add(d); dots.push(d); }
  const bub = bubbleMesh(1); bub.scale.setScalar(.001); g.add(bub); Object.assign(U, { A, B, cap, dots, bub }); return g; }
"""
BODY = {}
BODY[1] = r"""
const D = window.DURATION; studio();
const P = Person(); at(P, -1.3, -.4, 0); P.rotation.y = .35; scene.add(P); const HD = Hand(); HD.scale.setScalar(1.15); at(HD, .55, .55, 1.6); scene.add(HD);
const gl = Glow(3.2);
function frame(t) {
  const u = t / D, U = P.userData, hu = HD.userData; U.talk(talking('N', t));
  const sq = Math.max(0, Math.sin(t * 4.2)); const pulse = (t > 1.0) ? sq : 0; hu.curl(sstep(.6, 1.2, t) * (.3 + .7 * pulse)); hu.thumb.rotation.z = .9 - .5 * pulse;
  U.armR.rotation.z = -.5; U.armR.rotation.x = -.4; P.position.y = -.4 + Math.sin(t * 2) * .02; U.head.rotation.y = Math.sin(t * 1.3) * .12;
  HD.rotation.z = Math.sin(t * 2) * .06; const xr = sstep(.46, .6, u); hu.xray(xr); HD.scale.setScalar(lerp(1.0, 1.5, sstep(.35, .62, u)));
  at(HD, lerp(.55, .2, sstep(.4, .62, u)), lerp(.55, -.1, sstep(.4, .62, u)), 1.6);
  gl.visible = false;
  camKeys(t, KS([[0, [1.5, 1.4, 11], [-.4, .6, 0], 36], [.38, [.6, 1.2, 8.2], [.2, .7, 1], 34], [.62, [.3, .9, 5.8], [.2, .4, 1.6], 32], [1, [.3, .9, 5.2], [.2, .4, 1.6], 30]]));
}
"""
BODY[2] = r"""
const D = window.DURATION; studio(); const J = JointView(); scene.add(J); const U = J.userData;
const fl = Glow(7); const rg = [0, 1, 2].map(i => { const r = ring(1, '#ff4a3a'); r.visible = false; scene.add(r); return r; });
const POP = T.pop; const hand = Hand(); at(hand, 7, -4, -2); scene.add(hand);
function frame(t) {
  const sep = sstep(.5, POP - .3, t) * .75; U.B.position.y = -sep; U.A.position.y = sep * .15;
  U.cap.scale.set(1.1, 1.0 + sep * .6, .9); const co = sstep(1.6, POP - .15, t);
  U.dots.forEach((d, i) => { const c = co; const x = Math.cos(d.userData.a + t * d.userData.s) * d.userData.r * (1 - c), z = Math.sin(d.userData.a + t * d.userData.s) * d.userData.r * (1 - c) * .6; d.position.set(x * 1.0, d.userData.y * (1 - c) - sep * .2, z); d.scale.setScalar(1 - c * .6); d.visible = t < POP + .02; });
  const bs = sstep(POP - .9, POP, t) * .5 + sstep(POP, POP + .6, t) * .12; U.bub.scale.setScalar(Math.max(.001, bs)); U.bub.position.y = -sep * .2;
  const k = t - POP; fl.visible = k > 0 && k < .7; fl.position.set(0, 0, 1.4); fl.scale.setScalar(2 + k * 12); fl.material.opacity = Math.max(0, 1 - k / .7);
  rg.forEach((r, i) => { const kk = k - i * .12; r.visible = kk > 0 && kk < .8; r.scale.setScalar(.6 + kk * 5); r.material.opacity = Math.max(0, 1 - kk / .8); r.position.z = 1.2; });
  J.rotation.y = Math.sin(t * .5) * .15; J.rotation.z = Math.sin(t * .4) * .03;
  const sh = (k > 0 && k < .25) ? Math.sin(k * 90) * .06 : 0; J.position.x = sh;
  camKeys(t, KS([[0, [4.5, 1.2, 11], [0, 0, 0], 38], [.3, [2.2, .8, 7.5], [0, -.2, 0], 34], [.7, [0.8, .2, 5.2], [0, -.1, 0], 30], [1, [-.8, .3, 6.6], [0, -.1, 0], 32]]));
}
"""
BODY[3] = r"""
const D = window.DURATION; studio(); const J = JointView(); scene.add(J); const U = J.userData; U.B.position.y = -.4; U.cap.scale.set(1.1, 1.3, .9);
const clk = new THREE.Group(); const face = cyl(1.5, 1.5, .2, '#fff6e0', 40); face.rotation.x = Math.PI / 2; const rim = mk(new THREE.TorusGeometry(1.5, .12, 10, 48), '#f2b134'); const hnd = box(.1, 1.2, .08, '#c4282d'); at(hnd, 0, .6, .2); const hg = new THREE.Group(); hg.add(hnd); clk.add(face, rim, hg);
at(clk, 2.0, 3.0, -1.2); clk.scale.setScalar(.8); scene.add(clk); const tg = tag('20 min', '#ffffff', '#136a73', 2.2, .85); at(tg, 2.0, 1.5, -.6); scene.add(tg);
function frame(t) {
  const u = t / D; const sh = 1 - sstep(.1, .92, u);
  U.bub.scale.setScalar(Math.max(.001, .62 * sh)); U.bub.position.y = -.1;
  U.dots.forEach((d, i) => { const ap = sstep(.2 + i * .03, .8 + i * .008, u); const x = Math.cos(d.userData.a + t * d.userData.s) * d.userData.r, z = Math.sin(d.userData.a + t * d.userData.s) * d.userData.r * .6; d.visible = ap > 0; d.position.set(lerp(0, x, ap), lerp(-.1, d.userData.y - .3, ap), lerp(0, z, ap)); d.scale.setScalar(.4 + ap * .6); });
  U.B.position.y = lerp(-.4, -.1, sstep(.1, .8, u)); U.cap.scale.set(1.1, lerp(1.3, 1.0, sstep(.1, .8, u)), .9);
  hg.rotation.z = -u * Math.PI * 2 * 3; J.rotation.y = Math.sin(t * .6) * .25; clk.rotation.y = -.25 + Math.sin(t) * .05;
  camKeys(t, KS([[0, [-1.0, 1.0, 12], [.6, .8, 0], 38], [.5, [-.4, .8, 11], [.8, .9, 0], 38], [1, [.4, .8, 11], [.8, .9, 0], 38]]));
}
"""
BODY[4] = r"""
const D = window.DURATION; studio(); const L = Hand(), R = Hand(); at(L, -1.15, -.3, 0); at(R, 1.15, -.3, 0); L.scale.setScalar(.95); R.scale.setScalar(.95); L.rotation.y = .25; R.rotation.y = -.25; scene.add(L, R);
const t1 = tag('cracked', '#ffffff', '#136a73', 2.0, .8), t2 = tag('never cracked', '#ffffff', '#136a73', 2.0, .8); at(t1, -1.15, 2.6, 0); at(t2, 1.15, 2.6, 0); scene.add(t1, t2);
const yrs = tag('50+ years', '#f2b134', '#3a2a08', 2.8, 1.0); at(yrs, 0, 3.6, 1.5); scene.add(yrs);
const tl = Tick(), tr = Tick(); at(tl, -1.15, 1.2, 1.4); at(tr, 1.15, 1.2, 1.4); scene.add(tl, tr); const glw = Glow(5);
function frame(t) {
  const u = t / D; const xr = sstep(.5, .6, u); L.userData.xray(xr); R.userData.xray(xr);
  const crk = Math.max(0, Math.sin(t * 5)); const act = u < .5 ? 1 : 0; L.userData.curl((.25 + .75 * crk) * (u < .5 ? 1 : 0) * sstep(0, .1, u)); R.userData.curl(.1);
  L.position.y = Math.sin(t * 5) * .03 * act; L.rotation.z = Math.sin(t * 5) * .05 * act; R.rotation.z = Math.sin(t * 1.5) * .03;
  yrs.visible = u < .55; yrs.position.y = 3.6 + Math.sin(t * 2) * .05;
  const tk = sstep(.72, .85, u); tl.visible = tr.visible = tk > 0; tl.scale.setScalar(.5 * tk + .001); tr.scale.setScalar(.5 * tk + .001); tl.rotation.y = tr.rotation.y = t * 1.2;
  t1.visible = t2.visible = true; glw.visible = false;
  camKeys(t, KS([[0, [0, 1, 15], [0, .4, 0], 38], [.45, [0, .9, 12.5], [0, .5, 0], 38], [.6, [0, 1.0, 11], [0, .6, 0], 38], [1, [0, 1.0, 11], [0, .6, 0], 38]]));
}
"""
BODY[5] = r"""
const D = window.DURATION; studio(); const P = Person(); at(P, 0, -.6, 0); P.scale.setScalar(1.2); scene.add(P); const U = P.userData; const hd = Hand(); hd.scale.setScalar(.6); scene.add(hd);
const ok = Tick(); ok.scale.setScalar(.7); at(ok, 1.7, 2.5, 0); scene.add(ok); const q = tag('annoying?', '#ffffff', '#136a73', 2.3, .85); at(q, -1.2, 3.7, 0); scene.add(q); const q2 = tag('harmful?', '#ffffff', '#b3261e', 2.3, .85); at(q2, 1.2, 4.7, 0); scene.add(q2);
function frame(t) {
  const u = t / D; U.talk(talking('N', t)); const sq = Math.max(0, Math.sin(t * 4)); hd.userData.curl(.3 + .7 * sq * (u < .35 ? 1 : 0)); at(hd, 1.5, .7, 1.4); hd.rotation.z = -.1;
  P.rotation.y = Math.sin(t * .8) * .15; U.head.rotation.z = Math.sin(t * 1.7) * .08; U.armL.rotation.z = .4 + sstep(.45, .6, u) * .5; P.position.y = -.6 + Math.sin(t * 2) * .02;
  q.visible = u > .1; q2.visible = u > .5; const k = sstep(.72, .85, u); ok.visible = k > 0; ok.scale.setScalar(.7 * k + .001); ok.rotation.y = Math.sin(t * 2) * .4; q2.rotation.z = Math.sin(t * 5) * .03 * (u > .5 ? 1 : 0);
  camKeys(t, KS([[0, [0, 2.4, 13], [0, 1.9, 0], 40], [.6, [0, 2.6, 14], [0, 2.1, 0], 40], [1, [0, 2.8, 15], [0, 2.2, 0], 40]]));
}
"""
for n, (a, b) in enumerate(GROUPS, 1):
    t0 = 0.0 if n == 1 else S[a]["t0"] - 0.15
    t1 = (S[GROUPS[n][0]]["t0"] - 0.15) if n < len(GROUPS) else vo["total"]
    lines = [[round(S[i]["t0"] - t0, 3), round(S[i]["t1"] - t0, 3), "N"] for i in range(a, b + 1)]
    pop = round(S[3]["t0"] + .2 - t0, 3) if n == 2 else 0
    html = f"""<!doctype html><html><head><meta charset="utf-8"><title>knuckles {n}</title></head><body>
<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script><script>
window.DURATION = {t1 - t0:.3f}; const LINES = {json.dumps(lines)}; const T = {{pop: {pop}}};
{lib}
{EXTRA}
{BODY[n]}
window.seek(0);
</script></body></html>"""
    open(f"{out}/kscene{n}.html", "w").write(html); print(n, round(t0, 2), round(t1 - t0, 2), pop)
