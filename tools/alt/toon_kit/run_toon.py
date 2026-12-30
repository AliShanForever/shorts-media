"""usage: python3 run_toon.py story.py workdir [vo|stills|all]     vo = voices+timing only, stills = contact sheet workdir/stills.jpg (2 per shot), all = full video workdir/final.mp4
TOON_LANG=en python3 run_toon.py ... makes the translated version from the story's TR['en'] (use another WORKDIR).
See README.md for the story file format."""
import sys, os, json, subprocess, importlib.util, math, functools
K = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [K, os.path.dirname(K)]
import numpy as np, cv2, soundfile as sf
import toon; from toon import C, ease, cl
import assemble as A, sfx as X
cv2.setNumThreads(1); FPS = 30; W, H = 1080, 1920; SR = 48000
KD = os.environ.setdefault('KOKORO_DIR', os.path.expanduser('~/.cache/story-shorts'))
LANG = os.environ.get('TOON_LANG', 'hi'); KOK = dict(hi='hi', en='en-us', es='es', fr='fr-fr', it='it', pt='pt-br')
def load(p):
    sp = importlib.util.spec_from_file_location('story', p); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    if LANG != 'hi':
        R = m.TR[LANG]; L = R['lines']
        if len(L) != len(m.LINES): sys.exit(f"TR['{LANG}'] needs {len(m.LINES)} lines (one per LINES row), has {len(L)}")
        m.VOICES = R['voices']; m.LINES = [(w, x, x, g) for (w, _, _, g), x in zip(m.LINES, L)]; toon.TEXT.update(R.get('text', {}))
    return m
def voices(M, wd):
    key = json.dumps([M.VOICES, M.LINES], ensure_ascii=False)
    if os.path.exists(f'{wd}/vo.json') and os.path.exists(f'{wd}/vo.key') and open(f'{wd}/vo.key').read() == key: return
    subprocess.run([sys.executable, f'{K}/../voice_mix.py']+[f'toon_{w}={r}' for w, (r, sp) in M.VOICES.items()], check=True)
    L = [dict(who=w, v=f'toon_{w}', sp=M.VOICES[w][1], lang=KOK[LANG], tts=hi, cap=ro, gap=gap) for w, hi, ro, gap in M.LINES]
    json.dump(dict(lead=.35, tail=getattr(M, 'TAIL', 2.2), lines=L), open(f'{wd}/spec.json', 'w'), ensure_ascii=False)
    r = subprocess.run([sys.executable, f'{K}/../../vo.py', f'{wd}/spec.json', wd], capture_output=True, text=True); r.returncode and sys.exit(r.stderr[-1500:]); print(r.stdout)
    if LANG == 'en': subprocess.run([sys.executable, f'{K}/../align_words.py', f'{wd}/vo.wav', f'{wd}/vo.json'], check=False)  # measured word times
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{wd}/vo.wav', '-ar', '48000', f'{wd}/vo48.wav'], check=True); open(f'{wd}/vo.key', 'w').write(key)
# ---------- lighting (multiplied over the frame, so dark = cold night, >1 = glow) ----------
MOOD = dict(  # ambient rgb, light rgb, light centre, radius, vignette
    night=((.62, .74, 1.12), (.42, .30, .02), (560, 760), 900, .42), rain=((.58, .70, 1.02), (.22, .2, .16), (540, 600), 900, .45),
    warm=((.98, .86, .74), (.42, .30, .02), (560, 760), 1000, .38), gold=((1.06, .92, .70), (.34, .26, .06), (760, 300), 1300, .30),
    day=((1.0, 1.0, .98), (.12, .11, .06), (760, 240), 1300, .18), dusk=((1.0, .80, .86), (.28, .16, .02), (760, 400), 1100, .34), ward=((.80, .92, 1.02), (.22, .2, .14), (540, 700), 1000, .34))
@functools.lru_cache(None)
def lmap(name):
    a, l, c, r, v = MOOD[name]; y, x = np.mgrid[0:H:4, 0:W:4].astype(np.float32); d = np.hypot(x-c[0], y-c[1])/r; k = np.exp(-d*d*1.6); vg = 1-v*np.clip(np.hypot((x-540)/760, (y-900)/1250)-.45, 0, 1)**1.4*1.7
    beam = ((x+y*.32 > 700) & (x+y*.32 < 1130)).astype(np.float32); beam = cv2.GaussianBlur(beam, (0, 0), 3)*.055*np.clip(1.2-y/1500, 0, 1); m = np.stack([(a[i]+l[i]*k+beam)*vg for i in (2, 1, 0)], -1)
    return cv2.resize(np.clip(m/1.5*255, 0, 255), (W, H), interpolation=cv2.INTER_LINEAR).astype(np.uint8)
@functools.lru_cache(8)
def lmix(a, b, k): return lmap(a) if k <= 0 or a == b else lmap(b) if k >= 1 else cv2.addWeighted(lmap(a), 1-k, lmap(b), k, 0)
class Ctx:
    def __init__(s, M, wd):
        s.M = M; J = json.load(open(f'{wd}/vo.json')); s.sents = J['sents']; s.words = J['words']; s.total = J['total']; v, _ = sf.read(f'{wd}/vo48.wav'); n = SR//FPS; q = len(v)//n
        e = np.sqrt((v[:q*n].reshape(q, n)**2).mean(1)); s.env = np.clip(e/(np.percentile(e, 93)+1e-6), 0, 1); s.t = 0
        for i in range(len(s.words)-1): s.words[i]['t1'] = min(s.words[i]['t1'], s.words[i+1]['t0']-.02)
        s.shots = []; st = [max(0, s.T(a)-.12) if i else 0 for i, (a, *_ ) in enumerate(M.SHOTS)]+[s.total]
        for i, (a, fn, *o) in enumerate(M.SHOTS): s.shots.append((st[i], st[i+1], fn, o[0] if o else {}))
        for i, x in enumerate(s.shots):
            if x[1]-x[0] < .5: print('WARNING shot', i, 'is only', round(x[1]-x[0], 2), 's')
        ch = []; cur = []
        for w in s.words: w['i'] = next(i for i, z in enumerate(s.sents) if z['t0']-.05 <= w['t0'] <= z['t1']+.05)
        for w in s.words:
            if cur and (cur[-1]['i'] != w['i'] or len(cur) >= 3 or sum(len(z['w'])+1 for z in cur)+len(w['w']) > 17 or cur[-1]['w'][-1] in '.,?!'): ch.append(cur); cur = []
            cur.append(w)
        ch.append(cur); s.caps = []
        for i, c in enumerate(ch):
            t1 = min(c[-1]['t1']+.3, ch[i+1][0]['t0']-.02 if i+1 < len(ch) else 1e9); nar = c[0]['who'] in ('n', 'N'); tx = ' '.join(z['w'] for z in c).upper().strip('.,!').split(' ')
            im = A.cap_img(tx, size=86, col=(255, 230, 30) if nar else (255, 246, 226), width=980); s.caps.append((c[0]['t0'], t1, im))
    def T(s, a):
        """anchor -> seconds. 3.0 = line 3 starts, 3.5 = halfway through line 3, 3.99 = its end; numbers < 0 = seconds before the end"""
        if a < 0: return s.total+a
        i = int(a); z = s.sents[i]; return z['t0']+(a-i)*(z['t1']-z['t0'])
    def m(s, who):
        """mouth level 0..1 of a speaker now, or None while silent"""
        for z in s.sents:
            if z['who'] == who and z['t0']-.03 <= s.t <= z['t1']+.05: return float(s.env[min(len(s.env)-1, int(s.t*FPS))])
        return None
    def after(s, a, d=.5): """0->1 eased over d seconds starting at anchor a"""; return ease((s.t-s.T(a))/d)
_bg = {}
def bgsurf(i, o):
    if i not in _bg:
        _bg.clear(); S = C.ImageSurface(C.FORMAT_ARGB32, 1400, 2240); g = C.Context(S); g.translate(160, 160); o['bg'](g); S.flush(); b = o.get('blur', 0)
        if b: buf = np.frombuffer(S.get_data(), np.uint8).reshape(2240, S.get_stride()//4, 4); sm = cv2.resize(buf, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA); buf[:] = cv2.resize(cv2.GaussianBlur(sm, (0, 0), b/4), (buf.shape[1], buf.shape[0]), interpolation=cv2.INTER_LINEAR); S.mark_dirty()
        _bg[i] = S
    return _bg[i]
def frame(X_, t):
    i = max(k for k, s in enumerate(X_.shots) if s[0] <= t+1e-6); a, b, fn, o = X_.shots[i]; X_.t = t; u = cl((t-a)/(b-a)); T = t-a
    S = C.ImageSurface(C.FORMAT_RGB24, W, H); g = C.Context(S); cx0, cy0, z0, cx1, cy1, z1 = o.get('cam', (540, 960, 1.0, 540, 930, 1.07)); k = ease(u) if o.get('ease', 1) else u; cx, cy, z = cx0+(cx1-cx0)*k, cy0+(cy1-cy0)*k, z0+(z1-z0)*k; sh = o.get('shake', 0)*math.exp(-T*5); ox, oy = sh*math.sin(T*60), sh*math.cos(T*47)
    if o.get('bg'):
        p = o.get('par', .55); zb = 1+(z-1)*p; g.save(); g.translate(540+ox*.5, 960+oy*.5); g.scale(zb, zb); g.translate(-540-(cx-540)*p-160, -960-(cy-960)*p-160); g.set_source_surface(bgsurf(i, o), 0, 0); g.get_source().set_filter(C.FILTER_BILINEAR); g.paint(); g.restore()
    g.save(); g.translate(540+ox, 960+oy); g.scale(z, z); g.translate(-cx, -cy); fn(g, T, u, X_); g.restore(); S.flush()
    f = np.frombuffer(S.get_data(), np.uint8).reshape(H, S.get_stride()//4, 4)[:, :W, :3].copy(); mo = o.get('mood', 'night')
    L = lmap(mo) if isinstance(mo, str) else lmix(mo[0], mo[1], round(cl((t-X_.T(mo[2]))/mo[3])*24)/24); f = cv2.multiply(f, L, scale=1.5/255)
    fl = o.get('fade', 0)
    if fl and T < fl: f = cv2.convertScaleAbs(f, alpha=T/fl)
    for t0, t1, im in X_.caps:
        if t0-.02 <= t < t1: q = cl((t-t0)/.1); A.blend(f, im, 540, getattr(X_.M, 'CAPY', 1470), 1.0, .86+.14*toon.back(q) if q < 1 else 1.0)
    if t > X_.total-.35: f = cv2.convertScaleAbs(f, alpha=max(0, (X_.total-t)/.35))
    return f
# ---------- music and sound ----------
def bell(m, d=2.4): f = A.mtof(m); t = A.tt(d); return sum(a*np.sin(2*np.pi*f*r*t+.3*np.sin(2*np.pi*f*t)*np.exp(-t*6))*np.exp(-t*k) for r, a, k in ((1, 1, 1.7), (2, .45, 2.8), (3, .18, 4.4), (4.01, .08, 7)))*np.minimum(1, t/.004)*.35
def strings(ms, d): t = A.tt(d); y = sum(np.sin(2*np.pi*A.mtof(m)*r*t+.25*np.sin(2*np.pi*5.1*t))/h*(1 if h == 1 else .5) for m in ms for r in (.998, 1.002) for h in (1,))/len(ms)/2+sum(np.sin(4*np.pi*A.mtof(m)*t+.4*np.sin(2*np.pi*5.1*t)) for m in ms)/len(ms)*.18; n = len(y); a = int(min(n/3, .8*SR)); e = np.ones(n); e[:a] = np.linspace(0, 1, a); e[-a:] = np.linspace(1, 0, a); return y*e
PROG = dict(sad=[[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]], tender=[[60, 64, 67], [55, 59, 62], [57, 60, 64], [53, 57, 60]], playful=[[60, 64, 67], [65, 69, 72], [60, 64, 67], [67, 71, 74]])
def music(X_, spec):
    """spec: dict(a='sad', b='tender', turn=anchor, bpm=72, key=0, seed=1): sparse piano before the turn, strings + fuller piano after it"""
    tot = X_.total; out = np.zeros(int(tot*SR)+SR); bpm = spec.get('bpm', 72); bt = 60/bpm; bar = 4*bt; tr = X_.T(spec.get('turn', 0)); r = np.random.default_rng(spec.get('seed', 1)); key = spec.get('key', 0); b = 0; mel = 72; pat = [0, 2, 1, 2]
    while b*bar < tot:
        t0 = b*bar; full = t0 >= tr-bar/2; ch = [m+key for m in PROG[spec.get('b' if full else 'a', 'sad')][b % 4]]; A.place(out, t0, bell(ch[0]-12, 3), .55); A.place(out, t0, strings([m-(0 if full else 12) for m in ch], bar+.6), .34 if full else .13)
        for k_ in range(8 if full or spec.get('a') == 'playful' else 4): A.place(out, t0+k_*(bar/(8 if full or spec.get('a') == 'playful' else 4)), bell(ch[pat[k_ % 4]]+(12 if k_ % 8 > 3 else 0), 1.8), .30 if full else .24)
        for q in ((0, 1.5, 3) if full else (1, 2.5)):
            c = [m+12*o for m in ch for o in (1, 2) if 66+key <= m+12*o <= 86+key]; mel = min(c, key=lambda m: abs(m-mel-r.integers(-4, 5))+(3 if m == mel else 0)); A.place(out, t0+q*bt, bell(mel, 2.6), .42 if full else .30)
        b += 1
    n = int(tot*SR); out = out[:n]; e = np.ones(n); e[-int(1.2*SR):] = np.linspace(1, 0, int(1.2*SR)); d = np.zeros(n); q = int(.23*SR); d[q:] = out[:-q]*.22; q = int(.41*SR); d[q:] += out[:-q]*.13; return (out+d)*e
def fx(name, d=1.):
    t = A.tt(d); n = len(t); e = lambda k: np.exp(-t*k); s = lambda f: np.sin(2*np.pi*f*t)
    if name == 'ring': return ((s(1046)+s(1318))*.3*((t*16 % 1) < .7)*((t % 1.5) < .9))
    if name == 'rain': x = X.hp(X.noise(d), 1800)*.05+X.onepole_lp(X.noise(d), 700)*.10; f = np.minimum(1, np.minimum(t, d-t)/.6); return x*f
    if name == 'knock': y = np.zeros(n); h = X.hit(.16, 150); [A.place(y, q, h, .8) for q in (0, .2, .4)]; return y
    if name == 'coin': return (s(2637)+.6*s(3951))*e(9)*.35+X.tick(.12)[0]*0
    if name == 'crickets': return s(4300)*(.5+.5*np.sign(np.sin(2*np.pi*22*t)))*((t % 1.1) < .45)*.035
    if name == 'clock': y = np.zeros(n); [A.place(y, q*.5, X.tick(.1), .35) for q in range(int(d*2))]; return y
    if name == 'write': return X.hp(X.noise(d), 2500)*np.abs(np.sin(2*np.pi*4.2*t))**2*.10
    if name == 'batshot': return X.norm(X.hp(X.noise(d), 900)*e(60)+s(420)*e(35), .8)
    if name == 'laugh': return s(520*1.0)*0
    if name in A.SFX: return A.SFX[name]()
    f = getattr(X, name)
    try: return f()
    except TypeError: return f(d)
def audio(X_, wd):
    buf = np.zeros(int(X_.total*SR)+3*SR)
    for a, name, gain, *d in getattr(X_.M, 'SFX', []): A.place(buf, max(0, X_.T(a)), fx(name, *(d or [1.])), gain)
    for s in X_.shots[1:]: A.place(buf, max(0, s[0]-.12), X.whoosh(.32, False), .35)
    N = int(X_.total*SR); v, _ = sf.read(f'{wd}/vo48.wav'); v = np.pad(v, (0, max(0, N-len(v))))[:N]; m = music(X_, X_.M.MUSIC); m = m/np.abs(m).max()*.42; b = np.clip(buf[:N], -1, 1)*.55
    for nm, a in (('a_vo', v), ('a_mu', m), ('a_fx', b)): sf.write(f'{wd}/{nm}.wav', a.astype(np.float32), SR)
    fc = '[0:a]asplit[v1][v2];[1:a][v1]sidechaincompress=threshold=0.03:ratio=6:attack=30:release=420[mu];[v2][mu][2:a]amix=inputs=3:normalize=0:duration=first,loudnorm=I=-16:TP=-1.5:LRA=7[o]'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{wd}/a_vo.wav', '-i', f'{wd}/a_mu.wav', '-i', f'{wd}/a_fx.wav', '-filter_complex', fc, '-map', '[o]', '-ar', '48000', f'{wd}/mix.wav'], check=True)
def part(sp, wd, a, b, out):
    X_ = Ctx(load(sp), wd); p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', '30', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for f in range(a, b): p.stdin.write(cv2.cvtColor(frame(X_, f/FPS), cv2.COLOR_BGR2RGB).tobytes())
    p.stdin.close(); sys.exit(p.wait())
if __name__ == '__main__':
    sp, wd = sys.argv[1:3]; mode = sys.argv[3] if len(sys.argv) > 3 else 'all'; os.makedirs(wd, exist_ok=True)
    if mode == 'part': part(sp, wd, int(sys.argv[4]), int(sys.argv[5]), sys.argv[6])
    M = load(sp); voices(M, wd); X_ = Ctx(M, wd)
    if mode == 'vo': sys.exit()
    if mode == 'stills':
        only = [int(q) for q in sys.argv[4].split(',')] if len(sys.argv) > 4 else range(len(X_.shots)); ims = []
        for i in only:
            a, b, *_ = X_.shots[i]
            for q in (.25, .85): im = cv2.resize(frame(X_, a+(b-a)*q), (270, 480), interpolation=cv2.INTER_AREA); cv2.putText(im, f'{i}', (8, 34), 0, 1, (255, 255, 255), 2); ims.append(im)
        while len(ims) % 8: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(f'{wd}/stills.jpg', np.vstack([np.hstack(ims[r:r+8]) for r in range(0, len(ims), 8)])); print('stills ok', round(X_.total, 1), 's'); sys.exit()
    [fx(n_, *(d_ or [1.])) for _, n_, _, *d_ in getattr(M, 'SFX', [])]  # a wrong sfx name fails before the render
    N = int(X_.total*FPS); h = N//2; ps = [subprocess.Popen([sys.executable, __file__, sp, wd, 'part', str(a), str(b), f'{wd}/p{i}.mp4']) for i, (a, b) in enumerate(((0, h), (h, N)))]; audio(X_, wd)
    if any([p.wait() for p in ps]): sys.exit('render failed')
    open(f'{wd}/l.txt', 'w').write(f"file 'p0.mp4'\nfile 'p1.mp4'\n"); subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{wd}/l.txt', '-i', f'{wd}/mix.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', f'{wd}/final.mp4'], check=True); A.sheet(f'{wd}/final.mp4', f'{wd}/sheet.jpg', 12); print('done', round(X_.total, 1), 's', os.path.getsize(f'{wd}/final.mp4')//1000, 'KB')
