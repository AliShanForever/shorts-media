"""Jungle Ka Boss 'Suar Singh Ka Chhakka' (Jungle Cup final, umpire Sheru). usage: jkb_cricket_scenes.py vo.json outdir"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jgen import make
EX = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "jlib3.js")).read() + r"""
function breakStumps(st, k) { const u = st.userData; u.s.forEach((c, i) => { const d = i - 1; c.position.set(d * .2 + d * .7 * k, .5 * (1 - k) + .05 * k + Math.sin(k * 3.14) * 1.3, -k * .5 + (i % 2) * .15 * k); c.rotation.set(Math.PI / 2 * k, 0, d * .5 * k); });
  u.b.forEach((b, i) => { const d = i ? 1 : -1; b.position.set(d * .1 + d * 1.0 * k, 1.04 * (1 - k) + .03 * k + Math.sin(k * 3.14) * 2.0, k * .8); b.rotation.z = d * 2 * k; }); }
function Bat2() { const b = Bat(); b.rotation.z = 0; return b; }
"""
B = {}
B[1] = r"""
const D = window.DURATION; const ST = cricketSet(); const Rv = P(Boar(), -.1, 0, -1.2, .15), L = P(Otter(), .5, 0, 3.4, Math.PI - .2), S = P(Lion(), 1.8, 0, 1.0, -.4); SheruGear(S, 'ump'); const bat = Bat(); bat.position.set(.4, -.5, .3); Rv.userData.armR.add(bat); bat.rotation.x = -.6; const ball = Ball(); scene.add(ball);
const tr = LT(2) + .1, hit = tr + .9;
function frame(t) { rst(Rv); rst(L); rst(S); tk(L, 'K', t); act(Rv, 'lean', t, 0, hit); act(L, 'up', t, tr - .6, tr + .1); const u = sstep(tr, hit, t); ball.visible = t > tr && t < hit + .5; ball.position.set(lerp(.4, 0, u), lerp(1.2, .45, u) + Math.abs(Math.sin(u * 4.7)) * .3, lerp(3.2, -2.9, u)); if (t > hit) { ball.position.y += (t - hit) * 3; ball.position.z -= (t - hit) * 5; }
  Rv.userData.armR.rotation.x = -1.2 * sstep(hit - .25, hit - .05, t) + 1.2 * sstep(hit, hit + .2, t) * .6; breakStumps(ST.st, sstep(hit, hit + .7, t)); act(Rv, 'bow', t, hit + .5, D); act(S, 'shrug', t, LT(0) + 1, LE(0)); idle(S, t);
  camKeys(t, KS([[0, [0, 3.4, 12.5], [0, 1.4, -.5], 40], [.55, [1.0, 2.8, 10], [0, 1.2, -.6], 38], [.8, [-.4, 2.2, 7.6], [0, .9, -2.2], 34], [1, [-.4, 2.0, 7.4], [0, .9, -2.4], 34]])); }
"""
B[2] = r"""
const D = window.DURATION; const ST = cricketSet(); breakStumps(ST.st, 1); const Rv = P(Boar(), -.6, 0, .6, .2), S = P(Lion(), 8, 0, 1.4, -1.3); SheruGear(S, 'ump'); const bat = Bat(); bat.position.set(.4, -.5, .3); Rv.userData.armR.add(bat); bat.rotation.x = -.6;
function frame(t) { rst(Rv); rst(S); tk(Rv, 'R', t); tk(S, 'S', t); act(Rv, 'up', t, LT(0) + .2, LE(0)); act(Rv, 'shake', t, LT(0) + .2, LE(0)); const k = SheruEnter(S, t, LT(1) + .1, LE(1) + .3, 8, 1.4, 1.4); S.rotation.y = lerp(-1.3, -.2, sstep(LE(1) - .2, LE(1) + .6, t)); walk(S, t, .6, .45 * (1 - sstep(LE(1) + .2, LE(1) + .6, t)) * (k > .01 ? 1 : 0)); act(Rv, 'lean', t, LE(1), D);
  camKeys(t, KS([[0, [0, 2.6, 9.4], [0, 1.8, .4], 38], [.6, [.2, 2.4, 8.4], [.2, 1.8, .6], 36], [1, [.6, 2.4, 8.2], [.6, 1.8, .8], 36]])); }
function SheruEnter(S, t, a, b, x0, x1, z) { const k = sstep(a, b, t); S.userData.base.x = lerp(x0, x1, k); S.userData.base.z = z; return k; }
"""
B[3] = r"""
const D = window.DURATION; const ST = cricketSet(); breakStumps(ST.st, 1); const Rv = P(Boar(), -.9, 0, .8, .3), S = P(Lion(), 1.2, 0, 1.6, -.25); SheruGear(S, 'ump'); const bat = Bat(); bat.position.set(.4, -.5, .3); Rv.userData.armR.add(bat); bat.rotation.x = -.6;
function frame(t) { rst(Rv); rst(S); tk(S, 'S', t); tk(Rv, 'R', t); act(S, 'point', t, LT(0) + .2, LE(0)); act(S, 'pointL', t, LT(0) + 1.2, LE(0)); act(Rv, 'shake', t, LT(1) + .1, LE(1)); act(Rv, 'up', t, LT(1) + .3, LE(1) - .6); const w = sstep(LE(1) - .6, D, t); Rv.userData.base.x = lerp(-.9, -3.2, w); Rv.rotation.y = lerp(.3, 1.6, w); walk(Rv, t, .6, .4 * w * (1 - sstep(D - .3, D, t))); idle(S, t);
  camKeys(t, KS([[0, [0, 2.4, 9.2], [.2, 1.5, .8], 36], [.5, [.2, 2.2, 7.8], [.2, 1.6, .9], 34], [1, [-1.2, 2.2, 8.4], [-1.4, 1.6, .8], 36]])); }
"""
B[4] = r"""
const D = window.DURATION; const ST = cricketSet(); breakStumps(ST.st, 1); const Rv = P(Boar(), -1.1, 0, .2, 1.0), L = P(Otter(), 1.1, 0, 2.4, -.5), S = P(Lion(), 0, 0, -.3, 0); SheruGear(S, 'ump'); const bat = Bat(); bat.position.set(.4, -.5, .3); Rv.userData.armR.add(bat); bat.rotation.x = -.6;
function frame(t) { rst(Rv); rst(L); rst(S); tk(L, 'K', t); tk(Rv, 'R', t); const sf = sstep(LT(2) - .3, LT(2) + .6, t); Rv.rotation.y = lerp(1.0, .3, sstep(LT(0) + .4, LT(0) + 1.4, t)); act(L, 'point', t, LT(0) + 1.0, LE(0)); act(Rv, 'bow', t, LT(1) + .1, LE(1)); act(Rv, 'bow', t, LT(2), D); act(L, 'jump', t, LE(2), D); idle(L, t, 1);
  camKeys(t, KS([[0, [.4, 1.4, 6.8], [.6, 1.1, 1.5], 36], [.35, [-.2, 1.8, 7.8], [-.5, 1.6, .2], 34], [.7, [0, 2.2, 8.8], [-.2, 1.7, .4], 36], [1, [-.2, 2.2, 8.2], [-.6, 1.6, .2], 36]])); }
"""
B[5] = r"""
const D = window.DURATION; const ST = cricketSet(); const Rv = P(Boar(), -2.2, 0, 1.0, .6), L = P(Otter(), -2.2, 2.3, 1.0, .3), S = P(Lion(), 1.5, 0, 1.0, -.3), cf = Confetti(36); SheruGear(S, 'ump');
function frame(t) { rst(Rv); rst(L); rst(S); tk(S, 'S', t); const x = lerp(-2.0, 1.8, sstep(LE(0) - .2, D - .1, t)); Rv.userData.base.x = x; Rv.rotation.y = lerp(.6, -.4, sstep(LE(0), D, t)); L.position.set(x + .1, 2.55, 1.0); L.rotation.y = Rv.rotation.y; walk(Rv, t, .6, .3 * sstep(LE(0) - .2, LE(0) + .4, t)); act(L, 'up', t, LT(1) - .2, D); act(S, 'point', t, .3, LE(0)); act(S, 'laugh', t, LT(1) + .5, D); Rv.userData.base.x = x; S.position.x = lerp(1.5, 2.2, 0);
  cf.go(LT(1) - .3, t, 3.5, 6); idle(S, t);
  camKeys(t, KS([[0, [0, 2.8, 11], [0, 1.6, 0], 38], [.5, [-.2, 2.6, 10.2], [-.4, 1.8, .6], 36], [1, [.2, 2.8, 11], [.4, 1.8, .4], 38]])); }
"""
make(sys.argv[1], sys.argv[2], "jr", [(0, 2), (3, 4), (5, 6), (7, 9), (10, 11)], B, EX)
