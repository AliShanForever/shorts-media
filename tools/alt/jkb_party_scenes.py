"""Jungle Ka Boss 'Rangeela Ka Raaz' (Zebo Dadi's treehouse birthday). usage: jkb_party_scenes.py vo.json outdir"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jgen import make
EX = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "jlib3.js")).read() + r"""
function hue(h) { return '#' + new THREE.Color().setHSL(h % 1, .65, .55).getHexString(); }
function plank() { const g = new THREE.Group(); g.add(at(box(2.2, 3.2, .2, '#a8743a'), 0, 1.6, 0)); for (let i = 0; i < 5; i++) g.add(at(box(.03, 3.2, .22, '#7a4f2a'), -.9 + i * .45, 1.6, 0)); return g; }
function sign2() { const s = signBoard('DADI, AAP HAMARI RAUNAK HO', '#fff4e0', '#b3261e', 3.4, .6); return s; }
"""
B = {}
B[1] = r"""
const D = window.DURATION; const ST = partySet(); const Z = P(Zebra(), -1.7, 0, 1.0, .3), S = P(Lion(), 1.7, 0, 1.6, -.3), R = P(Chameleon(), .1, 0, -.3, 0); SheruGear(S, 'chef');
function frame(t) { rst(Z); rst(S); rst(R); const gone = LT(1) + .9; const k = sstep(gone, gone + .35, t); ST.cake.scale.setScalar(Math.max(.001, 1 - k)); ST.cake.rotation.y = k * 9; ST.cake.visible = t < gone + .36;
  tk(Z, 'D', t); tk(S, 'S', t); act(Z, 'up', t, .3, LE(0)); act(Z, 'shrug', t, gone + .3, D); act(S, 'cower', t, gone + .1, gone + 1.2); act(R, 'bow', t, gone + .2, D); idle(S, t); idle(Z, t, 1); R.userData.tail.rotation.z = Math.sin(t * 4) * .4;
  ST.cake.userData.flames.forEach((f, i) => f.scale.y = 1.6 + Math.sin(t * 14 + i) * .3);
  camKeys(t, KS([[0, [0, 3.4, 13.5], [0, 1.8, 0], 40], [.5, [0, 2.8, 11.6], [0, 1.6, .6], 38], [1, [0, 2.4, 10.4], [0, 1.5, .8], 36]])); }
"""
B[2] = r"""
const D = window.DURATION; const ST = partySet(); const Z = P(Zebra(), -1.6, 0, .2, .5), S = P(Lion(), -.2, 0, 2.2, .2), R = P(Chameleon(), 1.7, 0, 1.0, -.4); ST.cake.visible = false;
function frame(t) { rst(Z); rst(S); rst(R); tk(S, 'S', t); act(S, 'point', t, LT(0) + .6, LE(0)); act(S, 'pointL', t, LT(0) + 1.4, LE(0) + .2); act(Z, 'cower', t, LT(0) + .3, LE(0)); act(R, 'shake', t, LT(1) + .4, D); act(R, 'cower', t, LT(1) + .6, D); idle(S, t); idle(Z, t, 1);
  tintAll(R, '#' + new THREE.Color('#6fcf5a').lerp(new THREE.Color('#d6e8a0'), sstep(LT(1) + .6, LT(1) + 2, t)).getHexString());
  camKeys(t, KS([[0, [0, 2.8, 11], [0, 1.8, 1], 38], [.5, [0, 2.4, 9.6], [0, 1.8, 1.2], 36], [1, [1.2, 2.2, 8.0], [1.7, 1.6, 1.0], 34]])); }
"""
B[3] = r"""
const D = window.DURATION; const ST = partySet(); const pl = plank(); at(pl, 3.5, 0, -2.4); scene.add(pl); const S = P(Lion(), -1.8, 0, 2.2, -.1), R = P(Chameleon(), 3.5, 0, -1.9, 0); ST.cake.visible = false;
function frame(t) { rst(S); rst(R); mv(S, -1.8, 2.2, 1.6, 1.4, LT(1) - .3, LT(1) + 1.2, t); tk(R, 'R', t); tk(S, 'S', t); const wood = sstep(.2, 1.0, t) * (1 - sstep(LT(1) + 1.6, LT(1) + 2.2, t));
  tintAll(R, '#' + new THREE.Color('#6fcf5a').lerp(new THREE.Color('#a8743a'), wood).getHexString()); act(R, 'up', t, LT(0) + .2, LE(0)); act(S, 'point', t, LT(1) + .1, LE(1)); act(R, 'cower', t, LT(1) + 1.5, D); walk(S, t, .6, .4 * (sstep(LT(1) - .3, LT(1) + .2, t) * (1 - sstep(LT(1) + 1.0, LT(1) + 1.3, t)))); idle(S, t);
  camKeys(t, KS([[0, [2.0, 2.4, 9.4], [3.0, 1.6, -1], 36], [.55, [2.6, 2.2, 7.6], [3.2, 1.5, -1.2], 34], [1, [1.2, 2.4, 7.6], [2.2, 1.6, 0], 36]])); }
"""
B[4] = r"""
const D = window.DURATION; const ST = partySet(); const Z = P(Zebra(), -.2, 0, .6, .3), S = P(Lion(), -1.4, 0, 1.8, .2), R = P(Chameleon(), 1.5, 0, 1.2, -.3); ST.cake.visible = false;
const c2 = Cake(); at(c2, 2.7, 1.0, -1.6); scene.add(c2); const st = box(1.2, 1.0, 1.0, '#8a5a2e'); at(st, 2.7, .5, -1.6); scene.add(st); const sg = sign2(); at(sg, 2.2, 2.7, -1.0); scene.add(sg);
function frame(t) { rst(Z); rst(S); rst(R); const rv = LT(1) + .2; c2.visible = t > rv - .3; sg.visible = t > rv + .3; c2.scale.setScalar(Math.max(.001, sstep(rv - .3, rv + .2, t))); const sp = sstep(rv - .3, rv + .2, t); c2.rotation.y = (1 - sp) * 6; sg.scale.setScalar(Math.max(.001, sstep(rv + .3, rv + .7, t)));
  tk(R, 'R', t); act(R, 'up', t, .2, LE(0)); act(R, 'bow', t, LE(0), D); act(S, 'shake', t, 0, 0); act(S, 'shrug', t, .4, LE(0)); act(Z, 'up', t, rv + .6, D); act(Z, 'sway', t, rv + .6, D); idle(S, t);
  c2.userData.flames.forEach((f, i) => f.scale.y = 1.6 + Math.sin(t * 14 + i) * .3);
  camKeys(t, KS([[0, [.4, 2.6, 10], [.4, 1.6, 1], 36], [.5, [.8, 2.4, 9], [1.0, 1.6, .4], 34], [1, [1.6, 2.6, 8.2], [2.0, 1.6, -1.0], 34]])); }
"""
B[5] = r"""
const D = window.DURATION; const ST = partySet(); const Z = P(Zebra(), -1.3, 0, 1.2, .3), S = P(Lion(), 1.3, 0, 1.6, -.3), R = P(Chameleon(), 0, 0, -.2, 0), cf = Confetti(40); ST.cake.position.set(0, 1.08, -2.0); SheruGear(S, 'chef');
function frame(t) { rst(Z); rst(S); rst(R); tk(Z, 'D', t); tk(S, 'S', t); act(Z, 'laugh', t, 0, LE(0) + .5); act(Z, 'sway', t, 0, D); act(S, 'point', t, LT(1) + .3, LE(1)); act(S, 'laugh', t, LE(1), D); act(R, 'jump', t, LT(2) - .2, D); idle(S, t); tintAll(R, hue(t * .5));
  cf.go(LT(2) - .2, t); ST.cake.userData.flames.forEach((f, i) => { f.visible = t < LT(2) + 1.2; f.scale.y = 1.6 + Math.sin(t * 14 + i) * .3; });
  camKeys(t, KS([[0, [0, 2.8, 11.5], [0, 1.6, 0], 38], [.6, [0, 2.6, 10], [0, 1.6, .2], 36], [1, [0, 3.2, 13], [0, 1.8, 0], 40]])); }
"""
make(sys.argv[1], sys.argv[2], "jp", [(0, 1), (2, 3), (4, 5), (6, 7), (8, 10)], B, EX)
