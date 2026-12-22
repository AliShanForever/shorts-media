"""Jungle Ka Boss 'Bhoot Ka Show' (open-air cinema): usage jkb_cinema_scenes.py vo.json outdir"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jgen import make
EX = r"""
function Popcorn() { const g = new THREE.Group(); g.add(at(cyl(.28, .2, .45, '#d33a2a', 14), 0, 0, 0)); for (let i = 0; i < 9; i++) g.add(at(sph(.1, '#fff0b8'), Math.sin(i * 2.4) * .17, .28 + (i % 3) * .06, Math.cos(i * 2.4) * .17)); return g; }
function dustPuffs(n) { return dust(n, 4); }
function SheruEnter(S, t, a, b, x0, x1, z) { const k = sstep(a, b, t); S.userData.base.x = lerp(x0, x1, k); S.userData.base.z = z; return k; }
"""
B = {}
B[1] = r"""
const D = window.DURATION; const ST = cinemaSet(); const R = P(Rhino(), 1.2, 0, .3, -.35), K = P(Tortoise(), -1.0, 0, 1.7, .35);
function frame(t) { ST.screen.set('title'); mv(K, -1.0, 1.7, -2.7, 1.3, LT(2) + .1, LT(2) + 1.3, t); rst(R); rst(K);
  tk(R, 'R', t); act(R, 'point', t, LT(1) + .2, LE(1)); act(R, 'laugh', t, LE(1) - 1.2, LE(1) + .4); act(K, 'cower', t, LT(2) + .6, LE(2)); idle(R, t); idle(K, t, 1);
  camKeys(t, KS([[0, [0, 3.2, 13], [0, 2.2, 0], 40], [.35, [.4, 2.6, 9.4], [.4, 1.8, .6], 36], [.7, [-.2, 2.2, 8.6], [-.2, 1.5, 1], 34], [1, [-1.2, 1.9, 7.4], [-1.6, 1.2, 1.2], 34]])); }
"""
B[2] = r"""
const D = window.DURATION; const ST = cinemaSet(); const R = P(Rhino(), 1.2, 0, .3, -.2), K = P(Tortoise(), -2.7, 0, 1.3, Math.PI - .3); const HP = LT(0) + 1.7;
function frame(t) { ST.screen.set(t > HP ? 'ghost' : 'title', t); const go = mv(R, 1.2, .3, -1.2, .5, LT(2) + .1, LT(2) + 1.1, t); mv(K, -2.7, 1.3, -1.0, 1.7, LT(2) - .2, LT(2) + .8, t); rst(R); rst(K);
  tk(R, 'R', t); act(R, 'up', t, HP, LE(1)); act(R, 'shake', t, HP, LE(1) + .3); act(R, 'cower', t, LT(2) + 1.1, LE(2) + 1); act(K, 'sway', t, LT(2), LE(2)); idle(K, t, 1);
  ST.scr.scale.setScalar(1 + .015 * Math.sin(t * 20) * (t > HP ? 1 : 0));
  camKeys(t, KS([[0, [0, 3, 12], [0, 2.4, -1], 40], [.4, [0, 2.6, 9.5], [0, 2.4, -1], 38], [.62, [1, 2.8, 7.4], [1.0, 2.4, .2], 34], [1, [-.2, 2.4, 7.0], [-.9, 1.8, .8], 34]])); }
"""
B[3] = r"""
const D = window.DURATION; const ST = cinemaSet(); const R = P(Rhino(), -1.0, 0, .5, 0), K = P(Tortoise(), -1.0, 0, 1.7, Math.PI), S = P(Lion(), 8, 0, 2.4, -1.3), dp = dustPuffs(10);
function frame(t) { ST.screen.set('ghost', t); const k = SheruEnter(S, t, .2, LE(0) + .4, 8, 1.3, 2.4); rst(R); rst(K); rst(S); S.rotation.y = lerp(-1.3, .25, sstep(LE(0) - .3, LE(0) + .5, t)); walk(S, t, .6, .45 * (1 - sstep(LE(0), LE(0) + .5, t)));
  dp.forEach((m, i) => { m.visible = k < .98; m.position.set(S.userData.base.x + 1 + i * .45, .3 + (i % 3) * .2, 2.4); m.scale.setScalar(.35 + (i % 3) * .1); });
  tk(S, 'S', t); act(S, 'pointL', t, LT(1) + .6, LT(1) + 1.8); act(R, 'cower', t, 0, D); R.rotation.z += Math.sin(t * 30) * .03; idle(K, t, 1);
  camKeys(t, KS([[0, [0, 2.6, 12], [0, 1.6, 1], 40], [.4, [1.2, 2.2, 9.6], [.8, 1.8, 1.6], 38], [1, [1.6, 2.2, 7.8], [.6, 2.2, 1.4], 36]])); }
"""
B[4] = r"""
const D = window.DURATION; const ST = cinemaSet(); const R = P(Rhino(), -.2, 0, .6, .3), K = P(Tortoise(), -1.6, 0, 1.8, .5), S = P(Lion(), 2.1, 0, 1.9, -.35); const bm = K.userData.beam;
function frame(t) { ST.screen.set('ghost', t); rst(R); rst(K); rst(S); const on = sstep(LE(0) - .8, LE(0) - .3, t); bm.visible = on > .5; K.userData.armR.rotation.x = -1.2 * on;
  tk(K, 'K', t); tk(R, 'R', t); tk(S, 'S', t); act(R, 'hold', t, LT(1) + .8, D); act(R, 'bow', t, LT(2) - .1, LE(2) + .4); act(K, 'jump', t, LE(1) - 1.4, LE(1)); K.userData.armR.rotation.z = -.3 * on; act(S, 'laugh', t, LE(2) - .8, LE(2)); idle(S, t); idle(K, t, 1);
  camKeys(t, KS([[0, [-.8, 2.0, 8.2], [-1.4, 1.4, 1.6], 36], [.4, [-.5, 1.8, 7.0], [-1.0, 1.2, 1.4], 34], [1, [.3, 2.3, 8.4], [-.3, 1.6, 1.2], 38]])); }
"""
B[5] = r"""
const D = window.DURATION; const ST = cinemaSet(); const R = P(Rhino(), 1.3, 0, .8, -.4), K = P(Tortoise(), -1.3, 0, 1.6, .3), S = P(Lion(), 0, 0, 2.6, 0), pc = Popcorn(), cf = [];
for (let i = 0; i < 26; i++) { const c = box(.12, .02, .08, ['#f2c230', '#e8503a', '#2fa86a', '#2a7fc0'][i % 4]); c.castShadow = false; scene.add(c); cf.push(c); } scene.add(pc);
function frame(t) { ST.screen.set('title'); rst(R); rst(K); rst(S); tk(R, 'R', t); tk(S, 'S', t); act(R, 'bow', t, LT(0) - .1, LE(0)); act(S, 'point', t, LT(1) + .5, LT(1) + 1.8); act(R, 'point', t, LT(1) + 2.0, D);
  const g = sstep(LT(1) + 2.0, LT(1) + 2.6, t); pc.position.set(lerp(1.0, -.7, g), lerp(2.2, 1.2, g) + Math.sin(g * 3.14) * .5, lerp(.9, 1.6, g)); pc.rotation.z = Math.sin(t * 3) * .1; act(K, 'jump', t, LT(1) + 2.5, D); K.userData.armR.rotation.x = -1.2 * g;
  cf.forEach((c, i) => { const q = clamp((t - (LT(1) + 2.4) - i * .03) * .6); c.visible = q > 0 && q < 1; c.position.set(-2 + (i * .37) % 4, 6 - q * 6, .5 + (i % 5) * .4); c.rotation.set(q * 9 + i, q * 5, q * 4); });
  camKeys(t, KS([[0, [0, 3.0, 12.5], [0, 1.8, 1], 38], [.5, [.2, 2.6, 11.0], [.1, 1.8, 1.2], 38], [1, [0, 3.2, 14.5], [0, 2.4, 0], 40]])); }
"""
make(sys.argv[1], sys.argv[2], "jc", [(0, 2), (3, 5), (6, 7), (8, 10), (11, 12)], B, EX)
