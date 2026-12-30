import sys, os, math, json, subprocess, time, functools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "inked_kit"))
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
import engine as EN
EN.CACHE = "/home/claude/work/l2/cache"; os.makedirs(EN.CACHE, exist_ok=True)
from engine import Frame, compose, motion_blur, zoom_blur, cam_matrix, FW, FH, spring, kick, ease, mat, T, Rd
from engine import S as Sc
from finish import finish
from inked_snow_art import *
import inked_snow_art as C
import inked_snow_art as ST

D = os.environ.get("LD", "/home/claude/work/l2")
VO = json.load(open(f"{D}/vo.json")); WORDS = VO["words"]
END = VO["total"] + 0.3
OUT = f"{D}/shots"
# (start time, set, name)
TS = [(0.0,"street"),(4.9,"street"),(7.1,"board"),(11.8,"study"),(14.7,"study"),(18.7,"street"),(23.4,"street"),(26.8,"board"),(30.9,"street"),(33.5,"sewer"),(37.3,"study"),(41.4,"street")]
def shot_list():
    out = []
    for i, (t0, st) in enumerate(TS):
        t1 = TS[i + 1][0] if i + 1 < len(TS) else END
        f0, f1 = int(round(t0 * 30)), int(round(t1 * 30))
        out.append(dict(n=i + 1, t0=f0 / 30, nf=f1 - f0, f0=f0, set=st))
    return out
SH = shot_list()
def words_in(sh):
    t0, t1 = sh["t0"], sh["t0"] + sh["nf"] / 30
    return [dict(w=w["w"], t0=w["t0"] - t0, t1=w["t1"] - t0) for w in WORDS if t0 - 0.01 <= w["t0"] < t1]

@functools.lru_cache(None)
def SETL(name): return ST.SETS[name]()
PAR = {"sky": 1.0, "back": 1.0, "mid": 1.0, "ground": 1.0, "light": 1.0, "fore": 1.12}
ZL = {"sky": 0, "back": 10, "ground": 30, "mid": 36.5, "light": 40, "fore": 50}
REGION = {}
def use_set(fr, name):
    L = SETL(name); fr.setname = name; fr.setWH = (L["W"], L["H"])
    reg = REGION.get("r") or (0, 0, L["W"], L["H"]); rs = REGION.get("rs")
    for k in ("back", "ground", "mid", "light", "fore"):
        if L.get(k):
            fr.put(f"set-{name}-{k}-{reg}", (lambda k=k: L[k]), reg, 0, 0, 1.0, z=ZL[k], parallax=PAR[k], rs_fixed=rs)

def cue(fr, w, k=0, d=None):
    try: return fr.cue(w, k)
    except KeyError: return d if d is not None else 99.0
def speaking(fr, a=0.0, b=99.0):
    if not (a <= fr.t < b): return 0
    for w in fr.words:
        if w["t0"] - .02 <= fr.t < w["t1"] + .04: return 1 + int(fr.t * 11) % 2
    return 0
LOOKS = [(0.25, 0.0), (0.05, -0.05)]
def blink(fr, expr, off=0.0):
    return "blink" if expr in ("neutral", "smug") and ((fr.t + off) % 2.7) < .1 else expr

def wer(fr, expr, x, y, s, pose="hang", talk=(0, 99), z=35, rot=0.0, head_rot=0.0, front=None, tube=None, pose_t=-9, flip=False, bob=True, dx=0, who="doc"):
    b = math.sin(2 * math.pi * fr.t / 2.3) if bob else 0
    k = kick(fr.t - pose_t, 0.05)
    if front is None: front = pose in ("insert", "hold")
    lvl = speaking(fr, *talk); e = blink(fr, expr)
    lk = LOOKS[int(fr.t / .8) % 2]
    fl = -1.0 if flip else 1.0
    fr.put(f"wb-{who}-{pose}-{front}", lambda: C.body_f(pose, front, who)[0], (-340, -360, 340, 780), x, y, s, rot, z, True, sx=fl * (1 + k), sy=1 + .008 * b + k)
    fr.put(f"wh-{who}-{e}-{lk}-{lvl}", lambda: C.head_f(e, lk, lvl, who), (-230, -420, 230, 340), x, y, s, rot, z + .1, True, sx=fl,
           M_extra=mat(Rd(head_rot + k * 40), T(0, C.NECK_F - 3 * b)))
    if front:
        fr.put(f"wf-{who}-{pose}", lambda: C.body_f(pose, True, who)[1], (-340, -360, 340, 780), x, y, s, rot, z + .2, True, sx=fl, sy=1 + .008 * b + k)
    if tube == "insert":
        fr.put("wt-ins", lambda: catheter_line([(-130, 210), (-100, 235), (-62, 252)], "wti", 5), (-200, 150, 0, 320), x, y, s, rot, z + .3, True)
    if tube == "hang":
        sw = 14 * math.sin(fr.t * 6)
        fr.put("wt-hang", lambda: catheter_line([(0, 0), (6, 60), (-10, 130), (4, 200)], "wth", 4), (-60, -20, 60, 240), x + 150 * s * fl + sw * s, y + 330 * s, s, 0, z + .3, True)
    if tube == "coil":
        fr.put("wt-coil", tube_coil, (-340, -140, 340, 120), x, y + 270 * s, s * .5, 6 * math.sin(fr.t * 4), z + .3, True)

def brm(fr, expr, x, y, s, pose="hang", talk=(0, 99), z=35, rot=0.0, pose_t=-9, flip=False, shake=0.0):
    b = math.sin(2 * math.pi * fr.t / 2.1 + 1); k = kick(fr.t - pose_t, 0.05)
    lvl = speaking(fr, *talk); e = blink(fr, expr, 1.0); lk = LOOKS[int(fr.t / .8 + 1) % 2]
    fl = -1.0 if flip else 1.0; sh = shake * math.sin(fr.t * 30)
    fr.put(f"bb-{pose}", lambda: C.body_c(pose), (-520, -340, 520, 640), x + sh * s, y, s, rot, z, True, sx=fl * (1 + k), sy=1 + .01 * b + k)
    fr.put(f"bh-{e}-{lk}-{lvl}", lambda: C.head_c(e, lk, lvl), (-300, -280, 300, 320), x + sh * s, y, s, rot, z + .1, True, sx=fl,
           M_extra=mat(Rd(k * 40 + sh * .1), T(0, C.NECK_B - 3 * b)))

def motes(fr, region, n=16, z=41, seed=3):
    rng = np.random.default_rng(seed); base = rng.uniform(0, 1, (n, 2)); spd = rng.uniform(.02, .06, n); ph = rng.uniform(0, 6, n); x0, y0, x1, y1 = region
    def cb(dst, camM):
        for i in range(n):
            wx = x0 + (base[i, 0] + .03 * math.sin(fr.t * .8 + ph[i])) * (x1 - x0); wy = y0 + ((base[i, 1] - spd[i] * fr.t) % 1.0) * (y1 - y0)
            sx, sy = camM @ np.array([wx, wy, 1.0])
            if 0 <= sx < FW and 0 <= sy < FH: cv2.circle(dst, (int(sx), int(sy)), 3, (190, 235, 250), -1, cv2.LINE_AA)
    fr.draw(z, cb)

FONT = ImageFont.truetype("/home/claude/fonts/Nunito.ttf", 100); FONT.set_variation_by_name("Black")
_ti = {}
def text_sprite(txt, size, fill, stroke=(23, 11, 8)):
    k = (txt, size, fill)
    if k in _ti: return _ti[k]
    f = ImageFont.truetype("/home/claude/fonts/Nunito.ttf", size); f.set_variation_by_name("Black")
    d = ImageDraw.Draw(Image.new("RGBA", (10, 10))); bb = d.textbbox((0, 0), txt, font=f, stroke_width=9)
    im = Image.new("RGBA", (bb[2] - bb[0] + 30, bb[3] - bb[1] + 30), (0, 0, 0, 0)); ImageDraw.Draw(im).text((15 - bb[0], 15 - bb[1]), txt, font=f, fill=fill + (255,), stroke_width=9, stroke_fill=stroke + (255,))
    a = cv2.cvtColor(np.array(im), cv2.COLOR_RGBA2BGRA); _ti[k] = a; return a
def pop_text(fr, txt, t0, sx, sy, size=150, col=(255, 226, 26), rot=0.0, z=60):
    def cb(dst, camM):
        dt = fr.t - t0
        if dt < 0 or dt > 1.6: return
        sc = spring(dt, 3.0, 9.0) * (1 - ease((dt - 1.2) / .4))
        if sc <= .02: return
        spr = text_sprite(txt, size, col); h, w = spr.shape[:2]
        M = cv2.getRotationMatrix2D((w / 2, h / 2), rot + 6 * math.sin(dt * 20) * math.exp(-dt * 4), sc); M[0, 2] += sx - w / 2; M[1, 2] += sy - h / 2
        out = cv2.warpAffine(spr, M, (FW, FH), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
        a = out[:, :, 3:4].astype(np.float32) / 255; dst[:] = (out[:, :, :3] * a + dst * (1 - a)).astype(np.uint8)
    fr.draw(z, cb)

def cam_move(fr, a, b, k=None):
    u = ease(fr.u if k is None else k); fr.cam(*(a[i] + (b[i] - a[i]) * u for i in range(3)))
def gz(fr, a, b): cam_move(fr, a, b)

def confetti(fr, t0, z=62):
    rng = np.random.default_rng(11); n = 46; xs = rng.uniform(0, FW, n); ph = rng.uniform(0, 6, n); sp = rng.uniform(260, 520, n); cols = [(26, 226, 255), (92, 46, 122), (216, 240, 228), (120, 111, 31)]
    def cb(dst, camM):
        dt = fr.t - t0
        if dt < 0: return
        for i in range(n):
            y = -40 + dt * sp[i] + (i * 37 % 200); x = xs[i] + 40 * math.sin(dt * 3 + ph[i])
            if y < FH: cv2.rectangle(dst, (int(x), int(y)), (int(x + 14), int(y + 8 + 6 * math.sin(dt * 9 + ph[i]))), cols[i % 4], -1)
    fr.draw(z, cb)

def prop(fr, key, fn, bbox, x, y, s, rot=0.0, z=37):
    fr.put(key, fn, bbox, x, y, max(s, .01), rot, z, True)
def kid(fr, expr, x, y, s=.5, pose="hang", talk=(0, 99), **k): wer(fr, expr, x, y, s, pose, talk, who="boy", **k)
def sh1(fr):
    use_set(fr, "street"); cam_move(fr, (1000, 930, 1.0), (1050, 920, 1.2)); tc = cue(fr, "Cholera", 0, 2.4)
    prop(fr, "pump1", lambda: pump(True, "p1"), (-300, -200, 160, 360), 800, 1000, .95, 0, 36.5)
    kid(fr, "fear" if fr.t > tc else "sad", 1250, 1030, .55, "hang", (0, 99), pose_t=tc)
    pop_text(fr, "CHOLERA", tc, 540, 400, 150, (180, 230, 140), -5); motes(fr, (400, 300, 1700, 1400), 10)
def sh2(fr):
    use_set(fr, "street"); cam_move(fr, (1000, 940, 1.15), (900, 930, 1.3)); ta = cue(fr, "bad", 0, .5)
    brm(fr, "smug", 1000, 1050, .72, "point", (0, 99), pose_t=ta)
    s1 = spring(fr.t - ta, 2.6, 8.0)
    if s1 > 0: prop(fr, "smell2", smell, (-220, -120, 220, 140), 520, 560, 1.0 * s1, 3 * math.sin(fr.t * 2), 38)
    motes(fr, (300, 300, 1800, 1400), 8)
def sh3(fr):
    use_set(fr, "board"); cam_move(fr, (1000, 930, 1.0), (1000, 900, 1.2)); tm = cue(fr, "miasma", 0, .8)
    brm(fr, "anger", 680, 1050, .72, "point" if fr.t > tm else "hang", (0, 99), pose_t=tm)
    wer(fr, "smug", 1340, 980, .6, "hang", (99, 99), flip=True, head_rot=-3)
    s1 = spring(fr.t - cue(fr, "deadly", 0, 2.0), 2.6, 8.0)
    if s1 > 0: prop(fr, "smell3", smell, (-220, -120, 220, 140), 1000, 560, 1.1 * s1, 3 * math.sin(fr.t * 2), 38)
    pop_text(fr, "MIASMA", tm, 540, 380, 150, (180, 230, 140), -4)
def sh4(fr):
    use_set(fr, "study"); cam_move(fr, (1000, 900, 1.2), (1050, 860, 1.5)); tn = cue(fr, "not", 0, 1.5)
    wer(fr, "neutral" if fr.t < tn else "smug", 1000, 980, .75, "hang", (0, 99), pose_t=tn, head_rot=3 * math.sin(fr.t * 1.5))
    pop_text(fr, "?", cue(fr, "sure", 0, 2.0), 700, 380, 220, (255, 226, 26), 5); motes(fr, (500, 400, 1500, 1400))
def sh5(fr):
    use_set(fr, "study"); cam_move(fr, (1100, 940, 1.1), (1250, 930, 1.35)); tb = cue(fr, "bar", 0, 3.0)
    wer(fr, "smug", 1000, 980, .65, "point", (0, 99), pose_t=cue(fr, "draws", 0, .4))
    n = 0 if fr.t < .6 else min(12, 2 + int((fr.t - .6) * 3.5))
    prop(fr, f"map5-{n}", lambda: mapp(n, "m5"), (-310, -250, 320, 250), 1450, 1020, .5 * spring(fr.t - .3, 2.4, 8.0), -4, 38)
    pop_text(fr, "DEATH", cue(fr, "death", 0, 2.0), 540, 380, 140, (255, 226, 26), -4)
def sh6(fr):
    use_set(fr, "street"); cam_move(fr, (900, 900, 1.0), (1000, 880, 1.25)); tp = cue(fr, "pump", 0, 2.4)
    prop(fr, "pump6", lambda: pump(True, "p6"), (-300, -200, 160, 360), 1050, 960, 1.35 * spring(fr.t - .1, 2.4, 8.0), 0, 36.5)
    prop(fr, "map6", lambda: mapp(12, "m6"), (-310, -250, 320, 250), 560, 620, .38 * spring(fr.t - .3, 2.4, 8.0), -6 + 3 * math.sin(fr.t * 2), 38)
    pop_text(fr, "BROAD STREET", cue(fr, "Broad", 0, 3.2), 540, 330, 110, (255, 226, 26), -4); motes(fr, (300, 300, 1800, 1400), 8)
def sh7(fr):
    use_set(fr, "street"); cam_move(fr, (1000, 950, 1.1), (1000, 930, 1.3)); tf = cue(fr, "five", 0, .6)
    kid(fr, "shock" if fr.t > tf else "fear", 700, 1030, .6, "hang", (0, 99), pose_t=tf)
    brm(fr, "fear", 1330, 1060, .7, "hang", (99, 99), pose_t=tf + .15)
    pop_text(fr, "500", tf, 540, 360, 230, (255, 120, 90), -4); pop_text(fr, "10 DAYS", cue(fr, "ten", 0, 2.2), 540, 600, 120, (255, 226, 26), 4)
def sh8(fr):
    use_set(fr, "board"); cam_move(fr, (1100, 940, 1.1), (1000, 920, 1.3)); tb = cue(fr, "begs", 0, .6)
    wer(fr, "sad", 800, 980, .66, "cheer" if fr.t > tb else "hang", (0, 99), pose_t=tb, head_rot=4 * math.sin(fr.t * 3))
    brm(fr, "anger", 1330, 1050, .7, "hang", (99, 99), flip=True, pose_t=cue(fr, "away", 0, 2.0))
def sh9(fr):
    use_set(fr, "street"); cam_move(fr, (1000, 930, 1.0), (1000, 900, 1.2)); tn = cue(fr, "No", 0, .6); u = max(0, fr.t - .2)
    prop(fr, "pump9", lambda: pump(False, "p9"), (-300, -200, 160, 360), 1000, 990, 1.0, 0, 36.5)
    if fr.t < tn: prop(fr, "hnd9a", lambda: handle_prop("h9a"), (-20, -120, 280, 40), 760, 800, 1.0, 0, 38)
    else:
        d = fr.t - tn; prop(fr, "hnd9b", lambda: handle_prop("h9b"), (-20, -120, 280, 40), 760 + 300 * d, 800 - 500 * d + 900 * d * d, 1.0, 140 * d, 38)
    kid(fr, "joy" if fr.t > tn else "neutral", 1330, 1030, .55, "hang", (0, 99), pose_t=tn)
    brm(fr, "neutral", 700, 1060, .66, "hang", (99, 99), pose_t=tn)
    pop_text(fr, "NO HANDLE", tn, 540, 380, 130, (255, 226, 26), -5)
def sh10(fr):
    use_set(fr, "sewer"); cam_move(fr, (1000, 900, 1.0), (1000, 880, 1.25)); tl = cue(fr, "leaking", 0, 2.4)
    for i in range(3):
        y = 840 + ((fr.t * 260 + i * 130) % 400)
        prop(fr, f"dr{i}", lambda i=i: drip(f"dd{i}"), (-20, -30, 20, 160), 1290 + i * 6, y - 160, 1.0, 0, 38)
    for i in range(4):
        a = spring(fr.t - 1.0 - i * .25, 2.6, 8.0)
        if a > 0: prop(fr, f"gm10{i}", lambda i=i: germ(f"g10{i}", 1.4), (-110, -60, 40, 60), 700 + i * 150 + 20 * math.sin(fr.t * 3 + i), 1000 + 30 * math.cos(fr.t * 2 + i), 1.4 * a, 14 * math.sin(fr.t * 4 + i), 38)
    pop_text(fr, "LEAKING SEWER", tl, 540, 380, 100, (170, 215, 80), -4)
def sh11(fr):
    use_set(fr, "study"); cam_move(fr, (1000, 930, 1.1), (1000, 900, 1.35)); td = cue(fr, "dirty", 0, 1.2)
    wer(fr, "smug", 900, 980, .68, "point", (0, 99), pose_t=td)
    sc = spring(fr.t - td, 2.4, 8.0); prop(fr, "gl11", lambda: glass(.8, "#a38a4a", "g11"), (-70, -100, 70, 100), 1450, 980, .8 * sc, 3 * math.sin(fr.t * 3), 38)
    pop_text(fr, "DIRTY WATER", td, 540, 360, 110, (255, 226, 26), -4)
def sh12(fr):
    use_set(fr, "street"); te = cue(fr, "epidemiology", 0, 3.0); cam_move(fr, (1000, 960, 1.1), (1000, 920, 1.3)); tp = cue(fr, "One", 1, 1.0)
    pose = "cheer" if fr.t > tp else "hang"
    wer(fr, "joy", 1000, 980, .6, pose, (0, 99), pose_t=tp)
    brm(fr, "joy", 650, 1060, .66, pose, (99, 99), pose_t=tp + .1, shake=2.0 if fr.t > tp else 0)
    kid(fr, "joy", 1350, 1030, .55, pose, (99, 99), pose_t=tp + .2)
    pop_text(fr, "EPIDEMIOLOGY", te, 540, 420, 100, (255, 226, 26), -3); confetti(fr, te); motes(fr, (300, 300, 1800, 1400), 8)
SHOTFN = {i + 1: f for i, f in enumerate([sh1, sh2, sh3, sh4, sh5, sh6, sh7, sh8, sh9, sh10, sh11, sh12])}

# ------------------------------------------------------------------ captions + render
def chunks():
    out = []; cur = []
    for i, w in enumerate(WORDS):
        cur.append(w); txt = " ".join(x["w"] for x in cur)
        end = w["w"][-1] in ".,:!?" or len(cur) == 3 or (i + 1 < len(WORDS) and len(txt) + len(WORDS[i + 1]["w"]) > 15)
        if end: out.append(cur); cur = []
    if cur: out.append(cur)
    res = []
    for j, c in enumerate(out):
        t0 = c[0]["t0"]; t1 = out[j + 1][0]["t0"] if j + 1 < len(out) else c[-1]["t1"] + .6; t1 = min(t1, c[-1]["t1"] + .45)
        res.append(dict(t0=t0, t1=t1, txt=" ".join(x["w"] for x in c).upper().replace("\u2019", "'").rstrip(",.:")))
    return res
CH = chunks(); _ci = {}
def cap_img(txt, dim):
    k = (txt, dim)
    if k in _ci: return _ci[k]
    d = ImageDraw.Draw(Image.new("RGBA", (10, 10))); bb = d.textbbox((0, 0), txt, font=FONT, stroke_width=11)
    im = Image.new("RGBA", (bb[2] - bb[0] + 40, bb[3] - bb[1] + 40), (0, 0, 0, 0)); dr = ImageDraw.Draw(im); fc = (255, 226, 26) if not dim else (150, 133, 15)
    dr.text((20 - bb[0] + 5, 20 - bb[1] + 7), txt, font=FONT, fill=(23, 11, 8, 160), stroke_width=11, stroke_fill=(23, 11, 8, 160))
    dr.text((20 - bb[0], 20 - bb[1]), txt, font=FONT, fill=fc, stroke_width=11, stroke_fill=(23, 11, 8))
    a = cv2.cvtColor(np.array(im), cv2.COLOR_RGBA2BGRA)
    if a.shape[1] > FW - 40: s = (FW - 40) / a.shape[1]; a = cv2.resize(a, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    _ci[k] = a; return a
def burn_caption(img, tg):
    for c in CH:
        if c["t0"] <= tg < c["t1"]:
            ci = cap_img(c["txt"], (tg - c["t0"]) < 3 / 30); h, w = ci.shape[:2]; x0 = (FW - w) // 2; y0 = 1590 - h // 2
            a = ci[:, :, 3:4].astype(np.float32) / 255; roi = img[y0:y0 + h, x0:x0 + w].astype(np.float32); img[y0:y0 + h, x0:x0 + w] = (ci[:, :, :3] * a + roi * (1 - a)).astype(np.uint8)
    return img

def frames_for(sh):
    words = words_in(sh); fn = SHOTFN[sh["n"]]; shot = dict(dur=sh["nf"] / 30); REGION.clear(); frs = []
    for i in range(sh["nf"]):
        fr = Frame(shot, i / 30, words, sh["f0"] + i); fn(fr); frs.append(fr)
    W, H = frs[0].setWH; xs0, ys0, xs1, ys1, zm = [], [], [], [], 0
    for fr in frs:
        _, (cx, cy, z) = cam_matrix(fr.camv, (W, H)); xs0.append(cx - FW / 2 / z); xs1.append(cx + FW / 2 / z); ys0.append(cy - FH / 2 / z); ys1.append(cy + FH / 2 / z); zm = max(zm, z)
    m = 160; reg = (max(0, int(min(xs0) - m)), max(0, int(min(ys0) - m)), min(W, int(max(xs1) + m)), min(H, int(max(ys1) + m)))
    REGION.update(r=reg, rs=min(2.6, zm * 1.08)); out = []
    for i in range(sh["nf"]):
        fr = Frame(shot, i / 30, words, sh["f0"] + i); fn(fr); fr.zmax = zm; fr.szmax = zm; out.append(fr)
    return out, (W, H), (frs[0].camv[0], frs[0].camv[1])

def whip(img, n, i, nf):
    k = 3; loc = SH[n - 1]["set"]
    if i < k and n > 1:
        s = (k - i) / k; return zoom_blur(img, .22 * s) if SH[n - 2]["set"] != loc else motion_blur(img, 70 * s, 0)
    if i >= nf - k and n < len(SH):
        s = (i - (nf - k) + 1) / k; return zoom_blur(img, .22 * s) if SH[n]["set"] != loc else motion_blur(img, 70 * s, 0)
    return img

def render_shot(sh, preview=None):
    n = sh["n"]; frs, WH, base = frames_for(sh)
    if preview is not None:
        fr = frs[min(len(frs) - 1, int(len(frs) * preview))]; img = finish(compose(fr, None, WH, base), t=fr.fi / 30, frame=fr.fi); return burn_caption(img, sh["t0"] + fr.t)
    tmp = f"{OUT}/s{n:02d}.tmp.mp4"; final = f"{OUT}/s{n:02d}.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{FW}x{FH}", "-r", "30", "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-r", "30", tmp], stdin=subprocess.PIPE)
    for i, fr in enumerate(frs):
        img = whip(compose(fr, None, WH, base), n, i, len(frs)); img = finish(img, t=fr.fi / 30, frame=fr.fi); p.stdin.write(burn_caption(img, sh["t0"] + fr.t).tobytes())
    p.stdin.close(); r = p.wait()
    if r == 0: os.replace(tmp, final)
    return r

if __name__ == "__main__":
    mode = sys.argv[1]; ids = [int(x) for x in sys.argv[2].split(",")]
    for n in ids:
        t = time.time()
        if mode == "preview":
            cv2.imwrite(f"{OUT}/prev{n:02d}.jpg", render_shot(SH[n - 1], .6), [cv2.IMWRITE_JPEG_QUALITY, 85])
        else: print("shot", n, render_shot(SH[n - 1]), round(time.time() - t, 1), flush=True)
        print(n, round(time.time() - t, 1), flush=True)
