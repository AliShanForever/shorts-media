"""Lantern (Style 1): Why astronauts grow taller in space (astro avatar). usage lan_space_scenes.py vo.json outdir astro"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lgen import make
EX = r"""
function W_(t, a, b) { return sstep(a, a + .2, t) * (1 - sstep(b - .2, b, t)); }
function Spine(n = 7) { const g = new THREE.Group(); const v = [], d = []; for (let i = 0; i < n; i++) { const c = cyl(.55, .55, .3, '#eee2c4', 24); const sp = box(.18, .2, .5, '#d8c8a0'); sp.position.set(0, 0, -.5); c.add(sp); g.add(c); v.push(c); if (i < n - 1) { const q = cyl(.5, .5, .2, '#3aa8d8', 24); ghost(q, null, .8); q.castShadow = false; g.add(q); d.push(q); } }
  g.userData = { v, d, n, set(k) { const gap = lerp(.08, .36, k); let y = 0; for (let i = 0; i < n; i++) { v[i].position.y = y; y += .3; if (i < n - 1) { d[i].position.y = y + gap / 2; d[i].scale.y = gap / .2; y += gap; } } g.userData.h = y; } }; g.userData.set(0); return g; }
function Earth(r = 1.6) { const g = new THREE.Group(); g.add(sph(r, '#2a7fd0')); const rr = mulberry32(4); for (let i = 0; i < 9; i++) { const a = rr() * 6.28, b = (rr() - .5) * 2.4; const m = sph(r * .24, '#4fa24a', 1, .5, 1); const n = new THREE.Vector3(Math.cos(a) * Math.cos(b), Math.sin(b), Math.sin(a) * Math.cos(b)); m.position.copy(n.clone().multiplyScalar(r * .98)); m.lookAt(n.clone().multiplyScalar(5)); g.add(m); } return g; }
function Arrow(col = '#e0533f') { const g = new THREE.Group(); g.add(at(cyl(.12, .12, .9, col), 0, .5, 0), at(cyl(0, .3, .5, col), 0, -.2, 0)); return g; }
"""
B = {}
B[1] = r"""
const D = window.DURATION; studio(); const P = Avatar(AV); at(P, 0, -.3, 0); scene.add(P); const U = P.userData; const E = Earth(2.2); at(E, -1.6, 4.0, -6); scene.add(E);
const a = tag('TALLER IN SPACE', '#f2b632', '#3a2400', 3.3, .95); at(a, 0, 3.55, .6); scene.add(a); const b = tag('up to 3%', '#ffffff', '#136a73', 2.4, .85); at(b, 0, -1.2, .9); scene.add(b);
function frame(t) { U.talk(talking('N', t)); P.position.y = -.3 + Math.sin(t * 1.6) * .12; P.rotation.z = Math.sin(t * 1.1) * .05; E.rotation.y = t * .3; G2(U, 'wave', t, W_(t, .3, 1.8)); G2(U, 'point', t, W_(t, T.three - .2, D)); pop(a, t, .1); pop(b, t, T.three - .1);
  camKeys(t, KS([[0, [0, 1.3, 10.4], [0, 1.2, 0], 36], [1, [0, 1.6, 9.0], [0, 1.4, 0], 35]])); }
"""
B[2] = r"""
const D = window.DURATION; studio(); const sp = Spine(7); at(sp, 0, -1.8, 0); scene.add(sp); const ar = Arrow(); at(ar, 0, 4.3, 0); scene.add(ar); const ar2 = Arrow(); at(ar2, 1.4, 3.6, 0); ar2.scale.setScalar(.7); scene.add(ar2);
const a = tag('on Earth', '#ffffff', '#136a73', 2.4, .85); at(a, 0, 4.0, .9); scene.add(a); const b = tag('gravity squeezes', '#e0533f', '#ffffff', 3.2, .85); at(b, 0, -2.7, .9); scene.add(b); const vm = tag('visual metaphor', '#136a73', '#ffffff', 2.8, .7); at(vm, 0, 3.2, .9); scene.add(vm);
function frame(t) { const k = .12 + .08 * Math.sin(t * 3); sp.userData.set(k); ar.position.y = 3.35 - Math.sin(t * 4) * .1 - sstep(.3, 2, t) * .1; ar2.position.y = 3.0 - Math.sin(t * 4 + 1) * .1; ar.position.x = -1.2; ar2.position.x = 1.2; ar.visible = ar2.visible = t > .3; sp.rotation.y = Math.sin(t * .8) * .35; pop(a, t, .1); pop(b, t, T.gravity - .1); pop(vm, t, .2);
  camKeys(t, KS([[0, [0, 1.2, 10.6], [0, .6, 0], 36], [1, [0, 1.2, 9.4], [0, .8, 0], 35]])); }
"""
B[3] = r"""
const D = window.DURATION; studio(); const sp = Spine(7); at(sp, 0, -2.4, 0); scene.add(sp); const E = Earth(1.4); at(E, 2.2, 3.6, -3); scene.add(E); const st = []; for (let i = 0; i < 18; i++) { const s = sph(.05, '#fffbe0'); s.castShadow = false; scene.add(s); st.push(s); }
const a = tag('in orbit', '#ffffff', '#136a73', 2.4, .85); at(a, -.4, 4.0, .9); scene.add(a); const b = tag('the squeeze fades', '#2fcf6a', '#06330f', 3.3, .85); at(b, 0, -3.4, .9); scene.add(b);
function frame(t) { const k = sstep(.4, D - .2, t); sp.userData.set(k); sp.position.y = -1.9 - sp.userData.h * .0 + Math.sin(t * 1.4) * .08; sp.rotation.y = Math.sin(t * .8) * .35; E.rotation.y = t * .3; st.forEach((s, i) => { s.position.set(-4 + (i * 1.37) % 8, -2 + (i * .91) % 7, -2 - (i % 3)); s.position.y += Math.sin(t + i) * .1; }); pop(a, t, .1); pop(b, t, T.stretches - .6);
  camKeys(t, KS([[0, [0, 1.2, 10.8], [0, .4, 0], 36], [1, [0, 1.2, 9.8], [0, .6, 0], 35]])); }
"""
B[4] = r"""
const D = window.DURATION; studio(); const P = Avatar(AV); at(P, -.5, -.3, 0); scene.add(P); const U = P.userData; const rl = box(.3, 5.2, .2, '#ffffff'); at(rl, 1.4, 2.3, .2); scene.add(rl); for (let i = 0; i <= 10; i++) scene.add(at(box(i % 5 ? .22 : .4, .04, .22, '#136a73'), 1.25, -.3 + i * .5, .32));
const gr = box(.5, .12, .3, '#f2b632'); scene.add(gr); const cn = Counter(3.0, 1.15, '#f2b632', '#3a2400'); at(cn, 0, 3.7, .8); scene.add(cn); const tg = tag('first few days', '#ffffff', '#136a73', 3.0, .85); at(tg, 0, -1.5, .9); scene.add(tg); const vm = tag('about 2 inches (5 cm)', '#136a73', '#ffffff', 3.6, .8); at(vm, 0, 4.7, .6); scene.add(vm);
function frame(t) { U.talk(talking('N', t)); P.position.y = -.3 + Math.sin(t * 1.6) * .06; const k = sstep(T.inches - .2, T.inches + 1.4, t); gr.position.set(1.4, 4.0 + k * .28, .45); cn.userData.set('+' + (k * 2).toFixed(1) + ' in'); G2(U, 'think', t, W_(t, .2, T.inches)); G2(U, 'point', t, W_(t, T.inches, T.days)); G2(U, 'jump', t, W_(t, T.days, D) * .7); pop(cn, t, .1); pop(vm, t, T.inches - .1); pop(tg, t, T.days - .1);
  camKeys(t, KS([[0, [.3, 1.6, 10.8], [.2, 1.6, 0], 38], [1, [.3, 1.8, 9.6], [.3, 2.0, 0], 37]])); }
"""
B[5] = r"""
const D = window.DURATION; studio(); const sp = Spine(7); at(sp, 0, -1.8, 0); scene.add(sp); const E = Earth(2.0); at(E, 1.8, 4.6, -4); scene.add(E); const ar = Arrow(); at(ar, -1.4, 3.4, 0); scene.add(ar);
const a = tag('back on Earth', '#ffffff', '#136a73', 3.0, .85); at(a, -.3, 4.0, .9); scene.add(a); const b = tag('back to normal', '#f2b632', '#3a2400', 3.0, .85); at(b, 0, -2.7, .9); scene.add(b);
function frame(t) { const k = 1 - sstep(.4, 2.2, t) * .85 + .0; sp.userData.set(k * .9 + .1 * Math.sin(t * 3) * 0); sp.rotation.y = Math.sin(t * .8) * .35; E.rotation.y = t * .3; ar.visible = t > .5; ar.position.y = 3.1 - Math.sin(t * 4) * .1; pop(a, t, .1); pop(b, t, T.normal - .1);
  camKeys(t, KS([[0, [0, 1.2, 10.6], [0, .7, 0], 36], [1, [0, 1.2, 9.6], [0, .9, 0], 35]])); }
"""
B[6] = r"""
const D = window.DURATION; studio(); const P = Avatar(AV); at(P, 0, -.3, 0); scene.add(P); const U = P.userData; const sun = sph(.6, '#ffd04a'); sun.castShadow = false; at(sun, -1.8, 3.0, -.5); scene.add(sun); const a = tag('taller in the morning', '#f2b632', '#3a2400', 3.6, .85); at(a, 0, 3.7, .7); scene.add(a); const b = tag('gravity squashes you', '#e0533f', '#ffffff', 3.5, .85); at(b, 0, -1.2, .9); scene.add(b); const vm = tag('Educational only, not medical advice.', '#136a73', '#ffffff', 4.2, .6); at(vm, 0, -2.0, .9); scene.add(vm);
function frame(t) { U.talk(talking('N', t)); P.position.y = -.3 + Math.sin(t * 1.6) * .05; sun.scale.setScalar(1 + .06 * Math.sin(t * 3)); G2(U, 'shrug', t, W_(t, .2, T.squashing - .3)); G2(U, 'dance', t, W_(t, T.squashing - .3, D) * .6); pop(a, t, T.morning - .2); pop(b, t, T.squashing - .1); pop(vm, t, T.squashing + .6);
  camKeys(t, KS([[0, [0, 1.3, 10.4], [0, 1.0, 0], 36], [1, [0, 1.5, 9.2], [0, 1.2, 0], 35]])); }
"""
WORDS = dict(three=("three", 0), gravity=("gravity", 0), stretches=("stretches", 0), inches=("inches", 0), days=("days", 0), normal=("normal", 0), morning=("morning", 0), squashing=("squashing", 0))
make("ls", [(0, 1), (2, 2), (3, 3), (4, 5), (6, 6), (7, 8)], B, WORDS, EX)
