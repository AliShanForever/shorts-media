"""Shared assembly for the daily Shorts: captions (PIL, word-timed), synth music + sfx, ducked mix at -16 LUFS, mux.
Import from a per-video build script. All times in seconds on the final timeline."""
import os, sys, json, subprocess, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2, soundfile as sf
from PIL import Image, ImageDraw, ImageFont
import sfx as X
SR = X.SR
NUNITO = "/home/claude/fonts/Nunito.ttf"; NASTALIQ = "/root/.fonts/NotoNastaliqUrdu.ttf"

# ---------------- audio ----------------
def mtof(m): return 440 * 2 ** ((m - 69) / 12)
def tt(d): return np.arange(int(d * SR)) / SR
def place(buf, t0, x, g=1.0):
    i = max(0, int(t0 * SR)); x = x[:max(0, len(buf) - i)]; buf[i:i + len(x)] += x * g
def pluck(m, d=1.6, v=1.0):
    f = mtof(m); t = tt(d); y = sum((1 / h ** 1.4) * np.sin(2 * np.pi * f * h * t) * np.exp(-t * (2 + 1.5 * h)) for h in range(1, 6))
    return y * np.minimum(1, t / .004) * v * .3
def padv(ms, d):
    t = tt(d); y = sum(np.sin(2 * np.pi * mtof(m) * t * r) for m in ms for r in (1.002, .998)) / (2 * len(ms))
    n = len(y); e = np.ones(n); a = int(min(n / 3, .9 * SR)); e[:a] = np.linspace(0, 1, a); e[-a:] = np.linspace(1, 0, a); return y * e
def music_lantern(total, bpm=84):
    N = int(total * SR); out = np.zeros(N); beat = 60 / bpm; prog = [[60, 64, 67], [57, 60, 64], [53, 57, 60], [55, 59, 62]]
    bar = 4 * beat
    for b in range(int(total / bar) + 1):
        ch = prog[b % 4]; t0 = b * bar
        place(out, t0, padv([m - 12 for m in ch], bar + .5), .28)
        for k, m in enumerate([ch[0] + 12, ch[1] + 12, ch[2] + 12, ch[1] + 24, ch[2] + 12, ch[1] + 12, ch[0] + 24, ch[2] + 12]):
            place(out, t0 + k * beat / 2, pluck(m, 1.2, .7 + .2 * (k % 4 == 0)), .5)
    return out
def music_desi(total, bpm=96):
    N = int(total * SR); out = np.zeros(N); beat = 60 / bpm; t = tt(total)
    out += .10 * (np.sin(2 * np.pi * 146.83 * t) + .6 * np.sin(2 * np.pi * 220 * t * 1.003) + .4 * np.sin(2 * np.pi * 293.66 * t))
    for b in range(int(total / beat) + 1):
        t0 = b * beat; d = tt(.3)
        place(out, t0, np.sin(2 * np.pi * (62 * d + 24 * (1 - np.exp(-d * 30)) / 30)) * np.exp(-d * 11), .55 if b % 4 == 0 else .3)  # dhol thump
        for k in (0, 1, 2, 3):  # tabla-ish ticks
            dd = tt(.1); f = [310, 420, 260, 380][k]; place(out, t0 + k * beat / 4, (np.sin(2 * np.pi * f * dd) * np.exp(-dd * 38) + .3 * X.hp(X.noise(.1), 3000) * np.exp(-dd * 50)), .16 if k else .22)
    return out
SFX = {"whoosh": lambda: X.whoosh(.4), "hit": lambda: X.hit(.5), "chime": lambda: X.chime(1320, 1.4), "tick": lambda: X.tick(), "sting": lambda: X.sting(138.6, 1.2, True),
       "clank": lambda: X.clank(.6), "coin": lambda: X.coin(.5), "wah": lambda: X.wahwah(), "crowd": lambda: X.crowd(2.2), "slap": lambda: X.paper_slap(), "boom": lambda: X.hit(.9, 55), "crash": lambda: X.crash(1.6), "heart": lambda: X.heartbeat(1.2)}
def sfx_track(events, total):
    buf = np.zeros(int(total * SR) + SR)
    for t0, name, g in events: place(buf, t0, SFX[name](), g)
    return buf[:int(total * SR)]
def mix(vo_wav, music, sfxb, total, out_wav, tmp):
    os.makedirs(tmp, exist_ok=True); N = int(total * SR)
    v, sr = sf.read(vo_wav); v = v.astype(np.float32)
    if v.ndim > 1: v = v.mean(1)
    pad = np.zeros(N, np.float32); pad[:min(N, len(v))] = v[:N]
    m = np.zeros(N, np.float32); m[:min(N, len(music))] = music[:N]; s = np.zeros(N, np.float32); s[:min(N, len(sfxb))] = sfxb[:N]
    for nm, a in (("vo", pad), ("mu", m / (np.abs(m).max() + 1e-9) * .5), ("fx", s / (np.abs(s).max() + 1e-9) * .6)): sf.write(f"{tmp}/{nm}.wav", a, SR)
    fc = "[0:a]asplit[v1][v2];[1:a][v1]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=300[mud];[2:a]volume=.9[fxv];[v2][mud][fxv]amix=inputs=3:normalize=0:duration=first,loudnorm=I=-16:TP=-1.5:LRA=9[o]"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{tmp}/vo.wav", "-i", f"{tmp}/mu.wav", "-i", f"{tmp}/fx.wav", "-filter_complex", fc, "-map", "[o]", "-ar", "44100", out_wav], check=True)
# ---------------- captions ----------------
def chunks(words, maxw=3, maxlen=22):
    """words: [{w,t0,t1}] -> [(t0,t1,[w..])] 1-3 words, break at punctuation"""
    out = []; cur = []
    for w in words:
        cur.append(w); end = w["w"][-1] in ".?!,;:" or len(cur) >= maxw or sum(len(x["w"]) for x in cur) > maxlen
        if end: out.append((cur[0]["t0"], cur[-1]["t1"], [x["w"] for x in cur])); cur = []
    if cur: out.append((cur[0]["t0"], cur[-1]["t1"], [x["w"] for x in cur]))
    for i in range(len(out) - 1): out[i] = (out[i][0], max(out[i][1], min(out[i + 1][0], out[i][1] + .25)), out[i][2])
    return out
def cap_img(ws, gold=(), size=104, col=(255, 226, 26), gcol=(255, 201, 51), width=1000):
    f = ImageFont.truetype(NUNITO, size); f.set_variation_by_name("Black")
    words = [w.upper() if False else w for w in ws]; sp = int(size * .28)
    wd = [int(f.getlength(w)) for w in words]; tot = sum(wd) + sp * (len(words) - 1)
    if tot > width:  # shrink to fit
        k = width / tot; f = ImageFont.truetype(NUNITO, int(size * k)); f.set_variation_by_name("Black"); wd = [int(f.getlength(w)) for w in words]; sp = int(sp * k); tot = sum(wd) + sp * (len(words) - 1); size = int(size * k)
    im = Image.new("RGBA", (tot + 80, int(size * 1.6)), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = 40
    for w, ww in zip(words, wd):
        c = gcol if w.strip(".,!?;:'\u2019").lower() in gold else col
        d.text((x, 20), w, font=f, fill=c + (255,), stroke_width=max(6, size // 9), stroke_fill=(24, 12, 10, 255)); x += ww + sp
    return np.array(im)
def urdu_img(ur, ro, width=980):
    fu = ImageFont.truetype(NASTALIQ, 78, layout_engine=ImageFont.Layout.RAQM); fr = ImageFont.truetype(NUNITO, 50); fr.set_variation_by_name("ExtraBold")
    im = Image.new("RGBA", (1080, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    wu = fu.getlength(ur); d.text(((1080 - wu) / 2, 20), ur, font=fu, fill=(255, 244, 214, 255), stroke_width=7, stroke_fill=(30, 10, 30, 255), features=["-liga"] if False else None, direction="rtl")
    wr = fr.getlength(ro); d.text(((1080 - wr) / 2, 215), ro, font=fr, fill=(255, 216, 150, 255), stroke_width=6, stroke_fill=(30, 10, 30, 255))
    return np.array(im)
def blend(dst, rgba, cx, y, alpha=1.0, scale=1.0):
    if scale != 1.0: rgba = cv2.resize(rgba, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA)
    h, w = rgba.shape[:2]; x0 = int(cx - w / 2); y0 = int(y - (h - rgba.shape[0]) / 2)
    X0, Y0, X1, Y1 = max(x0, 0), max(y, 0), min(x0 + w, dst.shape[1]), min(y + h, dst.shape[0])
    if X1 <= X0 or Y1 <= Y0: return
    s = rgba[Y0 - y:Y1 - y, X0 - x0:X1 - x0]; a = s[:, :, 3:4].astype(np.float32) / 255 * alpha
    dst[Y0:Y1, X0:X1] = (s[:, :, 2::-1].astype(np.float32) * a + dst[Y0:Y1, X0:X1].astype(np.float32) * (1 - a)).astype(np.uint8)
def burn(video, items, out, y=1450, fps=30):
    """items: [(t0,t1,rgba_array,pop)]; draws with 3-frame dim then full (pop scale) """
    if os.path.exists(out) and os.path.getmtime(out) > os.path.getmtime(video): return
    rd = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", video, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
    wr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", str(fps), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    fi = 0; sz = 1080 * 1920 * 3
    while True:
        buf = rd.stdout.read(sz)
        if len(buf) < sz: break
        fr = np.frombuffer(buf, np.uint8).reshape(1920, 1080, 3).copy(); t = fi / fps
        for t0, t1, im, pop in items:
            if t0 - .02 <= t < t1:
                k = (t - t0) / .1; a = .5 if k < 1 else 1.0; s = (.88 + .12 * min(1, max(0, k))) if pop else 1.0
                if not pop: a = min(1.0, max(0.0, (t - t0) / .25)) * min(1.0, max(0.0, (t1 - t) / .3 + .0))
                blend(fr, im, 540, y, a, s)
        wr.stdin.write(fr.tobytes()); fi += 1
    wr.stdin.close(); wr.wait(); rd.wait()
def mux(video, audio, out):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-i", audio, "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-maxrate", "14M", "-bufsize", "28M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)
def concat(files, out):
    lst = out + ".txt"; open(lst, "w").write("".join(f"file '{os.path.abspath(f)}'\n" for f in files))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out], check=True)
def blur_whips(video, cuts, out, r=16, d=.1):
    """short blur-whip over each cut time"""
    flt = ",".join(f"boxblur=luma_radius={r}:luma_power=1:enable='between(t,{c - d:.3f},{c + d:.3f})'" for c in cuts)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-vf", flt, "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", out], check=True)
def sheet(video, out, n=8):
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video]).strip())
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-vf", f"fps={n / dur:.4f},scale=270:480,tile={n}x1", "-frames:v", "1", out], check=True)
