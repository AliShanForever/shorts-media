"""Jungle Ka Boss 'Station' episode: 5 director scenes (clay look). usage: jungle_station_scenes.py vo.json outdir"""
import json, sys, os
vo = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
lib = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "clay_lib.js")).read()
S = vo["sents"]; GROUPS = [(0, 1), (2, 3), (4, 7), (8, 10), (11, 13)]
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
function TTE(s = 1.5) { const g = Critter({ col: '#5a4030', kind: 'round', cloth: '#1c2a4a', s }); const U = g.userData; const cap = cyl(.3, .36, .2, '#10182e', 20); at(cap, 0, .4, .03); const pk = box(.5, .04, .25, '#0a0f20'); at(pk, 0, .3, .36); U.head.add(cap, pk);
  const bd = sph(.07, '#e3a530', 1, 1, .4); at(bd, .2, 1.15, .35); g.add(bd); const mo = box(.3, .05, .04, '#2a1a10'); at(mo, 0, -.1, .38); U.head.add(mo); return g; }
function Coach(col) { const g = new THREE.Group(); g.add(at(box(7, 2.5, 2.4, col), 0, 1.95, 0), at(box(7.1, .35, 2.5, '#2a2a30'), 0, .6, 0), at(box(7.1, .2, 2.5, '#d9d9df'), 0, 3.25, 0));
  for (let i = -2; i <= 2; i++) g.add(at(box(.9, .8, .06, '#bfe3ff'), i * 1.3, 2.3, 1.22)); [-2.4, 2.4].forEach(x => [-1.2, 1.2].forEach(z => { const w = cyl(.4, .4, .2, '#1b1b1f', 16); w.rotation.x = Math.PI / 2; at(w, x, .4, z); g.add(w); })); return g; }
function stationSet() {
  scene.background = skyTex([[0, '#78b4e8'], [0.55, '#f6dcae'], [1, '#f9e9c6']]); scene.fog = new THREE.Fog(C('#f6dcae'), 30, 90); lights('#cfe3ff', '#d9b078', '#fff1d0', [6, 14, 9], 1.15);
  const gr = mk(new THREE.PlaneGeometry(240, 240), '#b49a78', .95, false); gr.rotation.x = -Math.PI / 2; gr.position.y = -.05; scene.add(gr);
  scene.add(at(box(80, .4, 8, '#cfc7b8'), 0, -.15, 1.5)); scene.add(at(box(80, .04, .25, '#f2c230'), 0, .06, -1.9));
  [-2.5, -3.9].forEach(z => scene.add(at(box(90, .1, .12, '#6a6a72'), 0, .05, z - 2.2))); for (let i = -22; i < 23; i++) scene.add(at(box(.3, .08, 2.2, '#5a3a22'), i * 1.9, 0, -5.4));
  const tr = new THREE.Group(); ['#2f6fb0', '#b0402f', '#2f6fb0'].forEach((c, i) => tr.add(at(Coach(c), (i - 1) * 7.3, 0, 0))); at(tr, 0, 0, -5.4); scene.add(tr);
  scene.add(at(box(40, .2, 5, '#a8483a'), 0, 4.4, 2.2)); [-12, -4, 4, 12].forEach(x => scene.add(at(cyl(.15, .15, 4.3, '#4a4a52', 10), x, 2.1, 4.4)));
  const sg = signBoard('JUNGLE JUNCTION', '#1f4f8f', '#ffe08a', 5.4, 1.35); at(sg, 0, 3.4, 4.3); scene.add(sg);
  const ck = new THREE.Group(); const fc = cyl(.6, .6, .12, '#fff6e0', 32); fc.rotation.x = Math.PI / 2; const hh = box(.06, .4, .05, '#222'); at(hh, 0, .18, .08); const hm = box(.05, .3, .05, '#222'); hm.rotation.z = 1.6; at(hm, .12, 0, .08); ck.add(fc, hh, hm); at(ck, 4.3, 3.45, 4.3); scene.add(ck);
  [[-6, 4.8], [7, 4.9]].forEach(([x, z]) => { scene.add(at(box(2, .12, .6, '#7a4f2a'), x, .6, z - 2.2 + 3.2), at(box(2, .5, .1, '#7a4f2a'), x, .95, z - 2.5 + 3.2)); });
  [[-16, -20, 3], [14, -22, 3.4], [30, -18, 2.6]].forEach(([x, z, r]) => scene.add(at(Tree(r), x, 0, z)));
  return { train: tr }; }
"""
BODY = {}
BODY[1] = r"""
const D = window.DURATION; const ST = stationSet(); const B = TTE(); at(B, 1.4, 0, 0.8); face(B, -.7); scene.add(B);
const G = Gilli(); G.scale.setScalar(.95); at(G, -1.0, 0, 1.2); face(G, .7); scene.add(G); const bag = box(.35, .4, .22, '#c8422f'); G.userData.head.parent.add(bag); at(bag, .3, .9, -.3);
const tk = box(.3, .02, .2, '#f4f1e0'); scene.add(tk); const dst = dust(8, 4);
function frame(t) {
  const u = t / D; const b = B.userData, g = G.userData; b.talk(talking('M', t));
  ST.train.position.x = lerp(-70, 0, easeOut(u * 1.8)); dst.forEach((m, i) => { m.visible = u < .5; m.position.set(ST.train.position.x + 4 + i * .5, .3 + (i % 3) * .2, -7); m.scale.setScalar(.4); });
  const pt = sstep(.45, .6, u); b.armR.rotation.x = -1.4 * pt; b.armR.rotation.z = .3 + Math.sin(t * 10) * .12 * pt; b.head.rotation.y = Math.sin(t * 6) * .12 * pt; B.position.y = Math.abs(Math.sin(t * 9)) * .05 * pt;
  g.head.rotation.x = .25 * pt; g.talk(0); G.position.y = Math.abs(Math.sin(t * 4)) * .02; g.tail.rotation.z = Math.sin(t * 2) * .2; walk(G, t, .8, .35 * (1 - pt));
  tk.position.set(.9, 2.3, 1.3); tk.visible = u > .4; tk.rotation.y = t * 2;
  camKeys(t, KS([[0, [-9, 4, 16], [0, 2, 0], 42], [.4, [-1.5, 2.8, 12], [.2, 1.8, 1], 40], [.7, [1.0, 2.4, 9.6], [.2, 2.0, 1], 40], [1, [1.9, 2.6, 6.8], [1.4, 2.5, .8], 36]]));
}
"""
BODY[2] = r"""
const D = window.DURATION; const ST = stationSet(); const B = TTE(); at(B, 1.4, 0, 0.6); face(B, -.7); scene.add(B);
const G = Gilli(); G.scale.setScalar(.95); at(G, -1.0, 0, 1.3); face(G, .7); scene.add(G); const sw = sweat(6);
const coin = []; for (let i = 0; i < 3; i++) { const c = cyl(.08, .08, .02, '#d8d8e0', 14); c.rotation.x = Math.PI / 2; scene.add(c); coin.push(c); }
function frame(t) {
  const u = t / D; const b = B.userData, g = G.userData; b.talk(talking('M', t)); g.talk(talking('G', t));
  g.head.rotation.x = .3 + Math.sin(t * 3) * .05; g.armR.rotation.x = -1.2; g.armR.rotation.z = .5; g.armL.rotation.z = -.4; G.position.y = Math.abs(Math.sin(t * 5)) * .02 * (u < .5 ? 1 : 0); g.tail.rotation.z = Math.sin(t * 2) * .12;
  coin.forEach((c, i) => { c.position.set(-.5 + i * .06, 1.35 + i * .03, 1.9); c.rotation.z = t; c.visible = u < .5; });
  const sh = sstep(.55, .7, u); b.armR.rotation.x = -1.3 * sh; b.armR.rotation.z = .3 + Math.sin(t * 9) * .15 * sh; b.head.rotation.y = Math.sin(t * 7) * .15 * sh; B.position.y = Math.abs(Math.sin(t * 8)) * .05 * sh; B.scale.setScalar(1 + .04 * sh);
  sw.forEach((q, i) => { const k = (t * 1.3 + i / 6) % 1; q.visible = true; q.position.set(-1.0 + (i % 2 ? .3 : -.3), 2.0 - k * .6, 2.0); });
  camKeys(t, KS([[0, [-2.4, 1.6, 8.6], [-.9, 1.3, 1.2], 38], [.4, [-1.0, 1.2, 6.2], [-1.0, 1.3, 1.3], 34], [.52, [1.9, 1.8, 7.0], [1.4, 2.3, .6], 36], [.82, [1.7, 1.6, 6.2], [1.4, 2.4, .6], 36], [1, [.3, 2.2, 10.6], [.3, 1.9, 1], 40]]));
}
"""
BODY[3] = r"""
const D = window.DURATION; const ST = stationSet(); const B = TTE(); at(B, 1.5, 0, 0.5); face(B, -.7); scene.add(B);
const G = Gilli(); G.scale.setScalar(.95); at(G, -1.3, 0, 0.9); face(G, .7); scene.add(G); const SH = Lion(); scene.add(SH); const dst = dust(12, 6); const sw = sweat(8);
function frame(t) {
  const u = t / D; const b = B.userData, g = G.userData, s = SH.userData; b.talk(talking('M', t)); s.talk(talking('S', t)); g.talk(0);
  const w = sstep(.02, .3, u); const sx = lerp(9, 0.1, w); SH.position.set(sx, 0, 2.2); face(SH, -1.3); walk(SH, t, .55, .45 * (u < .3 ? 1 : 0)); s.armR.rotation.z = .12; s.armL.rotation.z = -.12;
  dst.forEach((m, i) => { m.visible = u < .32; m.position.set(sx + 1 + i * .5, .3 + (i % 3) * .2, 2.2); m.scale.setScalar(.4 + (i % 3) * .1); });
  const st = sstep(.36, .5, u); SH.rotation.y = lerp(-1.3, .35, st);
  const sk = sstep(.5, .9, u); B.scale.setScalar(lerp(1, .88, sk)); b.head.rotation.x = .25 * sk; b.armR.rotation.x = -1.3 * (1 - sstep(.3, .5, u)); b.head.rotation.y = Math.sin(t * 8) * .1 * sstep(.6, .7, u) * (1 - sk * .5);
  s.armR.rotation.x = -.9 * sstep(.55, .7, u) * (1 - sstep(.75, .85, u)); sw.forEach((q, i) => { const k = (t * 1.5 + i / 8) % 1; q.visible = u > .55; q.position.set(1.5 + (i % 2 ? .4 : -.4), 2.9 - k * .8, 1.0); });
  g.tail.rotation.z = Math.sin(t * 2) * .12 + sstep(.5, .6, u) * Math.sin(t * 8) * .3; G.position.y = Math.abs(Math.sin(t * 6)) * .03 * sstep(.6, .9, u);
  camKeys(t, KS([[0, [-1.5, 1.4, 11], [1.5, 2.0, 1.5], 40], [.2, [1.0, 1.2, 9.0], [1.0, 2.0, 1.5], 40], [.34, [.2, 1.4, 8.0], [.1, 2.4, 2.2], 36], [.5, [.2, 1.6, 11.5], [.2, 2.2, 1.2], 42], [.8, [.4, 1.4, 8.6], [.6, 2.4, 1.2], 38], [1, [1.6, 2.0, 8.0], [1.5, 2.2, .6], 36]]));
}
"""
BODY[4] = r"""
const D = window.DURATION; const ST = stationSet(); const B = TTE(); at(B, 1.5, 0, 0.5); face(B, -.7); scene.add(B);
const G = Gilli(); G.scale.setScalar(.95); at(G, -1.3, 0, 0.9); face(G, .7); scene.add(G); const SH = Lion(); at(SH, 0.1, 0, 2.2); face(SH, .35); scene.add(SH);
const nts = []; for (let i = 0; i < 30; i++) { const n = Note(); n.visible = false; n.castShadow = false; scene.add(n); nts.push(n); } const sw = sweat(8);
function frame(t) {
  const u = t / D; const b = B.userData, g = G.userData, s = SH.userData; b.talk(talking('M', t)); s.talk(talking('S', t));
  const sk = sstep(.1, .3, u); b.armR.rotation.x = -.6 + Math.sin(t * 5) * .4 * sk * (1 - sstep(.45, .5, u)); b.armL.rotation.x = -.6 + Math.cos(t * 5) * .4 * sk * (1 - sstep(.45, .5, u)); b.head.rotation.x = .2 + Math.sin(t * 7) * .06; B.scale.setScalar(1.0 - .1 * sk);
  s.armR.rotation.x = -1.3 + Math.sin(t * 4) * .25 * (u < .4 ? 1 : 0); s.armR.rotation.z = .3; SH.position.y = Math.sin(t * 2) * .01;
  const fl = sstep(.5, .9, u); nts.forEach((n, i) => { const k = clamp((fl * 1.4 - i * .03)); n.visible = k > 0 && k < 1; const x = lerp(1.3, -1.2 + (i % 5) * .1, k), z = lerp(.9, 1.5, k); n.position.set(x, 1.9 + Math.sin(k * 3.14) * 1.1 - k * .8, z); n.rotation.set(k * 6 + i, k * 4, k * 3); });
  g.armL.rotation.x = -1.2 * sstep(.8, .95, u); g.armR.rotation.x = -1.2 * sstep(.8, .95, u); g.head.rotation.x = .2 * (1 - sstep(.7, .9, u)); G.position.y = Math.abs(Math.sin(t * 7)) * .12 * sstep(.88, .96, u); g.tail.rotation.z = Math.sin(t * 8) * .3 * sstep(.8, .9, u);
  sw.forEach((q, i) => { const k = (t * 1.5 + i / 8) % 1; q.visible = u > .1; q.position.set(1.5 + (i % 2 ? .4 : -.4), 2.7 - k * .8, 1.0); });
  camKeys(t, KS([[0, [.3, 1.8, 11], [.2, 2.0, 1.2], 40], [.2, [1.8, 1.8, 7.0], [1.5, 2.1, .6], 36], [.45, [1.2, 1.6, 6.6], [1.4, 2.0, .6], 36], [.75, [-.2, 2.0, 10], [-.4, 2.0, 1.2], 40], [1, [-1.4, 1.4, 6.4], [-1.3, 1.6, 1.0], 34]]));
}
"""
BODY[5] = r"""
const D = window.DURATION; const ST = stationSet(); const B = TTE(); at(B, 1.5, 0, 0.5); face(B, -.7); scene.add(B);
const G = Gilli(); G.scale.setScalar(.95); at(G, -1.3, 0, 0.9); face(G, .6); scene.add(G); const SH = Lion(); at(SH, 0.1, 0, 2.2); face(SH, .35); scene.add(SH);
const bag = box(.35, .4, .22, '#c8422f'); scene.add(bag); const smk = []; for (let i = 0; i < 8; i++) { const s = sph(.4, '#f2f2f2', 1, 1, 1, 1); s.castShadow = false; scene.add(s); smk.push(s); }
function frame(t) {
  const u = t / D; const b = B.userData, g = G.userData, s = SH.userData; s.talk(talking('S', t)); g.talk(talking('G', t));
  const run = sstep(.3, .62, u); G.position.set(lerp(-1.3, -2.6, run), Math.abs(Math.sin(t * 12)) * .12 * run * (run < 1 ? 1 : 0), lerp(.9, -1.9, run)); face(G, lerp(.6, Math.PI, sstep(.28, .4, u))); G.scale.setScalar(.95 * (1 - sstep(.9, 1.0, u)) + .001); walk(G, t, 2.2, .7 * (run > 0 && run < 1 ? 1 : 0));
  const wv = sstep(.62, .7, u); g.armR.rotation.z = 2.4 * wv; g.armR.rotation.x = Math.sin(t * 9) * .3 * wv; G.visible = true; bag.position.set(G.position.x - .3, 1.2, G.position.z - .25); bag.visible = true;
  s.armR.rotation.x = -1.2 * sstep(.05, .15, u) * (1 - sstep(.3, .4, u)); s.armR.rotation.z = .3; SH.position.y = Math.sin(t * 2) * .01;
  const bow = sstep(.7, .85, u); b.head.rotation.x = .5 * bow; b.armR.rotation.x = -1.2 * bow; b.armR.rotation.z = .6 * bow; B.rotation.x = .2 * bow;
  const dep = sstep(.62, 1.0, u); ST.train.position.x = lerp(0, 55, dep * dep);
  smk.forEach((m, i) => { const k = (t * .6 + i / 8) % 1; m.visible = dep > .02; m.position.set(ST.train.position.x - 4 + i * .2, 3.8 + k * 2.5, -9); m.scale.setScalar(.5 + k); m.material.transparent = true; m.material.opacity = (1 - k) * .6; });
  camKeys(t, KS([[0, [-.2, 2.0, 9.5], [0, 2.2, 1], 38], [.3, [.4, 2.4, 10.6], [-.2, 2.0, 0], 40], [.6, [-1.4, 2.2, 7.0], [-2.0, 1.6, -1.2], 40], [.85, [0, 3.6, 14], [0, 2.0, 0], 40], [1, [0, 5.2, 19], [0, 2.0, 0], 40]]));
}
"""
for n, (a, b) in enumerate(GROUPS, 1):
    t0 = 0.0 if n == 1 else S[a]["t0"] - 0.15
    t1 = (S[GROUPS[n][0]]["t0"] - 0.15) if n < len(GROUPS) else vo["total"]
    lines = [[round(S[i]["t0"] - t0, 3), round(S[i]["t1"] - t0, 3), S[i]["who"]] for i in range(a, b + 1)]
    html = f"""<!doctype html><html><head><meta charset="utf-8"><title>station {n}</title></head><body>
<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script><script>
window.DURATION = {t1 - t0:.3f}; const LINES = {json.dumps(lines)};
{lib}
{EXTRA}
{BODY[n]}
window.seek(0);
</script></body></html>"""
    open(f"{out}/jscene{n}.html", "w").write(html); print(n, round(t0, 2), round(t1 - t0, 2))
