// Shared canvas helpers for stick-figure style scenes (director style: stick-figure). Pure functions of t.
const W = 1080, H = 1920, cv = document.getElementById('c'), ctx = cv.getContext('2d');
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lerp = (a, b, k) => a + (b - a) * k;
const sst = (a, b, x) => { const k = clamp((x - a) / (b - a)); return k * k * (3 - 2 * k) };
const eo = k => 1 - Math.pow(1 - clamp(k), 3), rad = d => d * Math.PI / 180;
function rngf(a) { return function () { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296 } }
const FONT = 'Inter, system-ui, sans-serif';
function bg(t, top = '#8fcffd', bot = '#d9f2fd', clouds = true, seed = 3) {
  const g = ctx.createLinearGradient(0, 0, 0, 1500); g.addColorStop(0, top); g.addColorStop(1, bot); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  if (!clouds) return; const r = rngf(seed);
  for (let i = 0; i < 4; i++) { const x = ((r() * 1400 + t * (8 + 6 * r())) % 1500) - 200, y = 1480 + r() * 110 - 220 + (i % 2) * 40; cloud(x, y, .8 + r() * .5) }
}
function cloud(x, y, s) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.fillStyle = '#fff'; ctx.strokeStyle = '#111'; ctx.lineWidth = 6; ctx.beginPath(); ctx.arc(0, 0, 40, Math.PI * .5, Math.PI * 1.5); ctx.arc(45, -22, 48, Math.PI, Math.PI * 1.9); ctx.arc(100, 0, 40, Math.PI * 1.5, Math.PI * .5); ctx.closePath(); ctx.fill(); ctx.stroke(); ctx.restore() }
function floor(y = 1420, col = '#8a8f98') { ctx.fillStyle = '#e8e8e8'; ctx.fillRect(0, y, W, 24); ctx.fillStyle = '#222'; ctx.fillRect(0, y + 24, W, 8); ctx.fillStyle = col; ctx.fillRect(0, y + 32, W, H - y); ctx.fillStyle = '#fff'; for (let x = 40; x < W; x += 200) ctx.fillRect(x, y + 190, 110, 12) }
function title(lines, y = 330, size = 78, col = '#000') { ctx.fillStyle = col; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.font = `900 ${size}px ${FONT}`; lines.forEach((l, i) => { let s = size; while (ctx.measureText(l).width > 860 && s > 30) { s -= 2; ctx.font = `900 ${s}px ${FONT}` } ctx.fillText(l, W / 2, y + i * (size + 8)); ctx.font = `900 ${size}px ${FONT}` }) }
function answer(txt, t, t0, y = 560, col = '#1e5fb4', size = 50) { const a = sst(t0, t0 + .5, t); if (a <= 0) return; ctx.globalAlpha = a; ctx.fillStyle = col; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.font = `800 ${size}px ${FONT}`; const ls = txt.split('|'); ls.forEach((l, i) => ctx.fillText(l, W / 2, y + i * (size + 10) + (1 - a) * 14)); ctx.globalAlpha = 1 }
function line(pts, w = 12, col = '#111') { ctx.strokeStyle = col; ctx.lineWidth = w; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.beginPath(); pts.forEach((p, i) => i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])); ctx.stroke() }
const dir = a => [Math.sin(rad(a)), Math.cos(rad(a))];
function limb(x, y, a1, a2, l1, l2) { const d1 = dir(a1), e = [x + d1[0] * l1, y + d1[1] * l1], d2 = dir(a1 + a2), h = [e[0] + d2[0] * l2, e[1] + d2[1] * l2]; line([[x, y], e, h]); return h }
// face: 'smile','flat','o','ugh','grin'
function head(x, y, r, face = 'smile', blink = 0, cap = null, look = 0) {
  ctx.fillStyle = '#fff'; ctx.strokeStyle = '#111'; ctx.lineWidth = 10; ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.fill(); ctx.stroke();
  const ey = y - r * .12; ctx.fillStyle = '#111';
  if (face === 'ugh') { line([[x - r * .55, ey - 4], [x - r * .15, ey - 4]], 7); line([[x + r * .15, ey - 4], [x + r * .55, ey - 4]], 7) }
  else if (blink > .5) { line([[x - r * .5 + look, ey], [x - r * .2 + look, ey]], 6); line([[x + r * .2 + look, ey], [x + r * .5 + look, ey]], 6) }
  else { ctx.beginPath(); ctx.arc(x - r * .36 + look, ey, r * .09, 0, 7); ctx.arc(x + r * .36 + look, ey, r * .09, 0, 7); ctx.fill() }
  const my = y + r * .4; ctx.strokeStyle = '#111'; ctx.lineWidth = 7; ctx.lineCap = 'round';
  if (face === 'smile' || face === 'grin') { ctx.beginPath(); ctx.arc(x, my - r * .15, r * (face === 'grin' ? .42 : .3), .15 * Math.PI, .85 * Math.PI); ctx.stroke() }
  else if (face === 'flat') line([[x - r * .25, my], [x + r * .25, my]], 7)
  else if (face === 'o') { ctx.beginPath(); ctx.arc(x, my, r * .13, 0, 7); ctx.stroke() }
  else if (face === 'ugh') { ctx.beginPath(); ctx.arc(x, my + r * .15, r * .28, 1.15 * Math.PI, 1.85 * Math.PI); ctx.stroke() }
  if (cap) { ctx.fillStyle = cap; ctx.strokeStyle = '#111'; ctx.lineWidth = 8; ctx.beginPath(); ctx.arc(x, y - r * .1, r * 1.02, Math.PI * 1.02, Math.PI * 1.98); ctx.closePath(); ctx.fill(); ctx.stroke(); ctx.beginPath(); ctx.moveTo(x + r * .2, y - r * .5); ctx.quadraticCurveTo(x + r * 1.3, y - r * .5, x + r * 1.35, y - r * .3); ctx.lineTo(x + r * .3, y - r * .3); ctx.fill(); ctx.stroke() }
}
// p: {lean, la:[a,b], ra:[a,b], ll:[a,b], rl:[a,b], face, blink, cap, look, s}
function figure(hx, hy, p = {}) {
  const s = p.s || 1, T = 130 * s, lean = p.lean || 0, up = [-Math.sin(rad(lean)), -Math.cos(rad(lean))];
  const sh = [hx + up[0] * T, hy + up[1] * T], r = 46 * s;
  const ll = p.ll || [0, 0], rl = p.rl || [0, 0], la = p.la || [20, 10], ra = p.ra || [-20, -10];
  line([[hx, hy], sh], 12);
  const L = 74 * s; limb(hx, hy, ll[0], ll[1], L, L); limb(hx, hy, rl[0], rl[1], L, L);
  const A = 58 * s; const lh = limb(sh[0], sh[1], la[0], la[1], A, A), rh = limb(sh[0], sh[1], ra[0], ra[1], A, A);
  const hdx = sh[0] + up[0] * (r + 8), hdy = sh[1] + up[1] * (r + 8); head(hdx, hdy, r, p.face || 'smile', p.blink || 0, p.cap, p.look || 0);
  return { lh, rh, head: [hdx, hdy], sh };
}
function bubble(x, y, txt, a = 1, tail = 'down', size = 56, fill = '#fff') { if (a <= 0) return; ctx.save(); ctx.globalAlpha = a; ctx.font = `900 ${size}px ${FONT}`; const w = ctx.measureText(txt).width + 70, h = size + 50; ctx.fillStyle = fill; ctx.strokeStyle = '#111'; ctx.lineWidth = 8; ctx.beginPath(); ctx.roundRect(x - w / 2, y - h / 2, w, h, 36); ctx.fill(); ctx.stroke(); ctx.beginPath(); const ty = tail === 'down' ? y + h / 2 : y - h / 2, dy = tail === 'down' ? 40 : -40; ctx.moveTo(x - 24, ty - dy * .02); ctx.lineTo(x - 10, ty + dy); ctx.lineTo(x + 24, ty - dy * .02); ctx.fillStyle = fill; ctx.fill(); ctx.stroke(); ctx.beginPath(); ctx.moveTo(x - 20, ty); ctx.lineTo(x + 20, ty); ctx.strokeStyle = fill; ctx.lineWidth = 12; ctx.stroke(); ctx.fillStyle = '#111'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(txt, x, y + 3); ctx.restore() }
function label(x, y, txt, a = 1, col = '#111', size = 44, align = 'center') { if (a <= 0) return; ctx.globalAlpha = a; ctx.fillStyle = col; ctx.textAlign = align; ctx.textBaseline = 'middle'; ctx.font = `800 ${size}px ${FONT}`; ctx.fillText(txt, x, y); ctx.globalAlpha = 1 }
function arrow(x1, y1, x2, y2, col = '#111', w = 10, dash = false) { ctx.save(); ctx.strokeStyle = col; ctx.fillStyle = col; ctx.lineWidth = w; ctx.lineCap = 'round'; if (dash) ctx.setLineDash([2, 22]); ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke(); ctx.setLineDash([]); const a = Math.atan2(y2 - y1, x2 - x1); ctx.beginPath(); ctx.moveTo(x2, y2); ctx.lineTo(x2 - 34 * Math.cos(a - .45), y2 - 34 * Math.sin(a - .45)); ctx.lineTo(x2 - 34 * Math.cos(a + .45), y2 - 34 * Math.sin(a + .45)); ctx.closePath(); ctx.fill(); ctx.restore() }
function rr(x, y, w, h, r, fill, stroke = '#111', lw = 8) { ctx.beginPath(); ctx.roundRect(x, y, w, h, r); if (fill) { ctx.fillStyle = fill; ctx.fill() } if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = lw; ctx.stroke() } }
function init(draw, DUR) { window.DURATION = DUR; window.seek = t => { ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.clearRect(0, 0, W, H); draw(t) }; window.seek(0) }
