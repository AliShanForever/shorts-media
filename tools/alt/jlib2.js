// Jungle Ka Boss shared scene helpers v2 (clay look). Needs clay_lib.js first. New creature builders + 3 sets + act() helper.
function KS(K) { return K.map(k => [k[0] * D, k[1], k[2], k[3]]); }
function camKeys(t, K) { let a = K[0], b = K[K.length - 1]; for (let i = 0; i < K.length - 1; i++) if (t >= K[i][0] && t < K[i + 1][0]) { a = K[i]; b = K[i + 1]; break; }
  const k = t <= K[0][0] ? 0 : (t >= K[K.length - 1][0] ? 1 : sstep(a[0], b[0], t)); const L = (p, q) => p.map((v, i) => lerp(v, q[i], k));
  setCam(L(a[1], b[1]), L(a[2], b[2]), lerp(a[3] || 36, b[3] || 36, k)); }
function face(c, ang) { c.rotation.y = ang; c.userData.ang = ang; }
function labelTex(txt, bg, fg) { const c = document.createElement('canvas'); c.width = 1024; c.height = 256; const g = c.getContext('2d'); g.fillStyle = bg; g.fillRect(0, 0, 1024, 256); g.strokeStyle = fg; g.lineWidth = 10; g.strokeRect(12, 12, 1000, 232);
  let fs = 120; g.font = 'bold ' + fs + 'px sans-serif'; while (g.measureText(txt).width > 940) { fs -= 6; g.font = 'bold ' + fs + 'px sans-serif'; }
  g.fillStyle = fg; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, 512, 136); const t = new THREE.CanvasTexture(c); t.encoding = THREE.sRGBEncoding; return t; }
function signBoard(txt, bg, fg, w, h) { return new THREE.Mesh(new THREE.BoxGeometry(w, h, .1), [0, 1, 2, 3, 4, 5].map(i => new THREE.MeshBasicMaterial(i === 4 ? { map: labelTex(txt, bg, fg) } : { color: C('#2b1a10') }))); }
function basic(geo, hex) { return new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ color: C(hex) })); }
function cone(r, h, hex, seg = 12) { return mk(new THREE.ConeGeometry(r, h, seg), hex); }
function dirCone(r, h, hex, dx, dy, dz) { const c = cone(r, h, hex, 6); c.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), new THREE.Vector3(dx, dy, dz).normalize()); return c; }
// ---- placement + acting ----
function P(o, x, y, z, ang = 0, s = 1) { o.position.set(x, y, z); o.rotation.y = ang; const b = o.userData.base = { x, y, z, ang, sx: o.scale.x * s, sy: o.scale.y * s, sz: o.scale.z * s }; o.scale.set(b.sx, b.sy, b.sz); scene.add(o); return o; }
function rst(o) { const b = o.userData.base, U = o.userData; o.position.set(b.x, b.y, b.z); o.rotation.set(0, b.ang, 0); o.scale.set(b.sx, b.sy, b.sz);
  ['armL', 'armR', 'head', 'legL', 'legR'].forEach(k => { if (U[k]) U[k].rotation.set(0, 0, 0); }); }
function mv(o, x0, z0, x1, z1, a, b, t) { const k = sstep(a, b, t); const bs = o.userData.base; bs.x = lerp(x0, x1, k); bs.z = lerp(z0, z1, k); return k; }
function W_(t, a, b) { return sstep(a, a + .15, t) * (1 - sstep(b - .15, b, t)); }
function act(o, kind, t, a, b) { const w = W_(t, a, b); if (w <= 0) return 0; const U = o.userData;
  if (kind === 'point') { U.armR.rotation.x = -1.4 * w; U.armR.rotation.z = .15; }
  if (kind === 'pointL') { U.armL.rotation.x = -1.4 * w; U.armL.rotation.z = -.15; }
  if (kind === 'wave') { U.armR.rotation.z = -2.2 * w; U.armR.rotation.x = Math.sin(t * 9) * .4 * w; }
  if (kind === 'up') { U.armL.rotation.z = 2.5 * w; U.armR.rotation.z = -2.5 * w; }
  if (kind === 'hold') { U.armL.rotation.x = -1.0 * w; U.armR.rotation.x = -1.0 * w; }
  if (kind === 'shake') { o.rotation.z += Math.sin(t * 38) * .09 * w; o.position.x += Math.sin(t * 31) * .04 * w; }
  if (kind === 'jump') { o.position.y += Math.abs(Math.sin(t * 8)) * .3 * w; U.armL.rotation.z = 2.2 * w; U.armR.rotation.z = -2.2 * w; }
  if (kind === 'laugh') { o.position.y += Math.abs(Math.sin(t * 14)) * .09 * w; U.head.rotation.x = -.25 * w; }
  if (kind === 'cower') { U.head.rotation.x = .5 * w; o.scale.y *= 1 - .16 * w; U.armL.rotation.x = -1.6 * w; U.armR.rotation.x = -1.6 * w; }
  if (kind === 'bow') { U.head.rotation.x = .55 * w; o.rotation.x = .2 * w; }
  if (kind === 'sway') { o.rotation.z += Math.sin(t * 2.2) * .08 * w; o.rotation.y += Math.sin(t * 1.5) * .15 * w; }
  if (kind === 'lean') { o.rotation.x = -.25 * w; }
  if (kind === 'shrug') { U.armL.rotation.z = 1.1 * w; U.armR.rotation.z = -1.1 * w; U.head.rotation.z = Math.sin(t * 3) * .12 * w; }
  return w; }
function idle(o, t, ph = 0) { o.position.y += Math.abs(Math.sin(t * 2.2 + ph)) * .012; o.userData.head.rotation.y += Math.sin(t * 1.3 + ph) * .06; }
function tk(o, who, t) { if (o.userData.talk) o.userData.talk(talking(who, t)); }
function LT(i) { return LINES[i][0]; } function LE(i) { return LINES[i][1]; }
// ---- creatures ----
function Rhino() { const g = Critter({ col: '#8b9099', kind: 'none', cloth: '#b3261e', s: 1.5 }); const U = g.userData, h = U.head; g.scale.x *= 1.2;
  h.add(at(sph(.22, '#a3a8b0', 1.3, .8, .9), 0, -.12, .3)); const hn = cone(.1, .42, '#efe6d2'); at(hn, 0, .02, .6); hn.rotation.x = Math.PI / 2 - .7; h.add(hn); const hn2 = cone(.06, .22, '#efe6d2'); at(hn2, 0, .2, .5); hn2.rotation.x = Math.PI / 2 - .5; h.add(hn2);
  [-.3, .3].forEach(x => h.add(at(sph(.1, '#7a7f88', 1, 1.4, .6), x, .34, -.05))); g.add(at(box(.5, .12, .06, '#e8c34a'), 0, .8, .37)); g.add(at(box(.14, .14, .08, '#e8c34a'), 0, .8, .4)); return g; }
function Tortoise() { const g = Critter({ col: '#8fbf5a', kind: 'none', cloth: '#f2c230', s: .62 }); const U = g.userData; const sh = sph(.55, '#5b8a3a', 1, .9, .95); at(sh, 0, 1.05, -.38); g.add(sh);
  [[0, .3, .3], [-.3, 0, .3], [.3, 0, .3], [0, -.3, .3]].forEach(([x, y, z]) => { const p = sph(.17, '#3f6a2b', 1, .5, .6); at(p, x * .8, 1.05 + y * .8 + .1, -.38 - .35 - z * .3); g.add(p); });
  U.head.add(at(sph(.3, '#8fbf5a', 1.05, 1.05, 1), 0, 0, 0)); U.head.scale.setScalar(1.1);
  const torch = new THREE.Group(); torch.add(at(cyl(.06, .08, .34, '#c0392b'), 0, 0, 0), at(sph(.09, '#fff3a0'), 0, .2, 0)); torch.rotation.x = Math.PI / 2; at(torch, 0, -.52, .22); U.armR.add(torch); U.torch = torch;
  const beam = mk(new THREE.ConeGeometry(.9, 2.6, 20, 1, true), '#fff6b0'); beam.material.transparent = true; beam.material.opacity = .28; beam.material.depthWrite = false; beam.material.side = THREE.DoubleSide; beam.castShadow = false;
  beam.rotation.x = -Math.PI / 2; at(beam, 0, -.52, 1.5); U.armR.add(beam); beam.visible = false; U.beam = beam; return g; }
function Hippo() { const g = Critter({ col: '#8f7da6', kind: 'round', cloth: '#f4f4ee', s: 1.45 }); const U = g.userData, h = U.head; g.scale.x *= 1.25;
  h.add(at(sph(.32, '#a899bd', 1.5, .6, .8), 0, -.2, .4)); [-.12, .12].forEach(x => h.add(at(sph(.035, '#3a2a40'), x, -.1, .66)));
  const hat = cyl(.2, .24, .3, '#ffffff', 18); at(hat, 0, .5, 0); h.add(hat); h.add(at(sph(.3, '#ffffff', 1, .75, 1), 0, .74, 0)); g.add(at(box(.6, .8, .05, '#ffffff'), 0, .85, .38)); g.add(at(box(.55, .1, .06, '#d35a3a'), 0, 1.15, .4)); return g; }
function Porcupine() { const g = Critter({ col: '#9b6f45', kind: 'round', cloth: '#3a7ab5', s: .62 }); const U = g.userData, h = U.head;
  for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 1.2 - .1; const c = dirCone(.05, .5, i % 2 ? '#2b2018' : '#e9dcc0', Math.sin(a) * .3, Math.cos(a) * .8 + .1, -.8); at(c, Math.cos(a * 1.1 + 1.5) * .3, .12 + Math.sin(a) * .26, -.28); h.add(c); }
  for (let i = 0; i < 14; i++) { const x = ((i % 7) - 3) * .13, y = .95 + Math.floor(i / 7) * .3; const c = dirCone(.06, .55, i % 2 ? '#2b2018' : '#e9dcc0', x * .5, .3, -1); at(c, x, y, -.38); g.add(c); }
  h.add(at(cone(.06, .18, '#2b2018'), 0, -.02, .46)); h.children[h.children.length - 1].rotation.x = Math.PI / 2; return g; }
function Buffalo() { const g = Critter({ col: '#3b3b46', kind: 'none', cloth: '#7a1f4a', s: 1.55 }); const U = g.userData, h = U.head; g.scale.x *= 1.15;
  [-1, 1].forEach(sx => { const hn = mk(new THREE.TorusGeometry(.34, .07, 8, 20, Math.PI * 1.15), '#d9d0b0'); at(hn, sx * .36, .3, 0); hn.rotation.z = sx > 0 ? -.4 : Math.PI + .4 - Math.PI * 1.15 + .2; h.add(hn); h.add(at(sph(.1, '#3b3b46', .8, 1.4, .6), sx * .4, .02, 0)); });
  h.add(at(sph(.22, '#555563', 1.3, .85, 1), 0, -.12, .3)); const ch = mk(new THREE.TorusGeometry(.4, .04, 8, 24), '#e3a530', .3); ch.rotation.x = 1.25; at(ch, 0, 1.35, .3); g.add(ch);
  g.add(at(sph(.09, '#e3a530', 1, 1, .5, .3), 0, 1.05, .42)); [-.2, .2].forEach(x => h.add(at(sph(.04, '#e3a530'), x * 1.9, -.1, 0))); return g; }
function Giraffe() { const g = Critter({ col: '#e6b84a', kind: 'none', cloth: '#1d5fa0', s: 1.0 }); const U = g.userData, h = U.head;
  const neck = cyl(.14, .2, 1.3, '#e6b84a'); at(neck, 0, 2.15, -.05); g.add(neck); h.position.y = 2.95; h.position.z = .12;
  for (let i = 0; i < 9; i++) { const sp = sph(.07, '#b8742a', 1, 1, .4); const a = i * 2.1; at(sp, Math.sin(a) * .17, 1.65 + i * .13, Math.cos(a) * .17 - .05 + .1); sp.lookAt(0, 0, 0); g.add(sp); }
  [-.14, .14].forEach(x => { h.add(at(cyl(.03, .03, .22, '#b8742a'), x, .42, 0)); h.add(at(sph(.06, '#6a4a1a'), x, .55, 0)); });
  h.add(at(sph(.2, '#f0cf7a', 1.2, .8, 1), 0, -.12, .3)); g.add(at(box(.3, .1, .06, '#d3392a'), 0, 1.5, .38)); return g; }
function Sparrow() { const g = Critter({ col: '#b57a45', kind: 'none', cloth: '#e2527a', s: .62 }); const U = g.userData, h = U.head;
  const bk = cone(.08, .26, '#f2a830'); at(bk, 0, -.05, .5); bk.rotation.x = Math.PI / 2; h.add(bk); h.add(at(cone(.05, .2, '#6a4224'), 0, .42, 0)); const sk = cone(.55, .6, '#e2527a', 20); at(sk, 0, .7, 0); g.add(sk);
  [-1, 1].forEach(s => h.add(at(sph(.06, '#e2527a'), s * .3, .2, -.05))); return g; }
function Gavel() { const g = new THREE.Group(); g.add(at(cyl(.03, .03, .4, '#6b4423'), 0, 0, 0), at(box(.2, .12, .12, '#6b4423'), 0, .2, 0)); return g; }
function Watch(r = .22) { const g = new THREE.Group(); g.add(at(cyl(r, r, .05, '#e3b53a', 28), 0, 0, 0), at(cyl(r * .85, r * .85, .06, '#fffbe8', 28), 0, 0, 0), at(box(.02, r * .6, .06, '#222'), 0, r * .25, 0), at(box(r * .5, .02, .07, '#222'), r * .2, 0, 0)); g.rotation.x = Math.PI / 2; const o = new THREE.Group(); o.add(g); const ring = mk(new THREE.TorusGeometry(.06, .015, 6, 12), '#e3b53a'); at(ring, 0, r * 1.05, 0); o.add(ring); return o; }
function Laddoo() { return sph(.13, '#f08a1c', 1, .9, 1); }
function Paddle(n = '9') { const g = new THREE.Group(); g.add(at(cyl(.025, .025, .5, '#6b4423'), 0, -.25, 0)); const s = signBoard(n, '#ffffff', '#b3261e', .6, .45); s.scale.set(1, 1, .3); at(s, 0, .1, 0); g.add(s); return g; }
// ---- sets ----
function starsAndSky(top, mid, bot, fogc, n = 80) { scene.background = skyTex([[0, top], [.55, mid], [1, bot]]); scene.fog = new THREE.Fog(C(fogc), 30, 90); const rr = mulberry32(11);
  for (let i = 0; i < n; i++) { const s = basic(new THREE.SphereGeometry(.07 + rr() * .06, 6, 6), '#fffbe0'); s.position.set((rr() - .5) * 60, 8 + rr() * 16, -28 - rr() * 10); scene.add(s); } }
function groundPlane(col) { const gr = mk(new THREE.PlaneGeometry(240, 240), col, .95, false); gr.rotation.x = -Math.PI / 2; gr.position.y = -.05; scene.add(gr); return gr; }
function screenTex() { const c = document.createElement('canvas'); c.width = 512; c.height = 288; const x = c.getContext('2d'); const t = new THREE.CanvasTexture(c); t.encoding = THREE.sRGBEncoding; let last = '';
  return { tex: t, set(mode, tt = 0) { if (mode + (mode === 'ghost' ? Math.floor(tt * 6) : '') === last) return; last = mode + (mode === 'ghost' ? Math.floor(tt * 6) : '');
    const gr = x.createLinearGradient(0, 0, 0, 288); if (mode === 'ghost') { gr.addColorStop(0, '#0a1020'); gr.addColorStop(1, '#2a3550'); } else { gr.addColorStop(0, '#3a6a9a'); gr.addColorStop(1, '#8ac07a'); } x.fillStyle = gr; x.fillRect(0, 0, 512, 288);
    if (mode === 'ghost') { const j = Math.sin(tt * 40) * 6; x.fillStyle = 'rgba(255,255,255,.9)'; x.beginPath(); x.moveTo(190 + j, 240); x.quadraticCurveTo(170 + j, 60, 256 + j, 50); x.quadraticCurveTo(342 + j, 60, 322 + j, 240); for (let i = 0; i < 5; i++) x.quadraticCurveTo(322 - i * 33 + j, 270 - (i % 2) * 20, 322 - (i + 1) * 26.4 + j, 240); x.fill();
      x.fillStyle = '#10182a'; x.beginPath(); x.ellipse(228 + j, 120, 16, 24, 0, 0, 7); x.ellipse(284 + j, 120, 16, 24, 0, 0, 7); x.fill(); x.beginPath(); x.ellipse(256 + j, 180, 20, 30, 0, 0, 7); x.fill(); }
    else { x.fillStyle = '#ffe9a0'; x.beginPath(); x.arc(400, 70, 36, 0, 7); x.fill(); x.fillStyle = '#4a7a3a'; x.fillRect(0, 210, 512, 78); x.fillStyle = '#fff'; x.font = 'bold 44px sans-serif'; x.textAlign = 'center'; x.fillText('BHOOT BANGLA', 256, 140); }
    t.needsUpdate = true; } }; }
function cinemaSet() { starsAndSky('#070a22', '#1b2050', '#3a2f5a', '#1b2050'); lights('#7f8fff', '#3a2a40', '#aab4ff', [-4, 10, 8], .8); groundPlane('#4a3a48');
  const st = screenTex(); st.set('title'); const scr = new THREE.Mesh(new THREE.PlaneGeometry(7.5, 4.2), new THREE.MeshBasicMaterial({ map: st.tex })); at(scr, 0, 4.0, -6); scene.add(scr);
  scene.add(at(box(8.1, 4.8, .2, '#1a1220'), 0, 4.0, -6.15)); scene.add(at(cyl(.1, .1, 2.2, '#2a2230'), -3.6, 1.0, -6), at(cyl(.1, .1, 2.2, '#2a2230'), 3.6, 1.0, -6));
  for (let i = 0; i < 14; i++) { const b = basic(new THREE.SphereGeometry(.1, 8, 8), i % 2 ? '#ffd35a' : '#ff7a5a'); b.position.set(-8 + i * 1.2, 6.6 - Math.sin(i / 13 * 3.14) * .8 * -1 - 1.0, -3.5); scene.add(b); }
  scene.add(at(box(14, .05, .05, '#2a2230'), 0, 5.7, -3.5));
  [[-5, -1.5], [5, -1.5], [-6.5, -4], [6.5, -4]].forEach(([x, z]) => { scene.add(at(box(2.4, .12, 1.0, '#8a4a2a'), x, .25, z)); });
  [[-12, -9, 3], [12, -10, 3.2], [-17, -6, 2.6]].forEach(([x, z, r]) => scene.add(at(Tree(r), x, 0, z))); return { screen: st, scr }; }
function halwaiSet(night) { if (night) { starsAndSky('#090c24', '#1c2250', '#4a3a60', '#1c2250', 60); lights('#7f8fff', '#3a2a40', '#b4bfff', [5, 10, 8], .75); groundPlane('#4a3a44'); const mn = basic(new THREE.SphereGeometry(1.2, 20, 20), '#fff6d0'); mn.position.set(-6, 9, -26); scene.add(mn); }
  else { scene.background = skyTex([[0, '#78b4e8'], [.55, '#f6dcae'], [1, '#f9e9c6']]); scene.fog = new THREE.Fog(C('#f6dcae'), 30, 90); lights('#cfe3ff', '#d9b078', '#fff1d0', [6, 14, 9], 1.1); groundPlane('#c9a878'); }
  scene.add(at(box(9, 5, .3, '#e4cfa0'), 0, 2.5, -6)); scene.add(at(box(6.2, 1.1, 1.5, '#8a5a2e'), 0, .55, -3.8)); scene.add(at(box(6.4, .15, 1.7, '#a8703a'), 0, 1.15, -3.8));
  for (let i = 0; i < 9; i++) { const b = box(1.1, .3, 3.0, i % 2 ? '#d33a2a' : '#fff4e0'); at(b, -4.4 + i * 1.1, 4.6 + (i % 2) * .02, -4.3); b.rotation.x = .35; scene.add(b); }
  const lad = []; [2.1, 3.0, 3.9].forEach((y, r) => { scene.add(at(box(6.4, .1, .9, '#6b4423'), 0, y - .4, -5.6)); for (let i = 0; i < 9; i++) { const l = Laddoo(); at(l, -3.0 + i * .75, y - .2, -5.6); l.castShadow = false; scene.add(l); lad.push(l); } });
  const sg = signBoard('MOTI MITHAI', '#8a1f2a', '#ffe08a', 4.0, .95); at(sg, 0, 5.4, -4.1); scene.add(sg); const lamp = basic(new THREE.SphereGeometry(.22, 12, 12), '#ffd980'); lamp.position.set(2.8, 4.1, -3.2); scene.add(lamp);
  const tray = box(1.2, .1, .8, '#c9c9d0'); at(tray, 1.8, 1.25, -3.8); scene.add(tray); [[-14, -10, 3], [13, -12, 3.2]].forEach(([x, z, r]) => scene.add(at(Tree(r), x, 0, z))); return { laddoos: lad, lamp }; }
function hallSet() { scene.background = skyTex([[0, '#f2a65a'], [.5, '#f9cf8e'], [1, '#fbe7c0']]); scene.fog = new THREE.Fog(C('#f9cf8e'), 30, 90); lights('#ffe9c4', '#c28a50', '#fff0d0', [-6, 12, 9], 1.15); groundPlane('#c9a070');
  scene.add(at(box(10, .5, 5, '#8a5a2e'), 0, .25, -3.5)); scene.add(at(box(11, 6, .3, '#7a1f4a'), 0, 3.4, -6.2)); const bn = signBoard('MELA NILAMI', '#2a1a4a', '#ffd35a', 5.6, 1.1); at(bn, 0, 5.6, -5.9); scene.add(bn);
  for (let i = 0; i < 12; i++) { const f = cone(.28, .55, ['#e8503a', '#f2c230', '#2fa86a', '#2a7fc0'][i % 4], 3); at(f, -5.5 + i, 6.55 - Math.sin(i / 11 * 3.14) * .5 * 0, -5.5); f.rotation.x = Math.PI; f.rotation.y = .5; scene.add(f); }
  scene.add(at(box(1.1, 1.3, .8, '#5a3a1e'), -3.3, 1.15, -2.2), at(box(.9, .1, .6, '#6b4423'), -3.3, 1.85, -2.2)); [-7, 7].forEach(x => { scene.add(at(box(3, .14, .8, '#7a4f2a'), x, .65, 1)); }); [[-12, -9, 3], [13, -10, 3.2]].forEach(([x, z, r]) => scene.add(at(Tree(r), x, 0, z))); return {}; }
