// Shared three.js (r128, global THREE) clay-cartoon kit for the zack-d-films style scenes. Pure functions of t.
const RW = 540, RH = 960, cv = document.getElementById('c');
cv.style.width = '1080px'; cv.style.height = '1920px';
const R = new THREE.WebGLRenderer({ canvas: cv, antialias: true }); R.setPixelRatio(1); R.setSize(RW, RH, false);
const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(40, RW / RH, .1, 200);
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lerp = (a, b, k) => a + (b - a) * k;
const sst = (a, b, x) => { const k = clamp((x - a) / (b - a)); return k * k * (3 - 2 * k) };
function rngf(a) { return function () { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296 } }
const mats = {}; const MT = c => mats[c] || (mats[c] = new THREE.MeshStandardMaterial({ color: c, roughness: .88, metalness: 0 }));
const SPH = new THREE.SphereGeometry(1, 20, 14), CYL = new THREE.CylinderGeometry(1, 1, 1, 18), BOX = new THREE.BoxGeometry(1, 1, 1), CON = new THREE.ConeGeometry(1, 1, 16), TOR = new THREE.TorusGeometry(1, .12, 8, 24);
function E(g, col, x = 0, y = 0, z = 0, sx = 1, sy = 1, sz = 1, par) { const m = new THREE.Mesh(g, MT(col)); m.position.set(x, y, z); m.scale.set(sx, sy, sz); if (par) par.add(m); return m }
// sky gradient
{ const c = document.createElement('canvas'); c.width = 4; c.height = 256; const g = c.getContext('2d'), gr = g.createLinearGradient(0, 0, 0, 256); gr.addColorStop(0, '#6fbfff'); gr.addColorStop(.6, '#cfeaff'); gr.addColorStop(1, '#ffe9bd'); g.fillStyle = gr; g.fillRect(0, 0, 4, 256); scene.background = new THREE.CanvasTexture(c) }
scene.fog = new THREE.Fog('#ffe9c8', 30, 70);
scene.add(new THREE.HemisphereLight('#cfe8ff', '#c9a165', .95));
const sun = new THREE.DirectionalLight('#fff0cf', 1.05); sun.position.set(4, 9, 7); scene.add(sun);
// ---------- characters ----------
function makeChar(kind) {
  const root = new THREE.Group(), P = {}; const K = {
    lion: { skin: '#eba43c', dark: '#a8601c', suit: '#f7f7f2', pants: '#f0f0ea' }, croc: { skin: '#62b050', dark: '#2f6f2a', suit: '#2c2c36', pants: '#3a3a46' },
    deer: { skin: '#cf9d62', dark: '#7a5230', suit: '#d8397a', pants: '#b32a63' }
  }[kind];
  E(SPH, K.suit, 0, 1.6, 0, .85, 1.05, .66, root);                                  // torso
  if (kind === 'croc') E(SPH, '#d8e8b8', 0, 1.5, .38, .55, .75, .4, root);
  if (kind === 'lion') { E(BOX, '#111', 0, 1.95, .62, .12, .7, .06, root); E(TOR, '#ffcc33', 0, 2.38, .38, .55, .55, .55, root).rotation.x = 1.2 }
  P.legL = new THREE.Group(); P.legR = new THREE.Group(); P.legL.position.set(-.36, 1.0, 0); P.legR.position.set(.36, 1.0, 0);
  for (const l of [P.legL, P.legR]) { E(CYL, K.pants, 0, -.4, 0, .27, .5, .27, l); E(SPH, '#222', 0, -.95, .12, .3, .2, .42, l); root.add(l) }
  P.armL = new THREE.Group(); P.armR = new THREE.Group(); P.armL.position.set(-.92, 2.2, 0); P.armR.position.set(.92, 2.2, 0);
  for (const a of [P.armL, P.armR]) { E(SPH, K.suit, 0, -.45, 0, .24, .62, .24, a); E(SPH, K.skin, 0, -1.12, 0, .26, .26, .26, a); root.add(a) }
  P.head = new THREE.Group(); P.head.position.set(0, 3.15, 0); root.add(P.head); const h = P.head;
  E(SPH, K.skin, 0, 0, 0, .78, .72, .72, h);
  const eyeY = .12, ex = .3;
  if (kind === 'lion') {
    for (let i = 0; i < 16; i++) { const a = i / 16 * 6.283; E(SPH, i % 2 ? K.dark : '#c97a26', Math.sin(a) * .85, Math.cos(a) * .82, -.12, .34, .34, .34, h) }
    E(SPH, K.dark, 0, 0, -.3, .98, .95, .5, h);
    E(SPH, '#f6d79a', 0, -.2, .55, .36, .28, .26, h); E(SPH, '#222', 0, -.05, .78, .1, .07, .06, h);
    for (const s of [-1, 1]) { E(SPH, K.skin, s * .55, .62, 0, .22, .22, .12, h); E(BOX, '#111', s * ex, eyeY, .66, .3, .18, .06, h) }
    E(BOX, '#111', 0, eyeY, .66, .3, .05, .05, h);
  } else if (kind === 'croc') {
    E(BOX, K.skin, 0, -.2, .75, .7, .3, .75, h); E(SPH, K.skin, 0, -.1, .6, .5, .26, .5, h);
    for (const s of [-1, 1]) { E(SPH, K.skin, s * .32, .62, .3, .2, .2, .2, h); E(SPH, '#fff', s * .32, .64, .46, .13, .13, .1, h); E(SPH, '#111', s * .32, .64, .55, .06, .06, .05, h) }
    for (let i = 0; i < 6; i++) E(BOX, '#fff', -.4 + i * .16, -.42, 1.0, .06, .09, .05, h);
  } else {
    for (const s of [-1, 1]) { E(SPH, K.skin, s * .72, .25, 0, .3, .12, .12, h); E(CYL, '#5a3a20', s * .4, .95, 0, .05, .5, .05, h).rotation.z = -s * .25; E(CYL, '#5a3a20', s * .55, 1.25, 0, .04, .28, .04, h).rotation.z = s * .5 }
    E(SPH, '#7a4a2a', 0, -.18, .62, .3, .22, .2, h); E(SPH, '#222', 0, -.12, .8, .09, .07, .06, h);
    for (const s of [-1, 1]) { E(SPH, '#fff', s * ex, eyeY, .58, .14, .14, .1, h); E(SPH, '#111', s * ex, eyeY, .66, .07, .07, .05, h) }
    E(SPH, '#f5e8d8', 0, .78, 0, .8, .45, .6, h).scale.set(.8, .22, .62); // white hair
  }
  if (kind !== 'deer' && kind !== 'croc') { }
  if (kind === 'croc') { /* eyes done */ } else if (kind === 'lion') { }
  P.mouth = E(SPH, '#3a0d0d', 0, -.38, kind === 'croc' ? .98 : .6, .22, .02, .08, h); P.kind = kind; P.root = root; P.mouthBase = [kind === 'croc' ? .98 : .6];
  const sh = new THREE.Mesh(new THREE.CircleGeometry(1, 20), new THREE.MeshBasicMaterial({ color: '#000', transparent: true, opacity: .22 })); sh.rotation.x = -Math.PI / 2; sh.position.y = .02; sh.scale.set(1.3, .8, 1); root.add(sh);
  scene.add(root); return P;
}
// p: x,y,z,ry,walk(phase),armL,armR (rad, negative = forward),talk 0..1,hr (head yaw), hx (head pitch), sx sy (squash), s scale
function pose(P, p) {
  const r = P.root; r.position.set(p.x || 0, p.y || 0, p.z || 0); r.rotation.y = p.ry || 0; const s = p.s || 1; r.scale.set(s * (p.sx || 1), s * (p.sy || 1), s * (p.sx || 1));
  const w = p.walk || 0, sw = Math.sin(w) * .6 * (p.walkAmt === undefined ? (p.walk !== undefined ? 1 : 0) : p.walkAmt);
  P.legL.rotation.x = sw; P.legR.rotation.x = -sw;
  P.armL.rotation.x = p.armL !== undefined ? p.armL : -sw * .8; P.armR.rotation.x = p.armR !== undefined ? p.armR : sw * .8;
  P.armL.rotation.z = p.armLz || 0; P.armR.rotation.z = p.armRz || 0;
  P.head.rotation.y = p.hr || 0; P.head.rotation.x = p.hx || 0; P.head.position.y = 3.15 + Math.abs(Math.sin(w)) * .05 * (p.walk !== undefined ? 1 : 0) + (p.bob || 0);
  P.mouth.scale.y = .02 + .16 * (p.talk || 0); r.visible = p.vis !== false;
}
// ---------- village set ----------
function buildVillage() {
  const g = new THREE.Group(); scene.add(g);
  E(CYL, '#d7b37a', 0, -.05, 0, 60, .1, 60, g);
  E(CYL, '#cdbf9e', 0, .08, .5, 6.5, .16, 4.6, g); E(CYL, '#b9ab8a', 0, .19, .5, 6.2, .06, 4.3, g);          // chaupal platform
  // banyan
  E(CYL, '#6b4a2c', -7, 3, -5, .9, 3.2, .9, g); for (const [x, y, z, s] of [[-7, 7.2, -5, 3.6], [-9.2, 6.2, -4.2, 2.6], [-4.8, 6.4, -5.5, 2.8], [-7, 8.6, -6, 2.4], [-10, 7.4, -6, 2.2]]) E(SPH, '#4f9a45', x, y, z, s, s * .8, s, g);
  for (let i = 0; i < 7; i++) E(CYL, '#6b4a2c', -9 + i * .6, 4.2, -3.6 + (i % 2), .05, 1.8, .05, g);
  // hut
  E(BOX, '#c7926a', 7.5, 1.4, -3.5, 3.2, 2.8, 2.6, g); E(CON, '#c9a24b', 7.5, 3.8, -3.5, 3.1, 1.9, 3.1, g).rotation.y = .78; E(BOX, '#5b3a22', 6.4, 1, -2.15, .95, 2, .08, g); E(BOX, '#7fd0ff', 8.6, 1.7, -2.15, .6, .6, .08, g);
  // well
  E(CYL, '#9a9a96', -3.6, .55, 2.6, 1.15, 1.1, 1.15, g); E(CYL, '#1a2c3a', -3.6, 1.11, 2.6, .85, .02, .85, g); E(CYL, '#6b4a2c', -4.6, 1.8, 2.6, .08, 1.5, .08, g); E(CYL, '#6b4a2c', -2.6, 1.8, 2.6, .08, 1.5, .08, g); E(BOX, '#7a5230', -3.6, 2.6, 2.6, 2.4, .12, .5, g);
  // hills + bushes + pots
  for (const [x, z, s] of [[-18, -30, 9], [8, -34, 11], [24, -30, 8], [-4, -38, 10]]) E(SPH, '#7fb45a', x, 0, z, s * 1.6, s, s, g);
  for (const [x, z] of [[2, -5], [-2, -6], [11, 1], [-12, 3], [13, -4]]) E(SPH, '#5fa04a', x, .5, z, 1, .7, 1, g);
  for (const [x, z] of [[5.2, 1.2], [-1, 3.9]]) { E(SPH, '#b5532c', x, .5, z, .45, .5, .45, g) }
  return g;
}
function camPath(t, k) { // k: [[t,[px,py,pz,lx,ly,lz,fov]],...]
  let i = 0; while (i < k.length - 2 && t > k[i + 1][0]) i++; const a = k[i], b = k[i + 1], u = sst(a[0], b[0], t);
  const v = a[1].map((x, j) => lerp(x, b[1][j], u)); cam.fov = v[6] || 40; cam.updateProjectionMatrix(); cam.position.set(v[0], v[1], v[2]); cam.lookAt(v[3], v[4], v[5]);
}
// speaking: mouth amount for who at global time tg
let VO = null;
function talk(who, tg) { if (!VO) return 0; for (const w of VO.words) if (w.who === who && tg >= w.t0 && tg <= w.t1 + .05) return .35 + .65 * Math.abs(Math.sin(tg * 15)); return 0 }
function dust(g, t, x, z, n, seed) { const r = rngf(seed); for (let i = 0; i < n; i++) { const a = r() * 6.28, sp = .6 + r() * 1.5, k = clamp(t); const m = g[i]; if (!m) continue; m.position.set(x + Math.cos(a) * sp * t * 2, .2 + t * 1.6 * r(), z + Math.sin(a) * sp * t * 1.2); const s = .25 + t * .9 * (.5 + r()); m.scale.set(s, s, s); m.material.opacity = Math.max(0, .6 - t * .45) } }
function makeDust(n) { const a = []; for (let i = 0; i < n; i++) { const m = new THREE.Mesh(SPH, new THREE.MeshBasicMaterial({ color: '#d9bd8a', transparent: true, opacity: 0 })); scene.add(m); a.push(m) } return a }
function confetti(t, n, cx, cy, cz, group) { const r = rngf(77), cols = ['#ff4d4d', '#ffd23f', '#3fa7ff', '#58d68d', '#ff7ad9']; for (let i = 0; i < n; i++) { const m = group[i]; const vx = (r() - .5) * 5, vy = 3 + r() * 5, vz = (r() - .5) * 4, ph = r() * 6; const tt = Math.max(0, t); m.position.set(cx + vx * tt, Math.max(.05, cy + vy * tt - 4.5 * tt * tt), cz + vz * tt); m.rotation.set(ph + tt * 6, ph + tt * 4, 0); m.visible = t > 0 } }
function makeConfetti(n) { const a = [], cols = ['#ff4d4d', '#ffd23f', '#3fa7ff', '#58d68d', '#ff7ad9']; for (let i = 0; i < n; i++) { const m = E(BOX, cols[i % 5], 0, 0, 0, .16, .02, .24); m.visible = false; scene.add(m); a.push(m) } return a }
function boot(DUR, draw) { fetch('vo.json').then(r => r.json()).then(v => { VO = v; window.DURATION = DUR; window.seek = t => { draw(t); R.render(scene, cam) }; window.seek(0) }) }
