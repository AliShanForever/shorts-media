"""Jungle Ka Boss 'Pul' (bridge toll) episode: 5 director scenes (clay look). usage: jungle_pul_scenes.py vo.json outdir"""
import json, sys, os
vo = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
lib = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "clay_lib.js")).read()
S = vo["sents"]; GROUPS = [(0, 2), (3, 5), (6, 7), (8, 9), (10, 11)]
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
function Hyena() { // Lakkadbagghe Thekedar: spotted hyena contractor, yellow helmet, orange vest
  const g = Critter({ col: '#b79a5a', kind: 'round', cloth: '#e8821a', s: 1.15 }); const U = g.userData;
  [[-.18, .2, .3], [.2, .24, .28], [0, .3, .3], [-.3, 0, .22], [.3, -.02, .24]].forEach(([x, y, z]) => U.head.add(at(sph(.05, '#4a3a1c', 1, 1, .6), x, y, z)));
  U.head.add(at(sph(.17, '#5a4a2a', 1.2, .8, .9), 0, -.1, .3));
  const hm = sph(.4, '#f2c21b', 1, .75, 1); at(hm, 0, .25, 0); const brim = cyl(.46, .46, .04, '#f2c21b', 20); at(brim, 0, .17, .08); U.head.add(hm, brim);
  const tail = sph(.12, '#8a6e38', .8, .8, 2.2); at(tail, 0, .85, -.5); g.add(tail); U.tail = tail;
  const ruler = box(.5, .05, .08, '#ffd24a'); at(ruler, 0, -.45, .05); U.armR.add(ruler); return g; }
function Bunty() { const g = Critter({ col: '#efe9de', kind: 'long', cloth: '#d0453b', s: .68 }); const U = g.userData; const n = box(.3, .02, .16, '#6fbf6a'); at(n, 0, -.5, .1); U.armR.add(n); U.note = n; return g; }
function bridgeSet(sunset) {
  scene.background = skyTex(sunset ? [[0, '#ff9a5a'], [.5, '#ffd9a0'], [1, '#fff0cf']] : [[0, '#7fb3e6'], [.55, '#f3d9a4'], [1, '#f7e3b8']]); scene.fog = new THREE.Fog(C('#f3dfb4'), 26, 80); lights('#cfe3ff', '#d9b078', '#fff1d0', [6, 14, 9], 1.15);
  const wr = mk(new THREE.PlaneGeometry(240, 240), '#3f8fb8', .25, false); wr.rotation.x = -Math.PI / 2; wr.position.y = -.6; scene.add(wr);
  [-1, 1].forEach(sd => { const b = box(30, 1.4, 90, '#c9a86a'); at(b, sd * 20.5, -.5, -12); scene.add(b); const gr = box(30, .05, 90, '#7fae4a'); at(gr, sd * 20.5, .2, -12); scene.add(gr); });
  [[-40, -48, 9], [-14, -50, 12], [16, -52, 11], [42, -46, 9]].forEach(([x, z, h]) => { const m = mk(new THREE.ConeGeometry(h * .9, h * 1.6, 7), '#8aa78f', .95, false); at(m, x, h * .7, z); scene.add(m); });
  [[-8, -5, 1.4], [-12, 2, 1.2], [8.5, -5, 1.5], [12, -2, 1.3], [-10, -10, 1.6], [10, -11, 1.7]].forEach(([x, z, s]) => scene.add(at(Tree(s), x, .2, z)));
  const planks = []; for (let i = 0; i < 10; i++) { const p = box(.95, .14, 3.2, i % 2 ? '#8a5a2e' : '#9a6a38'); at(p, -4.5 + i, .1, 0); scene.add(p); planks.push(p); }
  [-1.35, 1.35].forEach(z => scene.add(at(box(10, .22, .3, '#5a3a1e'), 0, -.12, z)));
  for (let i = 0; i < 6; i++) scene.add(at(box(.14, 1.0, .14, '#5a3a1e'), -4.6 + i * 1.84, .65, -1.5)); scene.add(at(box(10, .1, .1, '#6b4423'), 0, 1.1, -1.5));
  const rip = []; const rr = mulberry32(21); for (let i = 0; i < 16; i++) { const r = box(1.4, .02, .1, '#a5d6ea'); r.castShadow = false; r.userData = { x: (rr() - .5) * 24, z: (rr() - .5) * 8 + 3, v: .3 + rr() * .5 }; scene.add(r); rip.push(r); }
  const pole = new THREE.Group(); const pv = new THREE.Group(); at(pv, 0, .9, -1.4); pv.add(at(box(.14, .14, 2.8, '#f4f4f4'), 0, 0, 1.4)); for (let k = 0; k < 4; k++) pv.add(at(box(.15, .15, .35, '#c0301f'), 0, 0, .35 + k * .7)); pole.add(pv, at(box(.3, 1.0, .3, '#5a3a1e'), 0, .5, -1.4)); scene.add(pole);
  const post = box(.16, 3.2, .16, '#5a3a1e'); at(post, 1.9, 1.6, -.9); scene.add(post); const sign = signBoard('TOLL 500', '#b3261e', '#ffffff', 2.2, .95); at(sign, 1.9, 3.3, -.8); scene.add(sign);
  return { planks, rip, pv, sign, wr };
}
function ripples(ST, t) { ST.rip.forEach(r => { const u = r.userData; r.position.set(((u.x + t * u.v * 1.5 + 12) % 24) - 12, -.58, u.z); }); }
function plankFall(ST, k) { [7, 8].forEach((i, j) => { const p = ST.planks[i]; p.position.y = .1 - k * 3.2; p.rotation.z = (j ? -1 : 1) * k * 1.3; p.position.x = -4.5 + i + (j ? .3 : -.3) * k; p.visible = k < .98; }); }
function splash(arr, k, x, z) { arr.forEach((s, i) => { const a = i / arr.length * 6.28; const r = k * (.5 + (i % 3) * .3); s.visible = k > .02 && k < 1; s.position.set(x + Math.cos(a) * r, -.5 + Math.sin(k * 3.14) * (.8 + (i % 4) * .3), z + Math.sin(a) * r * .6); }); }
function mkSplash(n) { const a = []; for (let i = 0; i < n; i++) { const s = sph(.1, '#dff3ff', 1, 1, 1, .2); s.castShadow = false; s.visible = false; scene.add(s); a.push(s); } return a; }
function villagers() { const V = []; [['#8d6e63', 'long', '#4a7fb5', 5.9, 1.2], ['#7a8a4a', 'horn', '#b5524a', 6.8, .4], ['#6e6e78', 'round', '#6aa84f', 7.2, 1.6], ['#b08a5a', 'long', '#8e5fb5', 6.2, 2.2]].forEach(o => { const c = Critter({ col: o[0], kind: o[1], cloth: o[2] }); at(c, o[3], .2, o[4]); face(c, -.6); scene.add(c); V.push(c); }); return V; }
"""
BODY = {}
BODY[1] = r"""
const D = window.DURATION; const ST = bridgeSet(); const HY = Hyena(); at(HY, .9, 0, .5); face(HY, -.65); scene.add(HY);
const K = Bunty(); at(K, -.9, 0, .6); face(K, .55); scene.add(K); const sw = sweat(6);
const coin = cyl(.12, .12, .03, '#e3a530', 24); scene.add(coin);
function frame(t) {
  ripples(ST, t); const h = HY.userData, k = K.userData; ST.pv.rotation.x = 0; h.talk(talking('R', t)); k.talk(talking('K', t));
  const p1 = sstep(LINES[1][0] - .1, LINES[1][0] + .3, t) * (1 - sstep(LINES[2][0] - .2, LINES[2][0], t)); h.armR.rotation.x = -1.4 * p1; h.armR.rotation.z = .3 + Math.sin(t * 10) * .12 * p1; h.head.rotation.y = Math.sin(t * 5) * .12 * p1; HY.position.y = Math.abs(Math.sin(t * 8)) * .05 * p1; h.tail.rotation.x = Math.sin(t * 6) * .3;
  const ct = t * 6; coin.position.set(1.3, 2.7 + Math.abs(Math.sin(ct)) * .6, .6); coin.rotation.x = ct * 2.5;
  h.armL.rotation.z = -.4; k.head.rotation.x = .25; k.armR.rotation.x = -1.0; k.armL.rotation.z = -.2; K.position.y = Math.abs(Math.sin(t * 4)) * .02; sw.forEach((q, i) => { const kk = (t * 1.3 + i / 6) % 1; q.visible = t > LINES[2][0]; q.position.set(-.9 + (i % 2 ? .25 : -.25), 2.0 - kk * .6, 1.0); });
  camKeys(t, KS([[0, [-7, 4.5, 15], [0, 1.2, 0], 42], [F(0, 1.8), [-1.5, 3.0, 11.5], [0, 1.6, .3], 38], [F(1, -.15), [2.4, 2.6, 7.2], [.8, 2.0, .5], 34], [F(2, -.1), [-2.2, 1.8, 6.4], [-.9, 1.5, .6], 34], [1, [-1.4, 1.7, 5.4], [-.9, 1.4, .6], 32]]));
}
"""
BODY[2] = r"""
const D = window.DURATION; const ST = bridgeSet(); const HY = Hyena(); at(HY, .9, 0, .5); face(HY, -.65); scene.add(HY);
const K = Bunty(); at(K, -.7, 0, .6); face(K, .5); scene.add(K); const SH = Lion(); scene.add(SH); const dst = dust(12, 6); const sw = sweat(8);
function frame(t) {
  ripples(ST, t); const h = HY.userData, k = K.userData, s = SH.userData; h.talk(talking('R', t)); s.talk(talking('S', t)); k.talk(0);
  const w = sstep(.02, E(0, -.9), t); SH.position.set(lerp(-9, -2.0, w), 0, 1.5); face(SH, lerp(1.4, .5, sstep(E(0, -1.0), E(0, -.3), t))); walk(SH, t, .55, .45 * (1 - sstep(E(0, -1.0), E(0, -.5), t))); s.armL.rotation.z = -.12; s.armR.rotation.z = .12;
  dst.forEach((m, i) => { m.visible = w < .98; m.position.set(SH.position.x - 1 - i * .4, .3 + (i % 3) * .2, 1.5); m.scale.setScalar(.4 + (i % 3) * .1); });
  const sh = sstep(LINES[0][0] + .3, LINES[0][0] + 1.3, t) * 0 + sstep(LINES[1][0], LINES[1][0] + 1, t);
  h.armR.rotation.x = -1.4 * (1 - sstep(E(0, -.5), E(0, .2), t)) * (t < LINES[0][1] ? 1 : 0); h.head.rotation.x = .12 * sh; h.head.rotation.z = Math.sin(t * 9) * .06 * sh;
  const r5 = sstep(LINES[2][0], LINES[2][0] + .3, t); h.armR.rotation.x += -1.0 * r5; HY.position.y = Math.abs(Math.sin(t * 9)) * .06 * r5; sw.forEach((q, i) => { const kk = (t * 1.5 + i / 8) % 1; q.visible = t > LINES[1][0] + .5; q.position.set(.9 + (i % 2 ? .35 : -.35), 3.0 - kk * .8, 1.1); });
  k.head.rotation.x = .2 * (1 - sh); k.head.rotation.y = -.4 * sh; K.position.y = Math.abs(Math.sin(t * 6)) * .03 * sh;
  s.armR.rotation.x = -.9 * sstep(LINES[1][0], LINES[1][0] + .3, t) * (1 - sstep(LINES[1][1], LINES[1][1] + .3, t));
  camKeys(t, KS([[0, [-7, 1.8, 10], [-5, 2, 1.5], 40], [F(0, 2.0), [-3.4, 1.8, 8.4], [-2.4, 2.2, 1.5], 40], [F(1, -.1), [-.2, 2.6, 5.3], [-1.9, 2.7, 1.5], 30], [F(2, -.1), [2.4, 2.3, 5.4], [.9, 2.0, .5], 30], [1, [1.9, 2.3, 4.6], [.9, 2.2, .5], 28]]));
}
"""
BODY[3] = r"""
const D = window.DURATION; const ST = bridgeSet(); const HY = Hyena(); at(HY, .9, 0, .5); face(HY, 1.0); scene.add(HY);
const K = Bunty(); at(K, -.9, 0, .6); face(K, .5); scene.add(K); const SH = Lion(); at(SH, -2.0, 0, 1.5); face(SH, .6); scene.add(SH); const SP = mkSplash(18); const sw = sweat(8);
const tW0 = LINES[0][0] + 1.2, tW1 = LINES[1][1] - 1.3, tF = LINES[1][1] - .75;
function frame(t) {
  ripples(ST, t); const h = HY.userData, k = K.userData, s = SH.userData; s.talk(talking('S', t)); h.talk(0); k.talk(0);
  s.armR.rotation.x = -1.2 * sstep(LINES[0][0] + .9, LINES[0][0] + 1.3, t) * (1 - sstep(tW1, tW1 + .5, t)); s.armR.rotation.z = -.3; SH.position.y = Math.sin(t * 2) * .01;
  const w = sstep(tW0, tW1, t); const hx = lerp(.9, 3.0, w); const fl = sstep(tF, tF + .55, t); const cr = sstep(tF - 1.0, tF, t);
  HY.position.set(hx, -fl * 1.25 - Math.sin(clamp(fl)*3.14)*0, .5); face(HY, lerp(1.0, 1.35, w) + fl * 1.5); walk(HY, t, .5, .3 * (w < 1 ? 1 : 0) * (1 - fl)); h.armL.rotation.x = -2.2 * fl; h.armR.rotation.x = -2.2 * fl; HY.rotation.z = fl * .4;
  h.head.rotation.x = .2 * sstep(LINES[0][0] + 1, LINES[0][0] + 1.6, t); HY.scale.setScalar(1 - .02 * Math.sin(t * 40) * cr);
  plankFall(ST, fl); [6, 7, 8, 9].forEach(i => { if (i !== 7 && i !== 8) ST.planks[i].rotation.z = Math.sin(t * 40 + i) * .015 * cr * (w > .5 ? 1 : 0); });
  const sp = sstep(tF + .35, tF + 1.1, t); splash(SP, sp, 3.0, .5);
  sw.forEach((q, i) => { const kk = (t * 1.5 + i / 8) % 1; q.visible = t > tW0 && fl < .05; q.position.set(hx + (i % 2 ? .35 : -.35), 3.0 - kk * .8, 1.1); });
  k.head.rotation.y = -.3; k.armL.rotation.z = -.2 + fl * -1.5;
  camKeys(t, KS([[0, [-.4, 2.6, 6.2], [-1.6, 2.6, 1.5], 30], [clamp((tW0 + .6) / D), [1.4, 2.0, 9.4], [1.2, 1.6, .4], 38], [clamp((tW1 + .2) / D), [3.4, 1.8, 6.8], [3.0, 1.3, .4], 32], [clamp((tF - .2) / D), [3.6, 1.2, 5.6], [3.0, .9, .4], 30], [clamp((tF + .5) / D), [3.4, 1.4, 6.8], [3.0, .2, .4], 34], [1, [3.2, 1.8, 7.8], [3.0, .1, .4], 36]]));
}
"""
BODY[4] = r"""
const D = window.DURATION; const ST = bridgeSet(); plankFall(ST, 1); ST.pv.rotation.x = 0; const HY = Hyena(); at(HY, 3.0, -1.25, .5); face(HY, -.4); scene.add(HY);
const K = Bunty(); at(K, -.4, 0, .6); face(K, .5); scene.add(K); const SH = Lion(); at(SH, 1.4, 0, 1.1); face(SH, .7); scene.add(SH);
const ring = mk(new THREE.TorusGeometry(.7, .05, 8, 28), '#e6f6ff', .3, false); ring.rotation.x = Math.PI / 2; at(ring, 3.0, -.57, .5); scene.add(ring);
const kidSign = signBoard('KIDS FREE', '#1d6a3a', '#ffffff', 2.2, .95); at(kidSign, -.2, 3.2, -.8); scene.add(kidSign); const po = grp(); 
function frame(t) {
  ripples(ST, t); const h = HY.userData, k = K.userData, s = SH.userData; s.talk(talking('S', t)); h.talk(0); k.talk(0);
  const fs = sstep(0, .4, t); ST.sign.rotation.z = fs * -1.2 * (1 - sstep(.4, 1.0, t) * 0); ST.sign.position.y = 3.3 - fs * 2.1; ST.sign.position.x = 1.9 + fs * .3;
  s.armR.rotation.x = -1.3 * sstep(.05, .3, t) * (1 - sstep(LINES[1][0], LINES[1][0] + .3, t)); s.armR.rotation.z = -.2; s.armL.rotation.x = -.8 * sstep(LINES[1][0] + .4, LINES[1][0] + .8, t); SH.position.y = Math.sin(t * 2) * .01;
  const kk = sstep(LINES[1][0] + .8, LINES[1][0] + 1.4, t); kidSign.visible = kk > 0; kidSign.scale.setScalar(.001 + kk); kidSign.rotation.z = Math.sin(t * 4) * .04; ST.pv.rotation.x = -1.2 * sstep(LINES[1][0] + 1.0, LINES[1][0] + 1.6, t);
  h.head.rotation.x = .25 + Math.sin(t * 3) * .05; h.armL.rotation.x = -2.3; h.armR.rotation.x = -2.3; HY.rotation.z = Math.sin(t * 4) * .06; ring.scale.setScalar(1 + ((t * .6) % 1) * .5); ring.material.transparent = true; ring.material.opacity = 1 - ((t * .6) % 1);
  k.head.rotation.x = 0; k.armL.rotation.z = -1.5 * kk; k.armR.rotation.x = -2.2 * kk; K.position.y = Math.abs(Math.sin(t * 7)) * .15 * kk;
  camKeys(t, KS([[0, [2.0, 2.6, 7.6], [1.8, 1.6, .8], 36], [F(0, 1.8), [2.6, 1.6, 6.2], [2.5, 1.0, .6], 30], [F(1, -.1), [.8, 2.8, 7.8], [.8, 2.2, .8], 36], [1, [.4, 2.8, 9.4], [.5, 2.2, .8], 38]]));
}
"""
BODY[5] = r"""
const D = window.DURATION; const ST = bridgeSet(true); plankFall(ST, 1); ST.pv.rotation.x = -1.2; ST.sign.visible = false; const HY = Hyena(); at(HY, 3.0, -1.25, .5); face(HY, -.2); scene.add(HY);
const K = Bunty(); at(K, -.4, 0, .6); face(K, 1.2); scene.add(K); const SH = Lion(); at(SH, 1.1, 0, 1.2); face(SH, .45); scene.add(SH); const V = villagers();
const bot = cyl(.07, .07, .22, '#e8e8f0', 12); at(bot, 0, -.5, .1); K.userData.armR.add(bot); K.userData.note.visible = false;
const kidSign = signBoard('NAYA PUL  -  KIDS FREE', '#1d6a3a', '#ffffff', 3.4, 1.0); at(kidSign, .2, 3.4, -.8); scene.add(kidSign); const ring = mk(new THREE.TorusGeometry(.7, .05, 8, 28), '#e6f6ff', .3, false); ring.rotation.x = Math.PI / 2; at(ring, 3.0, -.57, .5); scene.add(ring);
const conf = []; const cr = mulberry32(11); for (let i = 0; i < 60; i++) { const b = box(.1, .02, .06, ['#ffd24a', '#ff6a5a', '#6ad0ff', '#ffffff', '#7bd66a'][i % 5]); b.castShadow = false; b.userData = { x: 1 + cr() * 7, z: (cr() - .3) * 4, s: .6 + cr(), p: cr() * 6 }; scene.add(b); conf.push(b); }
const tF = LINES[1][0] + .3;
function frame(t) {
  ripples(ST, t); const h = HY.userData, k = K.userData, s = SH.userData; h.talk(talking('R', t)); s.talk(0); k.talk(0);
  h.armL.rotation.x = -.4; h.armR.rotation.x = -2.3 * (1 - sstep(LINES[0][1] - .8, LINES[0][1], t)); h.head.rotation.x = .3 * Math.sin(t * 4) * (t < LINES[0][1] ? 1 : .2) + .1; ring.scale.setScalar(1 + ((t * .6) % 1) * .5); ring.material.transparent = true; ring.material.opacity = 1 - ((t * .6) % 1);
  const run = sstep(LINES[0][1] + .1, LINES[0][1] + 2.2, t); K.position.set(lerp(-.4, 6.2, run), .2 * sstep(4.9, 5.6, lerp(-.4, 6.2, run)) + Math.abs(Math.sin(t * 9)) * .12 * (run > 0 && run < 1 ? 1 : 0) * 0, .9); face(K, lerp(1.2, 1.5, run)); walk(K, t, 1.0, .7 * (run > 0 && run < 1 ? 1 : 0)); k.armR.rotation.x = -2.0;
  K.position.y = (K.position.x > 5.0 ? .2 : 0) + Math.abs(Math.sin(t * 9)) * .1 * (run > 0 && run < 1 ? 1 : 0);
  s.armR.rotation.x = -1.0 * sstep(.1, .4, t) * (1 - sstep(LINES[0][1], LINES[0][1] + .3, t)); SH.position.y = Math.sin(t * 2) * .01; const yy = sstep(LINES[0][1] + 1.6, LINES[0][1] + 2.2, t);
  V.forEach((c, i) => { c.rotation.y = lerp(-.6, 0, yy); c.position.y = .2 + yy * Math.abs(Math.sin(t * 5 + i)) * .4; c.userData.armL.rotation.z = -2.4 * yy; c.userData.armR.rotation.z = 2.4 * yy; c.userData.jaw.visible = yy > .3; c.userData.jaw.scale.y = .7; });
  conf.forEach((b, i) => { const u = b.userData; b.visible = t > LINES[0][1] + 1.8; const y = 7 - ((t - LINES[0][1] - 1.8) * 1.6 * u.s + u.p) % 8; b.position.set(u.x + Math.sin(t * 3 + u.p) * .5, Math.max(.25, y), u.z); b.rotation.set(t * 5 + u.p, t * 3, t * 4); });
  const sg = sstep(LINES[1][0] - .5, LINES[1][0], t); kidSign.visible = sg > 0; kidSign.scale.setScalar(.001 + sg); kidSign.rotation.z = Math.sin(t * 3) * .02;
  camKeys(t, KS([[0, [3.2, 1.6, 5.6], [3.0, .5, .5], 32], [F(0, 1.2), [2.0, 2.6, 9.4], [2.2, 1.4, .6], 38], [F(1, -.2), [3.2, 2.8, 12.5], [3.0, 1.8, .6], 38], [1, [2.4, 4.4, 17.5], [2.6, 1.8, .6], 40]]));
}
"""
for n, (a, b) in enumerate(GROUPS, 1):
    t0 = 0.0 if n == 1 else S[a]["t0"] - 0.15
    t1 = (S[GROUPS[n][0]]["t0"] - 0.15) if n < len(GROUPS) else vo["total"]
    lines = [[round(S[i]["t0"] - t0, 3), round(S[i]["t1"] - t0, 3), S[i]["who"]] for i in range(a, b + 1)]
    html = f"""<!doctype html><html><head><meta charset="utf-8"><title>pul {n}</title></head><body>
<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script><script>
window.DURATION = {t1 - t0:.3f}; const LINES = {json.dumps(lines)};
{lib}
{EXTRA}
{BODY[n]}
window.seek(0);
</script></body></html>"""
    open(f"{out}/pscene{n}.html", "w").write(html); print(n, round(t0, 2), round(t1 - t0, 2))
