"""Jungle Ka Boss 'Mithai Ka Chor' (sleepwalking halwai): usage jkb_halwai_scenes.py vo.json outdir"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jgen import make
EX = r"""
function Broom() { const g = new THREE.Group(); g.add(at(cyl(.025, .025, 1.0, '#6b4423'), 0, .5, 0), at(box(.3, .25, .12, '#d9b24a'), 0, -.05, 0)); return g; }
function silh(o, col = '#0a0a16') { o.traverse(m => { if (m.material && m.material.color) setColor(m, col); }); }
function Onlooker(col, cl, s, kind) { return Critter({ col, kind, cloth: cl, s }); }
function SheruEnter(S, t, a, b, x0, x1, z) { const k = sstep(a, b, t); S.userData.base.x = lerp(x0, x1, k); S.userData.base.z = z; return k; }
"""
B = {}
B[1] = r"""
const D = window.DURATION; const ST = halwaiSet(false); const M = P(Hippo(), 1.0, 0, -.6, -.3), K = P(Porcupine(), -1.3, 0, 1.5, .3), br = Broom(); scene.add(br);
const ol = [P(Onlooker('#c98a52', '#4a7fb5', .75, 'round'), -3.2, 0, .6, .5), P(Onlooker('#b0b0b8', '#7a9a3a', .8, 'long'), 3.2, 0, .8, -.5), P(Onlooker('#d9a05b', '#a8483a', .7, 'horn'), -2.4, 0, 3.0, .6)];
function frame(t) { rst(M); rst(K); ol.forEach(o => rst(o)); ST.laddoos.forEach((l, i) => { l.visible = t < .6 + (i * 7 % 27) * .12; });
  tk(M, 'M', t); tk(K, 'K', t); act(M, 'point', t, LT(1) + .4, LE(1)); act(M, 'shake', t, LT(1) + .6, LE(1) - .3); act(K, 'shrug', t, LT(2) + .8, LE(2)); K.userData.armR.rotation.x += -.3;
  ol.forEach((o, i) => { act(o, 'lean', t, LT(3), D); o.userData.head.rotation.y += Math.sin(t * 3 + i) * .05; });
  br.position.set(K.userData.base.x + .45, .5, K.userData.base.z + .2); br.rotation.z = -.25 + Math.sin(t * 3) * .05; idle(M, t); idle(K, t, 1);
  camKeys(t, KS([[0, [0, 3.2, 14], [0, 2.4, -2], 40], [.28, [.2, 2.8, 10.2], [.2, 2.2, -1], 38], [.5, [.8, 2.4, 8.2], [.8, 2, -.6], 36], [.78, [-.9, 1.6, 6.0], [-1.1, 1.1, 1.4], 36], [1, [0, 2.0, 11], [0, 1.6, 1], 40]])); }
"""
B[2] = r"""
const D = window.DURATION; const ST = halwaiSet(false); const M = P(Hippo(), 1.2, 0, -.5, -.3), K = P(Porcupine(), -1.3, 0, 1.4, .3), S = P(Lion(), 8, 0, 2.2, -1.3), dp = dust(10, 5);
function frame(t) { const k = SheruEnter(S, t, .1, LE(0) + .2, 8, .2, 2.2); rst(M); rst(K); rst(S); S.rotation.y = lerp(-1.3, 0, sstep(LE(0) - .2, LE(0) + .5, t)); walk(S, t, .6, .45 * (1 - sstep(LE(0), LE(0) + .5, t)));
  dp.forEach((m, i) => { m.visible = k < .98; m.position.set(S.userData.base.x + 1 + i * .45, .3 + (i % 3) * .2, 2.2); m.scale.setScalar(.35 + (i % 3) * .1); });
  tk(S, 'S', t); act(S, 'point', t, LT(1) + .9, LT(1) + 2.2); act(M, 'cower', t, LT(1) + 1.2, D); act(K, 'jump', t, LE(1) - 1.0, LE(1)); idle(K, t, 1);
  camKeys(t, KS([[0, [0, 2.8, 13], [0, 1.8, 0], 40], [.4, [1.4, 2.4, 9.4], [.6, 1.9, .8], 38], [1, [.4, 2.4, 8.2], [.2, 2.0, 1], 36]])); }
"""
B[3] = r"""
const D = window.DURATION; const ST = halwaiSet(true); const M = P(Hippo(), 6, 0, -2.4, -1.5), K = P(Porcupine(), -1.5, 0, 2.0, .5), S = P(Lion(), -3.0, 0, 1.0, .5); silh(M); S.scale.multiplyScalar(.8);
function frame(t) { rst(M); rst(K); rst(S); const k = mv(M, 6, -2.4, 1.4, -2.4, LT(0) + .5, LE(1) - 1.5, t); M.rotation.y = -1.3 * (1 - k) + .0 * k; M.rotation.z += Math.sin(t * 2) * .04; M.userData.armL.rotation.x = -1.5; M.userData.armR.rotation.x = -1.5; M.position.y += Math.abs(Math.sin(t * 3)) * .03; M.userData.legL.rotation.x = Math.sin(t * 3) * .3; M.userData.legR.rotation.x = -Math.sin(t * 3) * .3;
  ST.laddoos.forEach((l, i) => { l.visible = t < LE(1) - 1.2 + (i % 9) * .18 + Math.floor(i / 9) * .1 || false; }); act(S, 'lean', t, .1, D); act(K, 'lean', t, .1, D); idle(S, t); idle(K, t, 1);
  camKeys(t, KS([[0, [-.6, 2.0, 11], [.6, 2.2, -1.5], 42], [.5, [-.2, 2.2, 10], [1.0, 2.3, -1.8], 40], [1, [.6, 2.6, 9.6], [1.3, 2.5, -2.2], 38]])); }
"""
B[4] = r"""
const D = window.DURATION; const ST = halwaiSet(true); const M = P(Hippo(), 1.3, 0, 0, -.35), K = P(Porcupine(), -1.7, 0, 2.2, .4), S = P(Lion(), -.2, 0, 2.2, .3); const ld = Laddoo(); scene.add(ld); ld.scale.setScalar(1.3);
function frame(t) { rst(M); rst(K); rst(S); ST.laddoos.forEach((l, i) => { l.visible = i % 3 === 0 && i > 10; }); tk(S, 'S', t); tk(M, 'M', t);
  act(S, 'point', t, LT(0) + .2, LE(0)); act(M, 'up', t, LT(1) - .1, LE(1) + .2); act(M, 'shake', t, LT(1), LT(1) + .6); act(M, 'shrug', t, LE(1) + .2, LE(1) + 1.6); act(S, 'laugh', t, LT(2) + 1.5, LE(2));
  ld.position.set(M.userData.base.x - .1, 2.4 + (t < LT(1) ? 0 : Math.max(0, (t - LT(1)) * -.8)), .8); ld.visible = t < LE(1) + 1.2; idle(K, t, 1);
  camKeys(t, KS([[0, [-.3, 2.6, 10.5], [.5, 2, 0], 40], [.35, [.8, 2.3, 8.6], [1.0, 2.2, .2], 36], [.65, [1.3, 2.4, 7.0], [1.3, 2.4, .2], 34], [1, [.2, 2.4, 10], [.2, 2, 1], 38]])); }
"""
B[5] = r"""
const D = window.DURATION; const ST = halwaiSet(false); const M = P(Hippo(), 1.2, 0, -.2, -.35), K = P(Porcupine(), -1.2, 0, 1.6, .3), S = P(Lion(), 3.6, 0, 2.6, -.6), ld = Laddoo(), cf = [];
ld.scale.setScalar(1.5); scene.add(ld); for (let i = 0; i < 24; i++) { const c = box(.12, .02, .08, ['#f2c230', '#e8503a', '#2fa86a', '#2a7fc0'][i % 4]); c.castShadow = false; scene.add(c); cf.push(c); }
function frame(t) { rst(M); rst(K); rst(S); tk(M, 'M', t); act(M, 'bow', t, LT(0) + .2, LE(0)); const g = sstep(LE(0) - 1.0, LE(0), t); act(M, 'hold', t, LE(0) - 1.3, LE(0) + 1.5); ld.position.set(lerp(.7, -.9, g), lerp(2.0, 1.7, g), lerp(.8, 1.6, g)); act(K, 'jump', t, LE(0), D); K.userData.armR.rotation.x = -1.2 * g;
  act(S, 'wave', t, LT(1), D); cf.forEach((c, i) => { const q = clamp((t - LE(0) - i * .04) * .55); c.visible = q > 0 && q < 1; c.position.set(-2.4 + (i * .41) % 4.6, 6 - q * 6, .5 + (i % 5) * .4); c.rotation.set(q * 9 + i, q * 5, q * 4); }); idle(M, t);
  camKeys(t, KS([[0, [0, 2.4, 9.0], [0, 1.8, .6], 38], [.5, [.1, 2.4, 8.4], [0, 1.8, .8], 38], [1, [0, 3.4, 15], [0, 2.2, 0], 40]])); }
"""
make(sys.argv[1], sys.argv[2], "jh", [(0, 3), (4, 5), (6, 7), (8, 10), (11, 12)], B, EX)
