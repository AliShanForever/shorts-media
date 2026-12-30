// Lantern helpers v2 (needs knuckles EXTRA + lantern_avatars.js)
function Counter(w = 3.2, h = 1.25, bg = '#ffffff', fg = '#136a73') { const c = document.createElement('canvas'); c.width = 512; c.height = 200; const x = c.getContext('2d');
  const tx = new THREE.CanvasTexture(c); tx.encoding = THREE.sRGBEncoding; const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: tx, transparent: true })); let last = null;
  m.userData.set = (s) => { if (s === last) return; last = s; x.clearRect(0, 0, 512, 200); x.fillStyle = bg; x.beginPath(); x.roundRect(8, 8, 496, 184, 40); x.fill(); x.fillStyle = fg; x.font = 'bold 118px sans-serif'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(s, 256, 108); tx.needsUpdate = true; };
  return m; }
function pop(m, t, t0, k = .22) { const a = sstep(t0 - .05, t0 + k, t); m.visible = a > 0; m.scale.setScalar(.001 + a); m.rotation.z = Math.sin(t * 5) * .04; return a; }
function Gum(r = .4) { const g = new THREE.Group(); g.add(sph(r, '#ff6fa8', 1.1, .9, 1)); g.add(at(sph(r * .45, '#ff8fbf', 1, 1, .8), -r * .3, r * .3, r * .5)); return g; }
function Stomach() { const g = new THREE.Group(); const o = sph(1.5, '#f4a09a', 1.1, 1.25, .8); ghost(o, null, .5); o.castShadow = false; g.add(o); const inn = sph(1.2, '#d46a6a', 1.05, 1.2, .6); ghost(inn, null, .5); inn.castShadow = false; g.add(inn);
  const top = cyl(.28, .28, .9, '#f4a09a'); at(top, -.7, 1.8, 0); top.rotation.z = .3; g.add(top); const bot = cyl(.28, .28, .9, '#f4a09a'); at(bot, 1.2, -1.1, 0); bot.rotation.z = 1.2; g.add(bot); return g; }
function Mouse() { const g = new THREE.Group(); g.add(at(sph(.55, '#b8b0a8', 1.3, .95, 1), 0, .55, 0), at(sph(.34, '#c8c0b8', 1, 1, 1), .75, .62, 0), at(sph(.2, '#e8a0a8', 1, 1, .4), .62, 1.0, .25), at(sph(.2, '#e8a0a8', 1, 1, .4), .62, 1.0, -.25), at(sph(.07, '#e8708a'), 1.07, .58, 0), at(sph(.05, '#111'), .95, .75, .2), at(sph(.05, '#111'), .95, .75, -.2));
  const tail = mk(new THREE.TorusGeometry(.5, .04, 6, 16, Math.PI * 1.2), '#e8a0a8'); at(tail, -.95, .45, 0); tail.rotation.z = 2.4; g.add(tail); [[-.3, 0], [.3, 0]].forEach(([x]) => g.add(at(sph(.14, '#b8b0a8', 1, .6, 1), x, .08, .3))); return g; }
function SkinModel(n = 3) { const g = new THREE.Group(), U = g.userData; const sp = 3.0 / n; g.add(at(box(3.0, 1.5, 1.6, '#f2b58a'), 0, -.75, 0)); g.add(at(box(3.0, .16, 1.6, '#e8946a'), 0, -.08, 0)); g.add(at(box(3.0, .2, 1.62, '#f8d8b8'), 0, -.4, 0)); U.hairs = []; U.muscles = []; U.bumps = []; U.pockets = [];
  for (let i = 0; i < n; i++) { const x = -1.5 + sp * (i + .5); const H = new THREE.Group(); at(H, x, 0, .5); const hr = cyl(.045, .06, 1.4, '#3b2a20'); at(hr, 0, .7, 0); H.add(hr); g.add(H); U.hairs.push(H);
    const pk = cyl(.17, .12, .55, '#8a4a38'); at(pk, x, -.3, .82); g.add(pk); U.pockets.push(pk);
    const m = cyl(.08, .08, .9, '#d8403a'); const ang = -2.4; at(m, x + .42, -.8, .84); m.rotation.z = ang; g.add(m); U.muscles.push(m); m.userData.y0 = -.8;
    const b = sph(.34, '#f2b58a', 1, .25, 1); at(b, x, .02, .5); b.scale.y = .001; g.add(b); U.bumps.push(b); }
  U.set = u => { U.hairs.forEach((h, i) => { h.rotation.z = lerp(1.2, 0, u) * (i % 2 ? .9 : 1); }); U.muscles.forEach(m => { m.scale.y = 1 - .28 * u; m.material.color.copy(C(u > .5 ? '#ff5a4a' : '#d8403a')); }); U.bumps.forEach(b => { b.scale.y = Math.max(.001, .7 * u); b.position.y = .02 + .1 * u; }); };
  U.set(0); return g; }
function G2(U, n, t, k) { if (k > .001) Gesture(U, n, t, k); }
