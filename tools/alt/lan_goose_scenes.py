"""Lantern: Why do you get goosebumps (cat avatar). usage lan_goose_scenes.py vo.json outdir [avatar]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lgen import make
B = {}
FOOT = "function W_(t, a, b) { return sstep(a, a + .2, t) * (1 - sstep(b - .2, b, t)); }\n"
B[1] = FOOT + r"""
const D = window.DURATION; studio(); const P = Avatar(AV); at(P, 0, -.3, 0); scene.add(P); const U = P.userData;
const mg = new THREE.Group(); const rg = mk(new THREE.TorusGeometry(.6, .07, 10, 32), '#2a2a30'); mg.add(rg); const gl = mk(new THREE.CircleGeometry(.58, 28), '#ffffff'); gl.material.transparent = true; gl.material.opacity = .25; gl.castShadow = false; mg.add(gl); const hd = cyl(.06, .06, .9, '#6b4423'); at(hd, .55, -.75, 0); hd.rotation.z = .6; mg.add(hd); scene.add(mg);
const gb = tag('goosebumps', '#f2b632', '#3a2400', 2.8, .9); at(gb, 0, 3.4, .6); scene.add(gb); const fo = tag('hair follicle', '#ffffff', '#136a73', 2.8, .85); at(fo, 0, -1.2, .9); scene.add(fo);
function frame(t) { U.talk(talking('N', t)); P.position.y = -.3 + Math.sin(t * 2) * .02; G2(U, 'wave', t, W_(t, .1, 1.5)); G2(U, 'point', t, W_(t, T.look, T.look + 2.2)); pop(gb, t, .1); pop(fo, t, T.follicle - .2);
  const s = sstep(T.look - .2, T.look + .6, t); mg.visible = s > 0; mg.position.set(lerp(1.4, -.5, s) + Math.sin(t * 2.5) * .12 * s, .9 + Math.sin(t * 1.9) * .1, 1.2); mg.scale.setScalar(.001 + s * 1.2); mg.rotation.z = Math.sin(t * 2) * .1;
  camKeys(t, KS([[0, [0, 1.3, 10.4], [0, 1.0, 0], 36], [1, [0, 1.5, 9.2], [0, 1.2, 0], 35]])); }
"""
B[2] = FOOT + r"""
const D = window.DURATION; studio(); const K = SkinModel(3); at(K, 0, .3, 0); scene.add(K); const U = K.userData; U.set(0);
const a = tag('arrector pili', '#d8403a', '#ffffff', 2.9, .9); at(a, 0, 3.4, .9); scene.add(a); const b = tag('tiny muscle', '#ffffff', '#b3261e', 2.4, .8); at(b, 0, -1.2, .9); scene.add(b); const f = tag('hair follicle', '#ffffff', '#136a73', 2.6, .8); at(f, 0, -2.2, .9); scene.add(f);
function frame(t) { U.muscles.forEach((m, i) => { m.scale.x = 1 + .25 * Math.sin(t * 5 + i); }); K.rotation.y = Math.sin(t * .8) * .12; pop(a, t, T.arrector - .1); pop(b, t, T.tiny - .1); pop(f, t, .3);
  camKeys(t, KS([[0, [0, 1.6, 11.4], [0, .2, 0], 36], [1, [0, 1.2, 9.6], [0, .1, 0], 36]])); }
"""
B[3] = FOOT + r"""
const D = window.DURATION; studio(); const K = SkinModel(3); at(K, 0, .3, 0); scene.add(K); const U = K.userData;
const sn = []; for (let i = 0; i < 16; i++) { const s = sph(.07, '#ffffff'); s.castShadow = false; scene.add(s); sn.push(s); } const nd = []; for (let i = 0; i < 3; i++) { const s = sph(.1, '#ffe14a'); s.castShadow = false; scene.add(s); nd.push(s); }
const c = tag('cold', '#4fb4ff', '#06223f', 1.9, .9); at(c, -.8, 3.4, .9); scene.add(c); const n = tag('nerves: squeeze!', '#ffe14a', '#3a2c00', 3.0, .85); at(n, 0, -1.3, .9); scene.add(n); const g = tag('goosebump!', '#2fcf6a', '#06330f', 2.8, .95); at(g, 0, 3.4, 1.0); scene.add(g);
function frame(t) { const u = sstep(T.squeeze, T.squeeze + 1.3, t) * (1 - sstep(D - 1.0, D - .2, t) * 0); U.set(u); K.rotation.y = Math.sin(t * .8) * .1; pop(c, t, T.cold - .1); c.visible = c.visible && t < T.goose; pop(n, t, T.squeeze - .2); pop(g, t, T.goose - .1);
  sn.forEach((s, i) => { const k = (t * .35 + i / 16) % 1; s.visible = t > T.cold - .2 && t < T.upright; s.position.set(-1.4 + (i * .37) % 2.8 + Math.sin(t * 2 + i) * .1, 3.2 - k * 3.8, 1.0); });
  nd.forEach((d, i) => { const k = clamp((t - T.squeeze + .2 - i * .12) * 1.1); d.visible = k > 0 && k < 1; const m = U.muscles[i]; const sx = 1.9, sy = -.2; d.position.set(lerp(sx, m.position.x + .28, k), lerp(sy, -.55 + .3, k), 1.0); });
  camKeys(t, KS([[0, [0, 1.8, 11.4], [0, .2, 0], 36], [.6, [0, 1.0, 9.8], [0, .3, 0], 36], [1, [0, .7, 9.0], [0, .5, 0], 35]])); }
"""
B[4] = FOOT + r"""
const D = window.DURATION; studio(); const P = Avatar(AV); at(P, 0, -.3, 0); scene.add(P); const U = P.userData; function dirCone(r, h, hex, dx, dy, dz) { const c = new THREE.Mesh(new THREE.ConeGeometry(r, h, 6), new THREE.MeshStandardMaterial({color: hex, roughness: .7})); c.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), new THREE.Vector3(dx, dy, dz).normalize()); return c; }
const fr = new THREE.Group(); for (let i = 0; i < 22; i++) { const a = i / 22 * Math.PI * 2; const c = dirCone(.07, .4, '#e8903a', Math.cos(a), Math.sin(a), .2); at(c, Math.cos(a) * 1.0, .5 + Math.sin(a) * 1.0, .1); fr.add(c); } fr.visible = false; P.add(fr);
const a = tag('fur puffs up', '#e8903a', '#3a1c00', 2.8, .9); at(a, 0, 3.4, .6); scene.add(a); const w = tag('warm + bigger', '#ffffff', '#136a73', 2.8, .85); at(w, 0, -1.2, .9); scene.add(w); const l = tag('a leftover?', '#f2b632', '#3a2400', 2.6, .9); at(l, 0, 3.4, .7); scene.add(l);
function frame(t) { U.talk(talking('N', t)); const pf = sstep(T.puff, T.puff + .35, t) * (1 - sstep(T.leftover - .4, T.leftover, t)); P.scale.setScalar(1 + .16 * pf + .015 * Math.sin(t * 9) * pf); fr.visible = pf > .2; P.position.y = -.3 + Math.sin(t * 2) * .02 + Math.abs(Math.sin(t * 8)) * .1 * W_(t, T.puff, T.puff + 1.0);
  G2(U, 'jump', t, W_(t, T.puff, T.puff + 1.0)); G2(U, 'shrug', t, W_(t, T.leftover - .3, D)); pop(a, t, T.puff - .1); a.visible = a.visible && t < T.leftover - .3; pop(w, t, T.trap - .1); pop(l, t, T.leftover - .1);
  camKeys(t, KS([[0, [0, 1.3, 10.6], [0, 1.0, 0], 36], [1, [0, 1.5, 9.4], [0, 1.2, 0], 35]])); }
"""
B[5] = FOOT + r"""
const D = window.DURATION; studio(); const M = Mouse(); at(M, 0, -.3, 0); M.scale.setScalar(1.5); M.rotation.y = -.6; scene.add(M); const K = SkinModel(3); at(K, 0, .3, 0); scene.add(K); const U = K.userData; U.set(1); K.visible = false;
const a = tag('2020 mouse study', '#ffffff', '#136a73', 3.0, .9); at(a, 0, 3.4, .9); scene.add(a); const b = tag('cold mice', '#4fb4ff', '#06223f', 2.4, .85); at(b, 0, -1.2, .9); scene.add(b); const c = tag('hair stem cells', '#2fcf6a', '#06330f', 3.0, .85); at(c, 0, 3.4, .9); scene.add(c); const n = tag('new hair!', '#f2b632', '#3a2400', 2.4, .9); at(n, 0, -1.4, .9); scene.add(n);
function frame(t) { const sw = t > T.stem - .3; M.visible = !sw; K.visible = sw; M.position.y = -.3 + Math.abs(Math.sin(t * 4)) * .05; M.rotation.y = -.6 + Math.sin(t * 1.3) * .2; pop(a, t, .1); a.visible = a.visible && !sw; pop(b, t, T.mice - .1); b.visible = b.visible && !sw;
  U.hairs.forEach((h, i) => { const g = sstep(T.stem + i * .35, T.stem + i * .35 + 1.2, t); h.scale.set(1, .001 + g, 1); }); U.bumps.forEach(x => x.scale.y = .001); pop(c, t, T.stem - .1); pop(n, t, T.growh - .1);
  camKeys(t, KS([[0, [0, 1.3, 10.6], [0, 1.0, 0], 36], [.5, [0, 1.3, 10.0], [0, .8, 0], 36], [1, [0, 1.0, 9.4], [0, .5, 0], 35]])); }
"""
WORDS = dict(look=("closely", 0), follicle=("follicle", 0), arrector=("arrector", 0), tiny=("tiny", 0), cold=("cold", 0), squeeze=("squeeze", 0), upright=("upright", 0), goose=("goosebump", 1), puff=("puff", 0), trap=("trap", 0), leftover=("leftover", 0), mice=("mice", 0), stem=("stem", 0), growh=("grow", 0))
make("gb", [(0, 1), (2, 2), (3, 4), (5, 6), (7, 7)], B, WORDS)
