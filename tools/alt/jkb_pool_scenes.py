"""Jungle Ka Boss 'Pappu Ki Gend' (Jungle Pool, lifeguard Sheru). usage: jkb_pool_scenes.py vo.json outdir"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jgen import make
EX = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "jlib3.js")).read() + r"""
function bob(o, t, y0, a = .06, f = 2.2) { o.position.y = y0 + Math.sin(t * f) * a; }
"""
B = {}
B[1] = r"""
const D = window.DURATION; const ST = poolSet(); const Pp = P(Armadillo(), -1.0, 0, 1.9, .5), Kk = P(Hornbill(), 1.5, 0, .6, -.4), S = P(Lion(), .2, 0, -.2, 0); SheruGear(S, 'guard'); S.scale.multiplyScalar(.9);
function frame(t) { rst(Pp); rst(Kk); rst(S); tk(S, 'S', t); act(Pp, 'cower', t, LT(1) + .3, D); act(Kk, 'jump', t, .3, LE(0)); Kk.userData.armL.rotation.z = 1.2; idle(S, t); ST.ring.position.y = .12 + Math.sin(t * 2) * .03; ST.ring.position.x = 2.4 + Math.sin(t) * .3;
  camKeys(t, KS([[0, [0, 3.6, 13], [0, 1.2, -.5], 40], [.55, [-.2, 3.0, 11], [-.4, 1.2, .2], 38], [1, [-.8, 2.2, 8.6], [-1.0, 1.1, 1.4], 36]])); }
"""
B[2] = r"""
const D = window.DURATION; const ST = poolSet(); const Kk = P(Hornbill(), -1.8, 2.7, -3.4, 0), Pp = P(Armadillo(), 1.4, 0, 1.6, -.4); const td = LT(1) - .2, tl = td + 1.0;
function frame(t) { rst(Kk); rst(Pp); tk(Kk, 'R', t); act(Kk, 'point', t, 0, td - .2); const u = sstep(td, tl, t); Kk.userData.base.x = lerp(-1.8, -1.0, u); Kk.userData.base.z = lerp(-3.4, -1.2, u); Kk.position.set(lerp(-1.8, -1.0, u), lerp(2.7, .35, u * u) + Math.sin(u * 3.14) * 1.1 * (u > 0 ? 1 : 0), lerp(-3.4, -1.2, u)); Kk.rotation.x = u * 1.4 * (1 - sstep(tl, tl + .1, t)) + sstep(tl, tl + .1, t) * 1.2; Kk.rotation.y = 0; if (t > tl) { Kk.position.y = .1 + Math.sin(t * 3) * .05; Kk.position.x = -1.0; Kk.position.z = -1.2; }
  splash(ST, t, tl, -1.0, -1.2); act(Pp, 'laugh', t, 0, td); act(Pp, 'cower', t, tl, D);
  camKeys(t, KS([[0, [-.4, 3.2, 9.4], [-1.2, 2.0, -2.4], 38], [.35, [-.4, 3.0, 9.4], [-1.2, 1.8, -2.2], 38], [.65, [-.2, 2.2, 10.4], [-.9, 1.0, -1.4], 40], [1, [0, 2.4, 10.4], [-.6, 1.0, -.4], 40]])); }
"""
B[3] = r"""
const D = window.DURATION; const ST = poolSet(); const Kk = P(Hornbill(), -.3, 0, -1.2, 0), Pp = P(Armadillo(), .8, 0, 1.7, -.3), S = P(Lion(), 3.3, 0, -3.8, -.4); SheruGear(S, 'guard'); S.scale.multiplyScalar(.9);
function frame(t) { rst(Kk); rst(Pp); rst(S); tk(Kk, 'R', t); tk(Pp, 'K', t); Kk.position.y = .1 + Math.sin(t * 3) * .08; act(Kk, 'up', t, 0, D); act(Kk, 'shake', t, 0, D); splash(ST, t, .2, -.3, -1.2); act(S, 'wave', t, LT(1) + .2, LE(1)); act(Pp, 'cower', t, LT(2), LT(2) + 1.4); Pp.userData.base.x = lerp(.8, .5, sstep(LT(2) + 1.2, LE(2), t)); idle(Pp, t, 1);
  camKeys(t, KS([[0, [0, 3.2, 12.4], [0, 1.0, -1], 40], [.45, [1.4, 3.0, 11], [1.6, 1.0, -2.4], 38], [.75, [.4, 2.4, 9.4], [.4, 1.1, .6], 36], [1, [.4, 2.0, 8.0], [.5, 1.0, 1.3], 34]])); }
"""
B[4] = r"""
const D = window.DURATION; const ST = poolSet(); const Pp = P(Armadillo(), .6, 0, 1.8, -.3), Kk = P(Hornbill(), -.4, 0, -1.0, 0); const tj = LT(0) + .8, tl = tj + .9, tb = LT(2) - .2;
function frame(t) { rst(Pp); rst(Kk); tk(Kk, 'R', t); tk(Pp, 'K', t); const u = sstep(tj, tl, t); const drift = sstep(tb, LE(2), t); const px = lerp(.6, .3, u), pz = lerp(1.8, -.8, u); curl(Pp, t > tj + .2); const bx = lerp(px, 0.5, drift), bz = lerp(pz, 1.3, drift);
  Pp.position.set(bx, lerp(0, .02 + Math.sin(u * 3.14) * 1.2, 1) * (t < tl ? 1 : 0) + (t >= tl ? .2 + Math.sin(t * 2.5) * .06 : 0), bz); Pp.rotation.y = 0; Pp.userData.ball.rotation.x = t * .8 * (t > tl ? 1 : 0); Pp.userData.base.x = bx; Pp.userData.base.z = bz;
  act(Pp, 'cower', t, 0, tj); Kk.position.set(lerp(-.4, bx + .55, sstep(LT(1) - .3, LT(1) + .6, t)), .15 + Math.sin(t * 3) * .06, lerp(-1.0, bz - .3, sstep(LT(1) - .3, LT(1) + .6, t))); Kk.rotation.z = Math.sin(t * 2) * .12; Kk.userData.base.x = Kk.position.x; Kk.userData.base.z = Kk.position.z; act(Kk, 'up', t, 0, LT(1) - .2); splash(ST, t, tl, px, pz);
  camKeys(t, KS([[0, [.2, 2.8, 10.6], [.4, 1.0, .6], 38], [.4, [.6, 2.0, 8.6], [.2, .8, -.2], 36], [1, [.6, 1.8, 8.2], [.4, .6, .4], 36]])); }
"""
B[5] = r"""
const D = window.DURATION; const ST = poolSet(); const S = P(Lion(), 0, 0, 1.6, 0), Pp = P(Armadillo(), 1.3, 0, 1.2, -.4), Kk = P(Hornbill(), -1.5, 0, 1.0, .4), cf = Confetti(36); SheruGear(S, 'guard');
function frame(t) { rst(S); rst(Pp); rst(Kk); tk(S, 'S', t); tk(Kk, 'R', t); act(S, 'point', t, .2, LE(0)); act(S, 'laugh', t, LE(0) + .2, D); act(Pp, 'jump', t, LE(0) - .5, D); act(Kk, 'bow', t, LT(1) - .2, LE(1)); cf.go(LT(1) + 1.2, t, 3.2, 6); idle(S, t); ST.ring.position.y = .12 + Math.sin(t * 2) * .03;
  camKeys(t, KS([[0, [0, 2.8, 11], [0, 1.4, 0], 38], [.6, [.2, 2.6, 9.4], [.2, 1.4, .6], 36], [1, [0, 3.0, 11.6], [0, 1.6, 0], 40]])); }
"""
make(sys.argv[1], sys.argv[2], "jl", [(0, 1), (2, 3), (4, 6), (7, 9), (10, 11)], B, EX)
