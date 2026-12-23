"""(2026-12-23 remake as Fleming penicillin cast; docstring of the Snow original follows) Cast, sets and props for the 1854 Broad Street pump inked cartoon (Lantern Tales). Original cast: Dr. John Snow (tall gaunt caricature, stovepipe hat, long sideburns), Alderman Bumble (round, huge walrus moustache, bowler hat, brass-button waistcoat) and Tuppence (small pump boy in a flat cap). Palette: plum + mustard + sage on salmon skin."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "inked_kit"))
from parts import *
import parts as _parts, ink as _ink
PAL.update({"cob": "#5b3a8c", "cob_d": "#35205a", "cob_l": "#9a7bc9", "skin": "#f0847c", "skin_d": "#c05560", "skin_l": "#f9b2a0",
            "gold": "#e0b020", "gold_d": "#8f6a12", "gold_l": "#f4d870", "ox": "#a8442e", "ox_d": "#5e2216", "ox_l": "#d2705a",
            "cream": "#f2e8d4", "cream_d": "#b3a6c4", "cream_l": "#fff9ea", "sky": "#d7cce8", "sky_l": "#ece6f4", "sage": "#7fb59a", "sage_d": "#3f7a62"})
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
 "doc": dict(head=sc(BASE, .66, 1.18), ex=62, ey=-30, nose=(0, 38, 36, 70), earS=1.1, w=.8, coat=PAL["cob_d"], coat_d="#1e1038", shirt=PAL["cream_l"], pants=PAL["cob_d"], pants2="#1e1038", legw=.74),
 "prof": dict(head=sc(BASE, 1.14, .88), ex=56, ey=-20, nose=(0, 34, 58, 48), earS=.8, w=1.2, coat=PAL["gold"], coat_d=PAL["gold_d"], shirt=PAL["cream"], pants=PAL["ox_d"], pants2="#3a140c", legw=1.25),
 "boy": dict(head=sc(BASE, .9, .86), ex=56, ey=-18, nose=(0, 30, 34, 36), earS=1.5, w=.7, coat=PAL["sage"], coat_d=PAL["sage_d"], shirt=PAL["cream"], pants=PAL["ox"], pants2=PAL["ox_d"], legw=.7),
}
EXPR = {"neutral": ("normal", "normal", 0, "line"), "blink": ("blink", "normal", 0, "line"), "anger": ("angry", "angry", 26, "clench"),
        "joy": ("happy", "smug", 34, "grin"), "smug": ("smug", "smug", 0, "smirk"), "shock": ("shock", "shock", 80, "O"),
        "fear": ("fear", "sad", 30, "fear"), "sad": ("sad", "sad", 12, "line"), "sick": ("sad", "sad", 20, "fear")}

def hair_doc(seed):  # Snow: stovepipe hat, long sideburns
    o = []
    for sx in (-1, 1):
        o.append(fill([(sx * 96, -40), (sx * 120, 40), (sx * 108, 150), (sx * 90, 70)], INK, .6, seed + f"sb{sx}"))
    o.append(shape([(-130, -170), (130, -170), (214, -196), (170, -226), (-170, -226), (-214, -196)], PAL["cob_d"], 4.4, seed + "br", 2))
    o.append(shape([(-100, -222), (100, -222), (112, -520), (-112, -520)], PAL["cob_d"], 4.6, seed + "tp", 2))
    o.append(fill([(-100, -250), (100, -250), (102, -300), (-102, -300)], PAL["gold"], .6, seed + "bd"))
    o.append(ink([(-70, -240), (-76, -490)], w=5, col=PAL["cob_l"], op=.7, seed=seed + "hl", ti=.2, to=.3)); o.append(sparkle(-70, -420, 14))
    return "".join(o)
def hair_prof(seed):  # Bumble: ginger side curls, bowler hat
    o = []
    for sx in (-1, 1):
        for i in range(4): o.append(shape(blob(sx * (190 + i * 6), -90 + i * 46, 30, 26, .1, 9, seed + f"cu{sx}{i}"), PAL["ox_l"], 3.2, seed + f"cs{sx}{i}", 1))
    o.append(shape([(-270, -176), (270, -176), (300, -150), (230, -134), (-230, -134), (-300, -150)], PAL["ox_d"], 4.4, seed + "br", 2))
    o.append(shape([(-190, -170), (-200, -270), (-110, -350), (0, -372), (110, -350), (200, -270), (190, -170)], PAL["ox_d"], 4.6, seed + "dm", 2))
    o.append(fill([(-190, -190), (190, -190), (194, -222), (-194, -222)], PAL["gold"], .6, seed + "bn"))
    o.append(sparkle(-100, -310, 16))
    return "".join(o)
def hair_boy(seed):  # Tuppence: flat cap + freckles
    o = []
    o.append(shape([(-190, -150), (-180, -240), (-90, -300), (60, -300), (170, -250), (200, -160), (330, -150), (330, -120), (150, -110), (-150, -120)], PAL["cob"], 4.4, seed + "cap", 2))
    o.append(ink([(-150, -230), (0, -280), (140, -240)], w=3, col=PAL["cob_l"], seed=seed + "ch", ti=.2, to=.3))
    for i, (x, y) in enumerate([(-60, 50), (-30, 66), (0, 52), (34, 68), (62, 50), (-84, 70), (84, 70)]): o.append(fill(blob(x, y, 5, 4, 0, 6, seed + f"fr{i}"), PAL["skin_d"], .5, seed + f"ff{i}"))
    return "".join(o)
def head(who, expr="neutral", look=(0.25, 0.0), lvl=0):
    S_ = SPEC[who]; seed = f"snw-{who}-h"; em, bm, jaw, mm = EXPR[expr]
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
    o.append(sparkle(-ex - 18, ey - 20, 12))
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
    elif who == "boy": o.append(hair_boy(seed + "hr"))
    else:
        o.append(hair_prof(seed + "hr"))
        o.append(shape([(-170, 66), (-60, 56), (0, 70), (60, 56), (170, 66), (150, 118), (70, 100), (0, 96), (-70, 100), (-150, 118)], PAL["cream_l"], 4.2, seed + "mst", 2))
    if expr in ("fear", "sick"):
        for i, (x, y) in enumerate([(-wx * .8, -60), (wx * .85, -90), (wx * .9, -10)]):
            o.append(shape([(x, y - 16), (x + 9, y + 4), (x, y + 12), (x - 9, y + 4)], PAL["sky_l"], 2.4, seed + f"sw{i}", 1))
    if expr == "sick":  # green cheeks
        for sx in (-1, 1): o.append(fill(blob(sx * (ex + 20), 70, 40, 24, .1, 10, seed + f"gr{sx}"), "#9bc24a", .5, seed + f"grf{sx}", op=.6))
    return "".join(o)

def torso(who):
    S_ = SPEC[who]; w = S_["w"]; seed = f"snw-{who}-t"; o = []
    vest = [(x * w, y) for x, y in [(-98, 6), (-30, 80), (0, 170), (30, 80), (98, 6), (150, 80), (190, 220), (196, 330), (160, 420), (0, 446), (-160, 420), (-196, 330), (-190, 220), (-150, 80)]]
    shirt = [(x * w, y) for x, y in [(-100, -6), (100, -6), (130, 60), (0, 120), (-130, 60)]]
    o.append(shape(shirt, S_["shirt"], 4, seed + "sh", 1))
    if who == "doc":  # long white lab coat with lapels, pocket and pen
        coat = [(-96 * w, 4), (-24, 90), (0, 150), (24, 90), (96 * w, 4), (150 * w, 80), (196 * w, 240), (210 * w, 460), (0, 480), (-210 * w, 460), (-196 * w, 240), (-150 * w, 80)]
        o.append(lit_shape(coat, S_["coat"], S_["coat_d"], (40, -40), (260, 380), (300, 100), 4.6, seed + "c", None, 3, ticks(coat, .08, 9, 1.4, math.pi / 2, FINE, .5, seed + "ct")))
        o.append(ink([(0, 150), (2, 300), (0, 470)], w=3, seed=seed + "pl"))
        o.append(shape([(70 * w, 250), (140 * w, 244), (144 * w, 316), (74 * w, 322)], S_["coat_d"], 3, seed + "pk", 1)); o.append(ink([(100 * w, 244), (104 * w, 210)], w=6, col=PAL["ox"], seed=seed + "pen", ti=0, to=.2))
        o.append(shape([(-60, 20), (-12, 40), (-40, 110)], PAL["cream_l"], 3, seed + "l1", 1)); o.append(shape([(60, 20), (12, 40), (40, 110)], PAL["cream"], 3, seed + "l2", 1))
        o.append(shape([(-60, 40), (-6, 62), (-60, 90)], PAL["ox"], 3.4, seed + "bw1", 1)); o.append(shape([(60, 40), (6, 62), (60, 90)], PAL["ox_d"], 3.4, seed + "bw2", 1)); o.append(shape(blob(0, 62, 11, 13, .05, 8, seed + "tie"), PAL["ox"], 3, seed + "tieS", 1))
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
    S_ = SPEC[who]; seed = f"snw-{who}-l"; o = []; lw = S_["legw"]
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
    wd = 74 if who == "doc" else (84 if who == "boy" else 100)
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
    arms = POSES[pose]; A = [arm(who, 1, seed=f"snw{who}aR", **arms["r"]), arm(who, -1, seed=f"snw{who}aL", **arms["l"])]
    return legs(who) + ("" if front else "".join(A)) + torso(who), ("".join(A) if front else "")
def body_f(pose="hang", front=False, who="doc"): return _body(who, pose, front)
def head_f(e, lk, lvl, who="doc"): return head(who, e, lk, lvl)
def body_c(pose="hang"): return _body("prof", pose, False)[0] + _body("prof", pose, False)[1]
def head_c(e, lk, lvl): return head("prof", e, lk, lvl)

# ---------------- props ----------------
def glass(fill_frac=.8, col="#9bb35a", seed="glass"):
    body = [(-60, -80), (60, -80), (50, 90), (-50, 90)]; o = ""
    liq = [(-57, -80 + (1 - fill_frac) * 170), (57, -80 + (1 - fill_frac) * 170), (49, 88), (-49, 88)]
    o += fill(liq, col, .6, seed + "l", op=.9) if fill_frac > 0 else ""
    o += outline(body, 5, seed + "o") + ink([(-44, -66), (-38, 60)], w=3.4, col="#ffffff", op=.7, seed=seed + "gl", ti=.3, to=.3) + sparkle(-34, -50, 14)
    return o
def germ(seed="germ", s=1.0):
    pts = [(-60 + i * 12, 22 * math.sin(i * 0.9 + 0.3)) for i in range(11)]
    o = ink(pts, w=15 * s, col=INK, seed=seed + "o", ti=.1, to=.1, pv=0, wob=.1) + ink(pts, w=8 * s, col="#9bd04a", seed=seed + "i", ti=.1, to=.1, pv=0, wob=.1)
    o += shape(blob(-66, 0, 7, 7, 0, 8, seed + "e1"), INK, 2, seed + "e1s", 1)
    return o
def pump(handle=True, seed="pump"):
    o = shape([(-60, 300), (60, 300), (70, 340), (-70, 340)], PAL["cream_d"], 4.6, seed + "ba", 1)
    o += shape([(-44, -60), (44, -60), (56, 300), (-56, 300)], PAL["sage_d"], 5, seed + "bd", 2) + ticks([(-44, -60), (44, -60), (56, 300), (-56, 300)], .05, 10, 1.6, math.pi / 2, PAL["cob_d"], .6, seed + "bt")
    o += shape([(-70, -110), (70, -110), (60, -60), (-60, -60)], PAL["gold_d"], 4.6, seed + "cp", 1)
    o += shape([(40, 70), (150, 80), (150, 112), (40, 106)], PAL["sage_d"], 4.4, seed + "sp", 1)
    if handle:
        o += ink([(0, -90), (-120, -170), (-250, -150)], w=18, col=INK, seed=seed + "h0", ti=.1, to=.1, pv=0) + ink([(0, -90), (-120, -170), (-250, -150)], w=10, col=PAL["ox_l"], seed=seed + "h1", ti=.1, to=.1, pv=0)
        o += shape(blob(-256, -148, 20, 20, 0, 10, seed + "kn"), PAL["gold"], 4, seed + "ks", 1)
    return o + sparkle(-24, 20, 14)
def handle_prop(seed="hnd"):
    return ink([(0, 0), (120, -60), (250, -40)], w=22, col=INK, seed=seed + "o", ti=.1, to=.1, pv=0) + ink([(0, 0), (120, -60), (250, -40)], w=13, col=PAL["ox_l"], seed=seed + "i", ti=.1, to=.1, pv=0) + shape(blob(256, -38, 24, 24, 0, 10, seed + "k"), PAL["gold"], 4, seed + "ks", 1) + sparkle(120, -64, 12)
def bars(seed="bars", n=7):
    return "".join(shape([(i * 22 - 6, -34 - (i % 3) * 14), (i * 22 + 6, -34 - (i % 3) * 14), (i * 22 + 6, 14), (i * 22 - 6, 14)], INK, 2, seed + str(i), 1) for i in range(n))
def mapp(nbars=0, seed="map"):
    o = shape([(-300, -230), (300, -240), (310, 230), (-290, 240)], PAL["cream"], 6, seed + "p", 2) + ticks([(-300, -230), (300, -240), (310, 230), (-290, 240)], .03, 14, 1.8, math.pi / 4, PAL["gold_d"], .6, seed + "pt")
    for i, pts in enumerate([[(-280, -90), (-100, -110), (60, -80), (280, -100)], [(-270, 70), (-60, 50), (120, 80), (290, 60)], [(-160, -220), (-140, 0), (-170, 230)], [(60, -230), (40, 0), (70, 230)], [(-10, -200), (-10, 200)]]):
        o += ink(pts, w=16, col=PAL["cream_d"], seed=seed + f"st{i}", ti=0, to=0, pv=0, wob=.3)
    o += shape([(-30, -20), (30, -20), (30, 30), (-30, 30)], PAL["sage_d"], 4, seed + "pm", 1)
    rr = [(-60, -50), (-10, -60), (40, -40), (-40, 10), (0, 60), (30, 20), (-70, 40), (70, 0), (-20, -100), (50, -90), (10, 100), (-90, -10)]
    for i in range(min(nbars, len(rr))): o += g(bars(seed + f"b{i}", 1), rr[i][0], rr[i][1], 1.0)
    return o + sparkle(-250, -190, 18)
def smell(seed="smell"):  # green miasma cloud
    c = "".join(shape(blob(x, y, rx, ry, .03, 14, seed + str(i)), "#a9c98a", 4, seed + f"s{i}", 1) for i, (x, y, rx, ry) in enumerate([(-80, 10, 90, 60), (40, -30, 100, 70), (120, 20, 80, 56), (0, 50, 130, 50)]))
    return c + "".join(ink([(x, 80), (x + 20, 40), (x - 10, 0)], w=6, col="#6f9a50", seed=seed + f"w{x}", ti=.2, to=.4) for x in (-60, 0, 60))
def bucket(seed="bkt"):
    return shape([(-60, -50), (60, -50), (46, 70), (-46, 70)], PAL["gold_d"], 5, seed + "b", 2) + shape([(-60, -50), (60, -50), (56, -36), (-56, -36)], PAL["cream_d"], 3, seed + "w", 1) + ink([(-60, -50), (0, -130), (60, -50)], w=5, seed=seed + "hd", ti=0, to=0, pv=0)
def drip(seed="drip"):
    return "".join(shape([(x, y - 22), (x + 10, y + 6), (x, y + 16), (x - 10, y + 6)], PAL["sage"], 3, seed + str(i), 1) for i, (x, y) in enumerate([(0, 0), (6, 70), (-4, 140)]))
def sewer_pipe(seed="pipe"):
    return shape([(-400, -40), (300, -40), (300, 40), (-400, 40)], PAL["cream_d"], 5, seed + "p", 2) + shape([(280, -50), (330, -50), (330, 50), (280, 50)], PAL["gold_d"], 4.4, seed + "c", 1) + ticks([(-400, -40), (300, -40), (300, 40), (-400, 40)], .05, 10, 1.6, 0, PAL["cob_d"], .6, seed + "t")

# ---------------- sets ----------------
W_, H_ = 2000, 2000
def rc(x0, y0, x1, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
def room(name, wall, wall_d, floor, floor_d, deco, light=True):
    seed = f"set-{name}"; back = fill(rc(0, 0, W_, 1340), wall, 0, seed + "w") + fill([(0, 1340), (W_, 1340), (W_, H_), (0, H_)], floor, 0, seed + "f")
    back += fill([(0, 1340), (W_, 1340), (W_, 1500), (0, 1500)], floor_d, 0, seed + "fs", op=.6) + ink([(0, 1340), (W_, 1340)], w=5, seed=seed + "hz", ti=0, to=0)
    back += fill([(1300, 0), (W_, 0), (W_, 1340), (700, 1340)], wall_d, 0, seed + "shade", op=.55)
    back += ticks([(0, 1500), (W_, 1500), (W_, H_), (0, H_)], .004, 14, 1.6, math.pi / 2.4, FINE, .5, seed + "ft")
    back += deco(seed)
    lt = fill([(160, 0), (460, 0), (1200, 1340), (760, 1340)], "#fff3c0", 0, seed + "lt", op=.2) if light else ""
    return dict(W=W_, H=H_, back=back, light=lt, fore=fill(rc(-20, 1860, W_, H_ + 20), floor_d, 0, seed + "fg", op=.0))
def bricks_(x0, y0, x1, y1, sd, col=None):
    return ticks([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], .0035, 16, 1.6, 0, col or FINE, .35, sd + "bk")
def house(x, w, top, sd, i, col, win=3):
    o = shape(rc(x, top, x + w, 1340), col, 5, sd + f"h{i}", 2) + ticks(rc(x, top, x + w, 1340), .01, 12, 1.6, math.pi / 2, PAL["cob_d"], .5, sd + f"ht{i}")
    o += shape([(x - 20, top), (x + w / 2, top - 120), (x + w + 20, top)], PAL["ox_d"], 4.6, sd + f"rf{i}", 2)
    for j in range(win):
        for k in range(2):
            wx = x + 40 + j * (w - 80) / max(win, 1); wy = top + 60 + k * 300
            o += shape(rc(wx, wy, wx + 70, wy + 130), PAL["gold_l"] if (i + j + k) % 3 == 0 else PAL["cream_d"], 4, sd + f"w{i}{j}{k}", 1) + ink([(wx + 35, wy), (wx + 35, wy + 130)], w=3, seed=sd + f"wm{i}{j}{k}")
    return o
def deco_street(sd):
    o = ""
    for i, (x, w, top, c) in enumerate([(-40, 520, 380, PAL["ox_l"]), (500, 480, 260, PAL["cream"]), (980, 520, 420, PAL["gold_l"]), (1500, 560, 300, PAL["cob_l"])]): o += house(x, w, top, sd, i, c)
    o += shape(rc(1010, 640, 1040, 1340), INK, 4, sd + "lp", 1) + shape([(970, 600), (1080, 600), (1060, 680), (990, 680)], PAL["gold_l"], 4.6, sd + "lamp", 1) + sparkle(1000, 630, 16)
    o += ticks(rc(0, 1340, W_, 1500), .01, 14, 1.8, 0, PAL["cob_d"], .6, sd + "cob")
    return o
def deco_study(sd):
    o = shape(rc(120, 360, 760, 1000), PAL["cob_d"], 6, sd + "shf", 2)
    for r in range(3):
        o += shape(rc(150, 400 + r * 200, 730, 410 + r * 200), PAL["gold_d"], 4, sd + f"sh{r}", 1)
        for i in range(7): o += shape(rc(160 + i * 80, 280 + r * 200 + (i % 2) * 20, 215 + i * 80, 400 + r * 200), [PAL["ox"], PAL["gold"], PAL["sage"], PAL["cob_l"]][(i + r) % 4], 3.6, sd + f"bk{r}{i}", 1)
    o += shape(rc(1180, 260, 1760, 780), PAL["sky_l"], 7, sd + "win", 2) + ink([(1470, 260), (1470, 780)], w=6, seed=sd + "wm") + ink([(1180, 520), (1760, 520)], w=6, seed=sd + "wm2")
    o += shape(rc(1000, 1060, 1900, 1340), PAL["ox_d"], 5, sd + "desk", 2) + shape(rc(980, 1030, 1920, 1080), PAL["ox"], 5, sd + "dt", 1)
    o += shape([(1700, 880), (1740, 880), (1760, 1030), (1680, 1030)], PAL["gold"], 4, sd + "lmp", 1) + sparkle(1710, 900, 14)
    return o + bricks_(0, 0, 2000, 1340, sd)
def deco_board(sd):
    o = shape(rc(700, 220, 1300, 700), PAL["cream_l"], 6, sd + "pic", 2) + shape(blob(1000, 440, 150, 170, 0, 20, sd + "pf"), PAL["ox_l"], 5, sd + "pf2", 1)
    o += shape(rc(380, 1080, 1620, 1180), PAL["ox_d"], 6, sd + "tb", 2) + shape(rc(380, 1060, 1620, 1100), PAL["ox"], 5, sd + "tt", 1)
    o += shape([(0, 0), (260, 0), (200, 1340), (0, 1340)], PAL["cob"], 4.4, sd + "cur1", 2) + shape([(1760, 0), (2000, 0), (2000, 1340), (1820, 1340)], PAL["cob"], 4.4, sd + "cur2", 2)
    o += ticks([(0, 0), (260, 0), (200, 1340), (0, 1340)], .02, 40, 2, math.pi / 2, PAL["cob_d"], .6, sd + "cft")
    return o + bricks_(0, 0, 2000, 1340, sd)
def deco_sewer(sd):
    o = ""
    for i in range(9): o += shape(rc(60 + i * 220, 200 + (i % 3) * 330, 250 + i * 220, 480 + (i % 3) * 330), PAL["cob"] if i % 2 else PAL["cob_d"], 4.4, sd + f"br{i}", 1)
    o += g(sewer_pipe(sd + "sp"), 900, 760, 1.4) + g(drip(sd + "dr"), 1280, 840, 1.0)
    return o + ticks(rc(0, 1340, W_, H_), .004, 14, 1.6, 0, PAL["sage_d"], .5, sd + "sl")

# ===== Fleming remake: palette, cast tweaks, props, sets =====
PAL.update({"cob": "#1f6f78", "cob_d": "#0f3f48", "cob_l": "#6fb8bd", "skin": "#f08a5a", "skin_d": "#c25a3a", "skin_l": "#f8b890", "gold": "#e0a020", "gold_d": "#8f6012", "gold_l": "#f4d070",
            "ox": "#b8452e", "ox_d": "#5e2216", "ox_l": "#d98a6a", "sky": "#cfe6ea", "sky_l": "#e6f3f2", "sage": "#8fb98a", "sage_d": "#3f7a52"})
SPEC["doc"].update(head=sc(BASE, .6, 1.12), coat=PAL["cob_l"], coat_d=PAL["cob"], pants=PAL["cob_d"], pants2="#0a2a30", w=.8, legw=.72)
SPEC["prof"].update(head=sc(BASE, 1.1, 1.0), coat=PAL["ox"], coat_d=PAL["ox_d"], shirt=PAL["cream"], pants=PAL["cob_d"], pants2="#0a2a30", w=1.2, legw=1.2)
SPEC["boy"].update(head=sc(BASE, 1.0, .88), coat=PAL["cream_l"], coat_d=PAL["cream_d"], shirt=PAL["cream"], pants=PAL["ox_d"], pants2="#3a140c", w=1.1, legw=.9, ex=58, nose=(0, 28, 40, 34))
def hair_doc(seed):  # Fleming: swept silver hair, no hat
    o = []
    o.append(shape([(-120, -150), (-150, -230), (-60, -300), (60, -310), (150, -250), (130, -150), (60, -200), (-40, -190)], "#d9d9d9", 4.4, seed + "hr", 2))
    o.append(ink([(-100, -240), (0, -290), (110, -260)], w=3, col="#ffffff", seed=seed + "hl", ti=.2, to=.3)); o.append(sparkle(-40, -270, 12))
    return "".join(o)
def hair_prof(seed):  # Professor Gloom: bald, white tufts, monocle
    o = []
    for sx in (-1, 1):
        for i in range(4): o.append(shape(blob(sx * (200 + i * 4), -60 + i * 40, 30, 22, .1, 9, seed + f"tu{sx}{i}"), "#f4f4f4", 3.2, seed + f"ts{sx}{i}", 1))
    o.append(shape([(-60, -190), (60, -190), (50, -210), (-50, -210)], PAL["skin_l"], 2.4, seed + "gl", 1)); o.append(sparkle(-70, -150, 14))
    o.append(shape(blob(60, -20, 54, 54, .02, 16, seed + "mo"), PAL["sky_l"], 3.4, seed + "mo2", 1)); o.append(ink([(100, 20), (150, 150), (140, 260)], w=2.4, seed=seed + "mc", ti=.2, to=.2))
    return "".join(o)
def hair_boy(seed):  # Mrs Mopp: spotted headscarf + knot, rosy cheeks
    o = []
    o.append(shape([(-200, -90), (-190, -200), (-90, -280), (60, -285), (170, -230), (205, -100), (120, -150), (-110, -150)], PAL["gold"], 4.4, seed + "sc", 2))
    for i, (x, y) in enumerate([(-120, -190), (-40, -240), (50, -250), (120, -200), (-150, -130), (160, -130), (0, -190)]): o.append(fill(blob(x, y, 11, 11, 0, 7, seed + f"sp{i}"), PAL["ox"], .5, seed + f"sf{i}"))
    o.append(shape([(170, -170), (260, -230), (250, -150), (270, -90), (180, -130)], PAL["gold"], 4, seed + "kn", 2))
    for sx in (-1, 1): o.append(fill(blob(sx * 100, 62, 36, 22, .1, 10, seed + f"rc{sx}"), PAL["skin_l"], .5, seed + f"rf{sx}", op=.8))
    return "".join(o)
def dish(mould=1.0, clear=1.0, seed="dish", r=150):
    o = shape(blob(0, 0, r + 16, r + 16, .015, 26, seed + "rim"), PAL["cream_l"], 5, seed + "rim2", 1)
    o += fill(blob(0, 0, r, r, .015, 26, seed + "ag"), "#efdca0", 0, seed + "agf")
    mx, my = 46, -22; zr = 22 + 76 * clear; rg = np.random.default_rng(5)
    for i in range(90):
        a = rg.uniform(0, 6.28); d = r * .88 * math.sqrt(rg.uniform()); x, y = d * math.cos(a), d * math.sin(a)
        if math.hypot(x - mx, y - my) > zr * (1 if mould > 0 else 0): o += fill(blob(x, y, 8, 7, 0, 6, seed + f"c{i}"), PAL["gold"], .5, seed + f"cf{i}")
    if mould > 0:
        o += shape(blob(mx, my, 26 * mould + 2, 22 * mould + 2, .14, 14, seed + "m"), "#4f9a56", 3.8, seed + "ms", 1)
        o += "".join(fill(blob(mx + 9 * mould * math.cos(i * 2.1), my + 8 * mould * math.sin(i * 2.1), 5 * mould + 1, 5 * mould + 1, 0, 6, seed + f"md{i}"), "#d8f0d0", .5, seed + f"mf{i}") for i in range(5))
        if clear > .05: o += ink([(mx - zr, my), (mx, my - zr), (mx + zr, my), (mx, my + zr), (mx - zr, my)], w=3, col=PAL["gold_d"], seed=seed + "zr", ti=0, to=0, pv=0, wob=.3, op=.5)
    return o + sparkle(-90, -80, 16)
def suitcase(seed="case"):
    return shape([(-100, -60), (100, -60), (100, 70), (-100, 70)], PAL["ox"], 5, seed + "b", 2) + ink([(-40, -60), (-40, -100), (40, -100), (40, -60)], w=8, col=INK, seed=seed + "h", ti=0, to=0, pv=0) + shape([(-70, -60), (-50, -60), (-50, 70), (-70, 70)], PAL["gold"], 3, seed + "s1", 1) + shape([(50, -60), (70, -60), (70, 70), (50, 70)], PAL["gold"], 3, seed + "s2", 1) + sparkle(-80, -40, 12)
def calendar(n=14, seed="cal"):
    o = shape([(-110, -130), (110, -130), (110, 130), (-110, 130)], PAL["cream_l"], 5, seed + "p", 2) + shape([(-110, -130), (110, -130), (110, -80), (-110, -80)], PAL["ox"], 4, seed + "h", 1)
    for i in range(28):
        x, y = -85 + (i % 7) * 28, -55 + (i // 7) * 42; o += shape([(x, y), (x + 22, y), (x + 22, y + 32), (x, y + 32)], PAL["cream"], 2.4, seed + f"d{i}", 1)
        if i < n: o += ink([(x + 2, y + 2), (x + 20, y + 30)], w=4, col=PAL["ox_d"], seed=seed + f"x{i}", ti=.1, to=.1) + ink([(x + 20, y + 2), (x + 2, y + 30)], w=4, col=PAL["ox_d"], seed=seed + f"y{i}", ti=.1, to=.1)
    return o
def flask(seed="fl", fillc="#d8a020"):
    body = [(-30, -150), (30, -150), (36, -60), (110, 90), (110, 130), (-110, 130), (-110, 90), (-36, -60)]
    liq = [(-86, 20), (86, 20), (110, 90), (110, 130), (-110, 130), (-110, 90)]
    return fill(liq, fillc, .6, seed + "l", op=.9) + outline(body, 5, seed + "o") + shape([(-34, -165), (34, -165), (34, -145), (-34, -145)], PAL["cream_d"], 3.6, seed + "c", 1) + shape([(-60, 50), (60, 50), (60, 100), (-60, 100)], PAL["cream_l"], 3, seed + "lb", 1) + ink([(-40, 75), (40, 75)], w=6, seed=seed + "lt", ti=.1, to=.1) + ink([(-60, -20), (-86, 90)], w=3.4, col="#ffffff", op=.7, seed=seed + "gl", ti=.3, to=.3) + sparkle(-70, 60, 14)
def medal(seed="med"):
    return shape([(-24, -150), (-6, -150), (14, -30), (-8, -30)], PAL["cob"], 3.6, seed + "r1", 1) + shape([(24, -150), (6, -150), (-14, -30), (8, -30)], PAL["ox"], 3.6, seed + "r2", 1) + shape(blob(0, 20, 70, 70, .02, 20, seed + "d"), PAL["gold"], 5, seed + "d2", 1) + shape(blob(0, 20, 48, 48, .02, 18, seed + "i"), PAL["gold_l"], 3, seed + "i2", 1) + sparkle(-30, -4, 18)
def mop(seed="mop"):
    return ink([(0, -200), (0, 140)], w=14, col=INK, seed=seed + "o", ti=.1, to=.1, pv=0) + ink([(0, -200), (0, 140)], w=7, col=PAL["gold_d"], seed=seed + "i", ti=.1, to=.1, pv=0) + shape([(-60, 140), (60, 140), (90, 230), (-90, 230)], PAL["cream_d"], 4.4, seed + "h", 2) + ticks([(-60, 140), (60, 140), (90, 230), (-90, 230)], .08, 10, 1.6, math.pi / 2, FINE, .6, seed + "ht")
def bedp(seed="bed"):
    return shape([(-220, 0), (220, 0), (220, 60), (-220, 60)], PAL["ox_d"], 5, seed + "f", 1) + shape([(-220, -110), (-170, -110), (-170, 60), (-220, 60)], PAL["ox_d"], 5, seed + "hd", 1) + shape([(-170, -70), (210, -70), (210, 0), (-170, 0)], PAL["cob_l"], 5, seed + "bl", 2) + shape([(-160, -110), (-80, -110), (-80, -70), (-160, -70)], PAL["cream_l"], 4, seed + "pl", 1)
def deco_lab(sd):
    o = shape(rc(1180, 240, 1800, 800), PAL["sky_l"], 7, sd + "win", 2) + ink([(1490, 240), (1490, 800)], w=6, seed=sd + "wm") + ink([(1180, 520), (1800, 520)], w=6, seed=sd + "wm2")
    o += g(shape([(0, 0), (60, 0), (60, 200), (0, 200)], PAL["cob_l"], 4, sd + "sk1", 1), 1260, 560, 1.0) + g(shape([(0, 0), (90, 0), (90, 300), (0, 300)], PAL["cob"], 4, sd + "sk2", 1), 1380, 460, 1.0)
    for r in range(2):
        o += shape(rc(120, 360 + r * 280, 880, 380 + r * 280), PAL["gold_d"], 4, sd + f"sh{r}", 1)
        for i in range(8): o += g(flask(sd + f"f{r}{i}", ["#d8a020", "#6fb8bd", "#b8452e", "#8fb98a"][(i + r) % 4]), 190 + i * 90, 300 + r * 280 - 6, .26)
    o += shape(rc(900, 1060, 1960, 1340), PAL["gold_d"], 5, sd + "bn", 2) + shape(rc(880, 1030, 1980, 1080), PAL["gold"], 5, sd + "bt", 1)
    o += ink([(500, 0), (500, 260)], w=5, seed=sd + "lc") + shape([(430, 260), (570, 260), (540, 330), (460, 330)], PAL["gold_l"], 4.6, sd + "lp", 1) + sparkle(470, 290, 14)
    return o + bricks_(0, 0, 2000, 1340, sd)
def deco_beach(sd):
    o = fill(rc(0, 700, W_, 1340), PAL["cob_l"], 0, sd + "sea") + "".join(ink([(x, 760 + (x // 3) % 90), (x + 140, 740 + (x // 3) % 90)], w=5, col="#ffffff", op=.7, seed=sd + f"wv{x}", ti=.3, to=.3) for x in range(40, 1900, 230))
    o += shape(blob(300, 300, 120, 120, .02, 20, sd + "sun"), PAL["gold_l"], 5, sd + "sun2", 1) + sparkle(260, 260, 22)
    o += shape(rc(1300, 820, 1780, 1340), PAL["cream_l"], 5, sd + "hut", 2) + "".join(shape(rc(1300 + i * 96, 820, 1396 + i * 96, 1340), PAL["ox"], 3, sd + f"hs{i}", 1) for i in range(0, 5, 2))
    o += shape([(1260, 820), (1540, 640), (1820, 820)], PAL["gold"], 5, sd + "hr", 2)
    return o + ticks(rc(0, 1340, W_, H_), .004, 14, 1.6, 0, PAL["gold_d"], .5, sd + "sand")
def deco_ward(sd):
    o = shape(rc(940, 220, 1060, 420), PAL["ox"], 5, sd + "cr1", 1) + shape(rc(880, 280, 1120, 360), PAL["ox"], 5, sd + "cr2", 1)
    o += shape(rc(1380, 260, 1860, 760), PAL["sky_l"], 7, sd + "win", 2) + ink([(1620, 260), (1620, 760)], w=6, seed=sd + "wm")
    o += g(bedp(sd + "b1"), 420, 1180, 1.0) + g(bedp(sd + "b2"), 1500, 1180, 1.0)
    o += shape(rc(0, 120, W_, 160), PAL["cob_d"], 4, sd + "rail", 1) + shape([(120, 160), (700, 160), (680, 760), (140, 760)], PAL["cob_l"], 4.4, sd + "cu", 2) + ticks([(120, 160), (700, 160), (680, 760), (140, 760)], .02, 30, 2, math.pi / 2, PAL["cob_d"], .5, sd + "cft")
    return o + bricks_(0, 0, 2000, 1340, sd)
def SET_lab(): return room("lab", "#d8ecea", "#9fcac8", PAL["gold_l"], PAL["gold_d"], deco_lab, True)
def SET_beach(): return room("beach", PAL["sky"], PAL["cob_l"], "#f0d8a0", PAL["gold"], deco_beach, True)
def SET_ward(): return room("ward", PAL["cream"], PAL["cream_d"], PAL["sage"], PAL["sage_d"], deco_ward, False)
SETS = {"lab": SET_lab, "beach": SET_beach, "ward": SET_ward}
