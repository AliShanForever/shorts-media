// Lantern Tales avatar library (clay look). Needs Person(), sph/cyl/box/at/setColor from the clay lib. API = Person's: U.head, U.jaw, U.armL, U.armR, U.talk(a).
// Avatar(kind): 'girl' | 'robot' | 'astro' | 'cat' | 'granny' | 'kid' | 'chef'. Pick a DIFFERENT kind every video (check ledger/avatars.md).
// Gesture(U, name, t, k): 'wave' | 'think' | 'shrug' | 'dance' | 'jump' | 'point'  (k = 0..1 strength). Vary gestures per scene.
function sc(o, c) { o.traverse(m => { if (m.material && m.material.color) setColor(m, c); }); }
function Avatar(kind) { const P = Person(), U = P.userData, H = U.head, ch = P.children; const torso = ch[0], skin = H.children[0], hair = H.children[7];
  const arms = [U.armL, U.armR]; const clothe = c => { sc(torso, c); arms.forEach(a => sc(a.children[0], c)); };
  const add = (m, x, y, z) => { at(m, x, y, z); H.add(m); return m; };
  if (kind === 'girl') { clothe('#f2c230'); sc(skin, '#d99a6c'); sc(hair, '#3a1f14'); const pt = sph(.22, '#3a1f14', 1, 1.8, 1); add(pt, .05, .2, -.5); pt.rotation.x = .5; const bn = sph(.09, '#e8507a'); add(bn, .05, .5, -.38); const hood = sph(.9, '#f2c230', 1.05, .5, .75); at(hood, 0, .95, -.1); P.add(hood); }
  if (kind === 'robot') { clothe('#9aa5b1'); sc(skin, '#c9d2da'); sc(hair, '#c9d2da'); const an = cyl(.03, .03, .4, '#555'); add(an, 0, .75, 0); const bl = sph(.08, '#ff5a4a'); add(bl, 0, .98, 0); const bx = box(1.0, .9, .85, '#c9d2da'); add(bx, 0, 0, -.05); skin.visible = false; hair.visible = false; [-.2, .2].forEach(x => add(sph(.12, '#4fd6e0', 1, 1, .4), x, .12, .4)); }
  if (kind === 'astro') { clothe('#f2f2f2'); sc(skin, '#e0a878'); sc(hair, '#222'); const hl = sph(.78, '#ffffff', 1, 1, 1); hl.material.transparent = true; hl.material.opacity = .28; hl.material.depthWrite = false; hl.castShadow = false; add(hl, 0, 0, 0); const pk = box(.7, .9, .35, '#c9c9d0'); at(pk, 0, .1, -.6); P.add(pk); }
  if (kind === 'cat') { clothe('#6a4fb0'); sc(skin, '#e8903a'); sc(hair, '#e8903a'); [-.3, .3].forEach(x => { const e = cyl(0, .2, .4, '#e8903a', 12); add(e, x, .55, 0); e.rotation.z = x > 0 ? -.2 : .2; }); const tl = cyl(.07, .07, 1.0, '#e8903a'); at(tl, .5, -.9, -.6); tl.rotation.z = -.9; P.add(tl); [-.3, .3].forEach(x => { const w = cyl(.01, .01, .4, '#fff'); add(w, x, -.1, .5); w.rotation.z = Math.PI / 2; }); }
  if (kind === 'granny') { clothe('#9b59b6'); sc(skin, '#e8b896'); sc(hair, '#d9d9d9'); const bun = sph(.2, '#d9d9d9'); add(bun, 0, .55, -.2); [-.2, .2].forEach(x => { const gl = mk(new THREE.TorusGeometry(.12, .02, 8, 20), '#333', .4); add(gl, x, .12, .5); }); }
  if (kind === 'kid') { clothe('#e8503a'); sc(skin, '#c68642'); sc(hair, '#111'); H.scale.setScalar(1.25); const cp = cyl(.5, .5, .15, '#2f7fd0', 24); add(cp, 0, .42, .05); const bk = box(.5, .6, .25, '#2f7fd0'); at(bk, 0, .1, -.6); P.add(bk); }
  if (kind === 'chef') { clothe('#ffffff'); sc(skin, '#f0a878'); sc(hair, '#5a3a22'); const hat = cyl(.4, .34, .55, '#ffffff', 20); add(hat, 0, .75, 0); const top = sph(.46, '#ffffff', 1, .6, 1); add(top, 0, 1.05, 0); const mu = box(.5, .1, .1, '#5a3a22'); add(mu, 0, -.12, .5); }
  return P; }
function Gesture(U, name, t, k = 1) { const s = Math.sin;
  if (name === 'wave') { U.armR.rotation.z = -2.2 * k; U.armR.rotation.x = s(t * 8) * .4 * k; }
  if (name === 'think') { U.armR.rotation.z = -.4 * k; U.armR.rotation.x = -2.1 * k; U.head.rotation.z = .2 * k; U.head.rotation.x = -.1 * k; }
  if (name === 'shrug') { U.armL.rotation.z = 1.1 * k; U.armR.rotation.z = -1.1 * k; U.head.rotation.z = s(t * 3) * .15 * k; }
  if (name === 'dance') { U.armL.rotation.z = (1.4 + s(t * 7) * .5) * k; U.armR.rotation.z = (-1.4 + s(t * 7 + 1) * .5) * k; U.head.rotation.z = s(t * 5) * .2 * k; }
  if (name === 'jump') { U.armL.rotation.z = 2.4 * k; U.armR.rotation.z = -2.4 * k; }
  if (name === 'point') { U.armR.rotation.z = -1.5 * k; U.armR.rotation.x = -.6 * k; } }
