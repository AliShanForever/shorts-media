"""Build the 5 Jungle Ka Boss director scenes (self-contained HTML) from clay_lib.js + scene bodies.
usage: python jungle_scenes.py vo.json outdir"""
import json, sys, os
vo = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
lib = open(os.path.join(os.path.dirname(__file__), "clay_lib.js")).read()
S = vo["sents"]
GROUPS = [(0, 1), (2, 3), (4, 5), (6, 9), (10, 12)]
CAMKEYS = r"""
function camKeys(t, K) { let a = K[0], b = K[K.length - 1]; for (let i = 0; i < K.length - 1; i++) if (t >= K[i][0] && t < K[i + 1][0]) { a = K[i]; b = K[i + 1]; break; }
  const k = t <= K[0][0] ? 0 : (t >= K[K.length - 1][0] ? 1 : sstep(a[0], b[0], t)); const L = (p, q) => p.map((v, i) => lerp(v, q[i], k));
  setCam(L(a[1], b[1]), L(a[2], b[2]), lerp(a[3] || 36, b[3] || 36, k)); }
function face(c, ang) { c.rotation.y = ang; }
function look(c, yaw, pitch = 0) { c.userData.head.rotation.y = yaw; c.userData.head.rotation.x = pitch; }
const SKY1 = skyTex([[0, '#7fb3e6'], [0.55, '#f3d9a4'], [1, '#f7e3b8']]);
"""
BODY = {}
BODY[1] = r"""
scene.background = SKY1; scene.fog = new THREE.Fog(C('#f3dfb4'), 25, 70); lights('#cfe3ff', '#e0b070', '#fff1d0', [6, 12, 8], 1.15); village();
const well = Well(); scene.add(well);
const M = Croc(); at(M, 0, 0, -1.7); scene.add(M); M.userData.armL.rotation.z = -.6; M.userData.armR.rotation.z = .6;
const coin = cyl(.14, .14, .035, '#e3a530', 24); coin.rotation.x = 0; scene.add(coin);
const G = Gilli(); at(G, 1.3, 0, 3.4); face(G, Math.PI + .25); scene.add(G); const mt = Matka(); at(mt, 0, 0.5, 0.55); G.add(mt);
const Q = []; [['#8d6e63','long','#4a7fb5'],['#7a8a4a','horn','#b5524a'],['#6e6e78','round','#6aa84f'],['#b08a5a','long','#8e5fb5']].forEach((o, i) => { const c = Critter({ col: o[0], kind: o[1], cloth: o[2], s: 1.0 }); at(c, 2.6 + i * 1.3, 0, 4.2 + i * 1.5); face(c, Math.PI + .5); scene.add(c); const m = Matka(.22); at(m, 0, .45, .5); c.add(m); Q.push(c); });
const D = dust(0);
function frame(t) {
  camKeys(t, [[0, [4.5, 1.4, 10.5], [0.5, 1.6, 0]], [3.7, [3.2, 1.9, 8.2], [0.4, 1.9, -0.6]], [7.25, [1.3, 2.6, 2.9], [0, 2.5, -1.7], 32]]);
  const u = M.userData; u.talk(talking('N', t) ? 0 : talking('M', t));
  M.position.y = Math.sin(t * 2.2) * .02; u.head.rotation.y = Math.sin(t * .7) * .25; u.head.rotation.z = Math.sin(t * 1.6) * .05;
  const ct = t * 6; coin.position.set(.75, 2.1 + Math.abs(Math.sin(ct)) * 1.0, -0.8); coin.rotation.x = ct * 2.5; coin.rotation.z = .4;
  u.armR.rotation.x = -1.0 - Math.abs(Math.sin(ct)) * .4; u.armR.rotation.z = .9;
  const sh = t > 3.7 ? 1 : 0; u.armL.rotation.z = -.7 - sh * .4 * Math.sin(t * 9);
  G.userData.talk(0); G.position.y = Math.abs(Math.sin(t * 3)) * .02; G.userData.tail.rotation.z = Math.sin(t * 4) * .3;
  Q.forEach((c, i) => { c.position.y = Math.sin(t * 2 + i) * .02; c.userData.head.rotation.z = Math.sin(t * 1.3 + i) * .08; });
  well.userData.bucket.position.y = 1.1 + Math.sin(t * 1.5) * .03;
}
"""
BODY[2] = r"""
scene.background = SKY1; scene.fog = new THREE.Fog(C('#f3dfb4'), 25, 70); lights('#cfe3ff', '#e0b070', '#fff1d0', [6, 12, 8], 1.15); village();
const well = Well(); at(well, -2.6, 0, 0); scene.add(well);
const M = Croc(); at(M, 0, 0, -1.7); scene.add(M);
const G = Gilli(); at(G, 0, 0, 2.6); face(G, Math.PI); G.scale.setScalar(.85); scene.add(G); const mt = Matka(.3); at(mt, 0, 1.1, 0.5); G.add(mt); G.userData.armL.rotation.x = -1.2; G.userData.armR.rotation.x = -1.2;
const tears = []; for (let i = 0; i < 6; i++) { const s = sph(.04, '#8fd3ff', 1, 1.6, 1, .1); s.castShadow = false; scene.add(s); tears.push(s); }
const coin = cyl(.14, .14, .035, '#e3a530', 24); scene.add(coin);
function frame(t) {
  camKeys(t, [[0, [0.9, 1.1, 1.2], [0, 1.2, 2.6], 34], [2.95, [0.5, 1.2, 0.2], [0, 1.15, 2.6], 30], [2.96, [1.3, 2.0, 3.6], [0, 2.5, -1.7], 34], [5.4, [0.9, 2.5, 1.6], [0, 2.6, -1.7], 32]]);
  const g = G.userData; g.talk(talking('G', t)); G.position.y = Math.abs(Math.sin(t * 5)) * .015; g.head.rotation.z = Math.sin(t * 3) * .1; g.tail.rotation.z = Math.sin(t * 2) * .2; g.head.rotation.x = .15;
  tears.forEach((s, i) => { const k = (t * 1.3 + i / 6) % 1; s.position.set((i % 2 ? .13 : -.13) * G.scale.x, 1.75 * .85 - k * .6, 2.6 + .3); s.visible = t > .3; });
  const m = M.userData; m.talk(talking('M', t)); m.head.rotation.x = -.08 + Math.sin(t * 5) * .05; m.head.rotation.y = Math.sin(t * 1.3) * .15;
  const lau = t > 3.0 ? 1 : 0; M.position.y = lau * Math.abs(Math.sin(t * 9)) * .05; m.armR.rotation.x = -1.2 - lau * .2; m.armR.rotation.z = .5; m.armL.rotation.z = -.6 - lau * Math.sin(t * 8) * .2;
  coin.position.set(.9, 2.2 + Math.abs(Math.sin(t * 6)) * .7, -1.0); coin.rotation.x = t * 14;
}
"""
BODY[3] = r"""
scene.background = skyTex([[0, '#ffb067'], [0.45, '#ffd9a0'], [1, '#fff0cf']]); scene.fog = new THREE.Fog(C('#ffe0b0'), 14, 60); lights('#ffd9a8', '#c99a60', '#ffd08a', [-4, 6, -10], 1.0); village('#dfb27a');
const sun = sph(3.5, '#fff2c8', 1, 1, 1, 1); sun.material = new THREE.MeshBasicMaterial({ color: C('#fff2c8') }); at(sun, 0, 4, -45); scene.add(sun);
const S = Lion(); scene.add(S);
const V = []; [-2.6, 2.6, -3.6, 3.7, -2.4, 2.5].forEach((x, i) => { const c = Critter({ col: ['#8d6e63', '#7a8a4a', '#b08a5a', '#6e6e78'][i % 4], kind: ['long', 'round', 'horn'][i % 3], cloth: ['#4a7fb5', '#b5524a', '#6aa84f', '#8e5fb5'][i % 4] }); at(c, x, 0, -3 + i * 1.6); face(c, x < 0 ? .5 : -.5); scene.add(c); V.push(c); });
const D = dust(22);
function frame(t) {
  const p = sstep(0, 5.2, t); S.position.set(0, 0, lerp(-14, 1.2, p)); walk(S, t, .62, .42); S.userData.torso.rotation.y = Math.sin(t * 3.2) * .05;
  S.userData.armL.rotation.z = -.12; S.userData.armR.rotation.z = .12; S.userData.shade.position.y = 0;
  camKeys(t, [[0, [0.4, 0.5, 5], [0, 1.3, -6], 40], [3.0, [0.8, 0.7, 6.5], [0, 1.9, -1], 38], [4.6, [-0.7, 1.4, 5.8], [0, 2.1, 0.8], 36], [6.0, [0.15, 2.7, 3.3], [0, 2.7, 1.2], 30]]);
  V.forEach((c, i) => { const k = sstep(2.2 + i * .1, 3.0 + i * .1, t); c.userData.head.rotation.y = (c.position.x < 0 ? -.9 : .9) * k * 0; c.userData.jaw.visible = k > .5; c.userData.jaw.scale.y = .8; c.userData.head.rotation.x = -.15 * k; c.position.y = Math.sin(t * 2 + i) * .015; c.userData.armL.rotation.z = -.5 * k; c.userData.armR.rotation.z = .5 * k; });
  D.forEach((m, i) => { const u = m.userData; const k = ((t * .5 * u.v + i / D.length) % 1); m.position.set(S.position.x + u.x * (1 + k * 1.2), 0.2 + k * 1.6, S.position.z - 1 + u.z - k * 1.5); m.scale.setScalar((.5 + k * 1.2) * u.s); m.material.transparent = true; m.material.opacity = (1 - k) * .55; });
}
"""
BODY[4] = r"""
scene.background = SKY1; scene.fog = new THREE.Fog(C('#f3dfb4'), 25, 70); lights('#cfe3ff', '#e0b070', '#fff1d0', [6, 12, 8], 1.15); village();
const well = Well(); scene.add(well);
const M = Croc(); at(M, 1.5, 0, -0.2); face(M, -.9); scene.add(M);
const S = Lion(); at(S, -1.6, 0, 0.6); face(S, .8); scene.add(S); S.userData.armR.rotation.x = -.2;
const paper = box(.55, .01, .8, '#f1e2b8'); paper.visible = false; scene.add(paper); const stamp = sph(.1, '#b5302a', 1, .3, 1); paper.add(stamp); stamp.position.set(.12, .01, .2);
const V = []; [['#8d6e63','long','#4a7fb5',-4.5,3],['#7a8a4a','horn','#b5524a',4.2,3.5],['#6e6e78','round','#6aa84f',-3.2,5],['#b08a5a','long','#8e5fb5',3.0,5.4]].forEach(o => { const c = Critter({ col: o[0], kind: o[1], cloth: o[2] }); at(c, o[3], 0, o[4]); face(c, Math.PI + (o[3] < 0 ? .5 : -.5)); scene.add(c); V.push(c); });
const SW = sweat(8);
function frame(t) {
  camKeys(t, [[0, [-0.5, 1.3, 7.5], [0, 1.9, 0.3], 38], [1.75, [1.2, 2.5, 3.5], [-1.6, 2.7, 0.6], 30], [2.0, [-1.6, 2.1, 3.2], [1.5, 2.6, -.2], 30], [4.4, [-1.3, 2.2, 2.4], [1.5, 2.5, -.2], 28], [4.6, [1.2, 1.6, 3.3], [-1.6, 2.2, 0.6], 34], [8.0, [0.9, 1.9, 2.6], [-1.5, 2.3, 0.7], 32], [8.3, [-.4, 2.5, 3.0], [1.5, 2.5, -.2], 28], [10.5, [-.2, 2.5, 2.2], [1.5, 2.5, -.2], 24]]);
  const s = S.userData, m = M.userData;
  s.talk(talking('S', t)); m.talk(talking('M', t)); s.head.rotation.y = Math.sin(t * 1.1) * .08; S.position.y = Math.sin(t * 2) * .015;
  const un = sstep(5.0, 6.4, t); paper.visible = t > 4.8; paper.position.set(-1.0, 2.0 + .08 * Math.sin(t * 3), 1.4); paper.rotation.set(-1.2 + .4 * un, .3, 0); paper.scale.set(1, 1, .15 + .85 * un); paper.scale.z = Math.max(.01, paper.scale.z);
  stamp.visible = t > 7.0; s.armR.rotation.x = -1.3 * sstep(4.4, 5.0, t) - .1; s.armR.rotation.z = .35; s.armL.rotation.x = -1.2 * sstep(4.5, 5.1, t);
  const pale = sstep(8.6, 10.0, t); setColor(m.body.children ? m.head.children[0] : m.head, pale > .5 ? '#c9dca0' : '#5f9e3b'); m.head.children[0].material.color.copy(C('#5f9e3b')).lerp(C('#d6e3b0'), pale); m.head.children[1].material.color.copy(C('#5f9e3b')).lerp(C('#d6e3b0'), pale);
  M.position.x = 1.5 + Math.sin(t * 40) * .02 * pale; M.rotation.z = Math.sin(t * 30) * .02 * pale; m.head.rotation.z = Math.sin(t * 2) * .05;
  SW.forEach((d, i) => { d.visible = pale > .1; const k = (t * 1.1 + i / 8) % 1; d.position.set(1.5 + (i - 4) * .08, 3.0 - k * 1.0, 1.0); });
  V.forEach((c, i) => { c.position.y = Math.sin(t * 2 + i) * .02; c.userData.head.rotation.z = Math.sin(t * 1.5 + i) * .06; const g = sstep(5.0, 6.0, t); c.userData.jaw.visible = g > .5; c.userData.armL.rotation.z = -.4 * g; c.userData.armR.rotation.z = .4 * g; c.scale.setScalar(1 + .04 * Math.sin(t * 8) * g); });
}
"""
BODY[5] = r"""
scene.background = skyTex([[0, '#ff9a5a'], [0.5, '#ffd9a0'], [1, '#fff0cf']]); scene.fog = new THREE.Fog(C('#ffe0b0'), 22, 70); lights('#ffd9a8', '#c99a60', '#ffd08a', [-6, 8, 8], 1.1); village('#dfb27a');
const well = Well(); scene.add(well);
const S = Lion(); at(S, -1.9, 0, 0.9); face(S, 1.0); scene.add(S);
const G = Gilli(); at(G, 0.9, 0, 3.0); face(G, Math.PI + .2); G.scale.setScalar(.85); scene.add(G); const mt = Matka(.3); at(mt, 0, .5, .55); G.add(mt);
const jets = []; for (let i = 0; i < 26; i++) { const d = sph(.07, '#8fd3ff', 1, 1, 1, .15); d.castShadow = false; scene.add(d); jets.push(d); }
const M = Croc('#d0dca0'); at(M, 4.5, 0, -1.6); face(M, -.5); M.scale.setScalar(.8); scene.add(M); M.userData.armL.rotation.z = -.2; M.userData.armR.rotation.z = .2;
const V = []; [['#8d6e63','long','#4a7fb5',-4.2,2.4],['#7a8a4a','horn','#b5524a',3.6,2.2],['#6e6e78','round','#6aa84f',-3.2,4.4],['#b08a5a','long','#8e5fb5',2.4,5.2],['#c98a52','round','#e8c34a',-1.2,5.6]].forEach(o => { const c = Critter({ col: o[0], kind: o[1], cloth: o[2] }); at(c, o[3], 0, o[4]); face(c, Math.PI + (o[3] < 0 ? .5 : -.5)); scene.add(c); V.push(c); });
const conf = []; const cr = mulberry32(11); for (let i = 0; i < 60; i++) { const b = box(.1, .02, .06, ['#ffd24a', '#ff6a5a', '#6ad0ff', '#ffffff', '#7bd66a'][i % 5]); b.castShadow = false; b.userData = { x: (cr() - .5) * 9, z: (cr() - .5) * 6 + 2, s: .6 + cr(), p: cr() * 6 }; scene.add(b); conf.push(b); }
function frame(t) {
  const crank = sstep(.2, 1.8, t), s = S.userData; s.talk(talking('S', t));
  const U = well.userData; U.roll.rotation.x = crank * 14; U.bucket.position.y = 1.1 + crank * .9 - sstep(2.2, 2.9, t) * .8; U.rope.scale.y = 1 - crank * .25;
  s.armL.rotation.x = -1.1 + Math.sin(t * 9) * .3 * (t < 2); s.armR.rotation.x = -1.0 - Math.sin(t * 9) * .3 * (t < 2); S.position.y = Math.sin(t * 9) * .02 * (t < 2);
  const pour = sstep(2.4, 3.0, t) * (1 - sstep(5.6, 6.1, t));
  jets.forEach((d, i) => { const k = (t * 1.4 + i / 26) % 1; d.visible = pour > .05; d.position.set(lerp(-0.4, .9, k), 1.05 + Math.sin(k * Math.PI) * .7 - k * .55, lerp(1.1, 3.0, k)); });
  const happy = sstep(3.6, 4.0, t); G.rotation.y = lerp(Math.PI + .2, .1, sstep(3.3, 3.9, t)); G.position.y = happy * Math.abs(Math.sin(t * 6)) * .5; G.userData.talk(0); G.userData.tail.rotation.z = Math.sin(t * 8) * .4; mt.position.y = .5 + happy * .0;
  const yay = sstep(4.6, 5.2, t);
  V.forEach((c, i) => { c.rotation.y = lerp(Math.PI + (c.position.x < 0 ? .5 : -.5), 0, yay); c.position.y = yay * Math.abs(Math.sin(t * 5 + i)) * .45; c.userData.armL.rotation.z = -2.4 * yay; c.userData.armR.rotation.z = 2.4 * yay; c.userData.jaw.visible = yay > .3; c.userData.jaw.scale.y = .7; });
  M.userData.head.rotation.x = .3; M.userData.head.rotation.y = Math.sin(t) * .3;
  conf.forEach((b, i) => { const u = b.userData; const k = ((t - 4.3) * .35 * u.s + i * .017); b.visible = t > 4.3; const y = 7 - ((t - 4.3) * 1.6 * u.s + u.p) % 8; b.position.set(u.x + Math.sin(t * 3 + u.p) * .5, Math.max(.05, y), u.z); b.rotation.set(t * 5 + u.p, t * 3, t * 4); });
  camKeys(t, [[0, [-0.2, 1.6, 6.5], [-1.4, 2.0, 0.8], 36], [2.4, [2.2, 1.8, 6.0], [0.2, 1.4, 2.0], 32], [4.2, [1.6, 1.2, 6.5], [.9, 1.0, 3.0], 30], [6.0, [0.2, 2.8, 12.5], [0, 1.8, 2.0], 36], [9.2, [0.0, 5.0, 17.5], [0, 2.0, 1.0], 38]]);
}
"""
for n, (a, b) in enumerate(GROUPS, 1):
    t0 = 0.0 if n == 1 else S[a]["t0"] - 0.15
    t1 = (S[GROUPS[n][0]]["t0"] - 0.15) if n < len(GROUPS) else vo["total"]
    lines = [[round(S[i]["t0"] - t0, 3), round(S[i]["t1"] - t0, 3), S[i]["who"]] for i in range(a, b + 1)]
    html = f"""<!doctype html><html><head><meta charset="utf-8"><title>jungle scene {n}</title></head><body>
<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script><script>
window.DURATION = {t1 - t0:.3f}; const LINES = {json.dumps(lines)};
{lib}
{CAMKEYS}
{BODY[n]}
window.seek(0);
</script></body></html>"""
    open(f"{out}/jscene{n}.html", "w").write(html)
    print(n, round(t0, 2), round(t1 - t0, 2))
