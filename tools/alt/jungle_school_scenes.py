"""Jungle Ka Boss 'School' episode: 5 director scenes (clay look). usage: jungle_station_scenes.py vo.json outdir"""
import json, sys, os
vo = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
lib = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "clay_lib.js")).read()
S = vo["sents"]; GROUPS = [(0, 1), (2, 3), (4, 6), (7, 9), (10, 13)]
EXTRA = r"""
function KS(K) { return K.map(k => [k[0] * D, k[1], k[2], k[3]]); }
function camKeys(t, K) { let a = K[0], b = K[K.length - 1]; for (let i = 0; i < K.length - 1; i++) if (t >= K[i][0] && t < K[i + 1][0]) { a = K[i]; b = K[i + 1]; break; }
  const k = t <= K[0][0] ? 0 : (t >= K[K.length - 1][0] ? 1 : sstep(a[0], b[0], t)); const L = (p, q) => p.map((v, i) => lerp(v, q[i], k));
  setCam(L(a[1], b[1]), L(a[2], b[2]), lerp(a[3] || 36, b[3] || 36, k)); }
function face(c, ang) { c.rotation.y = ang; }
function labelTex(txt, bg, fg) { const c = document.createElement('canvas'); c.width = 1024; c.height = 256; const g = c.getContext('2d'); g.fillStyle = bg; g.fillRect(0, 0, 1024, 256); g.strokeStyle = fg; g.lineWidth = 10; g.strokeRect(12, 12, 1000, 232);
  g.fillStyle = fg; g.font = 'bold 120px sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, 512, 136); const t = new THREE.CanvasTexture(c); t.encoding = THREE.sRGBEncoding; return t; }
function signBoard(txt, bg, fg, w, h) { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, .1), [0, 1, 2, 3, 4, 5].map(i => new THREE.MeshBasicMaterial(i === 4 ? { map: labelTex(txt, bg, fg) } : { color: C('#2b1a10') }))); return m; }
function Note() { return box(.34, .02, .16, '#6fbf6a'); }

function Mst() { const g = Critter({ col: '#6a5a48', kind: 'none', cloth: '#7a2e22', s: 1.4 }); const U = g.userData;
  U.head.add(at(cyl(0, .14, .38, '#e8a830', 12), 0, -.06, .5)); U.head.children[U.head.children.length - 1].rotation.x = Math.PI / 2 + .3;
  [-.14, .14].forEach(x => U.head.add(at(mk(new THREE.TorusGeometry(.09, .018, 6, 16), '#222', .5), x, .1, .4)));
  U.cap = cyl(0, .26, .55, '#f4f4f4', 16); at(U.cap, 0, .55, 0); U.cap.visible = false; U.head.add(U.cap); return g; }
function schoolSet() {
  scene.background = skyTex([[0, '#78b4e8'], [0.55, '#f6dcae'], [1, '#f9e9c6']]); scene.fog = new THREE.Fog(C('#f6dcae'), 30, 90); lights('#cfe3ff', '#d9b078', '#fff1d0', [6, 14, 9], 1.15);
  const gr = mk(new THREE.PlaneGeometry(240, 240), '#c4a878', .95, false); gr.rotation.x = -Math.PI / 2; gr.position.y = -.05; scene.add(gr);
  const bd = new THREE.Group(); bd.add(at(box(16, 4.2, 3, '#eadbb0'), 0, 2.1, 0), at(box(16.6, .5, 3.6, '#a8483a'), 0, 4.4, 0)); [-5.5, -2.5, 2.5, 5.5].forEach(x => bd.add(at(box(1.5, 1.4, .1, '#7fb2d8'), x, 2.4, 1.55))); bd.add(at(box(1.6, 2.4, .12, '#6b4a2a'), 0, 1.2, 1.56)); at(bd, 0, 0, -7); scene.add(bd);
  const sg = signBoard('JUNGLE SCHOOL', '#1f4f8f', '#ffe08a', 5.4, 1.35); at(sg, 0, 3.5, -5.4); scene.add(sg);
  [[-11, -12, 3], [12, -13, 3.4], [18, -9, 2.6], [-17, -8, 2.8]].forEach(([x, z, r]) => scene.add(at(Tree(r), x, 0, z)));
  [[-5, -3.2], [5, -3.2]].forEach(([x, z]) => { scene.add(at(box(3, .14, .8, '#7a4f2a'), x, .65, z), at(box(.14, .65, .6, '#5a3a1e'), x - 1.3, .32, z), at(box(.14, .65, .6, '#5a3a1e'), x + 1.3, .32, z)); });
  const bb = signBoard('DAULAT KYA?', '#1d4a34', '#f5f5e0', 4.2, 1.6); at(bb, 0, 3.0, -2.2); scene.add(bb); return { board: bb }; }
function Note() { return box(.34, .02, .16, '#6fbf6a'); }
"""

BODY = {}
BODY[1] = r"""
const D = window.DURATION; const ST = schoolSet(); ST.board.visible = false; const B = Mst(); at(B, 1.4, 0, 0.8); face(B, -.7); scene.add(B);
const G = Gilli(); G.scale.setScalar(.95); at(G, -1.0, 0, 1.2); face(G, .7); scene.add(G);
const fee = signBoard('FEES 5000', '#b3261e', '#ffffff', 2.4, .95); at(fee, 1.4, 3.7, .8); scene.add(fee);
function frame(t) {
  const u = t / D; const b = B.userData, g = G.userData; b.talk(talking('M', t));
  const pt = sstep(LINES[1][0] - .1, LINES[1][0] + .3, t); b.armR.rotation.x = -1.4 * pt; b.armR.rotation.z = .3 + Math.sin(t * 10) * .12 * pt; b.head.rotation.y = Math.sin(t * 6) * .12 * pt; B.position.y = Math.abs(Math.sin(t * 9)) * .05 * pt;
  fee.visible = pt > .2; fee.scale.setScalar(.001 + pt); fee.rotation.z = Math.sin(t * 5) * .04;
  g.head.rotation.x = .2 * pt; g.talk(0); G.position.y = Math.abs(Math.sin(t * 4)) * .02; g.tail.rotation.z = Math.sin(t * 2) * .2; walk(G, t, .8, .35 * (1 - pt));
  camKeys(t, KS([[0, [-9, 4, 16], [0, 2, 0], 42], [.4, [-1.5, 2.8, 12], [.2, 1.8, 1], 40], [.7, [1.0, 2.4, 9.6], [.2, 2.0, 1], 40], [1, [1.9, 2.6, 6.8], [1.4, 2.5, .8], 36]]));
}
"""
BODY[2] = r"""
const D = window.DURATION; const ST = schoolSet(); ST.board.visible = false; const B = Mst(); at(B, 1.4, 0, 0.6); face(B, -.7); scene.add(B);
const G = Gilli(); G.scale.setScalar(.95); at(G, -1.0, 0, 1.3); face(G, .7); scene.add(G); const sw = sweat(6);
const coin = []; for (let i = 0; i < 3; i++) { const c = cyl(.08, .08, .02, '#d8d8e0', 14); c.rotation.x = Math.PI / 2; scene.add(c); coin.push(c); }
function frame(t) {
  const u = t / D; const b = B.userData, g = G.userData; b.talk(talking('M', t)); g.talk(talking('G', t)); const sh0 = LINES[1][0];
  g.head.rotation.x = .3 + Math.sin(t * 3) * .05; g.armR.rotation.x = -1.2; g.armR.rotation.z = .5; g.armL.rotation.z = -.4; G.position.y = Math.abs(Math.sin(t * 5)) * .02 * (t < sh0 ? 1 : 0); g.tail.rotation.z = Math.sin(t * 2) * .12;
  coin.forEach((c, i) => { c.position.set(-.5 + i * .06, 1.35 + i * .03, 1.9); c.rotation.z = t; c.visible = t < sh0; });
  const sh = sstep(sh0, sh0 + .2, t); b.armR.rotation.x = -1.3 * sh; b.armR.rotation.z = .3 + Math.sin(t * 9) * .15 * sh; b.head.rotation.y = Math.sin(t * 7) * .15 * sh; B.position.y = Math.abs(Math.sin(t * 8)) * .05 * sh; B.scale.setScalar(1 + .04 * sh);
  sw.forEach((q, i) => { const k = (t * 1.3 + i / 6) % 1; q.visible = true; q.position.set(-1.0 + (i % 2 ? .3 : -.3), 2.0 - k * .6, 2.0); });
  camKeys(t, KS([[0, [-2.4, 1.6, 8.6], [-.9, 1.3, 1.2], 38], [.45, [-1.0, 1.2, 6.2], [-1.0, 1.3, 1.3], 34], [.55, [1.9, 1.8, 7.0], [1.4, 2.3, .6], 36], [.85, [1.7, 1.6, 6.2], [1.4, 2.4, .6], 36], [1, [.3, 2.2, 10.6], [.3, 1.9, 1], 40]]));
}
"""
BODY[3] = r"""
const D = window.DURATION; const ST = schoolSet(); const B = Mst(); at(B, 1.5, 0, 0.5); face(B, -.7); scene.add(B);
const G = Gilli(); G.scale.setScalar(.95); at(G, -1.3, 0, 0.9); face(G, .7); scene.add(G); const SH = Lion(); scene.add(SH); const dst = dust(12, 6); const sw = sweat(8);
function frame(t) {
  const u = t / D; const b = B.userData, g = G.userData, s = SH.userData; b.talk(0); s.talk(talking('S', t)); g.talk(0);
  const w = sstep(.02, .3, u); const sx = lerp(9, 0.1, w); SH.position.set(sx, 0, 2.2); face(SH, -1.3); walk(SH, t, .55, .45 * (u < .3 ? 1 : 0)); s.armR.rotation.z = .12; s.armL.rotation.z = -.12;
  dst.forEach((m, i) => { m.visible = u < .32; m.position.set(sx + 1 + i * .5, .3 + (i % 3) * .2, 2.2); m.scale.setScalar(.4 + (i % 3) * .1); });
  const st = sstep(.36, .5, u); SH.rotation.y = lerp(-1.3, .35, st);
  const sk = sstep(.5, .9, u); B.scale.setScalar(lerp(1, .88, sk)); b.head.rotation.x = .25 * sk; b.armR.rotation.x = -1.3 * (1 - sstep(.3, .5, u)); b.head.rotation.y = Math.sin(t * 8) * .1 * sstep(.6, .7, u) * (1 - sk * .5);
  s.armR.rotation.x = -.9 * sstep(.55, .7, u) * (1 - sstep(.75, .85, u)); sw.forEach((q, i) => { const k = (t * 1.5 + i / 8) % 1; q.visible = u > .55; q.position.set(1.5 + (i % 2 ? .4 : -.4), 2.9 - k * .8, 1.0); });
  g.tail.rotation.z = Math.sin(t * 2) * .12; G.position.y = Math.abs(Math.sin(t * 6)) * .03 * sstep(.6, .9, u);
  camKeys(t, KS([[0, [-1.5, 1.4, 11], [1.5, 2.0, 1.5], 40], [.2, [1.0, 1.2, 9.0], [1.0, 2.0, 1.5], 40], [.34, [.2, 1.4, 8.0], [.1, 2.4, 2.2], 36], [.5, [.2, 1.6, 11.5], [.2, 2.2, 1.2], 42], [.8, [.4, 1.4, 8.6], [.6, 2.4, 1.2], 38], [1, [1.6, 2.0, 8.0], [1.5, 2.2, .6], 36]]));
}
"""
BODY[4] = r"""
const D = window.DURATION; const ST = schoolSet(); const B = Mst(); at(B, 1.5, 0, 0.5); face(B, -.7); scene.add(B);
const G = Gilli(); G.scale.setScalar(.95); at(G, -1.3, 0, 0.9); face(G, .6); scene.add(G); const SH = Lion(); at(SH, 0.1, 0, 2.2); face(SH, .35); scene.add(SH);
const nts = []; for (let i = 0; i < 24; i++) { const n = Note(); n.visible = false; n.castShadow = false; scene.add(n); nts.push(n); }
function frame(t) {
  const u = t / D; const b = B.userData, g = G.userData, s = SH.userData; b.talk(talking('M', t)); g.talk(talking('G', t)); s.talk(talking('S', t)); const mT = LINES[1][0], gT = LINES[2][0];
  const fl = sstep(mT, mT + 1.4, t) * (1 - sstep(gT - .1, gT + .3, t)); nts.forEach((n, i) => { const k = clamp(fl * 1.3 - i * .03); n.visible = k > 0 && k < 1 && fl > 0; n.position.set(1.5 - k * .6 + Math.sin(i) * .3, 1.9 + Math.sin(k * 3.14) * 1.0, .6 + k * 1.2); n.rotation.set(k * 6 + i, k * 4, k * 3); });
  b.armR.rotation.x = -1.0 * sstep(mT, mT + .3, t) * (1 - sstep(gT, gT + .3, t)); b.armR.rotation.z = .3; b.head.rotation.x = .1 * Math.sin(t * 5);
  g.head.rotation.x = .1 * (1 - sstep(gT - .2, gT + .2, t)); G.position.y = Math.abs(Math.sin(t * 7)) * .1 * sstep(gT + .3, gT + .6, t); g.tail.rotation.z = Math.sin(t * 6) * .25 * sstep(gT, gT + .4, t);
  s.armR.rotation.x = -1.3 * sstep(.02, .1, u) * (1 - sstep(.2, .3, u)); s.armR.rotation.z = .3; SH.position.y = Math.sin(t * 2) * .01;
  ST.board.visible = true; ST.board.rotation.z = Math.sin(t * 2) * .01;
  camKeys(t, KS([[0, [.3, 2.0, 11], [.2, 2.2, 1.2], 40], [.25, [.5, 2.2, 9], [.2, 2.4, .6], 38], [.5, [1.2, 1.8, 7.0], [1.4, 2.0, .6], 36], [.75, [-.6, 1.8, 7.4], [-1.2, 1.6, .8], 36], [1, [-.4, 2.2, 10], [0, 2.2, .8], 38]]));
}
"""
BODY[5] = r"""
const D = window.DURATION; const ST = schoolSet(); const B = Mst(); at(B, 1.5, 0, 0.5); face(B, -.7); scene.add(B); B.userData.cap.visible = true;
const G = Gilli(); G.scale.setScalar(.95); at(G, -1.3, 0, 0.9); face(G, .6); scene.add(G); const SH = Lion(); at(SH, 0.1, 0, 2.2); face(SH, .35); scene.add(SH);
const fail = signBoard('FAIL', '#b3261e', '#ffffff', 1.8, .85); at(fail, 1.5, 3.9, .5); scene.add(fail); const topr = signBoard('TOPPER', '#2a9a4a', '#ffffff', 2.2, .85); at(topr, -1.3, 3.5, .9); scene.add(topr);
const nts = []; for (let i = 0; i < 20; i++) { const n = Note(); n.visible = false; n.castShadow = false; scene.add(n); nts.push(n); }
function frame(t) {
  const u = t / D; const b = B.userData, g = G.userData, s = SH.userData; g.talk(talking('G', t)); s.talk(talking('S', t)); b.talk(0); const f0 = LINES[0][0] + 2.0, wz = LINES[1][0] + 1.5;
  const fk = sstep(.02, .15, u); fail.visible = fk > 0; fail.scale.setScalar(.001 + fk); fail.rotation.z = Math.sin(t * 3) * .05; topr.visible = u > .3; topr.scale.setScalar(.001 + sstep(.3, .45, u)); topr.rotation.z = Math.sin(t * 4) * .05;
  b.head.rotation.x = .35; B.scale.setScalar(.9); B.position.y = 0; b.armR.rotation.z = .2;
  const fl = sstep(LINES[1][0] + .5, LINES[1][0] + 2.2, t); nts.forEach((n, i) => { const k = clamp(fl * 1.3 - i * .035); n.visible = k > 0 && k < 1; n.position.set(.1 - k * 1.4 + Math.sin(i) * .2, 2.0 + Math.sin(k * 3.14) * 1.2 - k * .3, 2.2 - k * 1.2); n.rotation.set(k * 6 + i, k * 4, k * 3); });
  s.armR.rotation.x = -1.2 * sstep(.05, .15, u) * (1 - sstep(.3, .4, u)); s.armR.rotation.z = .3; SH.position.y = Math.sin(t * 2) * .01;
  const jj = sstep(wz + 1.0, wz + 1.4, t); G.position.y = Math.abs(Math.sin(t * 7)) * .12 * jj; g.armR.rotation.x = -2.0 * jj; g.armL.rotation.x = -2.0 * jj; g.tail.rotation.z = Math.sin(t * 8) * .3 * jj;
  camKeys(t, KS([[0, [1.8, 2.0, 8.0], [1.5, 2.1, .6], 36], [.3, [.4, 2.2, 10.6], [.2, 2.2, 1], 40], [.6, [-1.4, 2.2, 7.0], [-1.3, 2.2, .8], 36], [.85, [0, 2.6, 12], [0, 2.1, 1], 40], [1, [0, 3.2, 15], [0, 2.1, 1], 40]]));
}
"""
for n, (a, b) in enumerate(GROUPS, 1):
    t0 = 0.0 if n == 1 else S[a]["t0"] - 0.15
    t1 = (S[GROUPS[n][0]]["t0"] - 0.15) if n < len(GROUPS) else vo["total"]
    lines = [[round(S[i]["t0"] - t0, 3), round(S[i]["t1"] - t0, 3), S[i]["who"]] for i in range(a, b + 1)]
    html = f"""<!doctype html><html><head><meta charset="utf-8"><title>school {n}</title></head><body>
<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script><script>
window.DURATION = {t1 - t0:.3f}; const LINES = {json.dumps(lines)};
{lib}
{EXTRA}
{BODY[n]}
window.seek(0);
</script></body></html>"""
    open(f"{out}/scscene{n}.html", "w").write(html); print(n, round(t0, 2), round(t1 - t0, 2))
