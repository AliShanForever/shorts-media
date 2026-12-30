// Jungle Ka Boss helpers v3 (run 2026-12-23): NEW creatures/props/sets. Needs clay_lib.js + jlib2.js first. Reuse code, never the old casts.
function tintAll(o, hex) { o.traverse(m => { if (m.userData && m.userData.skin && m.material) setColor(m, hex); }); }
function tagSkin(o) { o.traverse(m => { if (m.isMesh) m.userData.skin = true; }); return o; }
function Chameleon() { const g = Critter({ col: '#6fcf5a', kind: 'none', cloth: '#7a4fb0', s: .9 }); const U = g.userData, h = U.head;
  [U.legL, U.legR, U.armL, U.armR].forEach(tagSkin); h.children[0].userData.skin = true;
  [-1, 1].forEach(s => { const e = sph(.17, '#6fcf5a'); e.userData.skin = true; h.add(at(e, s * .27, .22, .1)); h.add(at(sph(.1, '#fff'), s * .3, .25, .22)); h.add(at(sph(.05, '#111'), s * .31, .26, .31)); });
  const cr = cone(.1, .4, '#e8a23a'); h.add(at(cr, 0, .5, -.05));
  const tail = mk(new THREE.TorusGeometry(.3, .07, 8, 24, Math.PI * 1.7), '#6fcf5a'); tail.userData.skin = true; at(tail, 0, .75, -.5); g.add(tail); U.tail = tail;
  for (let i = 0; i < 5; i++) { const d = sph(.07, '#3f9a3a'); d.userData.skin = true; g.add(at(d, (i - 2) * .17, 1.15 + (i % 2) * .1, .33)); } return g; }
function Zebra() { const g = Critter({ col: '#f6f4ee', kind: 'round', cloth: '#d86a9a', s: 1.0 }); const U = g.userData, h = U.head;
  h.add(at(sph(.2, '#3a3a40', 1.2, .8, .9), 0, -.12, .34)); for (let i = 0; i < 4; i++) { h.add(at(box(.5 - i * .06, .04, .05, '#26262c'), 0, .08 + i * .1 - .04, .33 - i * .04)); }
  for (let i = 0; i < 4; i++) g.add(at(box(.7, .05, .06, '#26262c'), 0, .85 + i * .17, .33));
  [-.15, .15].forEach(x => { const gl = mk(new THREE.TorusGeometry(.1, .018, 8, 20), '#c9a23a', .4); h.add(at(gl, x, .1, .38)); });
  h.add(at(sph(.17, '#26262c'), 0, .42, -.15)); const sh = mk(new THREE.TorusGeometry(.42, .09, 8, 24), '#7a4fb0'); sh.rotation.x = 1.4; g.add(at(sh, 0, 1.35, .05)); return g; }
function Boar() { const g = Critter({ col: '#8a6a50', kind: 'round', cloth: '#1d4fa0', s: 1.5 }); const U = g.userData, h = U.head; g.scale.x *= 1.2;
  const sn = cyl(.17, .17, .12, '#d9a68a'); sn.rotation.x = Math.PI / 2; h.add(at(sn, 0, -.1, .5)); [-.06, .06].forEach(x => h.add(at(sph(.025, '#3a2018'), x, -.1, .57)));
  [-1, 1].forEach(s => { const t = cone(.05, .24, '#f4efe0'); t.rotation.z = -s * .25; h.add(at(t, s * .15, -.16, .44)); });
  for (let i = 0; i < 5; i++) h.add(at(cone(.05, .2, '#3a2a20'), 0, .36 - i * .01, .15 - i * .1));
  h.add(at(sph(.37, '#1d4fa0', 1, .55, 1), 0, .22, -.02)); h.add(at(box(.34, .03, .22, '#1d4fa0'), 0, .2, .38)); g.add(at(sph(.1, '#f4efe0', 1, 1, .4), 0, 1.0, .42)); return g; }
function Otter() { const g = Critter({ col: '#8a5a38', kind: 'round', cloth: '#2fa8c8', s: .62 }); const U = g.userData, h = U.head;
  h.add(at(sph(.2, '#f0d8b8', 1.2, .8, .9), 0, -.12, .3)); const tl = cyl(.05, .12, 1.0, '#8a5a38'); tl.rotation.x = 1.2; g.add(at(tl, 0, .55, -.6));
  [-1, 1].forEach(s => [0, 1, 2].forEach(i => { const w = cyl(.008, .008, .26, '#fff'); w.rotation.z = Math.PI / 2 + (i - 1) * .2; h.add(at(w, s * .28, -.08 - i * .02, .4)); }));
  h.add(at(sph(.4, '#e8503a', 1, .65, 1), 0, .2, -.02)); return g; }
function Hornbill() { const g = Critter({ col: '#26262f', kind: 'none', cloth: '#e8503a', s: 1.3 }); const U = g.userData, h = U.head;
  const bk = cone(.15, .6, '#f2a830'); bk.rotation.x = Math.PI / 2; h.add(at(bk, 0, -.04, .62)); h.add(at(sph(.13, '#e8503a', 1, .6, 1.5), 0, .18, .55));
  h.add(at(box(.5, .09, .08, '#0b0b0e'), 0, .12, .38)); g.add(at(sph(.28, '#f4f4ee', 1, .8, .6), 0, 1.35, .3));
  [-1, 1].forEach(s => { const w = sph(.14, '#26262f', .4, 1.6, .9); g.add(at(w, s * .55, 1.0, -.1)); }); return g; }
function Armadillo() { const g = Critter({ col: '#b8a08a', kind: 'round', cloth: '#6a8aa0', s: .62 }); const U = g.userData, h = U.head;
  const sn = cone(.12, .34, '#d8c0a8'); sn.rotation.x = Math.PI / 2; h.add(at(sn, 0, -.08, .5));
  const sh = sph(.55, '#8a7866', 1, .9, 1); g.add(at(sh, 0, 1.0, -.38)); for (let i = 0; i < 4; i++) { const r = mk(new THREE.TorusGeometry(.5 - Math.abs(i - 1.5) * .06, .03, 6, 24), '#5a4a3c'); r.rotation.y = Math.PI / 2; r.rotation.z = 0; g.add(at(r, -.3 + i * .2, 1.0, -.38)); }
  const ball = new THREE.Group(); ball.add(sph(.62, '#8a7866')); for (let i = 0; i < 4; i++) { const r = mk(new THREE.TorusGeometry(.62, .035, 6, 28), '#5a4a3c'); r.rotation.x = Math.PI / 2 + i * .45; r.rotation.y = i * .5; ball.add(r); }
  ball.add(at(sph(.2, '#b8a08a', 1, 1, .6), 0, .2, .55)); ball.position.y = .65; ball.visible = false; g.add(ball); U.ball = ball; return g; }
function curl(o, on) { const U = o.userData; o.children.forEach(c => { c.visible = c === U.ball ? on : !on; }); }
function Cake(r = .6) { const g = new THREE.Group(); g.add(at(cyl(r, r, .3, '#f6dcb4', 28), 0, .15, 0), at(cyl(r * .72, r * .72, .26, '#f08aa8', 28), 0, .43, 0), at(cyl(r * .5, r * .5, .22, '#fff4e0', 24), 0, .67, 0));
  const fl = []; for (let i = 0; i < 5; i++) { const a = i / 5 * 6.28; const c = cyl(.02, .02, .2, '#4a90d9', 8); g.add(at(c, Math.cos(a) * r * .3, .9, Math.sin(a) * r * .3)); const f = sph(.045, '#ffd04a', 1, 1.6, 1); f.castShadow = false; g.add(at(f, Math.cos(a) * r * .3, 1.04, Math.sin(a) * r * .3)); fl.push(f); } g.userData.flames = fl; return g; }
function Confetti(n) { const a = []; for (let i = 0; i < n; i++) { const c = box(.14, .02, .09, ['#f2c230', '#e8503a', '#2fa86a', '#2a7fc0', '#d86a9a'][i % 5]); c.castShadow = false; c.visible = false; scene.add(c); a.push(c); }
  return { go(t0, t, spread = 4, top = 6) { a.forEach((c, i) => { const q = clamp((t - t0 - i * .02) * .55); c.visible = q > 0 && q < 1; c.position.set(-spread + (i * 0.73) % (2 * spread), top - q * (top + .2), -1 + (i % 6) * .5); c.rotation.set(q * 9 + i, q * 5, q * 4); }); } }; }
function Bat() { const g = new THREE.Group(); g.add(at(cyl(.035, .035, .45, '#6b4423'), 0, 0, 0), at(box(.16, .55, .06, '#d9b878'), 0, .45, 0)); return g; }
function Ball(r = .12, col = '#d02a2a') { return sph(r, col); }
function Stumps() { const g = new THREE.Group(); const s = []; [-.2, 0, .2].forEach(x => { const c = cyl(.045, .045, 1.0, '#f4e8c0'); g.add(at(c, x, .5, 0)); s.push(c); }); const b1 = box(.3, .04, .05, '#c9a23a'), b2 = box(.3, .04, .05, '#c9a23a'); g.add(at(b1, -.1, 1.04, 0), at(b2, .1, 1.04, 0)); g.userData = { s, b: [b1, b2] }; return g; }
function SheruGear(S, kind) { const U = S.userData, T = U.torso, H = U.head;
  if (kind === 'chef') { const ap = box(.8, .9, .06, '#e0422f'); T.add(at(ap, 0, -.2, .52)); T.add(at(box(.82, .08, .08, '#f4f4ee'), 0, .2, .53)); const hat = cone(.28, .5, '#f2c230'); H.add(at(hat, 0, .72, 0)); H.add(at(sph(.07, '#e0422f'), 0, .98, 0)); }
  if (kind === 'ump') { const cp = cyl(.46, .5, .2, '#f4f4ee', 24); H.add(at(cp, 0, .52, 0)); H.add(at(box(.5, .04, .3, '#f4f4ee'), 0, .46, .45)); T.add(at(box(.14, .3, .06, '#1d1d24'), -.55, .35, .1)); const wh = cyl(.05, .05, .12, '#222', 12); wh.rotation.z = Math.PI / 2; T.add(at(wh, .1, .45, .55)); }
  if (kind === 'guard') { const cp = sph(.47, '#e0422f', 1, .6, 1); H.add(at(cp, 0, .48, 0)); H.add(at(box(.5, .04, .3, '#e0422f'), 0, .42, .45)); T.add(at(box(.5, .12, .06, '#e0422f'), 0, .55, .53)); T.add(at(box(.1, .34, .06, '#fff'), 0, .0, .55)); T.add(at(box(.34, .1, .06, '#fff'), 0, .0, .56)); const wh = cyl(.05, .05, .12, '#222', 12); wh.rotation.z = Math.PI / 2; T.add(at(wh, .1, .4, .56)); } }
function partySet() { scene.background = skyTex([[0, '#ffb98a'], [.5, '#ffd9a8'], [1, '#fff0cc']]); scene.fog = new THREE.Fog(C('#ffd9a8'), 30, 90); lights('#ffe9c4', '#b88a50', '#fff0d0', [-5, 12, 9], 1.15); groundPlane('#7aa05a');
  scene.add(at(box(12, .3, 6.5, '#a8743a'), 0, -.15, -1)); for (let i = 0; i < 8; i++) scene.add(at(box(.02, .02, 6.5, '#7a4f2a'), -5.2 + i * 1.5, .01, -1));
  [-5.6, 5.6].forEach(x => scene.add(at(cyl(.12, .12, 2.4, '#6b4423'), x, 1.2, -3.8))); scene.add(at(box(11.4, .12, .12, '#6b4423'), 0, 2.4, -3.8)); scene.add(at(box(11.4, .1, .1, '#6b4423'), 0, 1.0, -3.8));
  scene.add(at(cyl(.9, 1.2, 9, '#6b4423'), 0, 4.5, -8)); [[-4, 8, -7, 3.2], [3, 9, -8, 3.6], [0, 11, -9, 3.0], [6, 7, -7, 2.6], [-7, 7, -8, 2.8]].forEach(([x, y, z, r]) => scene.add(at(sph(r, ['#3f8a3a', '#4f9a45', '#2f7a30'][(x + 9 | 0) % 3], 1, .8, 1), x, y, z)));
  const bn = signBoard('HAPPY 80 DADI', '#d84a7a', '#fff7d0', 5.4, 1.0); at(bn, 0, 3.9, -3.7); scene.add(bn);
  for (let i = 0; i < 12; i++) { const f = cone(.2, .4, ['#f2c230', '#e8503a', '#2fa86a', '#2a7fc0'][i % 4], 3); f.rotation.x = Math.PI; at(f, -5.4 + i * .98, 2.2 - Math.sin(i / 11 * 3.14) * .35, -3.6); scene.add(f); }
  const tb = box(2.6, .15, 1.2, '#8a5a2e'); at(tb, 0, 1.0, -2.0); scene.add(tb); [-1.1, 1.1].forEach(x => scene.add(at(box(.14, 1.0, .14, '#6b4423'), x, .5, -2.0)));
  const cake = Cake(); at(cake, 0, 1.08, -2.0); scene.add(cake);
  [[-4.6, -2.2], [4.8, -2.4]].forEach(([x, z]) => { scene.add(at(sph(.35, ['#e8503a', '#2a7fc0'][z < -2.3 ? 1 : 0]), x, .6, z)); }); return { cake }; }
function cricketSet() { scene.background = skyTex([[0, '#78b8ec'], [.55, '#bfe0f0'], [1, '#f2f4d8']]); scene.fog = new THREE.Fog(C('#bfe0f0'), 35, 100); lights('#cfe3ff', '#7aa05a', '#fff6d8', [6, 14, 9], 1.15); groundPlane('#6aa84f');
  scene.add(at(box(2.8, .03, 16, '#d9bf8a'), 0, .01, -1)); const st = Stumps(); at(st, 0, 0, -3.0); scene.add(st); const st2 = Stumps(); at(st2, 0, 0, 5.5); scene.add(st2);
  scene.add(at(box(12, .15, 1.4, '#6b4423'), 0, .9, -9)); scene.add(at(box(12, .15, 1.4, '#6b4423'), 0, 1.7, -10.4)); for (let r = 0; r < 2; r++) for (let i = 0; i < 14; i++) scene.add(at(sph(.28, ['#e8503a', '#f2c230', '#2fa86a', '#2a7fc0', '#d86a9a', '#9a6ad8'][(i + r * 2) % 6]), -5.8 + i * .9, 1.35 + r * .8, -9 - r * 1.4));
  const bn = signBoard('JUNGLE CUP FINAL', '#1d4fa0', '#ffe08a', 6.2, 1.2); at(bn, 0, 4.6, -11); scene.add(bn);
  for (let i = 0; i < 10; i++) scene.add(at(cone(.12, .35, '#fff', 8), -6 + i * 1.34, .18, -6.5)); [[-12, -12, 3], [13, -13, 3.2]].forEach(([x, z, r]) => scene.add(at(Tree(r), x, 0, z))); return { st, st2 }; }
function poolSet() { scene.background = skyTex([[0, '#58b8f0'], [.55, '#a8dcf6'], [1, '#f6f2d8']]); scene.fog = new THREE.Fog(C('#a8dcf6'), 35, 100); lights('#d8ecff', '#a8c8b8', '#fff6d8', [-5, 14, 9], 1.15); groundPlane('#d8e8e0');
  scene.add(at(box(14, .2, 8, '#f2ece0'), 0, -.1, 1)); const wt = mk(new THREE.BoxGeometry(9, .06, 5.2), '#32b0dc', .15, false); wt.material.transparent = true; wt.material.opacity = .82; at(wt, 0, .04, -.8); scene.add(wt);
  scene.add(at(box(9.4, .16, .2, '#ffffff'), 0, .08, -3.5), at(box(9.4, .16, .2, '#ffffff'), 0, .08, 1.9), at(box(.2, .16, 5.6, '#ffffff'), -4.7, .08, -.8), at(box(.2, .16, 5.6, '#ffffff'), 4.7, .08, -.8));
  scene.add(at(cyl(.12, .12, 2.6, "#8a8a95"), -1.8, 1.3, -3.3), at(box(.9, .12, 3.2, "#e8503a"), -1.8, 2.6, -2.4));
  const ch = new THREE.Group(); ch.add(at(box(.8, .1, .8, '#ffffff'), 0, 1.9, 0), at(box(.1, 1.9, .1, '#ffffff'), -.3, .95, -.3), at(box(.1, 1.9, .1, '#ffffff'), .3, .95, -.3), at(box(.8, .7, .1, '#e0422f'), 0, 2.3, -.4)); at(ch, 4.9, 0, -3.4); scene.add(ch);
  const bn = signBoard('JUNGLE POOL', '#2a7fc0', '#ffffff', 4.4, .95); at(bn, 0, 4.4, -6); scene.add(bn); const fl = mk(new THREE.TorusGeometry(.35, .1, 10, 24), '#ffd04a'); fl.rotation.x = Math.PI / 2; at(fl, 2.4, .12, -1.6); scene.add(fl);
  const rg = []; for (let i = 0; i < 3; i++) { const r = mk(new THREE.TorusGeometry(1, .03, 6, 40), '#ffffff', .3, false); r.rotation.x = Math.PI / 2; r.material.transparent = true; r.visible = false; scene.add(r); rg.push(r); }
  [[-9, -7, 3], [9, -8, 3.2]].forEach(([x, z, r]) => scene.add(at(Tree(r), x, 0, z))); return { water: wt, rings: rg, ring: fl }; }
function splash(S, t, t0, x, z) { S.rings.forEach((r, i) => { const q = clamp((t - t0 - i * .18) * .8); r.visible = q > 0 && q < 1; r.position.set(x, .1, z); r.scale.setScalar(.3 + q * 2.6); r.material.opacity = 1 - q; }); }
