// Render a skillcase-director scene (HTML with window.DURATION + window.seek(t)) to a silent 1080x1920 30 fps MP4.
// usage: node director_render.js <scene.html> <out.mp4> [seconds]   (seconds defaults to window.DURATION)
//        node director_render.js <scene.html> <out_prefix> stills 0.5,1.5,3.5    (JPEG stills for checks)
// Needs: npm i --prefix /home/claude/dr three-r128@npm:three@0.128.0 three@0.170.0  (cdnjs is blocked here, so its
// three.js r128 URL is served from that local copy; "../node_modules/three/..." module paths go to three@0.170.0).
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'), { spawn } = require('child_process');
const NM = process.env.DR_NM || '/home/claude/dr/node_modules';
const FPS = +(process.env.FPS || 30);  // render on twos (FPS=15) to halve the cost; output is still 30 fps
(async () => {
  const [html, out, a3, a4] = process.argv.slice(2);
  const dir = path.dirname(path.resolve(html));
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on('pageerror', e => console.error('PAGEERR', e.message));
  await p.route('**/*', async route => {
    const u = new URL(route.request().url());
    if (u.hostname === 'cdnjs.cloudflare.com' && u.pathname.includes('three')) return route.fulfill({ status: 200, contentType: 'text/javascript', body: fs.readFileSync(path.join(NM, 'three-r128/build/three.min.js')) });
    if (u.hostname !== 'scene.local') return route.fulfill({ status: 404, body: '' });
    let rel = decodeURIComponent(u.pathname);
    let fp = rel.includes('/node_modules/') ? path.join(NM, rel.split('/node_modules/')[1]) : path.join(dir, rel);
    if (!fs.existsSync(fp)) return route.fulfill({ status: 404, body: '' });
    const ct = fp.endsWith('.js') ? 'text/javascript' : fp.endsWith('.json') ? 'application/json' : fp.endsWith('.html') ? 'text/html' : 'application/octet-stream';
    route.fulfill({ status: 200, contentType: ct, body: fs.readFileSync(fp) });
  });
  await p.goto('http://scene.local/sub/' + path.basename(html).replace(/^/, '../'));
  await p.waitForFunction(() => typeof window.seek === 'function' && window.DURATION, null, { timeout: 120000 });
  await p.evaluate(() => document.fonts && document.fonts.ready);
  const grab = async t => {
    await p.evaluate(async t => { await window.seek(t); await new Promise(r => requestAnimationFrame(() => r())); }, t);
    return p.screenshot({ type: 'jpeg', quality: 92, clip: { x: 0, y: 0, width: 1080, height: 1920 } });
  };
  if (a3 === 'stills') {
    for (const t of a4.split(',').map(Number)) fs.writeFileSync(`${out}_${t}.jpg`, await grab(t));
    await b.close(); return;
  }
  const dur = a3 ? +a3 : await p.evaluate(() => window.DURATION);
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-', '-r', '30', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', out]);
  const N = Math.round(dur * FPS), t0 = Date.now();
  for (let f = 0; f < N; f++) {
    const buf = await grab(f / FPS);
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (f % 60 === 0) console.log('frame', f, '/', N, ((Date.now() - t0) / (f + 1)).toFixed(0), 'ms/f');
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close();
})();
