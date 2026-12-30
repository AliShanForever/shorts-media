"""Lantern (Style 1): Why do onions make you cry (chef avatar). usage lan_onion_scenes.py vo.json outdir chef"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lgen import make
EX = r"""
function W_(t, a, b) { return sstep(a, a + .2, t) * (1 - sstep(b - .2, b, t)); }
function cone(r, h, hex, seg = 12) { return mk(new THREE.ConeGeometry(r, h, seg), hex); }
function Onion(r = 1.0) { const g = new THREE.Group(); g.add(sph(r, '#c98a4a', 1, 1.1, 1)); g.add(at(cone(r * .18, r * .6, '#a8692f', 10), 0, r * 1.2, 0)); for (let i = 0; i < 6; i++) { const m = mk(new THREE.TorusGeometry(r * (.55 + Math.sin(i / 5 * 3.14) * .42), .015, 6, 40), '#a8692f', .8, false); m.rotation.x = Math.PI / 2; m.position.y = (i - 2.5) * r * .3; m.rotation.y = i; g.add(m); } return g; }
function Eye(r = 1.1) { const g = new THREE.Group(); g.add(sph(r, '#ffffff')); const ir = sph(r * .5, '#3a7fb0', 1, 1, .4); at(ir, 0, 0, r * .86); g.add(ir); g.add(at(sph(r * .22, '#101018', 1, 1, .4), 0, 0, r * .98)); g.add(at(sph(r * .08, '#ffffff', 1, 1, .4), r * .12, r * .14, r * 1.02)); const film = sph(r * 1.06, '#9fe0ff'); ghost(film, null, .0); film.castShadow = false; g.add(film); g.userData.film = film; g.userData.iris = ir; return g; }
function Cells(nx, ny) { const g = new THREE.Group(); const cs = []; for (let i = 0; i < nx; i++) for (let j = 0; j < ny; j++) { const c = box(.62, .62, .16, (i + j) % 2 ? '#fff1d6' : '#fbe4bd'); const px = (i - (nx - 1) / 2) * .7, py = (j - (ny - 1) / 2) * .7; at(c, px, py, 0); g.add(c); const dot = sph(.11, (i * 3 + j) % 3 === 0 ? '#2a7fd0' : '#f2c230'); at(dot, px, py, .13); g.add(dot); cs.push({ c, dot, px, py, blue: (i * 3 + j) % 3 === 0 }); } g.userData.cs = cs; return g; }
function Knife() { const g = new THREE.Group(); g.add(at(box(.14, 1.9, .05, '#dfe5ea'), 0, 0, 0), at(box(.2, .8, .14, '#3a2a20'), 0, 1.3, 0)); return g; }
"""
B = {}
B[1] = r"""
const D = window.DURATION; studio(); const P = Avatar(AV); at(P, -.6, -.3, 0); scene.add(P); const U = P.userData; const on = Onion(.6); at(on, 1.15, 1.3, .9); scene.add(on);
const a = tag('WHY ONIONS MAKE YOU CRY', '#f2b632', '#3a2400', 3.2, .9); at(a, 0, 3.7, .6); scene.add(a); const b = tag('onion chemistry', '#ffffff', '#136a73', 2.8, .85); at(b, 0, -1.2, .9); scene.add(b);
function frame(t) { U.talk(talking('N', t)); P.position.y = -.3 + Math.sin(t * 2) * .02; on.rotation.y = t * 1.2; on.position.y = 1.3 + Math.sin(t * 2.4) * .08; G2(U, 'wave', t, W_(t, .2, 1.6)); G2(U, 'think', t, W_(t, T.defend - .1, D)); pop(a, t, .1); pop(b, t, T.trick - .2);
  camKeys(t, KS([[0, [0, 1.3, 10.4], [0, 1.0, 0], 36], [1, [0, 1.5, 9.2], [0, 1.2, 0], 35]])); }
"""
B[2] = r"""
const D = window.DURATION; studio(); const cl = Cells(5, 5); at(cl, 0, 1.5, 0); scene.add(cl); const kn = Knife(); scene.add(kn); const cs = cl.userData.cs;
const a = tag('inside an onion', '#ffffff', '#136a73', 3.0, .85); at(a, 0, 4.2, .9); scene.add(a); const b = tag('chemicals kept apart', '#f2b632', '#3a2400', 3.4, .85); at(b, 0, -.6, .9); scene.add(b); const c = tag('slice: they mix', '#e0533f', '#ffffff', 3.0, .85); at(c, 0, -.6, .95); scene.add(c); const vm = tag('visual metaphor', '#136a73', '#ffffff', 2.6, .65); at(vm, 0, -1.5, .9); scene.add(vm);
function frame(t) { const k = sstep(T.slice - .3, T.slice + .5, t), m = sstep(T.slice + .4, T.slice + 2.4, t); kn.position.set(-2.2 + k * 2.2 + 0, 4.2 - k * 3.4, .6); kn.rotation.z = .3 - k * .3; kn.visible = t > T.slice - .6 && t < T.slice + 1.2;
  cs.forEach((q, i) => { q.c.position.x = q.px + (q.px < 0 ? -1 : 1) * .06 * k; q.c.position.y = q.py + Math.sin(i + t * 3) * .015 * m; const tx = (Math.sin(i * 12.7) * .9), ty = (Math.cos(i * 7.3) * .9); q.dot.position.x = lerp(q.px, q.px * .3 + tx * .6, m) + Math.sin(t * 4 + i) * .06 * m; q.dot.position.y = lerp(q.py, q.py * .3 + ty * .6, m) + Math.cos(t * 4 + i) * .06 * m; });
  b.visible = t < T.slice + .4 && b.visible; pop(a, t, .1); pop(b, t, T.chem - .2); b.visible = b.visible && t < T.slice - .2; pop(c, t, T.slice - .1); pop(vm, t, .3);
  camKeys(t, KS([[0, [0, 1.8, 11], [0, 1.6, 0], 38], [1, [0, 1.8, 9.8], [0, 1.6, 0], 37]])); }
"""
B[3] = r"""
const D = window.DURATION; studio(); const on = Onion(.6); at(on, -.8, -.4, .6); scene.add(on); const ey = Eye(.75); at(ey, .8, 2.7, 0); ey.rotation.y = -.4; scene.add(ey); const gs = []; for (let i = 0; i < 16; i++) { const s = sph(.12, '#9ad84a', 1, 1, 1); ghost(s, null, .8); s.castShadow = false; scene.add(s); gs.push(s); }
const a = tag('a gas floats up', '#9ad84a', '#10300a', 3.0, .85); at(a, 0, 4.4, .9); scene.add(a); const b = tag('meets your eye', '#ffffff', '#136a73', 3.0, .85); at(b, 0, -1.4, .9); scene.add(b); const n = tag('syn-propanethial-S-oxide', '#136a73', '#ffffff', 3.4, .6); at(n, 0, -2.2, .9); scene.add(n);
function frame(t) { on.rotation.y = t * .8; gs.forEach((s, i) => { const k = ((t * .28 + i / 16) % 1); const e = k * k * (3 - 2 * k); s.position.set(lerp(-.8, .7, e) + Math.sin(i * 3 + t * 3) * .25 * (1 - e * .5), lerp(.5, 2.5, e), .5 + Math.cos(i) * .2); s.scale.setScalar(.7 + Math.sin(k * 3.14) * .6); }); ey.userData.film.material.opacity = .35 * sstep(T.eye - .3, T.eye + .8, t); pop(a, t, T.gas - .2); pop(b, t, T.eye - .1); pop(n, t, T.gas + .6);
  camKeys(t, KS([[0, [0, 1.6, 11], [0, 1.4, 0], 38], [1, [.2, 1.8, 9.8], [.2, 1.6, 0], 37]])); }
"""
B[4] = r"""
const D = window.DURATION; studio(); const ey = Eye(1.3); at(ey, 0, 2.2, 0); scene.add(ey); const dr = []; for (let i = 0; i < 12; i++) { const d = sph(.14, '#6fc8ff', 1, 1.5, 1); ghost(d, null, .85); d.castShadow = false; scene.add(d); dr.push(d); } const fl = Glow(3.2); at(fl, 0, 2.2, 1.0);
const a = tag('eye: irritated', '#e0533f', '#ffffff', 3.0, .85); at(a, 0, 4.4, .9); scene.add(a); const b = tag('tear glands: wash it out', '#ffffff', '#136a73', 3.4, .85); at(b, 0, -1.2, .9); scene.add(b);
function frame(t) { ey.userData.iris.position.x = Math.sin(t * 2) * .05; ey.scale.y = 1 - .08 * Math.abs(Math.sin(t * 3)) * sstep(.5, 1.5, t); fl.visible = true; fl.material.opacity = .4 * sstep(.2, 1, t); fl.material.color.set('#ff5a4a'); const q = sstep(T.glands - .5, T.glands + .6, t);
  dr.forEach((d, i) => { const k = clamp((t - T.glands - i * .22 + .4) * .45); d.visible = q > 0 && k > 0 && k < 1; d.position.set((i % 2 ? .5 : -.5) + Math.sin(i) * .15, 1.3 - k * 3.6, .9 + Math.cos(i) * .1); d.scale.setScalar(.8 + k * .4); }); pop(a, t, .1); pop(b, t, T.glands - .2);
  camKeys(t, KS([[0, [0, 1.6, 10.6], [0, 1.6, 0], 38], [1, [0, 1.4, 9.4], [0, 1.2, 0], 37]])); }
"""
B[5] = r"""
const D = window.DURATION; studio(); const P = Avatar(AV); at(P, -.8, -.3, 0); scene.add(P); const U = P.userData; const on = Onion(.55); at(on, 1.15, .2, .9); scene.add(on); const kn = Knife(); at(kn, 1.15, 1.6, 1.2); kn.scale.setScalar(.8); kn.rotation.z = .6; scene.add(kn); const ic = box(.8, .8, .8, '#bfe9ff'); ghost(ic, null, .7); at(ic, 1.0, 3.3, .5); scene.add(ic);
const a = tag('sharp knife', '#ffffff', '#136a73', 2.6, .85); at(a, 0, 4.4, .9); scene.add(a); const b = tag('chilled onion may help', '#9fe0ff', '#06303a', 3.2, .85); at(b, 0, -1.2, .9); scene.add(b);
function frame(t) { U.talk(talking('N', t)); P.position.y = -.3 + Math.sin(t * 2) * .02; on.rotation.y = t; kn.position.y = 1.6 + Math.sin(t * 3) * .05 + Math.abs(Math.sin(t * 6)) * .25 * W_(t, T.sharp, T.chilled - .3); ic.rotation.y = t; ic.rotation.x = t * .6; ic.position.y = 3.2 + Math.sin(t * 2) * .1; G2(U, 'point', t, W_(t, T.sharp, T.chilled)); G2(U, 'think', t, W_(t, T.chilled, D)); pop(a, t, T.sharp - .2); pop(b, t, T.chilled - .2);
  camKeys(t, KS([[0, [.4, 1.4, 10.6], [.4, 1.2, 0], 38], [1, [.4, 1.6, 9.4], [.4, 1.4, 0], 37]])); }
"""
B[6] = r"""
const D = window.DURATION; studio(); const P = Avatar(AV); at(P, 0, -.3, 0); scene.add(P); const U = P.userData; const ey = Eye(.5); at(ey, 1.1, 2.6, .8); scene.add(ey); const a = tag('not sadness', '#f2b632', '#3a2400', 3.0, .85); at(a, 0, 3.7, .6); scene.add(a); const b = tag('eyes doing their job', '#ffffff', '#136a73', 3.2, .85); at(b, 0, -1.2, .9); scene.add(b);
function frame(t) { U.talk(talking('N', t)); P.position.y = -.3 + Math.sin(t * 2) * .02; ey.rotation.y = Math.sin(t) * .4; G2(U, 'shrug', t, W_(t, .2, T.job - .3)); G2(U, 'dance', t, W_(t, T.job - .3, D) * .6); pop(a, t, T.tears - .5); pop(b, t, T.job - .3);
  camKeys(t, KS([[0, [0, 1.3, 10.4], [0, 1.0, 0], 36], [1, [0, 1.5, 9.2], [0, 1.2, 0], 35]])); }
"""
WORDS = dict(defend=("not", 0), trick=("trick", 0), chem=("compartments", 0), slice=("slice", 0), gas=("gas", 0), eye=("eye", 0), glands=("glands", 0), sharp=("sharp", 0), chilled=("chilled", 0), tears=("tears", 1), job=("job", 0))
make("lo", [(0, 1), (2, 3), (4, 5), (6, 6), (7, 7), (8, 8)], B, WORDS, EX)
