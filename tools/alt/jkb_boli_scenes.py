"""Jungle Ka Boss 'Purani Ghadi Ki Boli' (auction): usage jkb_boli_scenes.py vo.json outdir"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jgen import make
EX = r"""
function Podium() { const g = new THREE.Group(); g.add(at(box(1.4, 1.1, .8, '#5a3a1e'), 0, .55, 0), at(box(1.6, .12, 1.0, '#6b4423'), 0, 1.15, 0)); return g; }
function SheruEnter(S, t, a, b, x0, x1, z) { const k = sstep(a, b, t); S.userData.base.x = lerp(x0, x1, k); S.userData.base.z = z; return k; }
function Photo(w = 1.2, h = .9) { const c = document.createElement('canvas'); c.width = 256; c.height = 192; const x = c.getContext('2d'); x.fillStyle = '#e9dcc0'; x.fillRect(0, 0, 256, 192); x.fillStyle = '#7a6a50'; x.fillRect(14, 14, 228, 164); x.fillStyle = '#3b3b46'; x.beginPath(); x.ellipse(80, 120, 26, 30, 0, 0, 7); x.fill(); x.beginPath(); x.arc(80, 80, 22, 0, 7); x.fill();
  x.fillStyle = '#b57a45'; x.beginPath(); x.ellipse(170, 130, 22, 26, 0, 0, 7); x.fill(); x.beginPath(); x.arc(170, 96, 17, 0, 7); x.fill(); x.fillStyle = '#e3b53a'; x.beginPath(); x.arc(125, 135, 12, 0, 7); x.fill(); const t = new THREE.CanvasTexture(c); t.encoding = THREE.sRGBEncoding; return new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: t })); }
"""
B = {}
STAGE = "const ST = hallSet(); const A = P(Giraffe(), -1.7, .5, -2.4, .25), pod = Podium(); at(pod, -1.7, .5, -1.4); scene.add(pod); const wt = Watch(.3); scene.add(wt); const gv = Gavel(); scene.add(gv);"
B[1] = STAGE + r"""
const D = window.DURATION; const Bf = P(Buffalo(), 1.6, 0, 1.0, -.3), Ch = P(Sparrow(), -1.1, 0, 2.2, .3), pd = Paddle('9'); scene.add(pd); const dg = [];
function frame(t) { rst(A); rst(Bf); rst(Ch); wt.position.set(-1.7, 1.75, -1.3); wt.rotation.y = t * 1.2; wt.visible = true; tk(A, 'A', t); tk(Bf, 'B', t); act(A, 'point', t, LT(1) + .3, LE(1)); const pu = act(Bf, 'up', t, LT(2) + .1, LE(2) + .4); act(Bf, 'laugh', t, LE(2) - .5, LE(2) + .4);
  pd.visible = pu > 0; pd.position.set(Bf.userData.base.x + 1.05, 3.5, Bf.userData.base.z + .3); pd.rotation.z = -.15; gv.position.set(-1.0, 1.4, -1.0); gv.rotation.z = Math.sin(t * 9) * .3 * W_(t, LE(1) - .6, LE(1)); idle(A, t); idle(Ch, t, 1);
  camKeys(t, KS([[0, [0, 3.4, 13], [-.5, 2.2, -1], 40], [.35, [-.6, 2.8, 10.4], [-1.2, 2.2, -1.2], 38], [.65, [1.2, 3.0, 9.6], [1.2, 2.6, .8], 38], [1, [.4, 2.6, 9.0], [.4, 2.2, 1], 36]])); }
"""
B[2] = STAGE + r"""
const D = window.DURATION; const Bf = P(Buffalo(), 1.6, 0, 1.0, -.3), Ch = P(Sparrow(), -1.1, 0, 2.2, .3);
function frame(t) { rst(A); rst(Bf); rst(Ch); wt.position.set(-1.7, 1.75, -1.3); wt.rotation.y = t * 1.2; tk(Ch, 'C', t); tk(Bf, 'B', t); gv.position.set(-1.0, 1.4, -1.0); gv.visible = false;
  act(Ch, 'hold', t, LT(0) + .2, LE(0)); act(Ch, 'shrug', t, LE(0) - 1.0, LE(0)); Ch.userData.head.rotation.x += .25; act(Bf, 'laugh', t, LT(1), LE(1)); act(Bf, 'point', t, LT(1) + .3, LE(1)); idle(A, t); idle(Ch, t, 1);
  camKeys(t, KS([[0, [-.8, 2.0, 8.0], [-1.1, 1.3, 2.0], 36], [.45, [-.6, 1.6, 6.6], [-1.1, 1.2, 2.0], 34], [.55, [1.2, 3.0, 8.6], [1.6, 2.6, 1], 36], [1, [.9, 3.0, 8.0], [1.6, 2.8, 1], 36]])); }
"""
B[3] = STAGE + r"""
const D = window.DURATION; const Bf = P(Buffalo(), 1.9, 0, 1.0, -.3), Ch = P(Sparrow(), -1.3, 0, 2.2, .3), S = P(Lion(), 8, 0, 2.6, -1.3), dp = dust(10, 6);
function frame(t) { const k = SheruEnter(S, t, .2, LE(0) + .3, 8, .3, 2.6); rst(A); rst(Bf); rst(Ch); rst(S); S.rotation.y = lerp(-1.3, .1, sstep(LE(0) - .3, LE(0) + .5, t)); walk(S, t, .6, .45 * (1 - sstep(LE(0), LE(0) + .5, t))); wt.position.set(-1.7, 1.75, -1.3); wt.rotation.y = t;
  dp.forEach((m, i) => { m.visible = k < .98; m.position.set(S.userData.base.x + 1 + i * .45, .3 + (i % 3) * .2, 2.6); m.scale.setScalar(.35 + (i % 3) * .1); }); gv.visible = false; tk(S, 'S', t); act(S, 'point', t, LT(1) + .8, LE(1)); idle(A, t); idle(Ch, t, 1);
  camKeys(t, KS([[0, [0, 2.8, 13], [0, 1.8, 0], 40], [.45, [1.2, 2.4, 10], [.6, 1.9, 1.2], 38], [1, [.8, 2.4, 8.2], [.4, 2.1, 1.4], 36]])); }
"""
B[4] = STAGE + r"""
const D = window.DURATION; const Bf = P(Buffalo(), 1.6, 0, 1.0, -.45), Ch = P(Sparrow(), -1.4, 0, 2.2, .3), S = P(Lion(), .2, 0, 2.7, .1), cl = [], ph = Photo(); at(ph, 0, 3.0, 2.6); scene.add(ph); ph.visible = false;
for (let i = 0; i < 12; i++) { const c = box(.14, .02, .09, ['#f2c230', '#e8503a'][i % 2]); c.castShadow = false; scene.add(c); cl.push(c); }
function frame(t) { rst(A); rst(Bf); rst(Ch); rst(S); wt.visible = true; gv.visible = false; tk(S, 'S', t); tk(Bf, 'B', t);
  const hold = sstep(LT(0) + .4, LT(0) + 1.4, t) * (1 - sstep(LE(1) - .5, LE(1), t)); wt.position.set(lerp(-1.7, .2, hold), lerp(1.75, 2.4, hold), lerp(-1.3, 1.9, hold)); wt.scale.setScalar(1 + hold * 1.2); wt.rotation.y = t * (1 - hold) * 1.2; wt.rotation.z = hold * .2;
  ph.visible = t > LT(1) - .1 && t < LE(2) + 1.0; ph.position.set(.2, 3.4, 2.7); ph.scale.setScalar(1.6 * sstep(LT(1) - .1, LT(1) + .3, t) + .001); act(S, 'point', t, LT(0) + .2, LT(0) + 1.4); act(S, 'point', t, LT(2) - .3, LE(2)); act(Bf, 'cower', t, LT(2) + .3, LE(2)); act(Ch, 'sway', t, LT(1), D);
  idle(A, t); idle(Ch, t, 1); camKeys(t, KS([[0, [0, 2.8, 11], [.1, 2.1, 1.2], 38], [.4, [.2, 2.9, 8.2], [.2, 2.8, 2.2], 36], [.7, [1.0, 2.6, 8.6], [1.2, 2.2, 1], 36], [1, [.6, 2.6, 8.0], [.8, 2.0, 1], 36]])); }
"""
B[5] = STAGE + r"""
const D = window.DURATION; const Bf = P(Buffalo(), 1.8, 0, 1.0, -.4), Ch = P(Sparrow(), -1.2, 0, 2.2, .3), S = P(Lion(), -.1, 0, 2.7, 0), cf = []; const sc = signBoard('SCHOOL FUND 9 LAKH', '#2a7fc0', '#ffffff', 3.4, .9); at(sc, 1.8, 4.3, 1.0); scene.add(sc); sc.visible = false;
for (let i = 0; i < 24; i++) { const c = box(.12, .02, .08, ['#f2c230', '#e8503a', '#2fa86a', '#2a7fc0'][i % 4]); c.castShadow = false; scene.add(c); cf.push(c); }
function frame(t) { rst(A); rst(Bf); rst(Ch); rst(S); gv.visible = false; tk(Bf, 'B', t); tk(S, 'S', t); act(Bf, 'bow', t, LT(0) + .1, LT(0) + 1.4); const g = sstep(LT(1) - .4, LT(1) + .4, t); wt.position.set(lerp(.3, -1.0, g), lerp(2.2, 1.5, g), lerp(1.8, 2.3, g)); wt.scale.setScalar(2.2 - g * 1.0); wt.rotation.y = 0; wt.rotation.z = 0;
  sc.visible = t > LT(1) + .8; act(Ch, 'jump', t, LT(1) + .4, D); act(Bf, 'hold', t, LT(1) - .2, LT(1) + 1.0); act(S, 'wave', t, LT(2) - .2, D); cf.forEach((c, i) => { const q = clamp((t - LT(1) - i * .04) * .5); c.visible = q > 0 && q < 1; c.position.set(-2.4 + (i * .41) % 4.6, 6.5 - q * 6.5, .5 + (i % 5) * .4); c.rotation.set(q * 9 + i, q * 5, q * 4); }); idle(A, t); idle(S, t, 2);
  camKeys(t, KS([[0, [.3, 2.8, 9.6], [.5, 2.0, 1.4], 38], [.55, [.2, 2.6, 8.6], [0, 2.0, 1.6], 38], [1, [0, 3.4, 14], [0, 2.4, 0], 40]])); }
"""
make(sys.argv[1], sys.argv[2], "jb", [(0, 2), (3, 4), (5, 6), (7, 9), (10, 12)], B, EX)
