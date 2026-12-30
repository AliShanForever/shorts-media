"""Jungle Ka Boss 'Mela' (jhoola ticket) episode: 5 director scenes (clay look). usage: jungle_mela_scenes.py vo.json outdir"""
import json, sys, os
vo = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
lib = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "clay_lib.js")).read()
S = vo["sents"]; GROUPS = [(0, 3), (4, 4), (5, 6), (7, 9), (10, 11)]
EXTRA = r"""
function KS(K) { return K.map(k => [k[0] * D, k[1], k[2], k[3]]); }
function F(i, o = 0) { return clamp((LINES[i][0] + o) / D, 0, 1); }
function E(i, o = 0) { return clamp((LINES[i][1] + o) / D, 0, 1); }
function camKeys(t, K) { let a = K[0], b = K[K.length - 1]; for (let i = 0; i < K.length - 1; i++) if (t >= K[i][0] && t < K[i + 1][0]) { a = K[i]; b = K[i + 1]; break; }
  const k = t <= K[0][0] ? 0 : (t >= K[K.length - 1][0] ? 1 : sstep(a[0], b[0], t)); const L = (p, q) => p.map((v, i) => lerp(v, q[i], k));
  setCam(L(a[1], b[1]), L(a[2], b[2]), lerp(a[3] || 36, b[3] || 36, k)); }
function face(c, ang) { c.rotation.y = ang; }
function labelTex(txt, bg, fg) { const c = document.createElement('canvas'); c.width = 1024; c.height = 256; const g = c.getContext('2d'); g.fillStyle = bg; g.fillRect(0, 0, 1024, 256); g.strokeStyle = fg; g.lineWidth = 10; g.strokeRect(12, 12, 1000, 232);
  g.fillStyle = fg; g.font = 'bold 118px sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, 512, 136); const t = new THREE.CanvasTexture(c); t.encoding = THREE.sRGBEncoding; return t; }
function signBoard(txt, bg, fg, w, h) { return new THREE.Mesh(new THREE.BoxGeometry(w, h, .1), [0, 1, 2, 3, 4, 5].map(i => new THREE.MeshBasicMaterial(i === 4 ? { map: labelTex(txt, bg, fg) } : { color: C('#2b1a10') }))); }

function Oont() { // Oont Seth: camel ticket-master, orange turban, hump, gold waistcoat
  const g = Critter({ col: '#c9a15a', kind: 'round', cloth: '#b5524a', s: 1.25 }); const U = g.userData;
  const hump = sph(.34, '#c9a15a', 1, 1.1, 1); at(hump, 0, 1.3, -.42); g.add(hump); const hump2 = sph(.3, '#bd9650', 1, 1.1, 1); at(hump2, 0, 1.55, -.5); g.add(hump2);
  U.head.add(at(sph(.2, '#c9a15a', 1.2, .9, 1.3), 0, -.1, .36)); const tb = sph(.4, '#f08a1e', 1.05, .7, 1.05); at(tb, 0, .3, 0); U.head.add(tb); U.head.add(at(sph(.1, '#e3a530'), 0, .45, .3));
  const ticket = box(.35, .02, .2, '#fff3c0'); at(ticket, 0, -.5, .1); U.armR.add(ticket); U.ticket = ticket; return g; }
function Bunty() { const g = Critter({ col: '#efe9de', kind: 'long', cloth: '#d0453b', s: .68 }); const U = g.userData; const n = box(.3, .02, .16, '#6fbf6a'); at(n, 0, -.5, .1); U.armR.add(n); U.note = n; return g; }
function Wheel(cx, cy, cz, R) {
  const W = new THREE.Group(); at(W, cx, cy, cz); scene.add(W);
  const rim = mk(new THREE.TorusGeometry(R, .12, 8, 48), '#d0453b', .5); W.add(rim); const rim2 = mk(new THREE.TorusGeometry(R * .55, .08, 8, 36), '#e3a530', .5); W.add(rim2);
  const spokes = new THREE.Group(); for (let i = 0; i < 8; i++) { const s = box(.1, R * 2, .08, '#f4f1ea'); s.rotation.z = i * Math.PI / 8; spokes.add(s); } W.add(spokes);
  W.add(at(cyl(.35, .35, .5, '#2b1a10', 16), 0, 0, 0).rotateX(Math.PI / 2));
  [-1, 1].forEach(sd => { const l = box(.3, cy + .4, .3, '#5a3a1e'); l.rotation.z = sd * .22; at(l, cx + sd * 1.0 - cx, -cy / 2 + .2, 0); W.add(l); });
  const cabs = []; for (let i = 0; i < 8; i++) { const c = new THREE.Group(); const body = box(1.3, .8, 1.0, ['#e3a530', '#2f8fc9', '#d0453b', '#58b36a'][i % 4]); at(body, 0, -.45, 0); const roof = mk(new THREE.ConeGeometry(.95, .45, 4), '#f4f1ea', .6); roof.rotation.y = Math.PI / 4; at(roof, 0, .2, 0); c.add(body, roof, at(box(.06, .7, .06, '#222'), 0, .45, 0)); scene.add(c); cabs.push(c); }
  return { W, cabs, spokes, R, cx, cy, cz, setAng(a) { cabs.forEach((c, i) => { const q = a + i * Math.PI / 4; c.position.set(cx + R * Math.sin(q), cy + R * Math.cos(q) - .5, cz + .1); }); spokes.rotation.z = -a; rim2.rotation.z = -a; } };
}
function melaSet(sunset) {
  scene.background = skyTex(sunset ? [[0, '#ff9a5a'], [.5, '#ffd9a0'], [1, '#fff0cf']] : [[0, '#7fb3e6'], [.55, '#f3d9a4'], [1, '#f7e3b8']]); scene.fog = new THREE.Fog(C('#f3dfb4'), 30, 90); lights('#cfe3ff', '#d9b078', '#fff1d0', [6, 14, 9], 1.15);
  const gr = mk(new THREE.PlaneGeometry(240, 240), '#d8b077', .95, false); gr.rotation.x = -Math.PI / 2; scene.add(gr);
  [[-13, -8, '#d0453b'], [-8, -14, '#2f8fc9'], [13, -10, '#58b36a'], [9, -16, '#e3a530']].forEach(([x, z, c]) => { const t = mk(new THREE.ConeGeometry(2.6, 2.4, 6), c, .7); at(t, x, 3.4, z); scene.add(t); scene.add(at(box(4.6, 2.2, 4.6, '#f4f1ea'), x, 1.1, z)); });
  [[-7, -3, 1.2], [11, -4, 1.4], [-12, -6, 1.3]].forEach(([x, z, s]) => scene.add(at(Tree(s), x, 0, z)));
  const booth = box(3.2, 1.1, .9, '#8a5a2e'); at(booth, 0, .55, -.9); scene.add(booth); [-1.5, 1.5].forEach(x => scene.add(at(box(.16, 2.6, .16, '#5a3a1e'), x, 1.3, -1.25))); scene.add(at(box(3.4, .12, 1.2, '#d0453b'), 0, 2.65, -1.0));
  const sign = signBoard('JHOOLA 200', '#b3261e', '#ffffff', 2.6, .8); at(sign, -2.6, 2.4, -.8); scene.add(sign);
  const flags = []; for (let i = 0; i < 14; i++) { const f = mk(new THREE.ConeGeometry(.2, .45, 3), ['#ff6a5a', '#ffd24a', '#6ad0ff', '#7bd66a'][i % 4], .6, false); f.rotation.z = Math.PI; at(f, -8 + i * 1.25, 4.7 - Math.sin(i / 13 * Math.PI) * .6, 2.5); scene.add(f); flags.push(f); }
  return { sign, flags, booth };
}
function confetti(n, seed) { const c = []; const cr = mulberry32(seed); for (let i = 0; i < n; i++) { const b = box(.1, .02, .06, ['#ffd24a', '#ff6a5a', '#6ad0ff', '#ffffff', '#7bd66a'][i % 5]); b.castShadow = false; b.userData = { x: -4 + cr() * 12, z: -1 + cr() * 5, s: .6 + cr(), p: cr() * 8 }; b.visible = false; scene.add(b); c.push(b); } return c; }
function rain(c, t, t0) { c.forEach((b, i) => { const u = b.userData; b.visible = t > t0; const y = 8 - ((t - t0) * 1.6 * u.s + u.p) % 8; b.position.set(u.x + Math.sin(t * 3 + u.p) * .5, Math.max(.25, y), u.z); b.rotation.set(t * 4 + i, t * 3, 0); }); }
"""
BODY = {}
BODY[1] = r"""
const D = window.DURATION; const ST = melaSet(); const WH = Wheel(5.2, 4.4, -5, 3.2); const OT = Oont(); at(OT, 0, 0, -1.6); scene.add(OT);
const K = Bunty(); at(K, -1.2, 0, .8); face(K, .5); scene.add(K); const sw = sweat(6);
function frame(t) {
  WH.setAng(t * .5); const o = OT.userData, k = K.userData; o.talk(talking('O', t)); k.talk(talking('B', t));
  const p1 = sstep(LINES[1][0], LINES[1][0] + .3, t) * (1 - sstep(LINES[1][1], LINES[1][1] + .3, t)); o.armR.rotation.x = -1.3 * p1; o.armR.rotation.z = Math.sin(t * 9) * .1 * p1; o.head.rotation.x = .1 * p1;
  const p3 = sstep(LINES[3][0], LINES[3][0] + .3, t); o.armR.rotation.x += -1.0 * p3; o.armL.rotation.x = -.9 * p3; OT.position.y = Math.abs(Math.sin(t * 9)) * .05 * p3;
  k.head.rotation.x = .25; k.armR.rotation.x = -1.0 * sstep(LINES[2][0], LINES[2][0] + .3, t); K.position.y = Math.abs(Math.sin(t * 5)) * .03; ST.flags.forEach((f, i) => f.rotation.x = Math.sin(t * 3 + i) * .2);
  sw.forEach((q, i) => { const kk = (t * 1.3 + i / 6) % 1; q.visible = t > LINES[2][0]; q.position.set(-1.2 + (i % 2 ? .3 : -.3), 2.2 - kk * .7, 1.0); });
  camKeys(t, KS([[0, [-6, 3.5, 14], [1.5, 3, -1], 40], [F(0, 2.5), [-1.0, 2.6, 8.8], [0, 1.7, -1], 36], [F(1, -.1), [1.6, 2.5, 4.6], [0, 1.9, -1.5], 30], [F(2, -.1), [-2.8, 1.8, 4.4], [-1.2, 1.5, .8], 30], [F(3, -.1), [1.8, 2.6, 4.2], [0, 2.0, -1.5], 30], [1, [1.0, 2.4, 4.8], [0, 2.0, -1.5], 30]]));
}
"""
BODY[2] = r"""
const D = window.DURATION; const ST = melaSet(); const WH = Wheel(5.2, 4.4, -5, 3.2); const OT = Oont(); at(OT, 0, 0, -1.6); scene.add(OT); const K = Bunty(); at(K, -1.2, 0, .8); face(K, .5); scene.add(K);
const SH = Lion(); scene.add(SH); const dst = dust(12, 6);
function frame(t) {
  WH.setAng(t * .5); const s = SH.userData; const w = sstep(.05, D - .4, t); SH.position.set(lerp(-9, -3.2, w), 0, 1.6); face(SH, lerp(1.4, .5, sstep(D - 1.4, D - .5, t))); walk(SH, t, .55, .45 * (1 - sstep(D - 1.2, D - .5, t))); s.armL.rotation.z = -.12;
  dst.forEach((m, i) => { m.visible = w < .98; m.position.set(SH.position.x - 1 - i * .4, .3 + (i % 3) * .2, 1.6); m.scale.setScalar(.4 + (i % 3) * .1); }); OT.userData.talk(0); K.userData.head.rotation.y = -.5 * w; K.userData.talk(0);
  camKeys(t, KS([[0, [-8, 1.6, 10], [-5, 1.8, 1.6], 40], [.55, [-4.2, 1.5, 7.0], [-3.2, 2.0, 1.6], 34], [1, [-2.6, 2.4, 6.0], [-3.0, 2.2, 1.6], 32]]));
}
"""
BODY[3] = r"""
const D = window.DURATION; const ST = melaSet(); const WH = Wheel(5.2, 4.4, -5, 3.2); const OT = Oont(); at(OT, 0, 0, -1.6); scene.add(OT); const K = Bunty(); at(K, -1.2, 0, .9); face(K, .5); scene.add(K);
const SH = Lion(); at(SH, -2.4, 0, 1.4); face(SH, .55); scene.add(SH); const cn = grp(); const coins = []; for (let i = 0; i < 4; i++) { const c = cyl(.12, .12, .03, '#e3a530', 24); c.visible = false; scene.add(c); coins.push(c); }
function frame(t) {
  WH.setAng(t * .5); const o = OT.userData, s = SH.userData, k = K.userData; s.talk(talking('S', t)); o.talk(talking('O', t)); k.talk(0);
  s.armR.rotation.x = -1.2 * sstep(LINES[0][0] + .3, LINES[0][0] + .7, t) * (1 - sstep(LINES[0][1], LINES[0][1] + .3, t)); s.armR.rotation.z = -.3; SH.position.y = Math.sin(t * 2) * .01;
  const q = sstep(LINES[1][0], LINES[1][0] + .4, t); o.armR.rotation.x = -1.2 * q; o.armL.rotation.x = -.6 * q; o.head.rotation.x = -.1 * q; OT.position.y = Math.abs(Math.sin(t * 7)) * .05 * q;
  coins.forEach((c, i) => { const u = clamp((t - LINES[1][0] - .2 - i * .18) / .7); c.visible = u > 0 && u < 1; c.position.set(lerp(-2.0, -.3, u), 1.5 + Math.sin(u * 3.14) * 1.0, lerp(1.2, -1.2, u)); c.rotation.x = t * 12; });
  k.head.rotation.x = .1; k.armR.rotation.x = -.4; K.position.y = Math.abs(Math.sin(t * 6)) * .04;
  camKeys(t, KS([[0, [-1.2, 2.6, 6.8], [-2.0, 1.9, 1.4], 32], [F(0, 1.8), [-.6, 2.6, 7.4], [-1.2, 1.9, 0], 34], [F(1, -.1), [.6, 2.4, 4.6], [-.3, 2.0, -1.3], 30], [1, [-.4, 2.4, 5.8], [-1.2, 1.8, 0], 34]]));
}
"""
BODY[4] = r"""
const D = window.DURATION; const ST = melaSet(); const WH = Wheel(5.2, 4.4, -5, 3.2); const OT = Oont(); at(OT, 2.0, 0, 1.0); face(OT, -.4); scene.add(OT);
const SH = Lion(); SH.scale.setScalar(.42); at(SH, -.25, -.85, .05); WH.cabs[0].add(SH); const K = Bunty(); K.scale.setScalar(.5); at(K, .3, -.85, .05); WH.cabs[0].add(K);
const tS = LINES[0][0] + 2.4, tR = LINES[2][1] + .4; const k2 = 2, w1 = Math.PI * 2 * k2 / tS; const sw = sweat(8);
function ang(t) { if (t < tS) return w1 * t * (1 - .0 * t); if (t < tR) return Math.PI * 2 * k2 + Math.sin(t * 40) * .008 * Math.exp(-(t - tS) * 1.2); return Math.PI * 2 * k2 + (t - tR) * .6 * sstep(tR, tR + .6, t) + .0; }
function frame(t) {
  WH.setAng(ang(t)); const o = OT.userData, s = SH.userData, k = K.userData; s.talk(talking('S', t)); o.talk(talking('O', t)); k.talk(0);
  const st = sstep(tS, tS + .2, t); const pan = sstep(LINES[2][0], LINES[2][0] + .3, t);
  o.armL.rotation.x = -2.4 * st * (1 - pan); o.armR.rotation.x = -2.4 * st * (1 - pan); OT.position.y = Math.abs(Math.sin(t * 11)) * .1 * st * (1 - pan); OT.rotation.z = Math.sin(t * 13) * .08 * st * (1 - pan); o.head.rotation.x = -.4 * st;
  o.armR.rotation.x += -1.4 * pan; o.head.rotation.x += .5 * pan; s.armR.rotation.x = -1.1 * sstep(LINES[1][0], LINES[1][0] + .3, t) * (1 - sstep(LINES[1][1], LINES[1][1] + .3, t)); k.armL.rotation.z = -1.5 * st; k.armR.rotation.x = -2.2 * st; K.position.y = -.85 + Math.abs(Math.sin(t * 8)) * .05 * st;
  sw.forEach((q, i) => { const kk = (t * 1.5 + i / 8) % 1; q.visible = t > tS && t < tR; q.position.set(2.0 + (i % 2 ? .4 : -.4), 3.1 - kk * .8, 1.2); });
  camKeys(t, KS([[0, [1.5, 3.0, 10], [4.2, 4.0, -4], 40], [clamp((tS - .6) / D), [3.4, 5.4, 6.2], [5.2, 6.6, -5], 36], [clamp((tS + .4) / D), [4.2, 6.4, 3.6], [5.2, 7.2, -5], 30], [clamp((LINES[1][1]) / D), [2.8, 3.0, 8.4], [3.2, 4.4, -2], 40], [clamp((LINES[2][0]) / D), [3.2, 2.6, 6.4], [2.2, 1.6, 1.0], 32], [1, [2.8, 2.6, 6.8], [2.6, 3.2, -1], 34]]));
}
"""
BODY[5] = r"""
const D = window.DURATION; const ST = melaSet(true); const WH = Wheel(5.2, 4.4, -5, 3.2); const OT = Oont(); at(OT, 1.0, 0, 1.4); face(OT, -.3); scene.add(OT);
ST.sign.visible = false; const sign2 = signBoard('BACHCHE MUFT', '#1d6a3a', '#ffffff', 2.8, .8); at(sign2, -2.6, 2.4, -.8); scene.add(sign2);
const SH = Lion(); at(SH, -1.2, 0, 1.6); face(SH, .45); scene.add(SH); const kids = []; for (let i = 1; i < 8; i++) { const c = Critter({ col: ['#d9822b', '#efe9de', '#8d6e63', '#b08a5a'][i % 4], kind: ['round', 'long', 'horn'][i % 3], cloth: ['#e8c34a', '#4a7fb5', '#6aa84f', '#b5524a'][i % 4], s: .22 }); at(c, 0, -.85, .05); WH.cabs[i].add(c); kids.push(c); }
const cf = confetti(60, 11); const tK = LINES[0][0] + .2;
function frame(t) {
  WH.setAng(.6 * t + Math.PI * 4); const o = OT.userData, s = SH.userData; o.talk(0); s.talk(talking('S', t)); ST.flags.forEach((f, i) => f.rotation.x = Math.sin(t * 3 + i) * .2);
  kids.forEach((c, i) => { c.userData.armL.rotation.z = -2.4; c.userData.armR.rotation.z = 2.4; c.position.y = -.85 + Math.abs(Math.sin(t * 6 + i)) * .08; c.userData.talk(.8); });
  o.armL.rotation.x = -.5 + Math.sin(t * 8) * .2; o.armR.rotation.x = -.6 + Math.sin(t * 8 + 1) * .2; OT.position.y = Math.abs(Math.sin(t * 5)) * .06; o.head.rotation.x = .1;
  s.armR.rotation.x = -.9 * sstep(LINES[1][0], LINES[1][0] + .3, t); rain(cf, t, tK);
  camKeys(t, KS([[0, [-1.0, 2.2, 8.2], [-1.0, 1.6, 1.6], 34], [F(0, 1.5), [2.4, 3.4, 12.5], [4.0, 3.6, -3], 40], [F(1, -.1), [1.4, 3.0, 11.5], [3.0, 3.2, -2], 40], [1, [1.0, 3.6, 17.5], [3.4, 3.6, -3], 42]]));
}
"""
for n, (a, b) in enumerate(GROUPS, 1):
    t0 = 0.0 if n == 1 else S[a]["t0"] - 0.15
    t1 = (S[GROUPS[n][0]]["t0"] - 0.15) if n < len(GROUPS) else vo["total"]
    lines = [[round(S[i]["t0"] - t0, 3), round(S[i]["t1"] - t0, 3), S[i]["who"]] for i in range(a, b + 1)]
    html = f"""<!doctype html><html><head><meta charset="utf-8"><title>mela {n}</title></head><body>
<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script><script>
window.DURATION = {t1 - t0:.3f}; const LINES = {json.dumps(lines)};
{lib}
{EXTRA}
{BODY[n]}
window.seek(0);
</script></body></html>"""
    open(f"{out}/mscene{n}.html", "w").write(html); print(n, round(t0, 2), round(t1 - t0, 2))
