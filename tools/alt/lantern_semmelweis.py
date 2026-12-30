"""Lantern Tales, inked cartoon: 'The Doctor Who Said Wash Your Hands' (Semmelweis 1847). Original caricature cast.
usage: python lantern_semmelweis.py preview | render <worker 0|1> | one <shot n> """
import sys, os, json, math, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "inked_kit"))
import numpy as np, cv2
import ink as I
# ---- locked palette: ward teal / apricot skin / cream / plum / lemon ----
I.PAL.update({"cob": "#2a6f7a", "cob_d": "#17434d", "cob_l": "#5fa3ab", "skin": "#f2a05c", "skin_d": "#c9743a", "skin_l": "#fcc88a",
              "cream": "#f2ead0", "cream_d": "#b9b2cf", "cream_l": "#fff8e2", "ox": "#6b2d5c", "ox_d": "#3f1736", "ox_l": "#9a5a88",
              "gold": "#e8c43c", "gold_d": "#a88a1c", "gold_l": "#f7e48a", "sky": "#bfe0dc", "sky_l": "#e3f2ec"})
from parts import *
from engine import Frame, compose, mat, T, Rd, ease, spring, kick, S as Sc, FW, FH, motion_blur
from finish import finish
P = PAL
VO = json.load(open("/home/claude/work/lantern/vo.json")); SE = VO["sents"]; WORDS = VO["words"]
OUT = "/home/claude/work/lantern/shots"; os.makedirs(OUT, exist_ok=True)

# ------------------------------------------------------------------ heads
HEAD = [(-150, -150), (-70, -182), (60, -186), (150, -152), (184, -84), (196, -30), (214, 34), (200, 92), (218, 140), (190, 190),
        (122, 216), (40, 228), (-40, 226), (-126, 214), (-190, 188), (-218, 138), (-200, 92), (-216, 32), (-194, -32), (-186, -86)]
EXPR = {"neutral": ("normal", "normal", 0, "line"), "blink": ("blink", "normal", 0, "line"), "anger": ("angry", "angry", 26, "clench"),
        "joy": ("happy", "smug", 34, "grin"), "smug": ("smug", "smug", 0, "smirk"), "shock": ("shock", "shock", 80, "O"),
        "fear": ("fear", "sad", 30, "fear"), "sad": ("normal", "sad", 0, "frown"), "talk": ("normal", "normal", 40, "talk")}
CH = {
    "ignaz": dict(sx=.80, sy=1.10, coat=P["ox"], coat_d=P["ox_d"], sw=190, nose=(40, 62), hair="#1c120d", kind="ignaz"),
    "prof": dict(sx=1.14, sy=.96, coat="#2c2a33", coat_d="#16151b", sw=300, nose=(62, 56), hair="#f4f1e6", kind="prof"),
    "kol": dict(sx=.95, sy=1.0, coat="#5b7a46", coat_d="#37502a", sw=220, nose=(40, 40), hair="#6b3a1c", kind="kol"),
    "mum": dict(sx=.92, sy=.98, coat="#e9e2cf", coat_d="#b9b2cf", sw=200, nose=(28, 30), hair="#f4f1e6", kind="mum"),
}
def sc(pts, sx, sy): return [(x * sx, y * sy) for x, y in pts]

def hair_and_beard(c, jaw, seed):
    k = c["kind"]; o = []; hc = c["hair"]; sx, sy = c["sx"], c["sy"]
    if k == "ignaz":  # swept black hair + huge mutton-chop sideburns joined to a barbed moustache
        cap = sc([(-170, -90), (-150, -160), (-60, -205), (60, -208), (150, -165), (176, -88), (130, -118), (60, -150), (-30, -140), (-110, -112)], sx, sy)
        o.append(fill(cap, hc, 1, seed + "hair")); o.append(outline(cap, 3.4, seed + "hairo", 2))
        for i in range(9): o.append(ink([(-120 + i * 28, -150 * sy), (-110 + i * 28, -185 * sy), (-88 + i * 28, -192 * sy)], w=2.6, col=P["cob_l"], op=.5, seed=seed + f"hl{i}", ti=.2, to=.5))
        for s_ in (-1, 1):
            ch = sc([(s_ * 150, -40), (s_ * 205, -20), (s_ * 212, 60), (s_ * 176, 120 + jaw * .6), (s_ * 120, 140 + jaw * .6), (s_ * 100, 90), (s_ * 120, 20)], sx, sy)
            o.append(fill(ch, hc, 1, seed + f"ch{s_}")); o.append(outline(ch, 3.2, seed + f"cho{s_}", 1))
            for i in range(14): o.append(ink([(s_ * (120 + i * 5) * sx, (-10 + i * 9) * sy), (s_ * (150 + i * 4) * sx, (-2 + i * 9) * sy)], w=2, col=P["cob_l"], op=.35, seed=seed + f"cl{s_}{i}", ti=.2, to=.5))
        mo = sc([(-104, 98), (-60, 76), (0, 84), (60, 76), (104, 98), (92, 130), (50, 110), (0, 116), (-50, 110), (-92, 130)], sx, sy)
        mo = [(x, y + jaw * .45) for x, y in mo]
        o.append(fill(mo, hc, 1, seed + "mo")); o.append(outline(mo, 3, seed + "moo", 1))
    elif k == "prof":  # bald, white mutton chops + big white moustache + wisps
        for s_ in (-1, 1):
            ch = sc([(s_ * 170, -30), (s_ * 232, -10), (s_ * 238, 70), (s_ * 196, 150 + jaw * .5), (s_ * 130, 150 + jaw * .5), (s_ * 120, 80), (s_ * 150, 10)], sx, sy)
            o.append(fill(ch, hc, 1, seed + f"ch{s_}")); o.append(outline(ch, 3.4, seed + f"cho{s_}", 1))
            for i in range(10): o.append(fine([(s_ * (150 + i * 8) * sx, (-10 + i * 14) * sy), (s_ * (170 + i * 6) * sx, (6 + i * 14) * sy)], w=1.8, op=.8, seed=seed + f"cl{s_}{i}"))
        mo = sc([(-150, 100), (-90, 70), (0, 86), (90, 70), (150, 100), (140, 150), (92, 120), (0, 128), (-92, 120), (-140, 150)], sx, sy)
        mo = [(x, y + jaw * .45) for x, y in mo]
        o.append(fill(mo, hc, 1, seed + "mo")); o.append(outline(mo, 3.4, seed + "moo", 1))
        for i in range(4): o.append(ink([(-60 + i * 40, -176 * sy), (-50 + i * 40, -214 * sy), (-30 + i * 40, -222 * sy)], w=2.2, seed=seed + f"wisp{i}", ti=.1, to=.7))
    elif k == "kol":  # shaggy brown mop + thin moustache
        cap = sc([(-190, -60), (-170, -150), (-90, -210), (30, -218), (140, -190), (190, -110), (182, -40), (140, -100), (60, -135), (-30, -122), (-110, -90), (-150, -20)], sx, sy)
        o.append(fill(cap, hc, 1, seed + "hair")); o.append(outline(cap, 3.4, seed + "hairo", 2))
        mo = sc([(-70, 100), (0, 88), (70, 100), (50, 112), (0, 104), (-50, 112)], sx, sy)
        o.append(fill([(x, y + jaw * .45) for x, y in mo], hc, 1, seed + "mo"))
    elif k == "mum":  # white cap + bun
        cap = sc([(-196, -20), (-180, -140), (-90, -208), (40, -214), (150, -178), (196, -80), (190, 0), (150, -90), (60, -130), (-40, -122), (-120, -92), (-160, 0)], sx, sy)
        o.append(fill(cap, "#f6f2e4", 1, seed + "cap")); o.append(outline(cap, 3.4, seed + "capo", 2))
        o.append(fine([(-100, -150), (-20, -170), (70, -165)], w=2, seed=seed + "capf"))
        o.append(fill(blob(0, -232, 56, 36, .06, 10, seed + "bun"), P["cream_d"], 1, seed + "bunf")); o.append(outline(blob(0, -232, 56, 36, .06, 10, seed + "bun"), 3, seed + "buno", 1))
        for s_ in (-1, 1): o.append(fill(sc([(s_ * 180, -10), (s_ * 214, 30), (s_ * 196, 100), (s_ * 170, 60)], sx, sy), P["cream_d"], 1, seed + f"curl{s_}"))
    return "".join(o)

def head(who, expr="neutral", look=(0.25, 0.0)):
    c = CH[who]; seed = f"hd-{who}"; em, bm, jaw, mm = EXPR[expr]; sx, sy = c["sx"], c["sy"]; o = []
    outline_pts = jaw_warp(sc(HEAD, sx, sy), 110 * sy, jaw, 230 * sx)
    for s_ in (-1, 1):
        ear = blob(s_ * 205 * sx, 18 * sy, 30, 42, .06, 9, seed + f"ear{s_}")
        o.append(shape(ear, P["skin"] if s_ < 0 else P["skin_d"], 3.6, seed + f"earS{s_}", 1))
    light = [[(-150 * sx, -146 * sy), (-66 * sx, -178 * sy), (-6 * sx, -180 * sy), (-60 * sx, -158 * sy), (-120 * sx, -122 * sy), (-160 * sx, -96 * sy)], [(-60 * sx, -120 * sy), (-20 * sx, -132 * sy), (10 * sx, -130 * sy), (-30 * sx, -118 * sy)]]
    inside = dots([(-170 * sx, -40), (170 * sx, -40), (170 * sx, 120), (-170 * sx, 120)], 0.3, 1.1, P["skin_d"], .9, seed + "pores")
    o.append(lit_shape(outline_pts, P["skin"], P["skin_d"], (30, -260), (170, 240), (300, 0), 4.4, seed, light, 2, inside))
    o.append(brow(-52 * sx, -66 * sy, 56, bm, -1, seed=seed + "bl")); o.append(brow(52 * sx, -66 * sy, 56, bm, 1, seed=seed + "br"))
    for i, yy in enumerate((-118 * sy, -100 * sy)):
        o.append(fine([(-70, yy + 4), (-30, yy - 4), (0, yy - 2)], w=1.6, op=.6, seed=seed + f"fw{i}")); o.append(fine([(14, yy - 2), (50, yy - 4), (80, yy + 6)], w=1.6, op=.6, seed=seed + f"fw2{i}"))
    ey = -24 * sy
    if em == "happy":
        for s_ in (-1, 1):
            cx = s_ * 46 * sx
            o.append(fill([(cx - 22, ey + 4), (cx, ey - 10), (cx + 22, ey + 4), (cx, ey + 6)], P["skin"], .3, seed + f"hl{s_}"))
            o.append(ink([(cx - 22, ey + 6), (cx - 8, ey - 8), (cx + 8, ey - 8), (cx + 22, ey + 6)], w=4.6, seed=seed + f"he{s_}"))
    else:
        bags = 3 if who in ("ignaz", "prof") else 2
        o.append(eye(-46 * sx, ey, 38, 26, look, em, -1, "skin", seed + "el", bags=bags)); o.append(eye(46 * sx, ey, 38, 26, look, em, 1, "skin", seed + "er", bags=bags))
    if who == "prof":  # round gold spectacles
        for s_ in (-1, 1):
            r = blob(s_ * 46 * sx, ey, 42, 38, 0, 16, seed + f"gl{s_}")
            o.append(outline(r, 3.0, seed + f"glo{s_}", 1, col=P["gold_d"])); o.append(fill(r, "#ffffff", 0, seed + f"glf{s_}", op=.14))
        o.append(ink([(-6 * sx, ey - 4), (6 * sx, ey - 4)], w=3, col=P["gold_d"], seed=seed + "br"))
    jf = jaw * .6
    o.append(ink([(-62 * sx, 40), (-88 * sx, 92), (-104 * sx, 150 * sy + jf), (-100 * sx, 182 * sy + jf)], w=3.2, seed=seed + "nlf", ti=.2, to=.6))
    o.append(ink([(62 * sx, 40), (88 * sx, 92), (104 * sx, 150 * sy + jf), (100 * sx, 182 * sy + jf)], w=3.2, seed=seed + "nrf", ti=.2, to=.6))
    my = 140 * sy + jaw * .55
    if mm == "line": o.append(mouth_line(0, 146 * sy, 70, 0.1, seed + "ml"))
    elif mm == "frown": o.append(mouth_line(0, 150 * sy, 70, -0.5, seed + "mfr"))
    elif mm == "smirk": o.append(mouth_line(14, 144 * sy, 80, 0.5, seed + "sm", tilt=8))
    elif mm == "grin": o.append(mouth_open(0, my + 4, 250 * sx, 64 + jaw, 0.85, "cream", seed + "mg", gums=True))
    elif mm == "clench": o.append(mouth_open(0, my, 190 * sx, 46 + jaw * .5, -0.4, "cream", seed + "mc", tongue=False))
    elif mm == "O": o.append(mouth_open(0, my + 10, 140 * sx, 60 + jaw * 1.2, -0.15, "cream", seed + "mO"))
    elif mm == "fear": o.append(mouth_open(0, my, 160 * sx, 40 + jaw, -0.55, "cream", seed + "mf"))
    elif mm == "talk": o.append(mouth_open(0, my, 150 * sx, 50 + jaw * .6, 0.1, "cream", seed + "mt"))
    cy = 196 * sy + jaw
    o.append(fine([(-70 * sx, cy - 14), (-20 * sx, cy + 2), (30 * sx, cy + 2), (74 * sx, cy - 14)], w=2.2, op=.85, seed=seed + "dc"))
    nw, nh = c["nose"]
    nose = blob(0, 26, nw, nh, .05, 12, seed + "nose")
    o.append(lit_shape(nose, P["skin"], P["skin_d"], (10, -40), (40, 80), (80, 30), 4.2, seed + "nS", [[(-nw * .6, 0), (-nw * .3, -14), (0, -14), (-nw * .25, -2)]], 1))
    if who == "ignaz":  # hooked beak
        hook = [(-18, 70), (0, 96), (30, 84), (34, 62)]
        o.append(fill(hook, P["skin_d"], .6, seed + "hk")); o.append(ink([(-26, 40), (-12, 84), (22, 98), (40, 78)], w=3.4, seed=seed + "hko", ti=.1, to=.3))
    o.append(ink([(-nw * .6, 52 + nh * .3), (-22, 62 + nh * .3), (-8, 60 + nh * .3)], w=3.0, seed=seed + "nos1", ti=.3, to=.3)); o.append(ink([(8, 60 + nh * .3), (22, 62 + nh * .3), (nw * .6, 52 + nh * .3)], w=3.0, seed=seed + "nos2", ti=.3, to=.3))
    o.append(hair_and_beard(c, jaw, seed))
    if expr in ("fear", "shock"):
        for i, (x, y) in enumerate([(-170, -90), (180, -110)]):
            d = [(x, y - 16), (x + 9, y + 4), (x, y + 12), (x - 9, y + 4)]
            o.append(fill(d, "#9fd6e8", .2, seed + f"sw{i}")); o.append(outline(d, 2.2, seed + f"swo{i}", 1))
    return "".join(o)
NECK = 232

# ------------------------------------------------------------------ bodies (origin = head centre)
def body(who, pose="rest"):
    c = CH[who]; sw = c["sw"]; col, cold = c["coat"], c["coat_d"]; o = []; sy = c["sy"]
    top = NECK * sy - 20
    torso = [(-sw * .55, top), (sw * .55, top), (sw * 1.0, top + 90), (sw * 1.06, 760), (sw * .6, 1000), (-sw * .6, 1000), (-sw * 1.06, 760), (-sw * 1.0, top + 90)]
    A = {"rest": ((-sw - 8, 330), (-sw - 50, 560), (-sw - 40, 790), (sw + 8, 330), (sw + 50, 560), (sw + 40, 790)),
         "up": ((-sw - 8, 330), (-sw - 190, 300), (-sw - 250, 80), (sw + 8, 330), (sw + 190, 300), (sw + 250, 80)),
         "point": ((-sw - 8, 330), (-sw - 50, 560), (-sw - 40, 790), (sw + 8, 330), (sw + 200, 330), (sw + 380, 140)),
         "hold": ((-sw - 8, 330), (-sw - 70, 600), (-60, 720), (sw + 8, 330), (sw + 70, 600), (60, 720))}[pose]
    ls_, le, lw, rs_, re, rw = A
    if pose != "hold" or True:
        for (s0, e0, w0, side) in ((ls_, le, lw, "l"), (rs_, re, rw, "r")):
            t, _, _ = tube([s0, e0, w0], [70, 62, 52], col, cold, 4, seed=f"arm-{who}-{side}-{pose}")
            o.append(t)
    o.append(shape(torso, col, 4.4, f"torso-{who}", 2))
    o.append(fill([(-sw * .2, top), (sw * .2, top), (sw * .34, 700), (-sw * .34, 700)], P["cream_l"], .5, f"shirt-{who}"))
    o.append(ink([(-sw * .2, top), (-sw * .34, 700)], w=3.2, seed=f"lap1-{who}", ti=.1, to=.2)); o.append(ink([(sw * .2, top), (sw * .34, 700)], w=3.2, seed=f"lap2-{who}", ti=.1, to=.2))
    for i in range(4): o.append(fill(blob(0, top + 190 + i * 110, 9, 9, .05, 8, f"bt{who}{i}"), P["gold"], .2, f"btf{who}{i}"))
    if who == "ignaz": o.append(fill([(-70, top + 4), (0, top + 70), (70, top + 4), (40, top + 100), (-40, top + 100)], "#14110f", .6, "cravat"))
    if who == "prof":
        o.append(ink([(-sw * .45, 560), (-sw * .1, 600), (sw * .3, 560)], w=3, col=P["gold_d"], seed="chain1")); o.append(fill(blob(sw * .3, 566, 20, 20, .05, 8, "watch"), P["gold"], .2, "watchf"))
    o.append(fill([(-70, top - 10), (0, top + 30), (70, top - 10), (96, top + 36), (0, top + 90), (-96, top + 36)], P["cream_l"], .6, f"collar-{who}")); o.append(outline([(-70, top - 10), (0, top + 30), (70, top - 10), (96, top + 36), (0, top + 90), (-96, top + 36)], 3, f"colo-{who}", 1))
    if pose != "hold":
        hp = {"rest": ("open", "open"), "up": ("splay", "splay"), "point": ("open", "point")}[pose]
        for (w0, e0, side, hpz) in ((lw, le, "l", hp[0]), (rw, re, "r", hp[1])):
            dx, dy = w0[0] - e0[0], w0[1] - e0[1]; ang = math.degrees(math.atan2(dy, dx)) - 90
            o.append(f'<g transform="translate({w0[0]},{w0[1]}) rotate({ang:.1f}) scale(0.95)">{hand(hpz, side == "l", False, 1.0, f"h-{who}-{side}-{pose}")}</g>')
    return "".join(o)

# ------------------------------------------------------------------ set helpers
def rc(x0, y0, x1, y1, col, w=4, seed="rc", ink_on=True):
    o = f'<path d="M{x0},{y0}L{x1},{y0}L{x1},{y1}L{x0},{y1}Z" fill="{col}"/>'
    if ink_on and w:
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        o += ink([(x0, y0), (mx, y0), (x1, y0)], w=w, seed=seed + "a", ti=.05, to=.05) + ink([(x1, y0), (x1, my), (x1, y1)], w=w, seed=seed + "b", ti=.05, to=.05)
        o += ink([(x1, y1), (mx, y1), (x0, y1)], w=w, seed=seed + "c", ti=.05, to=.05) + ink([(x0, y1), (x0, my), (x0, y0)], w=w, seed=seed + "d", ti=.05, to=.05)
    return o
def poly(pts, col, w=4, seed="pl"): return f'<path d="M{" L".join(f"{x},{y}" for x, y in pts)}Z" fill="{col}"/>' + (outline(pts, w, seed, 1) if w else "")
def grad(id_, c0, c1, y0=0, y1=1920, x0=0, x1=0): return f'<defs><linearGradient id="{id_}" x1="0" y1="{y0}" x2="0" y2="{y1}" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="{c0}"/><stop offset="1" stop-color="{c1}"/></linearGradient></defs>'
def text(s, x, y, size, col, stroke=None, sw=0, anchor="middle", wt=900):
    st = f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" paint-order="stroke"' if stroke else ""
    return f'<text x="{x}" y="{y}" font-family="Nunito" font-weight="{wt}" font-size="{size}" fill="{col}" text-anchor="{anchor}"{st}>{s}</text>'
def label(s, size, col=None, stroke=None):
    return text(s, 0, size * .35, size, col or P["cream_l"], stroke or INK, size * .14)
def lbbox(s, size): w = len(s) * size * .7 + size; return (-w / 2, -size, w / 2, size)
def arch_window(x, y, w, h, sky, seed):
    pts = [(x - w / 2, y + h), (x - w / 2, y + w / 2)] + [(x + math.cos(math.radians(a)) * w / 2, y + w / 2 - math.sin(math.radians(a)) * w / 2) for a in range(180, -1, -20)] + [(x + w / 2, y + h)]
    pts = [(x - w / 2, y + h), (x - w / 2, y + w / 2), (x - w * .35, y + w * .12), (x, y), (x + w * .35, y + w * .12), (x + w / 2, y + w / 2), (x + w / 2, y + h)]
    o = f'<path d="M{" L".join(f"{a},{b}" for a, b in pts)}Z" fill="{sky}"/>'
    o += "".join(ink([pts[i], ((pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2), pts[i + 1]], w=5, seed=seed + f"w{i}", ti=.05, to=.05) for i in range(len(pts) - 1))
    o += ink([(x, y + 4), (x, y + h / 2), (x, y + h)], w=4, seed=seed + "mv") + ink([(x - w / 2, y + h * .55), (x, y + h * .55), (x + w / 2, y + h * .55)], w=4, seed=seed + "mh")
    return o
def planks(y0, y1, col, seed, cols=("#b98b5e", "#a77a50")):
    o = f'<path d="M0,{y0}H1080V{y1}H0Z" fill="{col}"/>'
    for i, y in enumerate(range(y0 + 40, y1, 70)): o += ink([(0, y), (540, y + 6 * ((-1) ** i)), (1080, y)], w=3, op=.7, seed=seed + f"p{i}", ti=.0, to=.0)
    rr = R(seed + "pk")
    for i in range(70): x = rr.u(0, 1080); y = rr.u(y0, y1); o += ink([(x, y), (x + 14, y + 2), (x + 28, y)], w=1.8, col=FINE, op=.6, seed=seed + f"g{i}")
    return o
def bed(x, y, s, seed, tilt=0):
    o = rc(-210, -150, -190, 20, "#2b2b33", 3, seed + "hp") + rc(190, -120, 210, 20, "#2b2b33", 3, seed + "fp")
    o += rc(-200, -40, 200, 70, P["cream_l"], 4, seed + "m") + poly([(-200, 10), (200, 10), (205, 80), (-205, 80)], P["cream"], 4, seed + "sheet")
    for i in range(5): o += fine([(-170 + i * 80, 16), (-160 + i * 80, 50), (-170 + i * 80, 76)], w=2, op=.7, seed=seed + f"f{i}")
    o += poly([(-190, -70), (-80, -86), (-70, -30), (-190, -20)], "#ffffff", 3.4, seed + "pil")
    o += rc(-196, 70, -176, 130, "#2b2b33", 3, seed + "l1") + rc(176, 70, 196, 130, "#2b2b33", 3, seed + "l2")
    return f'<g transform="translate({x},{y}) scale({s}) rotate({tilt})">{o}</g>'

# ------------------------------------------------------------------ sets
def set_street():
    o = grad("sk", "#9fd0cf", "#fbefc8", 0, 1100) + '<rect width="1080" height="1100" fill="url(#sk)"/>'
    o += fill(blob(820, 330, 90, 90, .02, 14, "sun"), "#fff6c9", 0, "sunf") + fill(blob(820, 330, 130, 130, .02, 14, "sun2"), "#fff6c9", 0, "sunf2", op=.35)
    rr = R("street")
    for i in range(6): x = i * 190; h = rr.u(180, 380); o += rc(x, 1180 - h, x + 170, 1180, ["#8fb7b8", "#a9c9c4", "#7da6ad"][i % 3], 3, f"bk{i}")
    o += rc(150, 560, 930, 1180, "#e9d9b0", 5, "hosp")  # hospital block
    o += poly([(150, 560), (540, 380), (930, 560)], "#6b2d5c", 5, "roof")
    o += rc(450, 300, 630, 560, "#d9c89a", 4, "tower") + poly([(450, 300), (540, 190), (630, 300)], "#6b2d5c", 4, "dome")
    o += fill(blob(540, 400, 34, 34, 0, 12, "clk"), P["cream_l"], 0, "clk") + outline(blob(540, 400, 34, 34, 0, 12, "clk"), 4, "clko", 1) + ink([(540, 400), (540, 378)], w=3, seed="clkh") + ink([(540, 400), (558, 408)], w=3, seed="clkm")
    for r_ in range(3):
        for c_ in range(8): x = 190 + c_ * 92; y = 620 + r_ * 150; o += rc(x, y, x + 54, y + 90, "#f6e7a6" if (r_ + c_) % 3 else "#9fd0cf", 3, f"w{r_}{c_}"); o += ink([(x + 27, y), (x + 27, y + 90)], w=2.4, seed=f"wm{r_}{c_}")
    o += rc(470, 960, 610, 1180, "#5a3a22", 4, "door") + poly([(470, 960), (540, 910), (610, 960)], "#5a3a22", 4, "doorarch")
    o += f'<path d="M0,1180H1080V1920H0Z" fill="#c8b48a"/>'
    for i in range(14):
        for j in range(8):
            if (i + j) % 2 == 0: o += fine([(j * 140 + (i % 2) * 70, 1190 + i * 52), (j * 140 + 60 + (i % 2) * 70, 1190 + i * 52 + 4)], w=2.4, op=.6, seed=f"cob{i}{j}")
    for x in (90, 990): o += ink([(x, 1190), (x, 800)], w=8, seed=f"lp{x}") + fill(blob(x, 780, 26, 34, 0, 10, f"lm{x}"), P["gold_l"], 0, f"lmf{x}") + outline(blob(x, 780, 26, 34, 0, 10, f"lm{x}"), 4, f"lmo{x}", 1)
    return o
def set_ward():
    o = '<rect width="1080" height="1920" fill="#1e5560"/>' + f'<rect y="0" width="1080" height="1300" fill="{P["cob"]}"/>'
    rr = R("ward")
    for i in range(160): x = rr.u(0, 1080); y = rr.u(40, 1280); o += ink([(x, y), (x + 8, y + 2)], w=1.8, col=P["cob_d"], op=.55, seed=f"wt{i}")
    for x in (180, 540, 900): o += arch_window(x, 180, 220, 640, P["sky_l"], f"aw{x}")
    for x, dx in ((180, 120), (540, 160), (900, 100)):
        o += f'<path d="M{x-90},700 L{x+90},700 L{x+dx+340},1300 L{x+dx-220},1300Z" fill="#fff6c9" fill-opacity=".20"/>'
    o += planks(1300, 1920, "#c19a6c", "wf")
    o += ink([(0, 1300), (540, 1304), (1080, 1300)], w=7, seed="skirt")
    o += bed(190, 1210, .72, "b1") + bed(540, 1200, .72, "b2") + bed(890, 1210, .72, "b3") + bed(300, 1560, 1.0, "b4") + bed(790, 1560, 1.0, "b5")
    return o
def set_study():
    o = grad("st", "#12313a", "#1d4a55", 0, 1920) + '<rect width="1080" height="1920" fill="url(#st)"/>'
    o += fill(blob(800, 330, 80, 80, .02, 14, "moon"), "#fff6c9", 0, "moonf") + fill(blob(800, 330, 150, 150, .02, 14, "moon2"), "#fff6c9", 0, "moonf2", op=.18)
    o += rc(620, 150, 980, 560, "#0f2a31", 6, "winf", True) + f'<path d="M628,158 H972 V552 H628Z" fill="#1c3f55"/>' + ink([(800, 158), (800, 356), (800, 552)], w=5, seed="winv") + ink([(628, 355), (800, 355), (972, 355)], w=5, seed="winh")
    o += fill(blob(790, 280, 46, 46, .02, 14, "wm"), "#fff6c9", 0, "wmf")
    for i in range(10): o += sparkle(640 + (i * 53) % 320, 190 + (i * 37) % 130, 6 + i % 3, "#fff6c9", f"st{i}")
    o += rc(40, 600, 560, 1240, "#4a2f21", 5, "shelf")
    rr = R("books")
    for row in range(4):
        x = 56
        while x < 540:
            w = rr.u(22, 40); h = rr.u(110, 140); col = ["#6b2d5c", "#2a6f7a", "#e8c43c", "#a5302a", "#f2ead0"][int(rr.u(0, 5))]
            o += rc(x, 600 + (row + 1) * 150 - h - 12, x + w, 600 + (row + 1) * 150 - 12, col, 3, f"bk{row}{int(x)}"); x += w + 3
        o += ink([(44, 600 + (row + 1) * 150), (300, 600 + (row + 1) * 150 + 3), (556, 600 + (row + 1) * 150)], w=6, seed=f"sh{row}")
    o += planks(1300, 1920, "#5a3a22", "sd", ("#4a2f21", "#3a2418"))
    o += poly([(0, 1300), (1080, 1300), (1080, 1380), (0, 1380)], "#6b4630", 5, "desk")
    o += rc(250, 1290, 600, 1330, "#f2ead0", 3, "paper1") + rc(640, 1296, 900, 1326, "#fff8e2", 3, "paper2")
    return o
def set_chart(sub=""):
    o = '<rect width="1080" height="1920" fill="#7a5a3c"/>' + planks(0, 1920, "#7a5a3c", "ch", ("#6a4a2e", "#5a3e26"))
    o += rc(60, 260, 1020, 1520, "#4a2f21", 7, "frame") + rc(100, 300, 980, 1480, "#1f4a44", 5, "board")
    rr = R("chalk")
    for i in range(70): x = rr.u(110, 970); y = rr.u(310, 1470); o += ink([(x, y), (x + 40, y + 3)], w=2, col="#cfe3d6", op=.1, seed=f"cd{i}")
    for g_ in range(5): y = 1380 - g_ * 220; o += ink([(150, y), (540, y + 2), (940, y)], w=2.4, col="#cfe3d6", op=.35, seed=f"gl{g_}")
    o += ink([(150, 1380), (540, 1383), (940, 1380)], w=5, col="#f2ead0", seed="axis")
    return o
def set_autopsy():
    o = grad("au", "#0e2a31", "#1d4350", 0, 1920) + '<rect width="1080" height="1920" fill="url(#au)"/>'
    o += rc(100, 220, 360, 700, "#274e57", 5, "cab") + rc(740, 220, 980, 700, "#274e57", 5, "cab2")
    for i in range(3):
        for x0 in (130, 770): o += poly([(x0, 330 + i * 120), (x0 + 60, 330 + i * 120), (x0 + 66, 410 + i * 120), (x0 - 6, 410 + i * 120)], "#9fd6c8", 3.4, f"jar{x0}{i}")
    o += ink([(540, 0), (540, 380)], w=5, seed="cord") + poly([(450, 430), (630, 430), (590, 380), (490, 380)], "#e8c43c", 4, "lamp")
    o += f'<path d="M470,436 L610,436 L900,1500 L180,1500Z" fill="#fff0b0" fill-opacity=".2"/>'
    o += planks(1500, 1920, "#2b3a40", "af", ("#1f2b30", "#1a242a"))
    o += poly([(180, 1280), (900, 1280), (960, 1340), (120, 1340)], "#a7b4b0", 5, "slab") + rc(150, 1340, 930, 1560, "#7f918d", 5, "slabb")
    return o
def set_hands():
    return '<defs><radialGradient id="hg" cx="540" cy="960" r="1100" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#8d4a7c"/><stop offset="1" stop-color="#2a1030"/></radialGradient></defs><rect width="1080" height="1920" fill="url(#hg)"/>' + "".join(sparkle(rr_x, rr_y, 8, "#fff0b0", f"hs{i}") for i, (rr_x, rr_y) in enumerate([(120, 300), (900, 420), (200, 1500), (960, 1650), (540, 220), (80, 900)]))
def set_basin(modern=False):
    wall, tile = ("#f6f1e2", "#d9d2bb") if modern else ("#e6dcbf", "#c9bd9a")
    o = f'<rect width="1080" height="1920" fill="{wall}"/>'
    for r_ in range(0, 1300, 110):
        o += ink([(0, r_), (540, r_ + 2), (1080, r_)], w=2.4, col=tile, op=.9, seed=f"tr{r_}", ti=0, to=0)
    for c_ in range(0, 1080, 110): o += ink([(c_, 0), (c_ + 2, 650), (c_, 1300)], w=2.4, col=tile, op=.9, seed=f"tc{c_}", ti=0, to=0)
    o += rc(0, 1300, 1080, 1920, "#8a6a4a" if not modern else "#b7c7c9", 4, "bfl")
    o += rc(160, 1100, 920, 1180, "#6b4630" if not modern else "#ffffff", 5, "stand") + rc(240, 1180, 300, 1500, "#6b4630" if not modern else "#e9eef0", 4, "leg1") + rc(780, 1180, 840, 1500, "#6b4630" if not modern else "#e9eef0", 4, "leg2")
    o += poly([(200, 1100), (880, 1100), (800, 1010), (280, 1010)], "#ffffff", 5, "bowlrim") + f'<path d="M290,1040 L790,1040 L760,1100 L320,1100Z" fill="{"#d7e86a" if not modern else "#a9d8ea"}"/>'
    return o
def set_hall():
    o = grad("hl", "#5a3a2a", "#3a2418", 0, 1920) + '<rect width="1080" height="1920" fill="url(#hl)"/>'
    for i in range(6): o += rc(30 + i * 175, 120, 170 + i * 175, 1250, "#6a4632" if i % 2 else "#62402e", 3, f"pn{i}")
    for x in (170, 540, 910): o += rc(x - 100, 320, x + 100, 640, "#e8c43c", 5, f"pf{x}") + rc(x - 84, 336, x + 84, 624, "#7e5b8a" if x != 540 else "#4f7a6a", 3, f"pp{x}") + fill(blob(x, 470, 46, 60, .03, 12, f"pf{x}"), P["skin"], 0, f"pfh{x}")
    o += ink([(540, 0), (540, 130)], w=5, seed="chn") + poly([(380, 160), (700, 160), (640, 230), (440, 230)], "#e8c43c", 4, "chand")
    o += planks(1250, 1920, "#3a2418", "hf", ("#2a1a10", "#4a2f21"))
    o += poly([(-20, 1380), (1100, 1380), (1100, 1920), (-20, 1920)], "#2a5a4a", 5, "table")
    return o
def set_gate():
    o = grad("gt", "#0c1630", "#2a3a62", 0, 1300) + '<rect width="1080" height="1300" fill="url(#gt)"/>'
    o += fill(blob(820, 380, 160, 160, .02, 16, "mh"), "#fff6c9", 0, "mhf", op=.16) + fill(blob(820, 380, 92, 92, .02, 16, "mn"), "#fff6c9", 0, "mnf") + outline(blob(820, 380, 92, 92, .02, 16, "mn"), 3, "mno", 1, col=FINE)
    for i in range(30): o += sparkle((i * 211) % 1060 + 10, (i * 97) % 700 + 40, 5 + i % 3, "#fff6c9", f"sg{i}")
    o += rc(60, 760, 250, 1300, "#6b6f80", 6, "pil1") + rc(830, 760, 1020, 1300, "#6b6f80", 6, "pil2") + rc(40, 720, 270, 780, "#85899a", 5, "cap1") + rc(810, 720, 1040, 780, "#85899a", 5, "cap2")
    for x in range(290, 810, 52): o += ink([(x, 800), (x, 1050), (x, 1300)], w=8, seed=f"bar{x}") + poly([(x - 8, 800), (x, 770), (x + 8, 800)], "#14161f", 3, f"sp{x}")
    o += ink([(270, 900), (540, 910), (810, 900)], w=8, seed="crossb")
    o += rc(330, 640, 750, 720, "#85899a", 5, "plaq") + text("1865", 540, 705, 62, "#2b2d38", None, 0)
    o += f'<path d="M0,1300H1080V1920H0Z" fill="#1c2236"/>' + "".join(ink([(x, 1330), (x + 60, 1336)], w=3, col="#3a4468", op=.9, seed=f"gr{x}") for x in range(0, 1080, 120))
    o += ink([(500, 1300), (480, 1500), (420, 1920)], w=60, col="#2a3150", seed="path1", ti=0, to=0)
    return o

# ------------------------------------------------------------------ props
def p_flame(k): s = 1 + .12 * math.sin(k * 1.9); return fill([(0, -70 * s), (22, -22), (16, 12), (0, 18), (-16, 12), (-22, -22)], "#ffd75a", .3, "fl") + fill([(0, -40), (9, -12), (0, 8), (-9, -12)], "#fff6c9", .2, "fl2") + ink([(0, 18), (0, 40)], w=3, seed="wick")
def p_candle(): return rc(-26, 0, 26, 190, P["cream_l"], 4, "cdl") + fill(blob(0, 0, 26, 9, 0, 8, "cdt"), P["cream"], 0, "cdt") + rc(-60, 190, 60, 214, P["gold"], 4, "cbase")
def p_scalpel(): return poly([(0, 0), (190, -10), (230, 8), (190, 14), (0, 10)], "#dfe9ea", 3.4, "bl") + rc(-150, -6, 0, 12, "#6b4630", 3.4, "hd") + sparkle(200, -4, 20)
def p_speck(i): return fill(blob(0, 0, 11, 11, .12, 8, f"sp{i}"), "#c4e04a", .3, f"spf{i}") + outline(blob(0, 0, 11, 11, .12, 8, f"sp{i}"), 2.4, f"spo{i}", 1) + ink([(-6, -12), (-10, -20)], w=2, seed=f"sl{i}")
def p_bubble(i): r = 14 + (i % 4) * 7; return fill(blob(0, 0, r, r, .02, 10, f"bu{i}"), "#ffffff", 0, f"buf{i}", op=.45) + outline(blob(0, 0, r, r, .02, 10, f"bu{i}"), 2.4, f"buo{i}", 1) + sparkle(-r * .3, -r * .3, r * .3, "#ffffff", f"bs{i}")
def p_bar(h, col, seed): h = max(6, h); return rc(-80, -h, 80, 0, col, 5, seed) + "".join(fine([(-70 + j * 28, -h + 12), (-52 + j * 28, -h + 40)], w=2, op=.5, seed=seed + f"t{j}") for j in range(6) if h > 60)
def p_lantern(): return rc(-70, -150, 70, 120, "#2a2a33", 5, "lan") + rc(-52, -110, 52, 90, "#ffe9a0", 3, "lang") + poly([(-80, -150), (0, -210), (80, -150)], "#6b2d5c", 4, "lanr") + ink([(-30, -210), (0, -260), (30, -210)], w=5, seed="lanh") + "".join(ink([(x, -110), (x, 90)], w=4, seed=f"lb{x}") for x in (-26, 26))
def p_glow(r, col="#fff0b0", op=.5): return f'<defs><radialGradient id="gg{r}"><stop offset="0" stop-color="{col}" stop-opacity="{op}"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient></defs><circle r="{r}" fill="url(#gg{r})"/>'
def p_frame(who, expr): return rc(-150, -190, 150, 190, "#e8c43c", 6, f"fr{who}") + rc(-130, -170, 130, 170, "#6c8f95", 4, f"fi{who}") + f'<g transform="translate(0,20) scale(0.34)">{head(who, expr)}</g>'
def p_fever(k): return "".join(ink([(-120 + i * 24, 20 * math.sin(k * 3 + i * 1.3)) for i in range(11)], w=4 - j, col="#c4402a", seed=f"fv{j}") for j in range(1))

# ------------------------------------------------------------------ shot helpers
LOOKS = [(0.25, 0.0), (0.45, 0.12), (0.05, -0.12), (0.35, 0.22)]
NH = {"ignaz": 232 * 1.1, "prof": 232 * .96, "kol": 232, "mum": 232 * .98}
def cam(fr, a, b, k=None):
    u = ease(fr.u) if k is None else k
    fr.scam = tuple(a[i] + (b[i] - a[i]) * u for i in range(3))
def cq(fr, w, k=0, d=None):
    try: return fr.cue(w, k)
    except KeyError: return fr.T * .5 if d is None else d
def put_set(fr, name, fn): fr.put(name, fn, (0, 0, 1080, 1920), 0, 0, 1.0, 0, 0, False)
def person(fr, who, expr, x, y, s, pose="rest", z=30, rot=0.0, hrot=0.0, look=None, blink=True, flap=False, bob=1.0, flip=False, ph=0.0):
    t = fr.t + ph; b = math.sin(2 * math.pi * t / 2.6) * bob
    if blink and expr in ("neutral", "smug", "sad") and (t % 2.9) < .1: expr = "blink"
    if flap and math.sin(t * 17) > 0: expr = "talk"
    lk = look or LOOKS[int(t / .6) % 4]; lk = (round(lk[0], 2), round(lk[1], 2)); nk = NH[who]
    fr.put(f"{who}-body-{pose}", lambda: body(who, pose), (-680, -140, 680, 1060), x, y, s, rot, z, False, flip=flip, sy=1 + .008 * b)
    fr.put(f"{who}-head-{expr}-{lk}", lambda: head(who, expr, lk), (-300, -440, 300, 470), x, y, s, rot, z + .1, False, flip=flip,
           M_extra=mat(T(0, nk), mat(Rd(hrot + 1.5 * math.sin(t * 1.3)), T(0, -nk - 3 * b))))
def txt(fr, s, size, x, y, z=50, sc_=1.0, col=None, rot=0.0, key=None):
    fr.put(f"txt-{s}-{size}-{col}", lambda: label(s, size, col), lbbox(s, size), x, y, sc_, rot, z, False)
def prop(fr, key, fn, bbox, x, y, s=1.0, rot=0.0, z=20, alpha=1.0, **kw): fr.put(key, fn, bbox, x, y, s, rot, z, False, alpha=alpha, **kw)
def motes(fr, n=14, col="#fff6c9", z=45, seed=3, region=(100, 300, 980, 1500)):
    rr = R(f"mt{seed}")
    for i in range(n):
        x0, y0, sp, ph = rr.u(region[0], region[2]), rr.u(region[1], region[3]), rr.u(12, 34), rr.u(0, 6)
        x = x0 + 30 * math.sin(fr.t * .7 + ph); y = region[1] + (y0 - region[1] - sp * fr.t) % (region[3] - region[1])
        prop(fr, f"mote-{col}", lambda: fill(blob(0, 0, 5, 5, .1, 8, "mote"), col, 0, "motef", op=.8), (-8, -8, 8, 8), x, y, 1.0, 0, z, .8)
def bubbles(fr, x0, y0, n=8, spread=140, rise=420, z=45, sc_=1.0):
    for i in range(n):
        k = (fr.t * .6 + i / n) % 1
        x = x0 + math.sin(i * 2.1) * spread + 18 * math.sin(fr.t * 3 + i); y = y0 - k * rise
        prop(fr, f"bub{i % 8}", lambda i=i: p_bubble(i), (-40, -40, 40, 40), x, y, sc_ * (.7 + .5 * k), 0, z, 1 - k * .6)
def hands_wash(fr, cx, cy, s=1.0, z=46):
    for sd, lit in ((-1, True), (1, False)):
        j = math.sin(fr.t * 15) * 22 * sd
        prop(fr, f"wh-{sd}", lambda lit=lit, sd=sd: hand("open", lit, False, 1.0, f"wh{sd}"), (-70, -20, 70, 190), cx + sd * 52 + j, cy + 16 * math.sin(fr.t * 15 + sd), s, 180 + sd * 12, z)

# ------------------------------------------------------------------ the 14 shots
def s1(fr):
    cam(fr, (540, 1050, 1.0), (540, 940, 1.16)); put_set(fr, "street", set_street)
    for i, (x, y, w) in enumerate(((200, 330, 1.0), (760, 220, .8), (500, 130, .6))):
        prop(fr, f"cloud{i}", lambda i=i: fill(blob(0, 0, 120, 44, .08, 14, f"cl{i}"), "#fffaf0", .4, f"cl{i}f") + outline(blob(0, 0, 120, 44, .08, 14, f"cl{i}"), 3, f"clo{i}", 1), (-150, -70, 150, 70), x + fr.t * 22 * (i + 1) * .6, y, w, 0, 2)
    for i in range(4):
        bx = 1000 - (fr.t * 140 + i * 90) % 1300; by = 420 + 40 * math.sin(fr.t * 4 + i) + i * 50
        prop(fr, f"bird{i}", lambda i=i: ink([(-22, -8), (0, 6), (22, -8)], w=4, seed=f"brd{i}"), (-30, -20, 30, 20), bx, by, 1.0, 0, 4)
    k = spring(fr.t - .25, 2.0, 6)
    txt(fr, "VIENNA, 1847", 130, 540, 330, 60, max(0.01, k), P["cream_l"])
def s2(fr):
    cam(fr, (540, 1150, 1.0), (560, 1330, 1.28)); put_set(fr, "ward", set_ward)
    for x, y, r in ((170, 1512, -8), (660, 1512, 6)):
        person_h = lambda: head("mum", "sad", (0.3, 0.1))
        prop(fr, "mum-sad", person_h, (-300, -440, 300, 470), x, y, .27, r + 2 * math.sin(fr.t * 1.5), 10)
    motes(fr, 16, "#fff6c9", 12, 4, (100, 300, 980, 1250))
    tt = cq(fr, "ten") if fr.words else 2.0
    txt(fr, "1 in 10", 150, 540, 760, 60, max(0.01, spring(fr.t - tt + .6, 2.0, 6)), "#f7e48a")
def s3(fr):
    cam(fr, (540, 1020, 1.0), (520, 1130, 1.22)); put_set(fr, "study", lambda: set_study_nodesk())
    person(fr, "ignaz", "sad", 500, 1010, .8, "rest", 30, hrot=3 * math.sin(fr.t * 1.1) - 4, look=(0.1, 0.55), flap=(cq(fr, "sleep", 0, 9) - .1 < fr.t < cq(fr, "sleep", 0, 9) + .7))
    desk(fr); candle(fr, 800, 1290)
def set_study_nodesk(): return set_study().split('<path d="M0,1300H1080')[0] if False else set_study_clean()
def set_study_clean():
    s = set_study(); i = s.rfind(poly([(0, 1300), (1080, 1300), (1080, 1380), (0, 1380)], "#6b4630", 5, "desk"))
    return s[:i] if i > 0 else s
def desk(fr):
    prop(fr, "desk", lambda: poly([(-20, 0), (1100, 0), (1100, 700), (-20, 700)], "#6b4630", 5, "deskf") + rc(250, -8, 600, 26, "#f2ead0", 3, "paper1") + rc(640, -4, 900, 22, "#fff8e2", 3, "paper2") + ink([(260, 12), (400, 8), (560, 14)], w=3, seed="wr1") + ink([(660, 10), (780, 8), (880, 12)], w=3, seed="wr2"), (-30, -20, 1110, 710), 0, 1300, 1.0, 0, 40)
def candle(fr, x, y):
    prop(fr, "glow340", lambda: p_glow(340, "#ffd98a", .5), (-345, -345, 345, 345), x, y - 120, 1.0 + .04 * math.sin(fr.t * 9), 0, 39)
    prop(fr, "candle", p_candle, (-70, -10, 70, 220), x, y - 190, 1.0, 0, 41)
    fk = int(fr.t * 12) % 6; prop(fr, f"flame{fk}", lambda: p_flame(fk), (-40, -90, 40, 60), x, y - 215 + 3 * math.sin(fr.t * 25), 1.0, 4 * math.sin(fr.t * 11), 42)
def s4(fr):
    cam(fr, (540, 1000, 1.0), (540, 1080, 1.14)); put_set(fr, "chart", set_chart)
    txt(fr, "Deaths of new mothers", 62, 540, 400, 20, 1.0, "#f2ead0")
    b1 = ease((fr.t - .1) / 1.1); b2 = ease((fr.t - max(.9, cq(fr, "midwives", 0, 1.5) - .5)) / 1.0)
    for x, h, col, nm, lab in ((380, 300, P["ox_l"], "Doctors", "about 10%"), (700, 110, P["cob_l"], "Midwives", "under 4%")):
        hh = h * (b1 if x < 500 else b2); hq = int(hh / 8) * 8
        if hq > 6: prop(fr, f"bar-{x}-{hq}", lambda hq=hq, col=col, x=x: p_bar(hq, col, f"b{x}"), (-90, -hq - 10, 90, 8), x, 1380, 1.0, 0, 10)
        txt(fr, nm, 50, x, 1445, 20, 1.0, "#f2ead0")
        if hh > 40: txt(fr, lab, 54, x, 1380 - hh - 40, 22, max(.01, spring(fr.t - 1.0, 2, 6)) if x < 500 else max(.01, spring(fr.t - 1.6, 2, 6)), "#f7e48a")
    person(fr, "ignaz", "sad", 540, 1740, .55, "rest", 30, look=(0.1, -0.2), hrot=3 * math.sin(fr.t * 1.2))
def s5(fr):
    cam(fr, (540, 1000, 1.0), (540, 1030, 1.2)); put_set(fr, "autopsy", set_autopsy)
    tc = cq(fr, "scalpel", 0, 2.0); die = cq(fr, "dies", 0, 1.2)
    ex = "shock" if tc - .2 < fr.t < die + .3 and fr.t > tc - .2 else ("sad" if fr.t > die + .3 else "neutral")
    person(fr, "kol", ex, 540, 960, .9, "up" if ex == "shock" else "rest", 30, hrot=-8 * (fr.t > die + .3))
    sx = 660 + 40 * ease((fr.t - tc + .4) / .6); prop(fr, "scalpel", p_scalpel, (-170, -30, 260, 40), sx, 1280 + 30 * math.sin(fr.t * 6), .9, -22 + 10 * math.sin(fr.t * 5), 44)
    motes(fr, 8, "#fff0b0", 45, 7, (300, 500, 800, 1300))
def s6(fr):
    cam(fr, (540, 960, 1.0), (540, 1040, 1.16)); put_set(fr, "study", set_study_clean)
    tl = cq(fr, "just", 0, 1.2)
    person(fr, "ignaz", "shock" if fr.t > tl - .6 else "sad", 540, 1050, .85, "up" if fr.t > tl - .6 else "rest", 30, look=(0.3, 0.2))
    desk(fr); candle(fr, 850, 1290)
    for who, x, r in (("kol", 190, -6), ("mum", 890, 6)):
        k = max(.01, spring(fr.t - .3, 2.0, 6)); prop(fr, f"pf-{who}", lambda who=who: p_frame(who, "sad"), (-160, -200, 160, 200), x, 640, .85 * k, r, 20)
    if fr.t > tl: 
        for j, (x0, x1) in enumerate(((290, 480), (790, 600))): prop(fr, f"fev{j}{int(fr.t*8)%4}", lambda j=j: p_fever(int(fr.t * 8)), (-130, -30, 130, 30), (x0 + x1) / 2, 660 + 40 * j, 1.0, 0, 21, .9)
def s7(fr):
    cam(fr, (540, 960, 1.0), (540, 1040, 1.22)); put_set(fr, "hands", set_hands)
    for sd, lit, x in ((-1, True, 330), (1, False, 750)):
        prop(fr, f"bighand{sd}", lambda lit=lit, sd=sd: hand("open", lit, False, 1.0, f"bh{sd}"), (-70, -20, 70, 190), x, 1340 - 10 * math.sin(fr.t * 2 + sd), 4.6, 180 + sd * 14, 20)
    cx, cy = 540, 1000
    for i in range(46):
        a = i * 2.4 + fr.t * (1.0 + (i % 3) * .3); r = 120 + (i * 37) % 360; k = min(1, fr.t / 1.0)
        x = cx + math.cos(a) * r * (.5 + .5 * k) + (1 - k) * (i * 53 % 500 - 250); y = cy + 90 + math.sin(a * 1.3) * r * .55 - (1 - k) * 200
        prop(fr, f"speck{i % 6}", lambda i=i: p_speck(i % 6), (-18, -26, 18, 18), x, y, 1.0 + .6 * (i % 3 == 0), a * 20, 30)
    txt(fr, "(visual metaphor)", 44, 540, 1720, 50, 1.0, "#f2ead0")
def s8(fr):
    cam(fr, (540, 960, 1.0), (540, 1020, 1.2)); put_set(fr, "basin_old", lambda: set_basin(False))
    prop(fr, "sign", lambda: rc(-330, -110, 330, 110, "#e8c43c", 6, "sg") + rc(-300, -86, 300, 86, "#1f4a44", 4, "sgb") + text("WASH HANDS", 0, -8, 76, "#f2ead0") + text("chlorinated lime", 0, 58, 52, "#d7e86a"), (-340, -120, 340, 120), 540, 330, 1.0, 1.2 * math.sin(fr.t * 1.4), 10)
    person(fr, "ignaz", "smug", 540, 560, .78, "hold", 30, look=(0.1, 0.5))
    hands_wash(fr, 540, 1090, 1.0); bubbles(fr, 540, 1060, 9, 150, 260)
def s9(fr):
    cam(fr, (540, 1000, 1.0), (540, 1070, 1.16)); put_set(fr, "chart", set_chart)
    td = cq(fr, "drop", 0, 1.0); te = cq(fr, "about", 0, 2.0)
    k = ease((fr.t - td) / max(.4, te - td)); val = 18.3 + (2.2 - 18.3) * k; hh = val * 30; hq = int(hh / 6) * 6
    grow = ease(fr.t / .6)
    prop(fr, f"bar2-{hq}", lambda: p_bar(hq, P["ox_l"] if val > 8 else P["cob_l"], "b9"), (-90, -hq - 10, 90, 8), 540, 1380, 1.0, 0, 10, 1.0, sy=grow)
    txt(fr, "Doctors' ward, 1847", 54, 540, 400, 20, 1.0, "#f2ead0")
    txt(fr, f"{val:.0f}%", 130, 540, 1380 - hh * grow - 80, 22, 1.0, "#f7e48a")
    txt(fr, "April", 48, 300, 1445, 20, 1.0 if val > 10 else .01, "#f2ead0"); txt(fr, "June", 48, 780, 1445, 20, .01 if val > 10 else 1.0, "#f2ead0")
    bubbles(fr, 540, 1380, 6, 100, 200, 30, .8)
def s10(fr):
    cam(fr, (540, 1000, 1.0), (540, 960, 1.14)); put_set(fr, "hall", set_hall)
    for who, x, flip, pose in (("prof", 280, False, "point"), ("prof", 800, True, "up")):
        j = math.sin(fr.t * 18 + x) * 1.5
        person(fr, who, "joy", x, 930 + 12 * abs(math.sin(fr.t * 9 + x)), .55, pose, 30, rot=j, flip=flip, ph=x * .01)
    person(fr, "ignaz", "sad", 540, 1190, .38, "rest", 25, look=(0.1, .4))
    for i, (w, x) in enumerate((("HA!", 190), ("HA HA!", 880))):
        k = max(.01, spring(fr.t - .5 - i * .3, 2.4, 6)); txt(fr, w, 90, x, 600 - 40 * i, 55, k, "#f7e48a", 8 * (i * 2 - 1))
def s11(fr):
    tr = cq(fr, "ridiculous", 0, 1.0); punch = 1 + .09 * kick(fr.t - tr, 1.0, 3.0, 6.0)
    cam(fr, (540, 1000, 1.0 * punch), (540, 1050, 1.12 * punch)); put_set(fr, "hall", set_hall)
    person(fr, "prof", "anger", 540, 980, 1.18, "point", 30, rot=2.5 * math.sin(fr.t * 12) * (fr.t > tr - .5), flap=True)
    motes(fr, 6, "#fff6c9", 45, 8, (200, 500, 900, 1300))
def s12(fr):
    cam(fr, (540, 1150, 1.0), (540, 1010, 1.18)); put_set(fr, "gate", set_gate)
    k = ease(fr.t / fr.T); x = 760 - 420 * k; person(fr, "ignaz", "sad", x, 1450 + 6 * abs(math.sin(fr.t * 6)), .3, "rest", 30, look=(-.3, .3), bob=2)
    for i in range(44):
        rr = R(f"sn{i}"); x0 = rr.u(0, 1080); sp = rr.u(60, 130); y = (rr.u(0, 1900) + fr.t * sp) % 1900; xx = x0 + 22 * math.sin(fr.t * 1.3 + i)
        prop(fr, f"snow{i % 3}", lambda i=i: fill(blob(0, 0, 5 + i % 3 * 2, 5 + i % 3 * 2, .1, 8, f"sn{i % 3}"), "#f6f8ff", 0, f"snf{i % 3}"), (-12, -12, 12, 12), xx, y, 1.0, 0, 46, .9)
def s13(fr):
    cam(fr, (540, 960, 1.0), (540, 1010, 1.18)); put_set(fr, "basin_mod", lambda: set_basin(True))
    prop(fr, "tap", lambda: poly([(-30, 0), (30, 0), (30, -130), (150, -130), (150, -90), (60, -90), (60, 40), (-30, 40)], "#c9d4d8", 5, "tap") + sparkle(120, -112, 14, "#ffffff"), (-40, -150, 170, 50), 480, 900, 1.2, 0, 15)
    prop(fr, "sign2", lambda: rc(-330, -110, 330, 110, "#6b2d5c", 6, "sg2") + text("CLEAN HANDS", 0, 20, 80, "#fff8e2"), (-340, -120, 340, 120), 540, 300, 1.0, 1.2 * math.sin(fr.t * 1.4), 10)
    wk = int(fr.t * 14) % 4; prop(fr, f"water{wk}", lambda: fill([(-14, 0), (14, 0), (18 + 5 * math.sin(wk), 180), (-18, 180)], "#9fd0e8", .4, "wat", op=.85) + ink([(-6, 0), (-8 + wk, 90), (-6, 180)], w=3, col="#ffffff", op=.7, seed=f"wl{wk}"), (-30, -5, 30, 190), 565, 940, 1.2, 0, 14)
    hands_wash(fr, 560, 1030, 1.5); bubbles(fr, 560, 1060, 12, 190, 420, 45, 1.2)
    for i in range(5): prop(fr, f"sp{i}", lambda i=i: sparkle(0, 0, 18, "#ffffff", f"sx{i}"), (-24, -24, 24, 24), 200 + i * 170, 700 + 120 * math.sin(i * 2), max(.01, abs(math.sin(fr.t * 3 + i))), fr.t * 60, 47)
def s14(fr):
    cam(fr, (540, 1000, 1.0), (540, 1120, 1.18)); put_set(fr, "study", set_study_clean)
    gl = 1 + .06 * math.sin(fr.t * 4); prop(fr, "glow620", lambda: p_glow(620, "#ffe6a0", .55), (-625, -625, 625, 625), 540, 1380, gl, 0, 8)
    person(fr, "ignaz", "smug" if fr.t < 1.5 else "joy", 540, 960, .85, "hold", 30, look=(0.0, 0.3))
    prop(fr, "lantern", p_lantern, (-90, -280, 90, 140), 540, 1520, 1.15, 3 * math.sin(fr.t * 1.5), 44)
    prop(fr, "glow300", lambda: p_glow(300, "#fff3c0", .8), (-305, -305, 305, 305), 540, 1500, gl, 0, 43)
    motes(fr, 14, "#ffe9a0", 46, 9, (150, 500, 930, 1500))
    k = max(.01, spring(fr.t - .8, 2.0, 6)); txt(fr, "Lantern Tales", 96, 540, 1790, 60, k, "#f7e48a")
SHOTS = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14]

# ------------------------------------------------------------------ timing + render
def shot_table():
    n = len(SHOTS); st = [0.0] + [max(0.0, SE[i]["t0"] - .12) for i in range(1, n)]; en = st[1:] + [VO["total"] + .25]
    return [dict(n=i + 1, t0=st[i], dur=en[i] - st[i], nf=int(round((en[i] - st[i]) * 30)), f0=int(round(st[i] * 30))) for i in range(n)]
def words_in(sh): return [dict(w=w["w"], t0=w["t0"] - sh["t0"], t1=w["t1"] - sh["t0"]) for w in WORDS if sh["t0"] - .01 <= w["t0"] < sh["t0"] + sh["dur"]]
def frame_img(sh, fi):
    t = fi / 30.0; fr = Frame(sh, t, words_in(sh), fi); fr.zmax = 1.4; fr.szmax = 1.4; fr.scam = (540, 960, 1.0)
    SHOTS[sh["n"] - 1](fr)
    return compose(fr)
def render_shot(sh, path):
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", path + ".tmp.mp4"], stdin=subprocess.PIPE)
    for fi in range(sh["nf"]):
        img = finish(frame_img(sh, fi / 1.0 * 1.0 / 1.0 if False else fi), fi / 30.0, sh["f0"] + fi)
        w = 3
        if fi < w: img = motion_blur(img, 90 * (1 - fi / w), 0)
        elif fi >= sh["nf"] - w: img = motion_blur(img, 90 * (fi - (sh["nf"] - w) + 1) / w, 0)
        ff.stdin.write(img.tobytes())
    ff.stdin.close(); ff.wait(); os.replace(path + ".tmp.mp4", path)
if __name__ == "__main__":
    ST = shot_table(); mode = sys.argv[1]
    if mode == "preview":
        sel = [int(a) for a in sys.argv[2:]] or range(1, len(ST) + 1)
        for n in sel:
            sh = ST[n - 1]; cv2.imwrite(f"{OUT}/pv{n:02d}.jpg", finish(frame_img(sh, int(sh["nf"] * .6)), 1.0, 7)); print("pv", n)
    elif mode == "render":
        w = int(sys.argv[2]); 
        for sh in ST:
            if sh["n"] % 2 == w % 2 or len(sys.argv) > 3 and int(sys.argv[3]) == sh["n"]:
                p = f"{OUT}/s{sh['n']:02d}.mp4"
                if not os.path.exists(p): render_shot(sh, p); print("done", sh["n"], flush=True)
