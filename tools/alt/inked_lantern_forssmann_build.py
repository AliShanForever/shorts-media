import sys, os, math, json, subprocess, time, functools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
import engine as EN
EN.CACHE = "/home/claude/work/lantern/cache"; os.makedirs(EN.CACHE, exist_ok=True)
from engine import Frame, compose, motion_blur, zoom_blur, cam_matrix, FW, FH, spring, kick, ease, mat, T, Rd
from engine import S as Sc
from finish import finish
from props import *
import cast as C
import sets as ST

D = "/home/claude/work/lantern"
VO = json.load(open(f"{D}/vo.json")); WORDS = VO["words"]
END = VO["total"] + 0.3
OUT = f"{D}/shots"
# (start time, set, name)
TS = [(0.0, "operating"), (3.0, "operating"), (4.75, "corridor"), (6.6, "operating"), (9.2, "operating"), (12.3, "office"), (15.6, "operating"),
      (18.6, "corridor"), (21.1, "xroom"), (24.7, "office"), (28.1, "operating"), (31.1, "hall"), (33.6, "hall"), (35.0, "hall"), (38.7, "operating")]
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

def wer(fr, expr, x, y, s, pose="hang", talk=(0, 99), z=35, rot=0.0, head_rot=0.0, front=None, tube=None, pose_t=-9, flip=False, bob=True, dx=0):
    b = math.sin(2 * math.pi * fr.t / 2.3) if bob else 0
    k = kick(fr.t - pose_t, 0.05)
    if front is None: front = pose in ("insert", "hold")
    lvl = speaking(fr, *talk); e = blink(fr, expr)
    lk = LOOKS[int(fr.t / .8) % 2]
    fl = -1.0 if flip else 1.0
    fr.put(f"wb-{pose}-{front}", lambda: C.body_f(pose, front)[0], (-340, -360, 340, 780), x, y, s, rot, z, True, sx=fl * (1 + k), sy=1 + .008 * b + k)
    fr.put(f"wh-{e}-{lk}-{lvl}", lambda: C.head_f(e, lk, lvl), (-230, -420, 230, 340), x, y, s, rot, z + .1, True, sx=fl,
           M_extra=mat(Rd(head_rot + k * 40), T(0, C.NECK_F - 3 * b)))
    if front:
        fr.put(f"wf-{pose}", lambda: C.body_f(pose, True)[1], (-340, -360, 340, 780), x, y, s, rot, z + .2, True, sx=fl, sy=1 + .008 * b + k)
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

def cloud(seed="cloud"):
    bl = [(-170, 0, 120, 90), (-60, -70, 120, 100), (70, -60, 120, 95), (170, 10, 110, 85), (0, 40, 190, 80)]
    o = "".join(ink(list(map(tuple, blob(x, y, rx, ry, .03, 14, f"{seed}{i}"))) + [tuple(blob(x, y, rx, ry, .03, 14, f"{seed}{i}")[0])], w=9, seed=f"{seed}o{i}", ti=0, to=0, wob=.2, pv=0) for i, (x, y, rx, ry) in enumerate(bl))
    o += "".join(fill(blob(x, y, rx, ry, .03, 14, f"{seed}{i}"), PAL["cream_l"], 0, f"{seed}f{i}") for i, (x, y, rx, ry) in enumerate(bl))
    o += "".join(shape(blob(-150 - j * 40, 150 + j * 60, 22 - j * 6, 18 - j * 5, 0, 8, f"{seed}d{j}"), PAL["cream_l"], 4, f"{seed}ds{j}", 1) for j in range(3))
    return o
def nosign(seed="nosign"):
    ring = blob(0, 0, 150, 150, 0, 22, seed + "r"); P = list(map(tuple, ring)) + [tuple(ring[0])]
    o = fill(blob(0, 0, 150, 150, 0, 22, seed + "r"), PAL["cream_l"], 0, seed + "bg")
    o += g(tube_coil(seed + "c"), 0, 0, .36)
    o += ink(P, w=34, col=INK, seed=seed + "ro", ti=0, to=0, pv=0, wob=.2) + ink(P, w=22, col=PAL["ox_l"], seed=seed + "ri", ti=0, to=0, pv=0, wob=.2)
    o += ink([(-106, -106), (106, 106)], w=38, col=INK, seed=seed + "so", ti=0, to=0, pv=0) + ink([(-106, -106), (106, 106)], w=24, col=PAL["ox_l"], seed=seed + "si", ti=0, to=0, pv=0)
    return o
def ruler(seed="ruler"):
    o = shape(rc(-440, -40, 440, 40), PAL["gold"], 5, seed + "b", 2)
    for i in range(0, 41):
        x = -420 + i * 21; l = 30 if i % 5 == 0 else 16
        o += ink([(x, -40), (x, -40 + l)], w=3, seed=seed + f"t{i}", ti=0, to=0, pv=0)
    return o + sparkle(-380, -22, 14)

def cam_move(fr, a, b, k=None):
    u = ease(fr.u if k is None else k); fr.cam(*(a[i] + (b[i] - a[i]) * u for i in range(3)))
def gz(fr, a, b): cam_move(fr, a, b)

# ------------------------------------------------------------------ shots
def sh1(fr):
    use_set(fr, "operating"); cam_move(fr, (1000, 930, 1.0), (1000, 880, 1.3))
    e = "smug" if fr.t > cue(fr, "aiming", 0, 99) else "neutral"
    wer(fr, e, 1000, 960, .62, "insert", (0, 99), tube="insert", head_rot=2 * math.sin(fr.t * 2)); motes(fr, (500, 400, 1500, 1400))
def sh2(fr):
    use_set(fr, "operating"); fr.blur = 4; cam_move(fr, (1000, 900, 1.0), (1060, 880, 1.3))
    fr.put("arm1", lambda: arm_close(.5), (-640, -520, 680, 320), 1000, 940, 1.0, -4 + 2 * math.sin(fr.t * 2), 36, True)
    fr.put("armf", lambda: arm_close(.5), (-640, -520, 680, 320), 1000, 940, 1.0, 0, 0, True, alpha=0) if False else None
    # animate frac by swapping prop key
    pass
def sh2(fr):
    use_set(fr, "operating"); fr.blur = 4; cam_move(fr, (1000, 900, 1.0), (1060, 880, 1.3))
    fq = int(ease(fr.u) * 12) / 12 * .5 + .1
    fr.put(f"arm-{fq:.3f}", lambda: arm_close(fq), (-640, -520, 680, 320), 1000, 940, 1.0, -4 + 2 * math.sin(fr.t * 2), 36, True); motes(fr, (500, 500, 1500, 1300))
def sh3(fr):
    use_set(fr, "corridor"); u = fr.u; cam_move(fr, (800, 990, 1.0), (1150, 990, 1.1))
    x = 420 + u * 1000; st = abs(math.sin(fr.t * 7))
    wer(fr, "neutral", x, 1030 - 14 * st, .5, "walk", (99, 99), rot=2 * math.sin(fr.t * 7), tube=None); motes(fr, (300, 300, 1800, 1400))
    pop_text(fr, "1929", cue(fr, "twenty-nine", 0, .5), 540, 330, 190, (255, 226, 26), -5)
def sh4(fr):
    use_set(fr, "operating"); cam_move(fr, (1000, 900, 1.2), (1000, 860, 1.5))
    e = "joy" if fr.t > cue(fr, "thin", 0, 99) else "smug"
    wer(fr, e, 1000, 880, .8, "hold", (0, 99), tube="coil", head_rot=3 * math.sin(fr.t * 2.2)); motes(fr, (500, 400, 1500, 1400))
def sh5(fr):
    use_set(fr, "operating"); fr.blur = 4; cam_move(fr, (1080, 700, 1.7), (1120, 660, 1.5))
    wer(fr, "joy", 960, 880, .8, "hold", (0, 99), tube=None, head_rot=-3)
    t0 = cue(fr, "vein", 0, 1.2) - .3; sc = spring(fr.t - t0, 2.6, 8.0)
    if sc > 0:
        fr.put("cloud", cloud, (-320, -190, 320, 280), 1400, 420, 1.15 * sc, 3 * math.sin(fr.t * 1.5), 36, True)
        bt = 1 + .07 * max(0, math.sin(fr.t * 8)) ** 3
        fr.put("hcl", lambda: heart("hc", True), (-240, -380, 280, 300), 1400, 420, .5 * sc * bt, 0, 36.2, True)
def sh6(fr):
    use_set(fr, "office"); tb = cue(fr, "So", 0, 1.1)
    cam_move(fr, (800, 980, 1.2), (1300, 990, 1.35), ease((fr.t - tb + .2) / .6))
    k = fr.t > tb
    brm(fr, "anger", 560, 1050, .65, "shake", (0, tb), shake=2.0 if not k else 0)
    wer(fr, "smug" if k else "neutral", 1330, 1035, .5, "hang", (tb, 99), pose_t=tb); motes(fr, (300, 300, 1800, 1400))
def sh7(fr):
    use_set(fr, "operating"); fr.blur = 4; a, b = cue(fr, "pushes", 0, 0.4), cue(fr, "centimetres", 0, 2.4)
    fq = int(ease((fr.t - a) / (b - a + .3)) * 20) / 20
    cam_move(fr, (1000, 900, 1.0), (1000, 860, 1.25))
    fr.put(f"arm-{fq:.3f}", lambda: arm_close(fq), (-640, -520, 680, 320), 1000, 1000, 1.0, 0, 36, True)
    tr = cue(fr, "sixty-five", 0, 1.5)
    sc = spring(fr.t - tr, 2.6, 8.0)
    if sc > 0: fr.put("ruler", ruler, (-460, -60, 460, 60), 1000, 560, 1.0 * sc, -3, 37, True)
    motes(fr, (500, 500, 1500, 1300))
def sh8(fr):
    use_set(fr, "corridor"); cx = 600 + ease(fr.u) * 800; cam_move(fr, (cx, 960, 1.35), (cx, 960, 1.35)); fr.cam(cx, 960, 1.35)
    st = abs(math.sin(fr.t * 7.5))
    wer(fr, "smug", cx, 740 - 18 * st, .92, "walk", (99, 99), rot=2.5 * math.sin(fr.t * 7.5), tube="hang"); motes(fr, (300, 300, 1900, 1400))
def sh9(fr):
    use_set(fr, "xroom"); tz = cue(fr, "The", 1, 1.4)
    cam_move(fr, (1000, 760, 1.25), (520, 940, 1.65), ease((fr.t - tz + .15) / .55))
    sc = spring(fr.t - .02, 2.4, 8.0) + .0001
    fr.put("plate", lambda: xray(), (-320, -460, 320, 440), 1000, 700, .95 * max(sc, .01), 2 * math.sin(fr.t * 2), 36.4, True)
    th = cue(fr, "tube", 0, 1.9); sp = sparkle_p = None
    brm(fr, "shock" if fr.t > th - .1 else "neutral", 430, 1040, .64, "hang", (tz, 99), pose_t=th - .1); wer(fr, "neutral", 1560, 1035, .5, "hang", (99, 99))
    motes(fr, (200, 300, 1800, 1400))
def sh10(fr):
    use_set(fr, "office"); tm = cue(fr, "mocked", 0, 1.0); tp = cue(fr, "pushed", 0, 1.9)
    cam_move(fr, (800, 1000, 1.25), (1000, 1000, 1.15))
    lau = fr.t > tm
    brm(fr, "joy" if lau else "anger", 600, 1050, .65, "belly" if lau else "point", (0, 99), pose_t=tm if lau else -9, shake=3.0 if lau else 0)
    shove = ease((fr.t - tp) / .35) * 700
    wer(fr, "sad" if fr.t < tm else "fear", 1250 + shove, 1035, .5, "hang", (99, 99), rot=-8 * ease((fr.t - tp) / .3) + 4 * math.sin(fr.t * 3) * (not lau), head_rot=6)
    for i, (w, sx, sy, r) in enumerate([("HA!", 760, 360, -8), ("HA HA!", 330, 520, 7), ("TSK!", 880, 650, 5)]): pop_text(fr, w, tm + i * .22, sx, sy, 130, (255, 226, 26), r)
    motes(fr, (300, 300, 1800, 1400))
def sh11(fr):
    use_set(fr, "operating"); fr.blur = 4; cam_move(fr, (1000, 900, 1.0), (1000, 880, 1.3))
    bt = 1 + .07 * max(0, math.sin(fr.t * 7.5)) ** 3
    fr.put("hh", lambda: heart("hh", True), (-240, -380, 280, 300), 1000, 960, 1.35 * bt, 3 * math.sin(fr.t * 3), 36, True)
    for i in range(3):
        ph = (fr.t * 1.3 + i / 3) % 1.0; r = 180 + ph * 380; al = (1 - ph) * .5
        def cb(dst, camM, r=r, al=al):
            c = camM @ np.array([1000, 900, 1.0]); ov = dst.copy(); cv2.circle(ov, (int(c[0]), int(c[1])), int(r * camM[0, 0]), (74, 208, 240), 7, cv2.LINE_AA); dst[:] = cv2.addWeighted(ov, al, dst, 1 - al, 0)
        fr.draw(35.5, cb)
    motes(fr, (500, 400, 1500, 1400))
def confetti(fr, t0, z=62):
    rng = np.random.default_rng(11); n = 46; xs = rng.uniform(0, FW, n); ph = rng.uniform(0, 6, n); sp = rng.uniform(260, 520, n); cols = [(26, 226, 255), (92, 46, 122), (216, 240, 228), (120, 111, 31)]
    def cb(dst, camM):
        dt = fr.t - t0
        if dt < 0: return
        for i in range(n):
            y = -40 + dt * sp[i] + (i * 37 % 200); x = xs[i] + 40 * math.sin(dt * 3 + ph[i])
            if y < FH: cv2.rectangle(dst, (int(x), int(y)), (int(x + 14), int(y + 8 + 6 * math.sin(dt * 9 + ph[i]))), cols[i % 4], -1)
    fr.draw(z, cb)
def sh12(fr):
    use_set(fr, "hall"); tn = cue(fr, "Nobel", 0, 1.8); cam_move(fr, (1000, 1010, 1.1), (1000, 980, 1.35))
    ch = fr.t > cue(fr, "shares", 0, 1.4)
    wer(fr, "joy", 1000, 962, .62, "cheer" if ch else "hang", (0, 99), pose_t=cue(fr, "shares", 0, 1.4)); confetti(fr, cue(fr, "shares", 0, 1.4)); motes(fr, (400, 300, 1600, 1400))
def sh13(fr):
    use_set(fr, "hall"); fr.blur = 4; cam_move(fr, (1000, 880, 1.0), (1000, 850, 1.2))
    sw = 6 * math.sin(fr.t * 3) * math.exp(-fr.t * .5)
    fr.put("medal", medal, (-200, -300, 200, 220), 1000, 880, 1.5 * spring(fr.t, 2.4, 8) + .01, sw, 36, True); confetti(fr, -.5, 62)
def sh14(fr):
    use_set(fr, "hall"); tp = cue(fr, "prize", 0, 2.5); cam_move(fr, (700, 1000, 1.4), (1300, 1000, 1.4), ease((fr.t - tp + .5) / .8))
    brm(fr, "joy", 600, 1050, .62, "belly", (0, tp), shake=3.0 if fr.t < tp + .3 else 0)
    wer(fr, "smug", 1400, 1020, .56, "hang", (tp, 99), pose_t=tp)
    fr.put("medal-s", medal, (-200, -300, 200, 220), 1400, 1020, .26 * spring(fr.t - tp + .4, 2.4, 8) + .01, 0, 36.3, True, M_extra=T(0, 250)) if False else None
    mm = .2 * spring(fr.t - tp + .4, 2.4, 8) + .01
    fr.put("medal-s", medal, (-200, -300, 200, 220), 1400, 1020 + 290 * .56 - 150 * .2 * 0, mm, 0, 36.3, True); motes(fr, (300, 300, 1800, 1400))
def sh15(fr):
    use_set(fr, "operating"); fr.blur = 3; cam_move(fr, (1000, 800, 1.5), (1000, 780, 1.7))
    tn = cue(fr, "Never", 0, .1)
    e = "anger" if fr.t > tn else "smug"
    wag = 6 * math.sin(fr.t * 9) * (fr.t > tn)
    wer(fr, e, 900, 1000, 1.0, "point", (0, 99), pose_t=tn, head_rot=wag * .3)
    fr.put("nosign", nosign, (-170, -170, 170, 170), 1215, 640, .95 * spring(fr.t - tn - .1, 2.5, 8) + .01, 6 * math.sin(fr.t * 2), 36.5, True); motes(fr, (400, 300, 1600, 1400))
SHOTFN = {1: sh1, 2: sh2, 3: sh3, 4: sh4, 5: sh5, 6: sh6, 7: sh7, 8: sh8, 9: sh9, 10: sh10, 11: sh11, 12: sh12, 13: sh13, 14: sh14, 15: sh15}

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
