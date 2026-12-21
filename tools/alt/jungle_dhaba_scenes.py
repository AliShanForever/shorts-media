"""Jungle Ka Boss 'Dhaba' episode: 5 director scenes (clay look). usage: jungle_dhaba_scenes.py vo.json outdir"""
import json, sys, os
vo = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
lib = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "clay_lib.js")).read()
S = vo["sents"]
GROUPS = [(0, 2), (3, 5), (6, 8), (9, 10), (11, 13)]
EXTRA = r"""
function KS(K) { return K.map(k => [k[0] * D, k[1], k[2], k[3]]); }
function camKeys(t, K) { let a = K[0], b = K[K.length - 1]; for (let i = 0; i < K.length - 1; i++) if (t >= K[i][0] && t < K[i + 1][0]) { a = K[i]; b = K[i + 1]; break; }
  const k = t <= K[0][0] ? 0 : (t >= K[K.length - 1][0] ? 1 : sstep(a[0], b[0], t)); const L = (p, q) => p.map((v, i) => lerp(v, q[i], k));
  setCam(L(a[1], b[1]), L(a[2], b[2]), lerp(a[3] || 36, b[3] || 36, k)); }
function face(c, ang) { c.rotation.y = ang; }
function labelTex(txt, bg, fg, sz = 70) { const c = document.createElement('canvas'); c.width = 512; c.height = 192; const g = c.getContext('2d'); g.fillStyle = bg; g.fillRect(0, 0, 512, 192); g.strokeStyle = fg; g.lineWidth = 8; g.strokeRect(10, 10, 492, 172); g.fillStyle = fg; g.font = 'bold ' + sz + 'px sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; const ls = txt.split('|'); ls.forEach((l, i) => g.fillText(l, 256, 96 + (i - (ls.length - 1) / 2) * (sz + 8))); const t = new THREE.CanvasTexture(c); t.encoding = THREE.sRGBEncoding; return t; }
function signBoard(txt, bg, fg, w = 3.2, h = 1.2) { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, .1), [0, 1, 2, 3, 4, 5].map(i => new THREE.MeshBasicMaterial(i === 4 ? { map: labelTex(txt, bg, fg) } : { color: C('#2b1a10') }))); m.castShadow = true; return m; }
function setSign(m, txt, bg, fg) { m.material[4].map = labelTex(txt, bg, fg); m.material[4].needsUpdate = true; }
function Fox() { const g = Critter({ col: '#e0702a', kind: 'long', cloth: '#7b2d8e', s: 1.22 }); const U = g.userData;
  const tail = sph(0.4, '#e87a30', .7, 1.9, .7); at(tail, 0, 1.0, -.55); tail.rotation.x = -.5; const tip = sph(.19, '#fff4e0', .9, 1, .9); at(tip, 0, 1.62, -.86);
  const chain = mk(new THREE.TorusGeometry(0.3, 0.04, 8, 24), '#e3a530', 0.3); chain.rotation.x = 1.15; at(chain, 0, 1.3, .2);
  const mo1 = box(.2, .035, .04, '#1a0f0a'), mo2 = box(.2, .035, .04, '#1a0f0a'); at(mo1, -.1, -.1, .38); at(mo2, .1, -.1, .38); mo1.rotation.z = .25; mo2.rotation.z = -.25; U.head.add(mo1, mo2);
  const pag = sph(.34, '#d8a31a', 1.05, .6, 1); at(pag, 0, .3, 0); U.head.add(pag);
  g.add(tail, tip, chain); Object.assign(U, { tail, tip, chain }); return g; }
function Glass(liq = '#7a3b14') { const g = new THREE.Group(); g.add(at(cyl(.07, .055, .17, '#f0dfc0', 14), 0, .085, 0), at(cyl(.062, .062, .02, liq, 14), 0, .16, 0)); return g; }
function Kettle() { const g = new THREE.Group(); g.add(at(cyl(.22, .26, .4, '#b8bcc4', 20), 0, .2, 0), at(cyl(.2, .2, .05, '#9aa0aa', 20), 0, .42, 0)); const sp = cyl(.04, .07, .3, '#b8bcc4', 10); at(sp, .3, .35, 0); sp.rotation.z = -.9; g.add(sp); const h = mk(new THREE.TorusGeometry(.2, .02, 6, 16, Math.PI), '#4a3a2a'); at(h, 0, .42, 0); g.add(h); return g; }
function Note() { return box(.34, .02, .16, '#6fbf6a'); }
function Truck() { const g = new THREE.Group(); g.add(at(box(3.4, 1.7, 1.7, '#d65a31'), -.5, 1.55, 0), at(box(1.3, 1.3, 1.65, '#2c6fb0'), 1.8, 1.35, 0), at(box(.05, .6, 1.2, '#cfe8ff'), 2.45, 1.7, 0));
  [-1.6, .2, 1.8].forEach(x => [-.85, .85].forEach(z => { const w = cyl(.42, .42, .3, '#1b1b1f', 18); w.rotation.x = Math.PI / 2; at(w, x, .42, z); g.add(w); })); g.add(at(box(3.6, .15, 1.8, '#333'), -.4, .75, 0)); return g; }
function Car() { const g = new THREE.Group(); g.add(at(box(2.8, .8, 1.3, '#f4f1ea'), 0, .8, 0), at(box(1.4, .7, 1.2, '#e8e4da'), -.2, 1.45, 0), at(box(.04, .45, 1.0, '#7fb2d8'), .5, 1.45, 0), at(box(.06, .22, .3, '#fff2a0'), 1.42, .85, .4), at(box(.06, .22, .3, '#fff2a0'), 1.42, .85, -.4));
  [-.9, .9].forEach(x => [-.65, .65].forEach(z => { const w = cyl(.33, .33, .22, '#1b1b1f', 18); w.rotation.x = Math.PI / 2; at(w, x, .33, z); g.add(w); })); return g; }
function dhabaSet(sky) {
  scene.background = sky; scene.fog = new THREE.Fog(C('#f3dfb4'), 28, 80); lights('#cfe3ff', '#e0b070', '#fff1d0', [6, 12, 8], 1.15);
  const gr = mk(new THREE.PlaneGeometry(220, 220), '#d8b077', .95, false); gr.rotation.x = -Math.PI / 2; scene.add(gr);
  const rd = mk(new THREE.PlaneGeometry(220, 6), '#55565e', .95, false); rd.rotation.x = -Math.PI / 2; at(rd, 0, .02, -8); scene.add(rd);
  for (let i = -10; i < 11; i++) scene.add(at(box(1.2, .02, .16, '#f2f0e6'), i * 4, .04, -8));
  [[-9, -13, 1.4], [-4, -14, 1.2], [6, -13, 1.5], [12, -14, 1.3], [-14, -12, 1.6]].forEach(([x, z, s]) => scene.add(at(Tree(s), x, 0, z)));
  [[-30, -45, 12], [10, -50, 16], [40, -48, 11]].forEach(([x, z, r]) => scene.add(at(sph(r, '#a8b878', 1.6, .55, 1.2, 1), x, -1, z)));
  const D = {};
  const roof = at(box(8.4, .14, 4.2, '#b0524a'), 0, 3.3, -1.0); roof.rotation.x = .1; scene.add(roof); for (let i = -4; i <= 4; i++) { const rib = box(.1, .05, 4.25, '#963f39'); at(rib, i * .95, 3.4, -1.0); rib.rotation.x = .1; scene.add(rib); }
  [[-4, -3], [4, -3], [-4, 1], [4, 1]].forEach(([x, z]) => scene.add(at(cyl(.09, .09, 3.3, '#5a3a22', 10), x, 1.65, z)));
  scene.add(at(box(8.2, 2.6, .12, '#e8d6a8'), 0, 1.3, -3.1));
  const cn = new THREE.Group(); cn.add(at(box(5.0, 1.0, 1.0, '#8a5a2e'), 0, .5, 0), at(box(5.2, .1, 1.15, '#a8743c'), 0, 1.02, 0), at(box(5.0, .06, .98, '#6a4222'), 0, .03, 0)); at(cn, 0, 0, -1.9); scene.add(cn); D.counter = cn;
  const stove = at(box(.9, .1, .6, '#2a2a2e'), -1.6, 1.12, -1.9); scene.add(stove); const ket = Kettle(); at(ket, -1.6, 1.17, -1.9); scene.add(ket); D.kettle = ket;
  const gl = []; for (let i = 0; i < 5; i++) { const q = Glass(); at(q, .1 + i * .3, 1.07, -1.7); scene.add(q); gl.push(q); } D.glasses = gl;
  [[-2.6, 1.3, 0.35], [2.7, 1.2, -0.3]].forEach(([x, z, r]) => { const cp = new THREE.Group(); cp.add(box(2.2, .12, 1.1, '#9a6a3a'), at(box(2.1, .03, 1.0, '#c97b5a'), 0, .08, 0)); [[-1, -.45], [1, -.45], [-1, .45], [1, .45]].forEach(([a, b]) => cp.add(at(cyl(.07, .07, .5, '#6a4222', 8), a, -.25, b))); at(cp, x, .55, z); cp.rotation.y = r; scene.add(cp); });
  const bd = signBoard('HIGHWAY|DHABA', '#1f4f8f', '#ffe08a', 3.4, 1.15); at(bd, 0, 3.95, -2.6); scene.add(bd);
  const pr = signBoard('CHAI Rs 5000', '#b3261e', '#fff4cc', 2.6, .9); at(pr, 2.4, 2.35, -3.0); scene.add(pr); D.price = pr;
  return D; }
const SKYD = skyTex([[0, '#7fb3e6'], [0.55, '#f3d9a4'], [1, '#f7e3b8']]);
"""
BODY = {}
BODY[1] = r"""
const D = window.DURATION; const DH = dhabaSet(SKYD);
const F = Fox(); at(F, 0.6, 0, -1.2); scene.add(F); F.userData.armR.rotation.z = .6; F.userData.armL.rotation.z = -.6;
const G = Gilli(); at(G, 1.2, 0, 2.6); face(G, Math.PI + .1); G.scale.setScalar(.9); scene.add(G);
const coin = cyl(.09, .09, .02, '#d8d8e0', 18); scene.add(coin);
const tr = Truck(); scene.add(tr); const dst = dust(8, 5);
const sw = sweat(6);
function frame(t) {
  const u = t / D; camKeys(t, KS([[0, [-5, 3.4, 13], [0, 2, -1], 40], [.28, [-1.5, 2.6, 9], [0.4, 2, -1.2], 36], [.5, [1.4, 2.3, 4.2], [.5, 2.3, -1.2], 30], [.68, [2.0, 1.2, 4.8], [1.2, .9, 2.6], 30], [1, [0.5, 2.4, 7.5], [.6, 1.6, 0], 36]]));
  tr.position.set(lerp(-16, 14, u * 1.1), 0, -7.6); const f = F.userData; f.talk(talking('M', t));
  F.position.y = Math.sin(t * 3) * .02; f.head.rotation.y = Math.sin(t * 1.4) * .22; f.head.rotation.z = Math.sin(t * 2.2) * .06; f.tail.rotation.z = Math.sin(t * 2) * .2; f.tip.position.x = Math.sin(t * 2) * .12;
  f.armR.rotation.x = -1.1 + Math.sin(t * 6) * .3 * (talking('M', t) > 0 ? 1 : 0); f.armR.rotation.z = .5; f.armL.rotation.z = -.6; f.armL.rotation.x = -.3;
  const g = G.userData; g.talk(talking('G', t)); G.position.y = Math.abs(Math.sin(t * 4)) * .015; g.tail.rotation.z = Math.sin(t * 3) * .15; g.head.rotation.x = .2;
  coin.position.set(.78, 1.05 + Math.sin(t * 5) * .03, 2.3); coin.rotation.x = Math.PI / 2; coin.rotation.z = t * 3;
  sw.forEach((s, i) => { const k = (t * 1.2 + i / 6) % 1; s.visible = u > .66; s.position.set(1.2 + (i % 2 ? .1 : -.1), 1.55 - k * .5, 2.9); });
  dst.forEach((m, i) => { m.position.set(tr.position.x - 2.4 - i * .6, .3 + (i % 3) * .2, -7.6); m.scale.setScalar(.4 + (i % 3) * .1); });
  DH.glasses.forEach((q, i) => q.position.y = 1.07 + Math.abs(Math.sin(t * 2 + i)) * 0.0);
}
"""
BODY[2] = r"""
const D = window.DURATION; const DH = dhabaSet(SKYD);
const F = Fox(); at(F, 0.6, 0, -1.2); scene.add(F);
const G = Gilli(); G.scale.setScalar(.9); scene.add(G); const sw = sweat(0);
const car = Car(); scene.add(car); const dst = dust(14, 6);
const SH = Lion(); scene.add(SH);
function frame(t) {
  const u = t / D; const f = F.userData, g = G.userData;
  const shoo = sstep(0, .08, u) * (1 - sstep(.28, .34, u));
  f.talk(talking('M', t)); f.armR.rotation.x = -1.5 + Math.sin(t * 14) * .5 * shoo; f.armR.rotation.z = .3; f.head.rotation.y = -.3 + Math.sin(t * 8) * .1 * shoo; F.position.y = Math.abs(Math.sin(t * 9)) * .04 * shoo;
  const away = sstep(.05, .5, u); G.position.set(lerp(1.2, -3.6, away), 0, lerp(2.6, 3.0, away)); face(G, lerp(Math.PI + .1, Math.PI * 1.5, away)); g.head.rotation.x = .45; g.talk(0); g.tail.rotation.z = -.4; g.head.rotation.z = Math.sin(t * 2) * .05; walk(G, t, .5, .25 * away);
  const cx = lerp(-16, -5.6, sstep(.28, .62, u)); car.position.set(cx, 0, -5.2); dst.forEach((m, i) => { m.position.set(cx - 1.6 - i * .5, .3 + (i % 4) * .22, -5.2 + (i % 3) * .3); m.scale.setScalar((.4 + (i % 3) * .12) * (u > .28 && u < .75 ? 1 : 0.0001)); });
  const wk = sstep(.62, .96, u); SH.position.set(lerp(-5.2, -1.0, wk), 0, lerp(-4.2, 2.2, wk)); face(SH, lerp(.5, .15, wk)); walk(SH, t, .62, .4 * (u > .62 ? 1 : 0)); SH.userData.talk(0); SH.visible = u > .6;
  SH.userData.armL.rotation.z = -.12; SH.userData.armR.rotation.z = .12;
  camKeys(t, KS([[0, [2.4, 1.9, 8.6], [.8, 1.9, 0], 34], [.26, [1.2, 1.5, 6.2], [-2.0, 1.2, 3.0], 32], [.34, [4, 1.5, 4.5], [-6, 1.2, -5], 40], [.6, [1.5, 1.4, 7], [-4.6, 1.0, -4.5], 38], [1, [.5, 1.6, 6.4], [-1, 1.7, 2.2], 32]]));
}
"""
BODY[3] = r"""
const D = window.DURATION; const DH = dhabaSet(SKYD);
const F = Fox(); at(F, 1.0, 0, -0.9); face(F, -.6); scene.add(F);
const SH = Lion(); at(SH, -1.6, 0, 0.8); face(SH, .7); scene.add(SH);
const gl = Glass('#8a4a1c'); scene.add(gl); const sw = sweat(8); const stm = []; for (let i = 0; i < 6; i++) { const s = sph(.07, '#ffffff', 1, 1.4, 1, 1); s.castShadow = false; s.material.transparent = true; s.material.opacity = .5; scene.add(s); stm.push(s); }
function frame(t) {
  const u = t / D; const f = F.userData, s = SH.userData; f.talk(talking('M', t)); s.talk(talking('S', t));
  const bow = sstep(.28, .4, u) * (1 - sstep(.5, .6, u)); F.position.y = Math.sin(t * 3) * .02; F.rotation.x = bow * .35; f.head.rotation.y = -.2 + Math.sin(t * 1.5) * .12; f.armR.rotation.x = -1.2 * bow; f.armR.rotation.z = .5; f.tail.rotation.z = Math.sin(t * 6) * .3 * bow; f.tip.position.x = Math.sin(t * 6) * .1;
  const serve = sstep(.3, .5, u); gl.position.set(lerp(1.0, -0.9, serve), lerp(1.55, 1.7, serve) + Math.sin(serve * 3.14) * .25, lerp(-.5, .8, serve) + 0); 
  const sip = sstep(.52, .64, u) * (1 - sstep(.74, .8, u)); gl.position.y += sip * .25; gl.position.x += sip * .0; s.armR.rotation.x = -1.0 - sip * .6; s.armL.rotation.z = -.15; s.head.rotation.x = -.05 * sip; SH.position.y = Math.sin(t * 2) * .01;
  s.head.rotation.y = Math.sin(t * .8) * .1; if (u > .62) { SH.rotation.y = lerp(.7, .4, sstep(.62, .75, u)); F.rotation.y = lerp(-.6, -.35, sstep(.62, .75, u)); }
  sw.forEach((q, i) => { const k = (t * 1.4 + i / 8) % 1; q.visible = u > .62; q.position.set(1.0 + (i % 2 ? .22 : -.22), 2.9 - k * .7, -.0); });
  stm.forEach((q, i) => { const k = (t * .7 + i / 6) % 1; q.visible = gl.position.y > 1.3; q.position.set(gl.position.x + Math.sin(t * 3 + i) * .05, gl.position.y + .25 + k * .5, gl.position.z); q.material.opacity = .5 * (1 - k); });
  camKeys(t, KS([[0, [-.2, 1.9, 7.2], [-.2, 1.8, 0], 34], [.3, [0.6, 1.9, 5.0], [.2, 1.7, -.2], 30], [.5, [-0.6, 1.8, 3.6], [-.9, 1.9, .8], 28], [.7, [3.2, 2.3, 5.2], [1.0, 2.2, -0.6], 30], [1, [1.0, 2.8, 3.4], [1.0, 2.6, -.8], 28]]));
}
"""
BODY[4] = r"""
const D = window.DURATION; const DH = dhabaSet(SKYD);
const F = Fox(); at(F, 1.3, 0, -0.9); face(F, -.4); scene.add(F);
const SH = Lion(); at(SH, -1.4, 0, .9); face(SH, .8); scene.add(SH);
const G = Gilli(); at(G, -3.4, 0, 3.6); face(G, .3); G.scale.setScalar(.9); scene.add(G);
const stack = []; for (let i = 0; i < 24; i++) { const b = box(.5, .12, .3, i % 3 ? '#6fbf6a' : '#8fd08a'); b.visible = false; scene.add(b); stack.push(b); }
const key = new THREE.Group(); key.add(mk(new THREE.TorusGeometry(.12, .03, 8, 16), '#e3a530', .3), at(box(.04, .3, .03, '#e3a530'), 0, -.22, 0)); scene.add(key);
const sw = sweat(8); const nt = []; for (let i = 0; i < 30; i++) { const n = Note(); n.castShadow = false; scene.add(n); nt.push(n); }
function frame(t) {
  const u = t / D; const f = F.userData, s = SH.userData; f.talk(talking('M', t)); s.talk(talking('S', t));
  const puff = sstep(0, .1, u) * (1 - sstep(.38, .46, u)); F.scale.setScalar(1 + puff * .08); F.position.y = puff * Math.abs(Math.sin(t * 8)) * .03; f.armR.rotation.x = -.5; f.armR.rotation.z = .9 * puff + .3; f.armL.rotation.z = -.9 * puff - .3; f.chain.position.y = 1.3 + Math.sin(t * 8) * .01;
  const shock = sstep(.55, .68, u); f.jaw.visible = shock > .2 || talking('M', t) > .15; f.jaw.scale.y = 1.0 * shock + (1 - shock) * (.3 + talking('M', t)); f.head.rotation.x = -.3 * shock; f.head.rotation.z = Math.sin(t * 20) * .1 * shock; F.rotation.y = -.4 + Math.sin(t * 15) * .06 * shock; f.armR.rotation.x = -.5 - shock * 1.2; f.armL.rotation.x = -.5 - shock * 1.2;
  const k = Math.floor(sstep(.38, .62, u) * 24); stack.forEach((b, i) => { b.visible = i < k; b.position.set(.0 + (i % 4) * .52 - .7, 1.12 + Math.floor(i / 4) * .13, -1.2 + (i % 2) * .02); b.rotation.y = (i % 5) * .05; });
  s.armR.rotation.x = -1.0 - Math.sin(t * 5) * .15 * (u < .4 ? 1 : 0); s.armL.rotation.z = -.2; SH.position.y = Math.sin(t * 2) * .01;
  const kp = sstep(.66, .94, u); const kx = lerp(-1.0, -3.3, kp), kz = lerp(.8, 3.5, kp); key.position.set(kx, 1.6 + Math.sin(kp * 3.14) * .9 - kp * .2, kz); key.visible = u > .62; key.rotation.y = t * 6;
  G.position.x = lerp(-3.4, -3.3, kp); G.userData.head.rotation.x = -.1; G.userData.tail.rotation.z = Math.sin(t * 8) * .4; G.position.y = kp > .9 ? Math.abs(Math.sin(t * 6)) * .3 : 0; G.rotation.y = lerp(.3, -.3, sstep(.6, .7, u));
  sw.forEach((q, i) => { const kk = (t * 1.6 + i / 8) % 1; q.visible = u > .5; q.position.set(1.3 + (i % 2 ? .24 : -.24), 2.8 - kk * .8, -.8); });
  nt.forEach((n, i) => { const kk = ((t - 0.3 * D * .0) * .5 + i * .033); n.visible = u > .66; const y = 6 - (((u - .66) * D) * 1.6 * (.7 + (i % 5) * .15) + (i % 7) * .5) % 7; n.position.set(-2 + (i % 6) * .9 + Math.sin(t * 3 + i) * .4, Math.max(.05, y), 1.0 + (i % 4)); n.rotation.set(t * 4 + i, t * 3, t * 2); });
  camKeys(t, KS([[0, [1.0, 2.1, 5.6], [1.2, 2.0, -.8], 30], [.4, [0.0, 1.9, 4.5], [-0.3, 1.5, -.4], 32], [.55, [1.6, 2.4, 3.0], [1.3, 2.5, -.9], 26], [.68, [-1.8, 1.6, 6.5], [-1.2, 1.4, 1.6], 34], [1, [-2.6, 1.4, 6.8], [-3.3, 1.3, 3.4], 28]]));
}
"""
BODY[5] = r"""
const D = window.DURATION; const DH = dhabaSet(SKYD);
const F = Fox(); scene.add(F); const fu = F.userData;
const tray = new THREE.Group(); tray.add(at(cyl(.38, .38, .04, '#c9ccd2', 22), 0, 0, 0)); const tg = []; for (let i = 0; i < 4; i++) { const q = Glass(); at(q, (i - 1.5) * .17, .02, (i % 2) * .08 - .04); tray.add(q); tg.push(q); } scene.add(tray);
const SH = Lion(); at(SH, 3.2, 0, .6); face(SH, -.7); scene.add(SH);
const G = Gilli(); at(G, -1.0, 0, 2.2); face(G, .3); G.scale.setScalar(.9); scene.add(G);
const V = []; [['#8d6e63', 'long', '#4a7fb5', -3.4, 2.6], ['#7a8a4a', 'horn', '#b5524a', 2.8, 3.0], ['#6e6e78', 'round', '#6aa84f', -2.0, 3.6], ['#b08a5a', 'long', '#8e5fb5', 0.9, 3.8], ['#c98a52', 'round', '#e8c34a', 4.4, 2.4]].forEach(o => { const c = Critter({ col: o[0], kind: o[1], cloth: o[2] }); at(c, o[3], 0, o[4]); face(c, Math.PI + (o[3] < 0 ? .4 : -.4)); scene.add(c); V.push(c); });
const conf = []; const cr = mulberry32(21); for (let i = 0; i < 70; i++) { const b = box(.1, .02, .06, ['#ffd24a', '#ff6a5a', '#6ad0ff', '#ffffff', '#7bd66a'][i % 5]); b.castShadow = false; b.userData = { x: (cr() - .5) * 10, z: (cr() - .5) * 6 + 2, s: .6 + cr(), p: cr() * 6 }; scene.add(b); conf.push(b); }
let swapped = false;
function frame(t) {
  const u = t / D; const f = fu;
  if (u > .3 && !swapped) { setSign(DH.price, 'CHAI MUFT|FREE', '#2c7a3f', '#fff4cc'); swapped = true; } if (u <= .3 && swapped) { setSign(DH.price, 'CHAI Rs 5000', '#b3261e', '#fff4cc'); swapped = false; }
  const run = t * 2.2; const px = Math.sin(run) * 3.4; F.position.set(px, 0, 1.0 + Math.cos(run * .7) * .6); face(F, Math.cos(run) > 0 ? 1.2 : -1.2);
  f.legL.rotation.x = Math.sin(t * 16) * .5; f.legR.rotation.x = -Math.sin(t * 16) * .5; F.position.y = Math.abs(Math.sin(t * 16)) * .06; f.talk(talking('M', t)); f.armL.rotation.x = -1.7; f.armR.rotation.x = -1.7; f.armL.rotation.z = -.5; f.armR.rotation.z = .5; f.tail.rotation.z = Math.sin(t * 9) * .4;
  tray.position.set(F.position.x, 2.75 + Math.abs(Math.sin(t * 16)) * .05, F.position.z); tray.rotation.z = Math.sin(t * 8) * .05;
  const s = SH.userData; s.talk(0); s.armR.rotation.x = -1.0 + Math.sin(t * 1.2) * .08; SH.position.y = Math.sin(t * 2) * .01;
  const yay = sstep(.15, .3, u); G.userData.tail.rotation.z = Math.sin(t * 8) * .4; G.position.y = yay * Math.abs(Math.sin(t * 6)) * .3; G.userData.armL.rotation.z = -2.2 * yay; G.userData.armR.rotation.z = 2.2 * yay;
  V.forEach((c, i) => { const y2 = sstep(.2 + i * .03, .35 + i * .03, u); c.rotation.y = lerp(Math.PI + (c.position.x < 0 ? .4 : -.4), 0, y2); c.position.y = y2 * Math.abs(Math.sin(t * 5 + i)) * .4; c.userData.armL.rotation.z = -2.4 * y2; c.userData.armR.rotation.z = 2.4 * y2; c.userData.jaw.visible = y2 > .3; c.userData.jaw.scale.y = .7; });
  conf.forEach((b, i) => { const uu = b.userData; b.visible = u > .25; const y = 7 - (((u - .25) * D) * 1.5 * uu.s + uu.p) % 8; b.position.set(uu.x + Math.sin(t * 3 + uu.p) * .5, Math.max(.05, y), uu.z); b.rotation.set(t * 5 + uu.p, t * 3, t * 4); });
  camKeys(t, KS([[0, [0, 2.2, 9.0], [0, 2.0, 0.6], 36], [.3, [-1.4, 2.6, 8.0], [0, 2.5, 0.4], 34], [.62, [1.5, 1.8, 8.0], [2.4, 1.6, 0.6], 32], [.85, [0, 3.2, 12.0], [0, 2.0, 1.0], 38], [1, [0, 4.6, 16.5], [0, 2.0, 1.0], 40]]));
}
"""
for n, (a, b) in enumerate(GROUPS, 1):
    t0 = 0.0 if n == 1 else S[a]["t0"] - 0.15
    t1 = (S[GROUPS[n][0]]["t0"] - 0.15) if n < len(GROUPS) else vo["total"]
    lines = [[round(S[i]["t0"] - t0, 3), round(S[i]["t1"] - t0, 3), S[i]["who"]] for i in range(a, b + 1)]
    html = f"""<!doctype html><html><head><meta charset="utf-8"><title>dhaba scene {n}</title></head><body>
<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script><script>
window.DURATION = {t1 - t0:.3f}; const LINES = {json.dumps(lines)};
{lib}
{EXTRA}
{BODY[n]}
window.seek(0);
</script></body></html>"""
    open(f"{out}/dscene{n}.html", "w").write(html)
    print(n, round(t0, 2), round(t1 - t0, 2))
