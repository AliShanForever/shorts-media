"""Cast, sets and props for the 'doctor drinks bacteria' inked cartoon (Lantern Tales). Original cast: Dr. Pim Quill (lanky, mop hair, round glasses, white lab coat) and Professor Gumbold (pear-shaped, bald, white side tufts, mutton chops, monocle)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "inked_kit"))
from parts import *
import parts as _parts, ink as _ink
# ---- locked palette for this video: teal + mustard on warm orange skin
PAL.update({"cob": "#1f7f86", "cob_d": "#135058", "cob_l": "#58b7b4", "skin": "#f2a05d", "skin_d": "#c9693e", "skin_l": "#fbc890",
            "gold": "#e8b23a", "gold_d": "#a87a1c", "gold_l": "#f8d878", "ox": "#b7432c", "ox_d": "#74231a", "ox_l": "#d96c4a",
            "cream": "#f4ead0", "cream_d": "#a9b6c6", "cream_l": "#fffaf0", "sky": "#bfe0dc", "sky_l": "#def0ec"})
NECK_F = -200; NECK_B = -190
def rc(x0, y0, x1, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
def dens(pts, step=22.0):
    P = np.asarray(pts, float); out = []
    for i in range(len(P)):
        a, b = P[i], P[(i + 1) % len(P)]; n = max(1, int(np.linalg.norm(b - a) / step))
        for k in range(n): out.append(a + (b - a) * k / n)
    return [tuple(p) for p in out]
def dfill(p, *a, **k): return _ink.fill(dens(p), *a, **k)
def dshape(p, *a, **k): return _ink.shape(dens(p), *a, **k)

BASE = [(-150, -150), (-70, -182), (60, -186), (150, -152), (184, -84), (196, -30), (214, 34), (200, 92), (218, 140), (190, 190),
        (122, 216), (40, 228), (-40, 226), (-126, 214), (-190, 188), (-218, 138), (-200, 92), (-216, 32), (-194, -32), (-186, -86)]
def sc(pts, sx, sy): return [(x * sx, y * sy) for x, y in pts]
SPEC = {
 "doc": dict(head=sc(BASE, .74, 1.1), ex=70, ey=-30, nose=(0, 34, 40, 62), earS=1.2, w=.86, coat=PAL["cream_l"], coat_d=PAL["cream_d"], shirt=PAL["cob"], pants=PAL["cob_d"], pants2="#0e3a40", legw=.78),
 "prof": dict(head=sc(BASE, 1.12, .9), ex=52, ey=-22, nose=(0, 30, 62, 52), earS=.8, w=1.2, coat=PAL["ox"], coat_d=PAL["ox_d"], shirt=PAL["cream"], pants=PAL["cob_d"], pants2="#0e3a40", legw=1.25),
}
EXPR = {"neutral": ("normal", "normal", 0, "line"), "blink": ("blink", "normal", 0, "line"), "anger": ("angry", "angry", 26, "clench"),
        "joy": ("happy", "smug", 34, "grin"), "smug": ("smug", "smug", 0, "smirk"), "shock": ("shock", "shock", 80, "O"),
        "fear": ("fear", "sad", 30, "fear"), "sad": ("sad", "sad", 12, "line"), "sick": ("sad", "sad", 20, "fear")}

def hair_doc(seed):
    o = []
    mass = [(-120, -150), (-150, -230), (-110, -300), (-40, -330), (30, -350), (110, -320), (150, -250), (130, -170), (60, -190), (-40, -196)]
    o.append(shape(mass, INK, 4.2, seed + "hm", 2))
    for i, (x, y) in enumerate([(-130, -250), (-60, -310), (20, -335), (100, -300)]):
        o.append(fill([(x, y), (x + 34, y - 46), (x + 20, y + 6)], INK, .6, seed + f"sp{i}"))
    o.append(fill([(60, -330), (90, -392), (112, -334)], INK, .6, seed + "cow"))
    for i in range(6): o.append(fine([(-100 + i * 36, -200), (-90 + i * 36, -270)], w=1.6, col=PAL["cob_l"], op=.5, seed=seed + f"hs{i}"))
    return "".join(o)
def hair_prof(seed):
    o = []
    for sx in (-1, 1):
        t = [(sx * 190, -60), (sx * 250, -90), (sx * 280, -30), (sx * 262, 40), (sx * 206, 20)]
        o.append(shape(t, PAL["cream_l"], 3.6, seed + f"tu{sx}", 2))
        o.append(ticks(t, .4, 8, 1.5, math.pi / 2 * (1 if sx > 0 else 1.2), FINE, .7, seed + f"tt{sx}"))
        ch = [(sx * 150, 20), (sx * 230, 40), (sx * 250, 130), (sx * 215, 200), (sx * 160, 190)]
        o.append(shape(ch, PAL["cream_l"], 3.6, seed + f"ch{sx}", 2))
    o.append(sparkle(-70, -160, 14))
    return "".join(o)

def head(who, expr="neutral", look=(0.25, 0.0), lvl=0):
    S_ = SPEC[who]; seed = f"pyl-{who}-h"; em, bm, jaw, mm = EXPR[expr]
    if lvl and mm in ("line", "smirk"): mm = "talk1" if lvl == 1 else "talk2"
    if lvl and mm == "talk2": jaw = max(jaw, 18)
    if lvl == 1 and mm == "talk1": jaw = max(jaw, 8)
    o = []; ex, ey = S_["ex"], S_["ey"]; HEAD = S_["head"]; wx = max(x for x, y in HEAD)
    out = jaw_warp(HEAD, 110, jaw, 230)
    for sx in (-1, 1):
        ear = blob(sx * (wx - 6), 18, 30 * S_["earS"], 44 * S_["earS"], .06, 9, seed + f"ear{sx}")
        o.append(shape(ear, PAL["skin"] if sx < 0 else PAL["skin_d"], 3.6, seed + f"eS{sx}", 1))
    inside = dots([(-wx, -40), (wx, -40), (wx, 120), (-wx, 120)], .3, 1.1, PAL["skin_d"], .9, seed + "pores")
    o.append(lit_shape(out, PAL["skin"], PAL["skin_d"], (30, -260), (170, 240), (300, 0), 4.4, seed, [[(-wx * .7, -146), (-wx * .3, -176), (-wx * .05, -176), (-wx * .4, -150), (-wx * .75, -100)]], 2, inside))
    o.append(brow(-ex, ey - 44, 56, bm, -1, seed=seed + "bl", thick=9 if who == "doc" else 7)); o.append(brow(ex, ey - 44, 56, bm, 1, seed=seed + "br", thick=9 if who == "doc" else 7))
    if em == "happy":
        for sx in (-1, 1):
            cx = sx * ex
            o.append(ink([(cx - 22, ey + 6), (cx - 8, ey - 8), (cx + 8, ey - 8), (cx + 22, ey + 6)], w=4.6, seed=seed + f"he{sx}"))
    else:
        o.append(eye(-ex, ey, 38, 26, look, em, -1, "skin", seed + "el", bags=3 if who == "prof" else 1)); o.append(eye(ex, ey, 38, 26, look, em, 1, "skin", seed + "er", bags=3 if who == "prof" else 1))
    if who == "doc":  # round glasses
        for sx in (-1, 1):
            c = blob(sx * ex, ey, 46, 44, 0, 18, seed + f"gl{sx}"); P = list(map(tuple, c)) + [tuple(c[0])]
            o.append(ink(P, w=5, seed=seed + f"glr{sx}", ti=0, to=0, pv=0, wob=.2))
        o.append(ink([(-ex + 44, ey - 6), (0, ey - 14), (ex - 44, ey - 6)], w=4, seed=seed + "br"))
        o.append(sparkle(-ex - 18, ey - 20, 12))
    else:  # monocle on the right eye
        c = blob(ex, ey, 50, 48, 0, 18, seed + "mon"); P = list(map(tuple, c)) + [tuple(c[0])]
        o.append(ink(P, w=5, col=PAL["gold_d"], seed=seed + "monr", ti=0, to=0, pv=0, wob=.2)); o.append(ink([(ex + 20, ey + 46), (ex + 40, ey + 170)], w=2.2, col=PAL["gold_d"], seed=seed + "chain"))
        o.append(sparkle(ex - 22, ey - 24, 12))
    jf = jaw * .6
    o.append(ink([(-62, 40), (-88, 92), (-104, 150 + jf)], w=3.2, seed=seed + "nlf", ti=.2, to=.6)); o.append(ink([(62, 40), (88, 92), (104, 150 + jf)], w=3.2, seed=seed + "nrf", ti=.2, to=.6))
    my = 140 + jaw * .55
    if mm == "line": o.append(mouth_line(0, 146, 70, .1, seed + "ml"))
    elif mm == "smirk": o.append(mouth_line(14, 144, 80, .5, seed + "sm", tilt=8))
    elif mm == "talk1": o.append(mouth_open(0, my, 110, 26 + jaw, .1, "cream", seed + "t1", tongue=False))
    elif mm == "talk2": o.append(mouth_open(0, my + 4, 130, 46 + jaw, .15, "cream", seed + "t2"))
    elif mm == "grin": o.append(mouth_open(0, my + 4, 250, 64 + jaw, .85, "cream", seed + "mg", gums=True, lower_teeth=True))
    elif mm == "clench": o.append(mouth_open(0, my, 190, 46 + jaw * .5, -.4, "cream", seed + "mc", tongue=False))
    elif mm == "O": o.append(mouth_open(0, my + 10, 140, 60 + jaw * 1.2, -.15, "cream", seed + "mO"))
    elif mm == "fear": o.append(mouth_open(0, my, 160, 40 + jaw, -.55, "cream", seed + "mf"))
    cy = 196 + jaw; o.append(fine([(-70, cy - 14), (-20, cy + 2), (30, cy + 2), (74, cy - 14)], w=2.2, op=.85, seed=seed + "dc"))
    nx, ny, nrx, nry = S_["nose"]
    nose = blob(nx, ny, nrx, nry, .05, 12, seed + "nose")
    o.append(lit_shape(nose, PAL["skin"], PAL["skin_d"], (10, -40), (40, 80), (80, 30), 4.2, seed + "nS", [[(-nrx * .6, ny - 30), (-nrx * .3, ny - 44), (0, ny - 44), (-nrx * .4, ny - 20)]], 1))
    o.append(ink([(-nrx * .6, ny + nry - 2), (-nrx * .3, ny + nry + 6), (-6, ny + nry + 4)], w=3, seed=seed + "n1", ti=.3, to=.3)); o.append(ink([(6, ny + nry + 4), (nrx * .3, ny + nry + 6), (nrx * .6, ny + nry - 2)], w=3, seed=seed + "n2", ti=.3, to=.3))
    if who == "doc": o.append(hair_doc(seed + "hr"))
    else:
        o.append(hair_prof(seed + "hr"))
        o.append(fill([(-70, 62), (0, 74), (70, 62), (60, 84), (0, 92), (-60, 84)], INK, .6, seed + "mst"))
    if expr in ("fear", "sick"):
        for i, (x, y) in enumerate([(-wx * .8, -60), (wx * .85, -90), (wx * .9, -10)]):
            o.append(shape([(x, y - 16), (x + 9, y + 4), (x, y + 12), (x - 9, y + 4)], PAL["sky_l"], 2.4, seed + f"sw{i}", 1))
    if expr == "sick":  # green cheeks
        for sx in (-1, 1): o.append(fill(blob(sx * (ex + 20), 70, 40, 24, .1, 10, seed + f"gr{sx}"), "#9bc24a", .5, seed + f"grf{sx}", op=.6))
    return "".join(o)

def torso(who):
    S_ = SPEC[who]; w = S_["w"]; seed = f"pyl-{who}-t"; o = []
    vest = [(x * w, y) for x, y in [(-98, 6), (-30, 80), (0, 170), (30, 80), (98, 6), (150, 80), (190, 220), (196, 330), (160, 420), (0, 446), (-160, 420), (-196, 330), (-190, 220), (-150, 80)]]
    shirt = [(x * w, y) for x, y in [(-100, -6), (100, -6), (130, 60), (0, 120), (-130, 60)]]
    o.append(shape(shirt, S_["shirt"], 4, seed + "sh", 1))
    if who == "doc":  # long white lab coat with lapels, pocket and pen
        coat = [(-96 * w, 4), (-24, 90), (0, 150), (24, 90), (96 * w, 4), (150 * w, 80), (196 * w, 240), (210 * w, 460), (0, 480), (-210 * w, 460), (-196 * w, 240), (-150 * w, 80)]
        o.append(lit_shape(coat, S_["coat"], S_["coat_d"], (40, -40), (260, 380), (300, 100), 4.6, seed + "c", None, 3, ticks(coat, .08, 9, 1.4, math.pi / 2, FINE, .5, seed + "ct")))
        o.append(ink([(0, 150), (2, 300), (0, 470)], w=3, seed=seed + "pl"))
        o.append(shape([(70 * w, 250), (140 * w, 244), (144 * w, 316), (74 * w, 322)], S_["coat_d"], 3, seed + "pk", 1)); o.append(ink([(100 * w, 244), (104 * w, 210)], w=6, col=PAL["ox"], seed=seed + "pen", ti=0, to=.2))
        o.append(shape([(-60, 20), (-12, 40), (-40, 110)], PAL["cream_l"], 3, seed + "l1", 1)); o.append(shape([(60, 20), (12, 40), (40, 110)], PAL["cream"], 3, seed + "l2", 1))
        o.append(shape(blob(-12, 50, 14, 20, .05, 8, seed + "tie"), PAL["gold"], 3, seed + "tieS", 1))
    else:
        pat = ""; rr = R(seed + "pat")
        for j, yy in enumerate(range(40, 460, 46)):
            for i, xx in enumerate(range(-220, 240, 56)): pat += ink([(xx + (j % 2) * 28, yy), (xx + 8 + (j % 2) * 28, yy - 6), (xx + 16 + (j % 2) * 28, yy)], w=2, col=PAL["ox_d"], seed=seed + f"p{i}{j}", ti=.2, to=.5)
        o.append(lit_shape(vest, S_["coat"], S_["coat_d"], (40, -40), (260, 380), (300, 100), 4.6, seed + "v", None, 3, pat))
        o.append(ink([(0, 170), (2, 300), (0, 440)], w=3, seed=seed + "plk"))
        for i, yy in enumerate((200, 260, 320, 380)): o.append(shape(blob(-12, yy, 8, 8, .05, 8, seed + f"bt{i}"), PAL["gold"], 2.4, seed + f"bs{i}", 1))
        for i, (x, y) in enumerate(catmull([(-12, 260), (-60, 300), (-110, 296), (-150, 270)], step=7)):
            o.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="4" ry="3" fill="{PAL["gold"]}" stroke="none"/>')
        o.append(shape([(-50, -18), (-6, 4), (-50, 28), (-58, 6)], PAL["cob"], 3.4, seed + "b1", 1)); o.append(shape([(50, -18), (6, 4), (50, 28), (58, 6)], PAL["cob_d"], 3.4, seed + "b2", 1))
        o.append(shape(blob(0, 5, 11, 13, .05, 8, seed + "kn"), PAL["cob"], 3, seed + "kk", 1))
        o.append(shape([(-56, -24), (-6, -4), (-30, 22)], PAL["cream"], 3, seed + "c1", 1)); o.append(shape([(56, -24), (6, -4), (30, 22)], PAL["cream_d"], 3, seed + "c2", 1))
    return "".join(o)
def legs(who):
    S_ = SPEC[who]; seed = f"pyl-{who}-l"; o = []; lw = S_["legw"]
    for sx in (-1, 1):
        x0 = sx * 86 * (1 if who == "prof" else .8)
        pts = [(x0, 400), (x0 + sx * 8, 480), (x0 + sx * 12, 556)]
        s, l, r = tube(pts, [136 * lw, 128 * lw, 118 * lw, 112 * lw, 110 * lw], S_["pants"] if sx < 0 else S_["pants2"], None, 4.4, seed + f"leg{sx}"); o.append(s)
        tx = x0 + sx * 12
        shoe = [(tx - 58, 556), (tx + 40 * sx if sx > 0 else tx - 40, 548), (tx + sx * 96, 566), (tx + sx * 104, 590), (tx + sx * 70, 604), (tx - sx * 50, 604), (tx - sx * 62, 582)]
        o.append(shape(shoe, INK, 4.2, seed + f"sh{sx}", 1)); o.append(sparkle(tx + sx * 72, 572, 10))
    return "".join(o)
def arm(who, side=1, sh=(130, 40), el=(190, 230), wr=(170, 390), hand_pose="open", lit=None, seed="a", hand_rot=None):
    S_ = SPEC[who]; lit = (side < 0) if lit is None else lit
    col = (S_["coat"] if who == "doc" else PAL["cream"]) if lit else (S_["coat_d"] if who == "doc" else PAL["cream_d"])
    wd = 74 if who == "doc" else 100
    s, l, r = tube([sh, el, wr], [wd + 14, wd, wd - 10, wd - 16, wd - 20], col, None, 4.2, seed + "sl"); o = [s]
    C = catmull([sh, el, wr], step=2); dd = C[-1] - C[-6]; dd /= np.linalg.norm(dd); q = C[-1]
    ang = math.degrees(math.atan2(dd[1], dd[0])) - 90 if hand_rot is None else hand_rot
    o.append(g(hand(hand_pose, lit, False, 1.5, seed + "hand"), q[0] + dd[0] * 2, q[1] + dd[1] * 2, 1.0, ang, flip=(side < 0)))
    return "".join(o)
POSES = {
 "hang": {"l": dict(sh=(-124, 80), el=(-196, 230), wr=(-196, 360), hand_pose="open"), "r": dict(sh=(124, 80), el=(196, 230), wr=(196, 360), hand_pose="open")},
 "hold": {"l": dict(sh=(-150, 90), el=(-230, 220), wr=(-120, 200), hand_pose="grip"), "r": dict(sh=(150, 90), el=(230, 220), wr=(120, 200), hand_pose="grip")},
 "drink": {"l": dict(sh=(-124, 80), el=(-196, 230), wr=(-196, 360), hand_pose="open"), "r": dict(sh=(150, 90), el=(250, 150), wr=(150, -10), hand_pose="grip")},
 "cheer": {"l": dict(sh=(-150, 90), el=(-280, -40), wr=(-250, -220), hand_pose="splay"), "r": dict(sh=(150, 90), el=(280, -40), wr=(250, -220), hand_pose="splay")},
 "point": {"l": dict(sh=(-124, 80), el=(-196, 230), wr=(-196, 360), hand_pose="open"), "r": dict(sh=(150, 90), el=(300, 100), wr=(440, 60), hand_pose="point")},
 "belly": {"l": dict(sh=(-150, 90), el=(-230, 230), wr=(-70, 280), hand_pose="grip"), "r": dict(sh=(150, 90), el=(230, 230), wr=(70, 280), hand_pose="grip")},
}
def _body(who, pose, front):
    arms = POSES[pose]; A = [arm(who, 1, seed=f"pyl{who}aR", **arms["r"]), arm(who, -1, seed=f"pyl{who}aL", **arms["l"])]
    return legs(who) + ("" if front else "".join(A)) + torso(who), ("".join(A) if front else "")
def body_f(pose="hang", front=False): return _body("doc", pose, front)
def head_f(e, lk, lvl): return head("doc", e, lk, lvl)
def body_c(pose="hang"): return _body("prof", pose, False)[0] + _body("prof", pose, False)[1]
def head_c(e, lk, lvl): return head("prof", e, lk, lvl)

# ---------------- props ----------------
def glass(fill_frac=.8, col="#9bb35a", seed="glass"):
    body = [(-60, -80), (60, -80), (50, 90), (-50, 90)]; o = ""
    liq = [(-57, -80 + (1 - fill_frac) * 170), (57, -80 + (1 - fill_frac) * 170), (49, 88), (-49, 88)]
    o += fill(liq, col, .6, seed + "l", op=.9) if fill_frac > 0 else ""
    o += "".join(ink([(-52 + i * 30, -50 + i * 20), (-40 + i * 30, -30 + i * 20)], w=3, col="#4f6a1f", seed=seed + f"s{i}", ti=0, to=.5, pv=0) for i in range(3)) if fill_frac > 0 else ""
    o += outline(body, 5, seed + "o") + ink([(-44, -66), (-38, 60)], w=3.4, col="#ffffff", op=.7, seed=seed + "gl", ti=.3, to=.3) + sparkle(-34, -50, 14)
    return o
def germ(seed="germ", s=1.0):
    pts = [(-60 + i * 12, 22 * math.sin(i * 0.9 + 0.3)) for i in range(11)]
    o = ink(pts, w=15 * s, col=INK, seed=seed + "o", ti=.1, to=.1, pv=0, wob=.1) + ink(pts, w=8 * s, col="#9bd04a", seed=seed + "i", ti=.1, to=.1, pv=0, wob=.1)
    o += shape(blob(-66, 0, 7, 7, 0, 8, seed + "e1"), INK, 2, seed + "e1s", 1)
    for i in range(4): o += ink([(-66, -2 + i * 2), (-90, -10 + i * 8)], w=2.4, seed=seed + f"f{i}", ti=0, to=.5, pv=0)
    return o
def germ_cloud(seed="gc"):
    return "".join(g(germ(seed + str(i)), x, y, .7, r) for i, (x, y, r) in enumerate([(-80, -60, 30), (70, -30, -20), (-20, 40, 70), (90, 80, 10), (-100, 90, -40)]))
def chili(seed="chili"):
    b = [(-70, -20), (-20, -50), (60, -30), (110, 30), (130, 100), (60, 60), (-20, 30), (-70, 10)]
    return shape(b, PAL["ox_l"], 4.6, seed + "b", 2) + shape([(-70, -20), (-100, -50), (-60, -52), (-30, -40)], "#4f8f3a", 3.4, seed + "st", 1) + sparkle(-10, -22, 12)
def stress(seed="stress"):  # storm scribble cloud
    c = "".join(shape(blob(x, y, rx, ry, .03, 14, seed + str(i)), PAL["cream_d"], 4, seed + f"s{i}", 1) for i, (x, y, rx, ry) in enumerate([(-80, 0, 90, 60), (40, -30, 100, 70), (110, 20, 80, 56), (0, 40, 130, 50)]))
    bolt = shape([(0, 50), (-30, 130), (6, 120), (-18, 200), (50, 100), (14, 108), (36, 50)], PAL["gold"], 3.6, seed + "bolt", 1)
    return c + bolt
def pill_bottle(seed="pb"):
    return shape(rc(-60, -90, 60, 100), PAL["gold"], 5, seed + "b", 2) + shape(rc(-66, -130, 66, -88), PAL["cream_l"], 4.6, seed + "c", 1) + shape(rc(-48, -50, 48, 50), PAL["cream_l"], 3.4, seed + "lab", 1) + ink([(-26, -20), (26, -20)], w=4, seed=seed + "t1") + ink([(-26, 6), (20, 6)], w=4, seed=seed + "t2") + sparkle(-40, -70, 14)
def pill(seed="pill"):
    return shape(blob(0, 0, 38, 20, 0, 14, seed), PAL["cream_l"], 4, seed + "p", 1) + fill([(0, -19), (36, -10), (36, 10), (0, 19)], PAL["ox_l"], .5, seed + "h")
def medal(seed="medal"):
    o = shape([(-70, -300), (-20, -300), (30, -100), (-30, -100)], PAL["cob"], 4, seed + "r1", 1) + shape([(70, -300), (20, -300), (-30, -100), (30, -100)], PAL["ox"], 4, seed + "r2", 1)
    o += shape(blob(0, 0, 130, 130, .02, 22, seed + "d"), PAL["gold"], 6, seed + "ds", 2) + shape(blob(0, 0, 100, 100, .02, 22, seed + "i"), PAL["gold_l"], 3.4, seed + "is", 1)
    o += shape([(-14, -50), (14, -50), (14, -14), (50, -14), (50, 14), (14, 14), (14, 50), (-14, 50), (-14, 14), (-50, 14), (-50, -14), (-14, -14)], PAL["gold_d"], 3.6, seed + "x", 1) + sparkle(-60, -60, 22)
    return o
def nosign(seed="nosign"):
    ring = blob(0, 0, 150, 150, 0, 22, seed + "r"); P = list(map(tuple, ring)) + [tuple(ring[0])]
    o = fill(blob(0, 0, 150, 150, 0, 22, seed + "r"), PAL["cream_l"], 0, seed + "bg") + g(glass(.8, seed=seed + "g"), 0, 0, .8)
    o += ink(P, w=34, col=INK, seed=seed + "ro", ti=0, to=0, pv=0, wob=.2) + ink(P, w=22, col=PAL["ox_l"], seed=seed + "ri", ti=0, to=0, pv=0, wob=.2)
    o += ink([(-106, -106), (106, 106)], w=38, col=INK, seed=seed + "so", ti=0, to=0, pv=0) + ink([(-106, -106), (106, 106)], w=24, col=PAL["ox_l"], seed=seed + "si", ti=0, to=0, pv=0)
    return o
def lens(seed="lens"):  # microscope view circle with germs
    ring = blob(0, 0, 250, 250, 0, 26, seed + "r"); P = list(map(tuple, ring)) + [tuple(ring[0])]
    o = fill(blob(0, 0, 250, 250, 0, 26, seed + "r"), PAL["sky_l"], 0, seed + "bg") + "".join(g(germ(seed + str(i), 1.2), x, y, 1.2, r) for i, (x, y, r) in enumerate([(-60, -110, 20), (40, -30, -35), (-40, 60, 60), (80, 110, 5), (-120, 10, -70), (110, -120, 40)]))
    return o + ink(P, w=30, col=INK, seed=seed + "ro", ti=0, to=0, pv=0, wob=.2) + ink(P, w=18, col=PAL["gold"], seed=seed + "ri", ti=0, to=0, pv=0, wob=.2) + sparkle(-170, -170, 26)
def microscope(seed="micro"):
    o = shape([(-110, 300), (110, 300), (110, 330), (-110, 330)], INK, 4, seed + "bs", 1) + shape([(-20, -200), (30, -200), (50, 300), (-10, 300)], PAL["cob"], 4.4, seed + "arm", 2)
    o += shape([(-80, -240), (-30, -240), (-26, -120), (-76, -120)], PAL["cob_d"], 4, seed + "tube", 1) + shape([(-60, 40), (80, 40), (80, 70), (-60, 70)], PAL["gold"], 4, seed + "stage", 1) + sparkle(-10, -160, 14)
    return o
def stomach(seed="stom", sore=True):
    b = [(-150, -190), (-40, -230), (60, -200), (90, -120), (170, -40), (200, 60), (140, 160), (30, 190), (-70, 150), (-120, 40), (-190, -50)]
    o = shape(b, PAL["skin_l"], 6, seed + "b", 2) + ticks(b, .09, 10, 1.6, math.pi / 3, PAL["skin_d"], .8, seed + "t")
    if sore: o += "".join(shape(blob(x, y, r, r * .8, .1, 9, seed + f"u{i}"), PAL["ox_l"], 3.6, seed + f"us{i}", 1) for i, (x, y, r) in enumerate([(-40, -40, 34), (50, 10, 26), (-10, 70, 22)]))
    return o + sparkle(-100, -130, 18)
def stink(seed="stink"):
    return "".join(ink([(x, 0), (x + 24, -40), (x - 10, -80), (x + 22, -130)], w=7, col="#8cb04a", seed=seed + str(i), ti=.2, to=.4, pv=.3, wob=.5) for i, x in enumerate((-50, 0, 50)))
def heartbeat_bubble(seed="hb"): return ""

# ---------------- sets ----------------
W_, H_ = 2000, 2000
def room(name, wall, wall_d, floor, floor_d, deco, light=True):
    seed = f"set-{name}"; back = fill(rc(0, 0, W_, 1340), wall, 0, seed + "w") + fill([(0, 1340), (W_, 1340), (W_, H_), (0, H_)], floor, 0, seed + "f")
    back += fill([(0, 1340), (W_, 1340), (W_, 1500), (0, 1500)], floor_d, 0, seed + "fs", op=.6) + ink([(0, 1340), (W_, 1340)], w=5, seed=seed + "hz", ti=0, to=0)
    back += fill([(1300, 0), (W_, 0), (W_, 1340), (700, 1340)], wall_d, 0, seed + "shade", op=.55)
    back += ticks([(0, 1500), (W_, 1500), (W_, H_), (0, H_)], .004, 14, 1.6, math.pi / 2.4, FINE, .5, seed + "ft")
    back += deco(seed)
    lt = fill([(160, 0), (460, 0), (1200, 1340), (760, 1340)], "#fff3c0", 0, seed + "lt", op=.22) if light else ""
    return dict(W=W_, H=H_, back=back, light=lt, fore=fill(rc(-20, 1860, W_, H_ + 20), floor_d, 0, seed + "fg", op=.0))
def deco_lab(sd):
    o = shape(rc(120, 540, 640, 620), PAL["gold_d"], 5, sd + "sh1", 2) + shape(rc(120, 860, 640, 940), PAL["gold_d"], 5, sd + "sh2", 2)
    for i, (x, y, c) in enumerate([(160, 540, "#9bd04a"), (260, 540, PAL["ox_l"]), (360, 540, PAL["cob_l"]), (160, 860, PAL["gold_l"]), (300, 860, "#9bd04a"), (480, 860, PAL["ox_l"])]):
        o += shape([(x, y - 150), (x + 70, y - 150), (x + 90, y), (x - 20, y)], c, 4, sd + f"jar{i}", 1) + sparkle(x + 14, y - 110, 12)
    o += shape(rc(1180, 1000, 1900, 1340), PAL["cream_d"], 5, sd + "bench", 2) + shape(rc(1180, 980, 1900, 1030), PAL["cob_d"], 5, sd + "top", 1)
    o += g(microscope(sd + "mic"), 1500, 800, .8) + "".join(g(glass(.6, seed=sd + f"bk{i}"), 1760 + i * 0, 880, .35) for i in range(1))
    o += shape(rc(1100, 300, 1700, 640), PAL["sky_l"], 6, sd + "win", 2) + ink([(1400, 300), (1400, 640)], w=5, seed=sd + "wm") + ink([(1100, 470), (1700, 470)], w=5, seed=sd + "wm2")
    o += bricks_(0, 0, 2000, 1340, sd)
    return o
def bricks_(x0, y0, x1, y1, sd):
    return ticks([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], .0035, 16, 1.6, 0, FINE, .35, sd + "bk")
def deco_hall(sd):
    o = shape(rc(700, 220, 1300, 780), PAL["cream_l"], 6, sd + "scr", 2) + "".join(ink([(760, 300 + i * 70), (1240 - i * 90, 300 + i * 70)], w=6, col=PAL["cob_d"], seed=sd + f"tx{i}", ti=.1, to=.2) for i in range(5))
    o += shape(rc(1500, 960, 1760, 1340), PAL["gold_d"], 6, sd + "pod", 2) + shape(rc(1470, 930, 1790, 980), PAL["gold"], 5, sd + "pt", 1)
    for i in range(4): o += shape(rc(80 + i * 150, 1200 - (i % 2) * 30, 200 + i * 150, 1340), PAL["ox_d"], 4.6, sd + f"ch{i}", 1)
    o += shape([(0, 0), (260, 0), (200, 1340), (0, 1340)], PAL["ox"], 4.4, sd + "cur1", 2) + shape([(1760, 0), (2000, 0), (2000, 1340), (1820, 1340)], PAL["ox"], 4.4, sd + "cur2", 2)
    o += ticks([(0, 0), (260, 0), (200, 1340), (0, 1340)], .02, 40, 2, math.pi / 2, PAL["ox_d"], .6, sd + "cft")
    return o + bricks_(0, 0, 2000, 1340, sd)
def deco_home(sd):
    o = shape(rc(1160, 180, 1740, 760), PAL["cob_d"], 7, sd + "win", 2) + shape(blob(1560, 360, 80, 80, 0, 18, sd + "moon"), PAL["cream_l"], 4, sd + "ms", 1) + sparkle(1530, 330, 20)
    o += "".join(sparkle(1250 + i * 130, 560 - (i % 2) * 120, 10) for i in range(4))
    o += ink([(1450, 180), (1450, 760)], w=6, seed=sd + "wm") + ink([(1160, 470), (1740, 470)], w=6, seed=sd + "wm2")
    o += shape([(120, 1010), (1060, 1010), (1060, 1340), (120, 1340)], PAL["gold_d"], 6, sd + "bed", 2) + shape([(140, 880), (420, 880), (420, 1010), (140, 1010)], PAL["cream_l"], 5, sd + "pil", 1)
    o += shape([(420, 1000), (1060, 1000), (1060, 1260), (420, 1260)], PAL["cob"], 5, sd + "bl", 2) + ticks([(420, 1000), (1060, 1000), (1060, 1260), (420, 1260)], .01, 16, 2, math.pi / 3, PAL["cob_d"], .7, sd + "bt")
    o += shape(rc(1380, 1180, 1500, 1340), PAL["ox_d"], 5, sd + "tb", 1) + g(glass(.5, "#cfe6f0", sd + "wg"), 1440, 1130, .4)
    return o + bricks_(0, 0, 2000, 1340, sd)
def deco_stomach(sd):
    o = ""
    for i in range(14): o += ink([(100 + i * 140, 0), (60 + i * 140, 500), (140 + i * 140, 1000), (70 + i * 140, 1500), (110 + i * 140, 1900)], w=5, col=PAL["ox"], op=.5, seed=sd + f"v{i}", ti=0, to=0, pv=.2, wob=.8)
    for i in range(10): o += shape(blob(150 + (i * 311) % 1800, 200 + (i * 477) % 1500, 90, 60, .1, 10, sd + f"bl{i}"), PAL["skin_l"], 3, sd + f"bs{i}", 1)
    return o
def SET_lab(): return room("lab", PAL["sky"], PAL["cob_l"], PAL["cream"], PAL["cream_d"], deco_lab)
def SET_hall(): return room("hall", PAL["gold_l"], PAL["gold"], PAL["ox_l"], PAL["ox_d"], deco_hall)
def SET_home(): return room("home", PAL["cob"], PAL["cob_d"], PAL["cob_d"], "#0e3a40", deco_home, False)
def SET_stom(): return room("stom", PAL["ox_l"], PAL["ox"], PAL["ox_l"], PAL["ox"], deco_stomach, False)
SETS = {"lab": SET_lab, "hall": SET_hall, "home": SET_home, "stomach": SET_stom}
