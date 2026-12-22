"""Lantern: What happens if you swallow gum (kid avatar). usage lan_gum_scenes.py vo.json outdir [avatar]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lgen import make
B = {}
B[1] = r"""
const D = window.DURATION; studio(); const P = Avatar(AV); at(P, 0, -.3, 0); scene.add(P); const U = P.userData; const g = Gum(.5); at(g, 1.1, 1.9, .8); scene.add(g);
const sv = tag('7 YEARS?', '#f2b632', '#3a2400', 2.6, .95); at(sv, 0, 3.55, .5); scene.add(sv); const my = tag('MYTH', '#e0533f', '#ffffff', 2.2, .9); at(my, 0, 3.55, .6); scene.add(my); const tl = tag('swallowed gum', '#ffffff', '#136a73', 3.0, .85); at(tl, 0, -1.2, .9); scene.add(tl);
function frame(t) { U.talk(talking('N', t)); P.position.y = -.3 + Math.sin(t * 2) * .02; g.rotation.y = t * 1.4; g.position.y = 1.9 + Math.sin(t * 2.6) * .1; g.scale.setScalar(1 + .12 * Math.sin(t * 2.6));
  G2(U, 'point', t, W_(t, .3, 1.8)); G2(U, 'shrug', t, W_(t, T.myth - .1, T.myth + 1.8)); pop(tl, t, 0.1); pop(sv, t, T.seven - .1); sv.visible = sv.visible && t < T.myth; pop(my, t, T.myth - .1);
  camKeys(t, KS([[0, [0, 1.3, 10.4], [0, 1.0, 0], 36], [1, [0, 1.5, 9.4], [0, 1.2, 0], 35]])); }
function W_(t, a, b) { return sstep(a, a + .2, t) * (1 - sstep(b - .2, b, t)); }
"""
B[2] = r"""
const D = window.DURATION; studio(); const S = Stomach(); at(S, 0, .9, 0); scene.add(S); const gm = Gum(.38); scene.add(gm); const bread = box(.7, .45, .5, '#d9a05b'); scene.add(bread); const bub = [];
for (let i = 0; i < 14; i++) { const b = bubbleMesh(.07 + (i % 3) * .03); scene.add(b); bub.push(b); }
const t1 = tag('food: digested', '#2fcf6a', '#06330f', 2.9, .85); at(t1, 0, 2.7, .9); scene.add(t1); const t2 = tag('gum: stays whole', '#ff6fa8', '#ffffff', 2.9, .85); at(t2, 0, -1.1, .9); scene.add(t2); const ac = tag('stomach acid', '#f2b632', '#3a2400', 2.6, .8); at(ac, 0, 3.55, .9); scene.add(ac);
function frame(t) { S.scale.setScalar(1 + .02 * Math.sin(t * 2.2)); gm.position.set(.3 + Math.sin(t * 1.3) * .25, .6 + Math.sin(t * 1.7) * .15, .6); gm.rotation.y = t; const dg = sstep(T.base - 1.2, T.base + .6, t); bread.position.set(-.5 + Math.sin(t * 1.1) * .15, 1.4 - dg * .3, .6); bread.scale.setScalar(Math.max(.001, 1 - dg * 1.02)); bread.rotation.z = t * .6;
  bub.forEach((b, i) => { const k = (t * .35 + i / 14) % 1; b.position.set(Math.sin(i * 2.3 + t) * .9, .2 + k * 1.9, .5 + Math.cos(i) * .3); b.scale.setScalar(.5 + k); b.material.opacity = .55 * (1 - k * .7); });
  pop(ac, t, .1); pop(t1, t, T.digested - .2); pop(t2, t, T.base - .1); camKeys(t, KS([[0, [0, 1.6, 10.2], [0, 1.2, 0], 36], [1, [0, 1.4, 9.0], [0, 1.1, 0], 35]])); }
"""
B[3] = r"""
const D = window.DURATION; studio(); const cv = new THREE.CatmullRomCurve3([[-1.1, 3.3, 0], [1.2, 2.5, 0], [-1.2, 1.5, 0], [1.2, .5, 0], [-1.2, -.5, 0], [1.1, -1.5, 0], [.5, -2.3, 0]].map(p => new THREE.Vector3(...p)));
const tube = new THREE.Mesh(new THREE.TubeGeometry(cv, 90, .34, 14), new THREE.MeshStandardMaterial({ color: C('#f4a09a'), roughness: .6, transparent: true, opacity: .55 })); tube.castShadow = false; scene.add(tube);
const gm = Gum(.26); scene.add(gm); const fd = []; for (let i = 0; i < 6; i++) { const f = sph(.12, ['#d9a05b', '#8fbf5a', '#e8503a'][i % 3]); scene.add(f); fd.push(f); }
const a = tag('it keeps moving', '#ffffff', '#136a73', 2.8, .8); at(a, 0, 3.55, .9); scene.add(a); const b = tag('passes out', '#f2b632', '#3a2400', 2.3, .8); at(b, .2, -2.95, .9); scene.add(b); const arr = tag('digestive tract', '#136a73', '#ffffff', 3.2, .8); at(arr, 0, -1.2, .9); arr.position.x = 0; scene.add(arr); arr.visible = false;
function frame(t) { const u = clamp((t - .4) / (T.stool + .6 - .4)); const p = cv.getPoint(Math.min(.999, u * .96)); gm.position.set(p.x, p.y, .1); gm.rotation.set(t * 2, t * 1.4, 0); gm.visible = u < .97 || true;
  fd.forEach((f, i) => { const k = clamp(u - .05 - i * .045); const q = cv.getPoint(Math.min(.999, k * .96)); f.position.set(q.x, q.y, .1); f.visible = k > 0 && k < .97; });
  pop(a, t, .2); pop(b, t, T.stool - .2); camKeys(t, KS([[0, [0, 1.6, 11.8], [0, .6, 0], 38], [1, [0, .8, 10.4], [0, .2, 0], 38]])); }
"""
B[4] = r"""
const D = window.DURATION; studio(); const P = Avatar(AV); at(P, 0, -.3, 0); scene.add(P); const U = P.userData; const ok = Tick(); ok.scale.setScalar(.5); at(ok, 1.3, 2.8, .8); scene.add(ok); const hm = tag('generally harmless', '#2fcf6a', '#06330f', 2.95, .85); at(hm, 0, -1.2, .9); scene.add(hm); const one = tag('one piece', '#ffffff', '#136a73', 2.4, .85); at(one, 0, 3.55, .6); scene.add(one);
function frame(t) { U.talk(talking('N', t)); P.position.y = -.3 + Math.abs(Math.sin(t * 5)) * .12 * W_(t, T.harmless - .2, D); G2(U, 'jump', t, W_(t, T.harmless - .1, D)); G2(U, 'wave', t, W_(t, .2, 1.8)); pop(one, t, .1); pop(hm, t, T.harmless - .1); const o = pop(ok, t, T.harmless + .2); ok.rotation.y = Math.sin(t * 2) * .4; ok.scale.setScalar(.5 * o + .001);
  camKeys(t, KS([[0, [0, 1.3, 10.4], [0, 1.0, 0], 36], [1, [0, 1.5, 9.2], [0, 1.2, 0], 35]])); }
function W_(t, a, b) { return sstep(a, a + .2, t) * (1 - sstep(b - .2, b, t)); }
"""
B[5] = r"""
const D = window.DURATION; studio(); const P = Avatar(AV); P.scale.setScalar(.8); at(P, -.9, -.6, 0); scene.add(P); const U = P.userData; const blk = new THREE.Group(); const tb = cyl(.45, .45, 2.4, '#f4a09a'); tb.rotation.z = Math.PI / 2; ghost(tb, null, .5); tb.castShadow = false; blk.add(tb);
for (let i = 0; i < 7; i++) { const g = Gum(.24); at(g, -.9 + i * .3, Math.sin(i * 2) * .1, 0); g.rotation.set(i, i * 2, 0); blk.add(g); } at(blk, 0, 3.0, .3); scene.add(blk);
const t1 = tag('rare', '#f2b632', '#3a2400', 1.8, .85); at(t1, 1.0, 1.6, .9); scene.add(t1); const t2 = tag('gum + constipation', '#e0533f', '#ffffff', 3.0, .85); at(t2, 0, 4.0, .9); scene.add(t2); const t3 = tag('blocked in kids', '#ffffff', '#b3261e', 2.8, .8); at(t3, 0, -1.2, .9); scene.add(t3);
function frame(t) { U.talk(talking('N', t)); P.position.y = -.6 + Math.sin(t * 2) * .02; G2(U, 'think', t, W_(t, .4, D)); blk.rotation.z = Math.sin(t * 3) * .02; pop(t1, t, T.rare - .1); pop(t2, t, T.large - .1); pop(t3, t, T.blocked - .2); blk.children.forEach((c, i) => { if (i) c.position.y = Math.sin(i * 2) * .1 + Math.sin(t * 4 + i) * .02; });
  camKeys(t, KS([[0, [0, 1.8, 10.8], [0, 1.4, 0], 38], [1, [0, 2.0, 9.6], [0, 1.8, 0], 37]])); }
function W_(t, a, b) { return sstep(a, a + .2, t) * (1 - sstep(b - .2, b, t)); }
"""
B[6] = r"""
const D = window.DURATION; studio(); const P = Avatar(AV); at(P, 0, -.3, 0); scene.add(P); const U = P.userData; const g = Gum(.45); at(g, -1.2, 2.2, .8); scene.add(g); const no = tag('NOT 7 YEARS', '#e0533f', '#ffffff', 3.2, .95); at(no, 0, 3.7, .6); scene.add(no); const hb = tag('not a habit', '#ffffff', '#136a73', 2.6, .85); at(hb, 0, -1.1, .9); scene.add(hb);
function frame(t) { U.talk(talking('N', t)); P.position.y = -.3 + Math.sin(t * 2) * .02; G2(U, 'shrug', t, W_(t, .1, T.habit - .2)); G2(U, 'dance', t, W_(t, T.habit - .2, D) * .5); g.rotation.y = t * 2; g.position.y = 2.2 + Math.sin(t * 3) * .1; pop(no, t, .1); pop(hb, t, T.habit - .1);
  camKeys(t, KS([[0, [0, 1.3, 10.4], [0, 1.0, 0], 36], [1, [0, 1.5, 9.2], [0, 1.2, 0], 35]])); }
function W_(t, a, b) { return sstep(a, a + .2, t) * (1 - sstep(b - .2, b, t)); }
"""
WORDS = dict(seven=("seven", 0), myth=("myth", 0), base=("base", 0), digested=("digested", 0), stool=("stool", 0), harmless=("harmless", 0), rare=("rare", 0), large=("large", 0), blocked=("blocked", 0), habit=("habit", 0))
make("lg", [(0, 1), (2, 2), (3, 4), (5, 5), (6, 6), (7, 7)], B, WORDS)
