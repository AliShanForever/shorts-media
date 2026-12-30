// Clay-cartoon 3D helpers (three.js r128, no add-ons). Self-contained scenes = this lib + a scene body.
const W = 1080, H = 1920;
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const lerp = (a, b, k) => a + (b - a) * k;
const sstep = (a, b, x) => { const k = clamp((x - a) / (b - a)); return k * k * (3 - 2 * k); };
const easeOut = k => 1 - Math.pow(1 - clamp(k), 3);
function mulberry32(a) { return function () { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const C = hex => new THREE.Color(hex).convertSRGBToLinear();
const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(W, H, false); renderer.outputEncoding = THREE.sRGBEncoding;
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
document.body.style.cssText = 'margin:0;width:1080px;height:1920px;overflow:hidden;background:#000';
renderer.domElement.style.cssText = 'position:absolute;left:0;top:0;width:1080px;height:1920px';
document.body.appendChild(renderer.domElement);
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(36, W / H, 0.1, 300);
function setCam(p, l, fov) { camera.position.set(p[0], p[1], p[2]); camera.lookAt(l[0], l[1], l[2]); if (fov && camera.fov !== fov) { camera.fov = fov; camera.updateProjectionMatrix(); } }
function skyTex(stops) { const c = document.createElement('canvas'); c.width = 64; c.height = 256; const g = c.getContext('2d'); const gr = g.createLinearGradient(0, 0, 0, 256); stops.forEach(([k, col]) => gr.addColorStop(k, col)); g.fillStyle = gr; g.fillRect(0, 0, 64, 256); const t = new THREE.CanvasTexture(c); t.encoding = THREE.sRGBEncoding; return t; }
function lights(sky, ground, keyCol, keyPos, inten) {
  scene.add(new THREE.HemisphereLight(C(sky), C(ground), 0.95));
  const d = new THREE.DirectionalLight(C(keyCol), inten || 1.1); d.position.set(...keyPos); d.castShadow = true;
  d.shadow.mapSize.set(1536, 1536); const s = 9; Object.assign(d.shadow.camera, { left: -s, right: s, top: s, bottom: -s, near: 1, far: 60 }); d.shadow.bias = -0.0004; scene.add(d); scene.add(d.target); return d;
}
function mk(geo, hex, rough = 0.62, cast = true) { const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ color: C(hex), roughness: rough, metalness: 0 })); m.castShadow = cast; m.receiveShadow = true; return m; }
const sph = (r, hex, sx = 1, sy = 1, sz = 1, rough) => { const m = mk(new THREE.SphereGeometry(r, 28, 18), hex, rough); m.scale.set(sx, sy, sz); return m; };
const cyl = (r0, r1, h, hex, seg = 20) => mk(new THREE.CylinderGeometry(r0, r1, h, seg), hex);
const box = (w, h, d, hex) => mk(new THREE.BoxGeometry(w, h, d), hex);
function limb(r, len, hex) { const g = new THREE.Group(); const c = cyl(r, r, len, hex); c.position.y = -len / 2; const a = sph(r, hex); const b = sph(r, hex); b.position.y = -len; g.add(c, a, b); return g; }
function at(o, x, y, z) { o.position.set(x, y, z); return o; }
function grp(...kids) { const g = new THREE.Group(); kids.forEach(k => g.add(k)); return g; }
function setColor(m, hex) { m.material.color.copy(C(hex)); }

// ---------- characters ----------
function Lion() { // Sheru Bhai: lion head, white three-piece suit, shades, gold chain
  const g = new THREE.Group(), U = g.userData;
  const legL = grp(limb(0.17, 0.85, '#f4f1ea')), legR = grp(limb(0.17, 0.85, '#f4f1ea')); at(legL, -0.22, 0.95, 0); at(legR, 0.22, 0.95, 0);
  const shoeL = sph(0.2, '#1b1410', 1, .6, 1.5); at(shoeL, 0, -0.9, 0.12); legL.add(shoeL); const shoeR = shoeL.clone(); legR.add(shoeR);
  const torso = grp(sph(0.62, '#f7f4ec', 1, 1.2, 0.78), at(sph(0.2, '#14110f', .75, 1.3, .3), 0, 0.1, 0.46), at(sph(0.07, '#e3a530'), 0, 0.28, 0.5));
  at(torso, 0, 1.75, 0);
  const chain = mk(new THREE.TorusGeometry(0.32, 0.035, 8, 28), '#e3a530', 0.3); chain.rotation.x = 1.25; at(chain, 0, 2.2, 0.28); chain.scale.set(1, 1.2, 1);
  const pend = sph(0.1, '#e3a530', 1, 1, .5, .3); at(pend, 0, 1.78, 0.52);
  const armL = grp(limb(0.13, 0.75, '#f7f4ec')), armR = grp(limb(0.13, 0.75, '#f7f4ec')); at(armL, -0.7, 2.15, 0); at(armR, 0.7, 2.15, 0);
  [armL, armR].forEach(a => { const f = sph(0.17, '#e0a458'); f.position.y = -0.82; a.add(f); });
  const head = new THREE.Group(); at(head, 0, 2.75, 0.05);
  const mane = []; const rr = mulberry32(5);
  for (let i = 0; i < 26; i++) { const a = i / 26 * Math.PI * 2; const s = sph(0.2 + rr() * .06, i % 3 ? '#b4602a' : '#8e4519', 1, 1.15, 1); s.position.set(Math.cos(a) * 0.56, Math.sin(a) * 0.58, -0.12 - rr() * .06); head.add(s); mane.push(s); }
  head.add(at(sph(0.6, '#a5531f', 1, 1.02, .75), 0, 0, -0.18));
  head.add(sph(0.46, '#e6a95a', 1, 1.04, 0.95));
  const snout = sph(0.3, '#f2c98b', 1.15, .8, .9); at(snout, 0, -0.12, 0.38); head.add(snout);
  head.add(at(sph(0.1, '#2a1812', 1.3, .85, .8), 0, -0.01, 0.6));
  const jaw = new THREE.Group(); at(jaw, 0, -0.2, 0.3); const jw = sph(0.24, '#f2c98b', 1.1, .55, .95); at(jw, 0, -0.06, 0.1); const mouthIn = sph(0.2, '#3b0f0c', 1, .3, .9); at(mouthIn, 0, 0.02, 0.1); jaw.add(mouthIn, jw); head.add(jaw);
  const earL = sph(0.15, '#c97b34', 1, 1, .5), earR = earL.clone(); at(earL, -0.38, 0.4, 0.05); at(earR, 0.38, 0.4, 0.05); head.add(earL, earR);
  const shade = grp(at(sph(0.17, '#0b0b0e', 1.2, .8, .45), -0.2, 0.1, 0.42), at(sph(0.17, '#0b0b0e', 1.2, .8, .45), 0.2, 0.1, 0.42), at(box(0.1, 0.04, 0.04, '#0b0b0e'), 0, 0.12, 0.45)); head.add(shade);
  const glint = sph(0.03, '#ffffff', 1, 1, 1); at(glint, -0.26, 0.14, 0.6); head.add(glint);
  g.add(legL, legR, torso, chain, pend, armL, armR, head);
  Object.assign(U, { legL, legR, torso, armL, armR, head, jaw, shade, chain, talk(a) { jaw.rotation.x = a * 0.5; jaw.scale.y = 1 + a * .3; } });
  return g;
}
function Croc(skin = '#5f9e3b') { // Magar Seth: croc moneylender, maroon vest, white topi, gold chains
  const g = new THREE.Group(), U = g.userData;
  const body = sph(0.8, '#7a1f2b', 1, 1.05, .85); at(body, 0, 1.2, 0);
  const belly = sph(0.62, '#e9d9a8', .9, 1, .5); at(belly, 0, 1.15, 0.45);
  const legL = grp(limb(0.2, 0.7, skin)), legR = grp(limb(0.2, 0.7, skin)); at(legL, -0.35, 0.72, 0.05); at(legR, 0.35, 0.72, 0.05);
  const tail = grp(sph(0.28, skin, .8, .8, 2.0)); at(tail, 0, 0.55, -0.9);
  const chain = mk(new THREE.TorusGeometry(0.45, 0.05, 8, 28), '#e3a530', 0.3); chain.rotation.x = 1.3; at(chain, 0, 1.78, 0.32);
  const armL = grp(limb(0.15, 0.75, skin)), armR = grp(limb(0.15, 0.75, skin)); at(armL, -0.85, 1.75, 0.05); at(armR, 0.85, 1.75, 0.05);
  const head = new THREE.Group(); at(head, 0, 2.35, 0.15);
  head.add(sph(0.5, skin, 1.1, .95, 1));
  const upper = sph(0.42, skin, 1.0, .5, 1.5); at(upper, 0, -0.08, 0.7); head.add(upper);
  const jaw = new THREE.Group(); at(jaw, 0, -0.2, 0.25);
  const low = sph(0.4, skin, 1.0, .4, 1.5); at(low, 0, -0.1, 0.45); const inn = sph(0.36, '#4a1010', 1, .3, 1.35); at(inn, 0, 0.02, 0.45); jaw.add(inn, low);
  const rr = mulberry32(9); for (let i = 0; i < 7; i++) { const t = mk(new THREE.ConeGeometry(0.035, 0.1, 8), '#fffaf0'); t.position.set(-0.27 + i * 0.09, 0.07, 0.55 + (i % 2) * .22); t.rotation.x = Math.PI; jaw.add(t); const t2 = t.clone(); t2.position.y = -0.04; t2.position.z -= .0; t2.rotation.x = 0; }
  head.add(jaw);
  const eyeL = grp(sph(0.14, skin, 1, 1, 1), at(sph(0.1, '#fff6d8'), 0, 0.03, 0.08), at(sph(0.05, '#111'), 0, 0.03, 0.17)), eyeR = eyeL.clone(); at(eyeL, -0.25, 0.4, 0.1); at(eyeR, 0.25, 0.4, 0.1); head.add(eyeL, eyeR);
  const topi = cyl(0.36, 0.42, 0.28, '#f1ead8'); at(topi, 0, 0.62, -0.05); head.add(topi);
  const nost = sph(.04, '#1c3510'); at(nost, -.1, .08, 1.18); head.add(nost, at(nost.clone(), .1, .08, 1.18));
  g.add(body, belly, legL, legR, tail, chain, armL, armR, head);
  Object.assign(U, { body, legL, legR, armL, armR, head, jaw, eyeL, eyeR, tail, skin, talk(a) { jaw.rotation.x = a * 0.45; } });
  return g;
}
function Critter(opts) { // villager: body color, ears kind, size
  const { col = '#c98a52', kind = 'round', s = 1, cloth = '#4a7fb5' } = opts; const g = new THREE.Group(), U = g.userData;
  const body = sph(0.42, cloth, 1, 1.15, .85); at(body, 0, 0.95, 0);
  const legL = grp(limb(0.11, 0.5, col)), legR = grp(limb(0.11, 0.5, col)); at(legL, -0.15, 0.55, 0); at(legR, 0.15, 0.55, 0);
  const armL = grp(limb(0.09, 0.5, col)), armR = grp(limb(0.09, 0.5, col)); at(armL, -0.45, 1.2, 0); at(armR, 0.45, 1.2, 0);
  const head = new THREE.Group(); at(head, 0, 1.65, 0.03); head.add(sph(0.36, col, 1, 1, .95));
  head.add(at(sph(0.15, '#f2d3a5', 1.1, .8, .8), 0, -0.1, 0.28), at(sph(0.04, '#2a1812'), 0, -0.04, 0.4));
  const eL = grp(sph(0.07, '#fff'), at(sph(0.035, '#111'), 0, 0, 0.05)); at(eL, -0.14, 0.1, 0.3); const eR = eL.clone(); at(eR, 0.14, 0.1, 0.3); head.add(eL, eR);
  if (kind === 'round') { head.add(at(sph(0.13, col), -0.26, 0.28, 0), at(sph(0.13, col), 0.26, 0.28, 0)); }
  if (kind === 'long') { head.add(at(sph(0.1, col, 1, 3.2, .6), -0.14, 0.62, 0), at(sph(0.1, col, 1, 3.2, .6), 0.14, 0.62, 0)); }
  if (kind === 'horn') { const h1 = mk(new THREE.ConeGeometry(0.07, 0.3, 10), '#efe3c4'); at(h1, -0.18, 0.4, 0); h1.rotation.z = .4; const h2 = h1.clone(); at(h2, 0.18, 0.4, 0); h2.rotation.z = -.4; head.add(h1, h2, at(sph(0.1, col, .8, 1.5, .5), -0.34, 0.1, 0), at(sph(0.1, col, .8, 1.5, .5), 0.34, 0.1, 0)); }
  const jaw = at(sph(0.1, '#3b0f0c', 1.3, .3, .8), 0, -0.16, 0.3); jaw.visible = false; head.add(jaw);
  g.add(body, legL, legR, armL, armR, head); g.scale.setScalar(s);
  Object.assign(U, { body, legL, legR, armL, armR, head, jaw, talk(a) { jaw.visible = a > .15; jaw.scale.y = .3 + a } });
  return g;
}
function Gilli() { // squirrel kid
  const g = Critter({ col: '#d9822b', kind: 'round', s: .62, cloth: '#e8c34a' }); const U = g.userData;
  const tail = sph(0.35, '#e6953d', .7, 1.9, .7); at(tail, 0, 1.0, -0.5); tail.rotation.x = -0.4; g.add(tail); U.tail = tail;
  return g;
}
function Matka(r = 0.26, col = '#b4562a') { const g = new THREE.Group(); g.add(sph(r, col, 1, .95, 1)); const neck = cyl(r * .55, r * .7, r * .5, col); at(neck, 0, r * .9, 0); g.add(neck); const lip = mk(new THREE.TorusGeometry(r * .58, r * .07, 8, 20), col); lip.rotation.x = Math.PI / 2; at(lip, 0, r * 1.15, 0); g.add(lip); return g; }
function Well() {
  const g = new THREE.Group(), U = g.userData;
  const rr = mulberry32(3);
  for (let i = 0; i < 18; i++) { const a = i / 18 * Math.PI * 2; const b = box(0.62, 0.34, 0.3, ['#9a8f7f', '#8a7f70', '#a89d8b'][i % 3]); b.position.set(Math.cos(a) * 1.0, 0.17, Math.sin(a) * 1.0); b.rotation.y = -a + Math.PI / 2; g.add(b); const b2 = b.clone(); b2.position.y = 0.5; b2.rotation.y += 0.17; g.add(b2); }
  const inn = cyl(0.9, 0.9, 0.05, '#0d1d2a'); at(inn, 0, 0.62, 0); g.add(inn); U.water = inn;
  const pL = box(0.14, 2.5, 0.14, '#6b4423'); at(pL, -1.15, 1.3, 0); const pR = pL.clone(); at(pR, 1.15, 1.3, 0); const beam = box(2.6, 0.14, 0.14, '#6b4423'); at(beam, 0, 2.5, 0);
  const roll = cyl(0.1, 0.1, 2.0, '#8b5a2b'); roll.rotation.z = Math.PI / 2; at(roll, 0, 2.2, 0);
  const rope = cyl(0.025, 0.025, 1.0, '#c9b27a'); at(rope, 0, 1.7, 0); const bucket = cyl(0.2, 0.15, 0.3, '#7b4a22'); at(bucket, 0, 1.1, 0);
  g.add(pL, pR, beam, roll, rope, bucket); Object.assign(U, { rope, bucket, roll }); return g;
}
function Hut(seed, col = '#d9b88a') { const g = new THREE.Group(); g.add(at(cyl(1.3, 1.3, 1.5, col, 16), 0, 0.75, 0)); g.add(at(mk(new THREE.ConeGeometry(1.7, 1.2, 16), '#c9a13c'), 0, 2.1, 0)); g.add(at(box(0.5, 0.9, 0.1, '#5a3a1e'), 0, 0.45, 1.28)); return g; }
function Tree(s = 1) { const g = new THREE.Group(); g.add(at(cyl(0.18, 0.28, 2.2, '#6b4a2a', 10), 0, 1.1, 0)); [[0, 2.8, 0, 1.1], [-.7, 2.4, .2, .8], [.7, 2.5, -.2, .85], [0, 3.5, 0, .7]].forEach(([x, y, z, r]) => g.add(at(sph(r, '#5f8f3a'), x, y, z))); g.scale.setScalar(s); return g; }
function village(ground = '#d8b077', far = '#c9a06a') {
  const gr = mk(new THREE.PlaneGeometry(200, 200), ground, .95, false); gr.rotation.x = -Math.PI / 2; scene.add(gr);
  const path = mk(new THREE.PlaneGeometry(4, 120), '#c79a5e', .95, false); path.rotation.x = -Math.PI / 2; path.position.y = 0.01; path.position.z = 20; scene.add(path);
  [[-9, -6], [-5, -14], [8, -8], [12, -16], [-13, -12], [4, -20]].forEach(([x, z], i) => scene.add(at(Hut(i), x, 0, z)));
  [[-7, -3, 1.2], [9, -3, 1.4], [-11, -8, 1.3], [14, -10, 1.6], [2, -12, 1.5]].forEach(([x, z, s]) => scene.add(at(Tree(s), x, 0, z)));
}
function dust(n, seed = 2) { const rr = mulberry32(seed); const a = []; for (let i = 0; i < n; i++) { const m = sph(0.35, '#e3c692', 1, .8, 1, 1); m.castShadow = false; m.userData = { x: (rr() - .5) * 3, z: (rr() - .5) * 2, v: .5 + rr(), s: .6 + rr() }; scene.add(m); a.push(m); } return a; }
function sweat(n) { const a = []; for (let i = 0; i < n; i++) { const m = sph(0.045, '#8fd3ff', 1, 1.5, 1, .2); m.castShadow = false; m.visible = false; scene.add(m); a.push(m); } return a; }
// speech timing: LINES = [[t0,t1,'S'|'M'|'G'|'N'],...] relative to scene start
function talking(who, t) { for (const [a, b, w] of LINES) if (w === who && t >= a && t <= b) return 0.45 + 0.45 * Math.abs(Math.sin(t * 17)); return 0; }
function walk(c, t, sp = 1, amp = .5) { const U = c.userData, s = Math.sin(t * sp * 5.2); U.legL.rotation.x = s * amp; U.legR.rotation.x = -s * amp; U.armL.rotation.x = -s * amp * .8; U.armR.rotation.x = s * amp * .8; c.position.y = Math.abs(Math.cos(t * sp * 5.2)) * 0.05; }
window.seek = async function (t) { frame(t); renderer.render(scene, camera); };
