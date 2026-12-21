"""Lantern Tales, inked cartoon: 'The Day Boston Got Flooded With Molasses' (1919). Brand-new cast + palette on top of lantern_semmelweis' engine.
usage: python lantern_molasses.py preview [n..] | render <worker 0|1>   (needs /home/claude/work/lantern/vo.json)"""
import sys, os, math, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lantern_semmelweis as L
from lantern_semmelweis import *  # noqa  (helpers, engine names)
import ink as I
# ---- locked palette: molasses amber / brick / periwinkle / cream / salmon skin
P.update({"cob": "#2f4a8a", "cob_d": "#1b2c57", "cob_l": "#8aa0d6", "skin": "#f0875a", "skin_d": "#c25a3a", "skin_l": "#fbb98f",
          "cream": "#f4e8c8", "cream_d": "#bdb3d4", "cream_l": "#fff7e0", "ox": "#8a2f22", "ox_d": "#4e1812", "ox_l": "#bf5a45",
          "gold": "#e0a82e", "gold_d": "#8f5a14", "gold_l": "#f6d27a", "sky": "#bcd6ee", "sky_l": "#e3eef8"})
MOL, MOL_D, MOL_L = "#6b3010", "#3e1a08", "#a85c24"
L.CH.clear(); L.CH.update({
    "boss": dict(sx=1.2, sy=.95, coat=P["ox"], coat_d=P["ox_d"], sw=320, nose=(70, 60), hair="#1c120d", kind="boss"),
    "pip": dict(sx=.78, sy=1.14, coat=P["cob"], coat_d=P["cob_d"], sw=170, nose=(36, 46), hair="#6b3a1c", kind="pip"),
    "nora": dict(sx=.74, sy=.88, coat=P["gold"], coat_d=P["gold_d"], sw=150, nose=(26, 28), hair="#3a1f10", kind="nora"),
    "judge": dict(sx=1.02, sy=1.05, coat="#232a45", coat_d="#12162a", sw=250, nose=(52, 52), hair="#f4f1e6", kind="judge")})
L.NH.clear(); L.NH.update({k: 232 * v["sy"] for k, v in L.CH.items()})
sc = L.sc

def hair_and_beard(c, jaw, seed):
    k = c["kind"]; o = []; hc = c["hair"]; sx, sy = c["sx"], c["sy"]
    if k == "boss":  # bowler hat + giant curled handlebar moustache
        dome = blob(0, -200 * sy, 150 * sx, 105, .04, 14, seed + "dome")
        o.append(fill(dome, "#2a2118", 1, seed + "domef")); o.append(outline(dome, 3.6, seed + "domeo", 2))
        brim = sc([(-250, -150), (-130, -176), (130, -176), (250, -150), (210, -122), (0, -136), (-210, -122)], sx, sy)
        o.append(fill(brim, "#2a2118", 1, seed + "brim")); o.append(outline(brim, 3.6, seed + "brimo", 2))
        o.append(ink([(-100, -230 * sy), (-30, -262 * sy), (60, -250 * sy)], w=3, col=P["cream_d"], op=.6, seed=seed + "hat_hl"))
        o.append(fill(sc([(-140, -170), (140, -170), (140, -150), (-140, -150)], sx, sy), P["gold"], .6, seed + "band"))
        for s_ in (-1, 1):
            m = sc([(0, 92), (s_ * 70, 78), (s_ * 150, 96), (s_ * 210, 70), (s_ * 232, 24), (s_ * 206, 44), (s_ * 160, 124), (s_ * 70, 118), (0, 118)], sx, sy)
            m = [(x, y + jaw * .45) for x, y in m]
            o.append(fill(m, hc, 1, seed + f"mo{s_}")); o.append(outline(m, 3, seed + f"moo{s_}", 1))
    elif k == "pip":  # flat cap, big ears are in head; wispy sideburns
        cap = sc([(-196, -70), (-176, -156), (-60, -214), (90, -212), (186, -150), (210, -80), (280, -66), (206, -52), (140, -100), (0, -118), (-120, -100)], sx, sy)
        o.append(fill(cap, P["cob_d"], 1, seed + "cap")); o.append(outline(cap, 3.6, seed + "capo", 2))
        for i in range(7): o.append(fine([(-150 + i * 40, -150 * sy), (-136 + i * 40, -190 * sy)], w=2, op=.7, col=P["cob_l"], seed=seed + f"cf{i}"))
        o.append(fill(blob(0, -226 * sy, 14, 14, .05, 8, seed + "btn"), P["gold"], .3, seed + "btnf"))
        for s_ in (-1, 1):
            sb = sc([(s_ * 168, -40), (s_ * 196, 20), (s_ * 180, 96), (s_ * 150, 40)], sx, sy)
            o.append(fill(sb, hc, 1, seed + f"sb{s_}"))
    elif k == "nora":  # newsboy cap with a button + freckles
        cap = sc([(-210, -40), (-196, -140), (-90, -204), (60, -214), (170, -170), (212, -80), (200, -20), (150, -86), (60, -118), (-60, -112), (-150, -70)], sx, sy)
        o.append(fill(cap, P["ox_l"], 1, seed + "cap")); o.append(outline(cap, 3.6, seed + "capo", 2))
        peak = sc([(-170, -80), (-40, -112), (150, -96), (176, -60), (0, -70), (-150, -50)], sx, sy)
        o.append(fill(peak, P["ox"], .8, seed + "peak")); o.append(outline(peak, 3.2, seed + "peako", 1))
        o.append(fill(blob(0, -218 * sy, 16, 16, .05, 8, seed + "btn"), P["gold_l"], .3, seed + "btnf"))
        for s_ in (-1, 1):
            for j in range(5): o.append(fill(blob(s_ * (40 + j * 18) * sx, (52 + (j % 2) * 14) * sy, 5, 5, .1, 7, seed + f"fr{s_}{j}"), P["skin_d"], .2, seed + f"frf{s_}{j}"))
        for s_ in (-1, 1):
            tuft = sc([(s_ * 196, -20), (s_ * 220, 40), (s_ * 190, 70), (s_ * 176, 10)], sx, sy)
            o.append(fill(tuft, hc, 1, seed + f"tf{s_}"))
    elif k == "judge":  # bald, giant white beard + bushy brows
        for s_ in (-1, 1):
            br = sc([(s_ * 6, -84), (s_ * 40, -118), (s_ * 100, -112), (s_ * 104, -88), (s_ * 50, -80)], sx, sy)
            o.append(fill(br, hc, 1, seed + f"brw{s_}")); o.append(outline(br, 2.8, seed + f"brwo{s_}", 1))
        bd = sc([(-200, -10), (-210, 100), (-170, 220 + jaw * .5), (-90, 330 + jaw * .6), (0, 372 + jaw * .6), (90, 330 + jaw * .6), (170, 220 + jaw * .5), (210, 100), (200, -10), (140, 60), (60, 92), (0, 84), (-60, 92), (-140, 60)], sx, sy)
        o.append(fill(bd, hc, 1, seed + "beard")); o.append(outline(bd, 3.6, seed + "beardo", 2))
        for i in range(10): o.append(fine([(-150 + i * 34, 140), (-140 + i * 34, 230 + (i % 3) * 20), (-146 + i * 34, 290)], w=2, op=.8, seed=seed + f"bh{i}"))
        mo = sc([(-120, 104), (-60, 84), (0, 96), (60, 84), (120, 104), (100, 140), (0, 124), (-100, 140)], sx, sy)
        mo = [(x, y + jaw * .45) for x, y in mo]
        o.append(fill(mo, hc, 1, seed + "mo")); o.append(outline(mo, 3, seed + "moo", 1))
    return "".join(o)
L.hair_and_beard = hair_and_beard

# ------------------------------------------------------------------ sets
def sky_grad(c0, c1, h=1300): return grad("sk", c0, c1, 0, h) + f'<rect width="1080" height="{h}" fill="url(#sk)"/>'
def bricks(x0, y0, x1, y1, col, seed, mortar="#7a3a2a"):
    o = rc(x0, y0, x1, y1, col, 4, seed)
    for i, y in enumerate(range(int(y0) + 30, int(y1), 34)):
        o += fine([(x0 + 6, y), ((x0 + x1) / 2, y + 2), (x1 - 6, y)], w=1.8, op=.55, col=mortar, seed=seed + f"r{i}")
    return o
def windows(x0, y0, cols, rows, dx, dy, col, seed, lit=None):
    o = ""
    for r_ in range(rows):
        for c_ in range(cols):
            x, y = x0 + c_ * dx, y0 + r_ * dy
            o += rc(x, y, x + 44, y + 70, (lit if lit and (r_ + c_) % 2 else col), 3, seed + f"{r_}{c_}") + ink([(x + 22, y), (x + 22, y + 70)], w=2.4, seed=seed + f"m{r_}{c_}") + ink([(x, y + 34), (x + 44, y + 34)], w=2.4, seed=seed + f"h{r_}{c_}")
    return o
def cobbles(y0, base, seed):
    o = f'<path d="M0,{y0}H1080V1920H0Z" fill="{base}"/>'
    for i in range(14):
        for j in range(8):
            if (i + j) % 2 == 0: o += fine([(j * 140 + (i % 2) * 70, y0 + 12 + i * 50), (j * 140 + 62 + (i % 2) * 70, y0 + 16 + i * 50)], w=2.4, op=.6, seed=f"{seed}c{i}{j}")
    return o
def tank(x0, y0, x1, y1, seed, col="#8d96a6"):
    o = rc(x0, y0, x1, y1, col, 6, seed)
    n = int((y1 - y0) / 120)
    for i in range(1, n + 1):
        y = y0 + i * 120; o += ink([(x0, y), ((x0 + x1) / 2, y + 3), (x1, y)], w=7, seed=seed + f"hp{i}")
        for j in range(int((x1 - x0) / 56)): o += fill(blob(x0 + 28 + j * 56, y - 60, 8, 8, .05, 8, seed + f"rv{i}{j}"), P["cob_l"], .2, seed + f"rvf{i}{j}") + ink([(x0 + 22 + j * 56, y - 62), (x0 + 30 + j * 56, y - 66)], w=1.6, seed=seed + f"rg{i}{j}", col="#ffffff", op=.8)
    for j in range(5): o += fine([(x0 + 40 + j * (x1 - x0) / 5, y0 + 10), (x0 + 50 + j * (x1 - x0) / 5, y1 - 10)], w=3, op=.25, col=P["cob_d"], seed=seed + f"sh{j}")
    return o
def set_tank_street():
    o = sky_grad("#a9cdea", "#fbefc8", 1250)
    rr = R("tkst")
    for i in range(5): x = i * 230 - 40; h = rr.u(280, 520); o += bricks(x, 1250 - h, x + 220, 1250, ["#b9553f", "#a0472f", "#c46b4a"][i % 3], f"fb{i}", "#6e3022") + windows(x + 26, 1250 - h + 40, 3, int(h // 150), 62, 120, "#bcd6ee", f"fw{i}", "#f6d27a")
    o += tank(330, 330, 900, 1250, "tk")
    o += poly([(310, 330), (615, 190), (920, 330)], "#6a738a", 6, "tkroof") + rc(590, 120, 640, 200, "#6a738a", 4, "tkpipe")
    o += rc(360, 640, 870, 780, P["cream_l"], 4, "tklab") + text("MOLASSES", 615, 748, 96, "#4e1812")
    o += ink([(300, 1250), (330, 330)], w=5, seed="lad1") + "".join(ink([(304 + i * .4, 1230 - i * 70), (350, 1230 - i * 70)], w=3, seed=f"lr{i}") for i in range(13))
    o += cobbles(1250, "#a88a68", "ts")
    for x in (80, 1000): o += ink([(x, 1260), (x, 880)], w=9, seed=f"lp{x}") + fill(blob(x, 860, 26, 34, 0, 10, f"lm{x}"), P["gold_l"], 0, f"lmf{x}") + outline(blob(x, 860, 26, 34, 0, 10, f"lm{x}"), 4, f"lmo{x}", 1)
    return o
def set_street(day=True):
    o = sky_grad("#a9cdea", "#fbefc8", 1250) if day else sky_grad("#1b2c57", "#bf5a45", 1250)
    rr = R("st2" + str(day))
    for i in range(6):
        x = i * 190 - 20; h = rr.u(380, 700); col = ["#b9553f", "#a0472f", "#c46b4a"][i % 3] if day else ["#4e1812", "#3a1410", "#5a2a22"][i % 3]
        o += bricks(x, 1250 - h, x + 180, 1250, col, f"sb{i}", "#6e3022") + windows(x + 22, 1250 - h + 40, 3, int(h // 150), 52, 120, "#bcd6ee" if day else "#1b2c57", f"sw{i}", "#f6d27a")
    o += cobbles(1250, "#a88a68" if day else "#3a2a30", "sc")
    o += ink([(0, 1252), (540, 1256), (1080, 1252)], w=8, seed="curb")
    return o
def set_tankwall(painted=0.0):
    o = '<rect width="1080" height="1920" fill="#8d96a6"/>'
    for r_ in range(0, 1920, 330):
        o += ink([(0, r_), (540, r_ + 3), (1080, r_)], w=9, seed=f"tw{r_}")
        for c_ in range(24): x = 24 + c_ * 46; o += fill(blob(x, r_ + 30, 9, 9, .05, 8, f"twr{r_}{c_}"), P["cob_l"], .2, f"twrf{r_}{c_}") + fill(blob(x, r_ + 300, 9, 9, .05, 8, f"twq{r_}{c_}"), P["cob_l"], .2, f"twqf{r_}{c_}")
    for c_ in range(0, 1080, 360): o += ink([(c_, 0), (c_ + 4, 960), (c_, 1920)], w=7, seed=f"twv{c_}")
    rr = R("rust")
    for i in range(36): x = rr.u(0, 1080); y = rr.u(0, 1500); o += ink([(x, y), (x + 3, y + rr.u(60, 200))], w=3, col="#7a3a2a", op=.4, seed=f"ru{i}")
    return o
def set_court():
    o = grad("hl", "#5a3a2a", "#3a2418", 0, 1920) + '<rect width="1080" height="1920" fill="url(#hl)"/>'
    for i in range(6): o += rc(30 + i * 175, 120, 170 + i * 175, 1250, "#6a4632" if i % 2 else "#62402e", 3, f"cp{i}")
    o += rc(380, 200, 700, 520, P["cream_l"], 5, "cseal") + fill(blob(540, 360, 100, 100, .02, 14, "cseal2"), P["gold"], .3, "cseal3") + ink([(540, 290), (540, 430)], w=5, seed="scl1") + ink([(470, 320), (610, 320)], w=5, seed="scl2")
    o += planks(1250, 1920, "#3a2418", "cf", ("#2a1a10", "#4a2f21"))
    o += poly([(-20, 1380), (1100, 1380), (1100, 1920), (-20, 1920)], "#5a3a2a", 5, "bench") + ink([(0, 1384), (540, 1388), (1080, 1384)], w=7, seed="bench2")
    return o
def set_office():
    o = '<rect width="1080" height="1920" fill="#d9c8a4"/>' + rc(80, 160, 440, 700, "#bcd6ee", 6, "ow") + ink([(260, 160), (260, 700)], w=5, seed="ow1") + ink([(80, 430), (440, 430)], w=5, seed="ow2")
    for i in range(6): o += rc(560, 180 + i * 90, 1020, 250 + i * 90, ["#8a2f22", "#2f4a8a", "#e0a82e"][i % 3], 3, f"fl{i}")
    o += planks(1250, 1920, "#7a5a3c", "of", ("#6a4a2e", "#5a3e26")) + poly([(-20, 1330), (1100, 1330), (1100, 1920), (-20, 1920)], "#6b4630", 5, "odesk")
    return o

# ------------------------------------------------------------------ props
def p_wave(kq):
    ph = kq * .9; pts = [(-790, 50), (-786, -260), (-740, -540), (-660, -750), (-540, -850), (-420, -810), (-376, -700), (-430, -650)]
    pts += [(-300 + i * 140, -(740 + 26 * math.sin(ph + i * .8))) for i in range(9)] + [(900, 50)]
    o = fill(pts, MOL, 1, "wvf") + outline(pts, 5, "wvo", 3)
    for i in range(4): o += ink([(-700 + i * 30, -120 - i * 150), (-560 + i * 60, -250 - i * 150), (-380 + i * 90, -240 - i * 140)], w=6, col=MOL_L, op=.75, seed=f"wvh{i}")
    for i in range(14): o += fill(blob(-300 + i * 90, -300 - (i * 53) % 380, 22, 12, .1, 8, f"wvb{i}"), MOL_D, .3, f"wvbf{i}", op=.45)
    for i in range(6):
        a = ph + i * 1.7; o += fill(blob(-700 - 30 * ((i * 3) % 5) + 22 * math.sin(a), -820 + 60 * i - 25 * math.cos(a), 16, 20, .1, 8, f"wvd{i}"), MOL, .3, f"wvdf{i}") + sparkle(-700 - 30 * ((i * 3) % 5), -826 + 60 * i, 8, "#f6d27a", f"wvs{i}")
    return o
def p_drop(): return fill([(0, -30), (14, 0), (10, 16), (0, 20), (-10, 16), (-14, 0)], MOL, .4, "dr") + sparkle(-3, -4, 6, "#f6d27a", "drs")
def p_brush(): return rc(-12, -250, 12, 0, "#6b4630", 3.4, "bh") + rc(-34, 0, 34, 60, "#d9c8a4", 3.4, "bf") + poly([(-34, 60), (34, 60), (30, 130), (-30, 130)], MOL, 3.4, "bt")
def p_split(): return poly([(0, -420), (36, -250), (-30, -120), (40, 20), (-20, 160), (0, 330), (70, 330), (80, 160), (20, 20), (90, -120), (30, -250), (50, -420)], "#2a1208", 5, "sp1")
def p_gush(k): h = 120 + 480 * k; return poly([(-70, 0), (70, 0), (160, h * .6), (240, h), (-240, h), (-160, h * .6)], MOL, 5, "gu") + "".join(ink([(-120 + i * 70, 10), (-100 + i * 80, h * .6), (-160 + i * 100, h - 20)], w=5, col=MOL_L, op=.7, seed=f"gl{i}") for i in range(4))
def p_wagon(): return rc(-130, -80, 130, 40, "#7a5a3c", 5, "wg") + "".join(fill(blob(x, 60, 50, 50, .02, 12, f"wh{x}"), P["cream"], .3, f"whf{x}") + outline(blob(x, 60, 50, 50, .02, 12, f"wh{x}"), 5, f"who{x}", 1) + ink([(x - 50, 60), (x + 50, 60)], w=3, seed=f"whs{x}") + ink([(x, 10), (x, 110)], w=3, seed=f"whv{x}") for x in (-80, 80))
def p_barrel(): return poly([(-50, -70), (50, -70), (64, 0), (50, 70), (-50, 70), (-64, 0)], "#7a5a3c", 5, "ba") + ink([(-60, -34), (0, -28), (60, -34)], w=5, seed="ba1") + ink([(-60, 34), (0, 40), (60, 34)], w=5, seed="ba2")
def p_plank(): return rc(-130, -18, 130, 18, "#a07850", 4, "pk") + ink([(-110, 0), (0, 3), (110, 0)], w=2, col=FINE, seed="pk2")
def p_traincar(): return rc(-170, -90, 170, 40, P["ox"], 5, "tc") + rc(-140, -60, -80, -10, "#bcd6ee", 3, "tw1") + rc(-50, -60, 10, -10, "#bcd6ee", 3, "tw2") + rc(80, -60, 140, -10, "#bcd6ee", 3, "tw3") + "".join(fill(blob(x, 54, 30, 30, .02, 10, f"tr{x}"), "#2a2118", .3, f"trf{x}") for x in (-110, 0, 110))
def p_roof(): return poly([(-150, 50), (0, -80), (150, 50)], "#6a738a", 5, "rf") + rc(-120, 50, 120, 90, "#b9553f", 4, "rf2")
def p_gavel(): return rc(-26, -50, 26, 20, "#6b4630", 4, "gv") + rc(-8, 20, 8, 150, "#8a5a36", 3, "gvh")
def p_coin(i): return fill(blob(0, 0, 24, 24, .03, 10, f"co{i}"), P["gold"], .3, f"cof{i}") + outline(blob(0, 0, 24, 24, .03, 10, f"co{i}"), 3.4, f"coo{i}", 1) + ink([(-8, 0), (8, 0)], w=3, seed=f"cos{i}") + sparkle(8, -8, 7, "#fff7e0", f"cosp{i}")
def p_blueprint(): return rc(-300, -200, 300, 200, "#7fa2d6", 6, "bp") + "".join(ink([(-280, -170 + i * 40), (0, -168 + i * 40), (280, -170 + i * 40)], w=1.8, col="#cfe0f6", op=.5, seed=f"bpg{i}") for i in range(9))
def p_stamp(): return rc(-200, -70, 200, 70, "#e8c9c0", 6, "stp", False) + outline([(-200, -70), (200, -70), (200, 70), (-200, 70)], 8, "stpo", 2, col=P["ox"]) + text("APPROVED", 0, 26, 74, P["ox"])
def lbl(fr, s, size, x, y, z=60, k=1.0, col=None, rot=0.0): txt(fr, s, size, x, y, z, max(.01, k), col, rot)

# ------------------------------------------------------------------ shots
def drips(fr, x, y0, y1, n=3, z=30):
    for i in range(n):
        k = (fr.t * .8 + i / n) % 1; prop(fr, "drop", p_drop, (-20, -35, 20, 25), x + i * 46 - 46, y0 + (y1 - y0) * k, 1.0, 0, z, 1 - .3 * k)
def shake(fr, amt, t0, d=.6):
    k = max(0, 1 - (fr.t - t0) / d) if fr.t >= t0 else 0
    if k > 0: fr.scam = (fr.scam[0] + amt * k * math.sin(fr.t * 61), fr.scam[1] + amt * k * math.cos(fr.t * 47), fr.scam[2])
def wave(fr, x, y, s=1.0, z=34):
    kq = int(fr.t * 8) % 8; prop(fr, f"wave{kq}", lambda: p_wave(kq), (-800, -870, 910, 60), x, y, s, 0, z)
def s1(fr):
    cam(fr, (540, 1050, 1.0), (590, 900, 1.14)); put_set(fr, "tankst", set_tank_street)
    for i, (x, y, w) in enumerate(((200, 330, 1.0), (800, 220, .8), (480, 120, .6))):
        prop(fr, f"cloud{i}", lambda i=i: fill(blob(0, 0, 120, 44, .08, 14, f"cl{i}"), "#fffaf0", .4, f"cl{i}f") + outline(blob(0, 0, 120, 44, .08, 14, f"cl{i}"), 3, f"clo{i}", 1), (-150, -70, 150, 70), x + fr.t * 18 * (i + 1), y, w, 0, 2)
    for i in range(3): prop(fr, f"smoke{i}", lambda i=i: fill(blob(0, 0, 40, 34, .1, 10, f"sm{i}"), "#e9e4f2", .3, f"smf{i}", op=.8), (-50, -50, 50, 50), 150 + i * 330 + 10 * math.sin(fr.t + i), 700 - ((fr.t * 60 + i * 80) % 260), .6 + ((fr.t * 60 + i * 80) % 260) / 260, 0, 3)
    for i in range(3): prop(fr, f"bird{i}", lambda i=i: ink([(-22, -8), (0, 6), (22, -8)], w=4, seed=f"brd{i}"), (-30, -20, 30, 20), 1100 - (fr.t * 130 + i * 110) % 1400, 480 + 36 * math.sin(fr.t * 4 + i) + i * 50, 1.0, 0, 4)
    lbl(fr, "BOSTON, 1919", 124, 540, 330, 60, spring(fr.t - .25, 2.0, 6), P["cream_l"])
def s2(fr):
    cam(fr, (540, 1000, 1.0), (560, 1050, 1.16)); put_set(fr, "tankwall", set_tankwall)
    tp = cq(fr, "paints", 0, fr.T * .7); k = ease((fr.t - tp + 1.0) / 1.6)
    if k > .02:
        prop(fr, f"paint{int(k * 20)}", lambda: poly([(0, 0), (1080 * max(.02, k), 0), (1080 * max(.02, k) + 24, 700), (0, 700)], MOL, 0, "pnt") + ink([(0, 700), (540 * k, 706), (1080 * k + 24, 700)], w=5, seed="pnte"), (-10, -10, 1120, 720), 0, 380, 1.0, 0, 8)
    person(fr, "boss", "smug", 330, 1080, .78, "rest", 30, look=(0.3, 0.0))
    person(fr, "pip", "fear", 820, 1250, .62, "rest", 31, look=(-.4, .2), hrot=5 * math.sin(fr.t * 5))
    bx = 640 + 120 * math.sin(fr.t * 3.2); prop(fr, "brush", p_brush, (-40, -260, 40, 140), bx, 1180 + 20 * math.sin(fr.t * 6.4), .8, -20 + 14 * math.sin(fr.t * 3.2), 40)
    drips(fr, 760, 1000, 1450, 3, 12)
    lbl(fr, "creeeak…", 76, 540, 560 + 8 * math.sin(fr.t * 9), 60, spring(fr.t - .5, 2.0, 6), "#f6d27a", 4 * math.sin(fr.t * 7))
def s3(fr):
    cam(fr, (540, 1000, 1.0), (540, 1010, 1.22)); tb = cq(fr, "bursts", 0, fr.T * .75); put_set(fr, "tankwall", set_tankwall)
    shake(fr, 14, tb - .1, .9)
    k = max(0.0, min(1.0, (fr.t - tb + .1) / .5))
    if k > 0:
        prop(fr, "split", p_split, (-100, -430, 110, 340), 540, 850, 1.0 + 2.0 * k, 0, 15, min(1, k * 3))
        kg = max(.02, min(1, (fr.t - tb) / 1.2)); gq = int(kg * 12)
        prop(fr, f"gush{gq}", lambda: p_gush(gq / 12), (-250, -5, 250, 620), 540, 700, 1.9, 0, 20)
        for i in range(10):
            a = i * .63; d = (fr.t - tb) * (500 + i * 60)
            if d > 0: prop(fr, f"rivet", lambda: fill(blob(0, 0, 14, 14, .05, 8, "rvt"), P["cob_l"], .2, "rvtf") + outline(blob(0, 0, 14, 14, .05, 8, "rvt"), 3, "rvto", 1), (-20, -20, 20, 20), 540 + math.cos(a) * d, 850 + math.sin(a) * d * .8 + 420 * (fr.t - tb) ** 2, 1.0, fr.t * 400, 36, max(0, 1 - (fr.t - tb) * .5))
        lbl(fr, "BOOM!", 190, 540, 400, 62, spring(fr.t - tb, 2.4, 5), "#f6d27a", -6)
    person(fr, "pip", "shock", 220, 1620, .55, "up", 33, look=(.3, -.2))
    person(fr, "boss", "shock", 880, 1650, .5, "up", 33, look=(-.3, -.2))
def s4(fr):
    cam(fr, (540, 960, 1.0), (560, 980, 1.12)); put_set(fr, "street", set_street)
    k = ease(fr.t / fr.T); wave(fr, 1850 - 1150 * k, 1330, 1.0, 34)
    person(fr, "nora", "fear", 230, 1560, .62, "up", 36, look=(.6, 0), bob=2, hrot=6 * math.sin(fr.t * 8))
    lbl(fr, "taller than a house!", 70, 540, 300, 60, spring(fr.t - 1.0, 2.0, 6), P["cream_l"], -3)
    prop(fr, "meas", lambda: ink([(-12, 0), (0, 0), (0, -800), (-12, -800), (0, -800)], w=7, col="#f6d27a", seed="ms"), (-20, -810, 10, 10), 100, 1330, 1.0, 0, 50, min(1, fr.t))
def s5(fr):
    cam(fr, (540, 1000, 1.0), (520, 1010, 1.16)); put_set(fr, "street", set_street)
    wave(fr, 840 + 20 * math.sin(fr.t * 20), 1420, 1.0, 34)
    for i in range(10):
        y = 360 + (i * 137) % 900; x = (1300 - (fr.t * 1800 + i * 300)) % 1500 - 200
        prop(fr, "streak", lambda: ink([(-120, 0), (0, 2), (120, 0)], w=7, col="#ffffff", op=.7, seed="sk"), (-130, -8, 130, 8), x, y, 1.0, 0, 52, .7)
    person(fr, "nora", "fear", 230, 1560, .64, "up", 36, look=(.6, 0), bob=3, hrot=6 * math.sin(fr.t * 9))
    lbl(fr, "35 mph", 190, 540, 360, 62, spring(fr.t - .3, 2.2, 6) * (1 + .05 * math.sin(fr.t * 10)), "#f6d27a", -4)
def s6(fr):
    cam(fr, (540, 1000, 1.0), (560, 1020, 1.14)); put_set(fr, "street", set_street)
    wave(fr, 1000 - 500 * ease(fr.t / fr.T), 1480, 1.15, 34)
    for i, (fn, key, bb, sp, y0, rot, s_) in enumerate(((p_wagon, "wagon", (-140, -90, 140, 120), 330, 1100, 2.2, 1.0), (p_barrel, "barrel", (-70, -80, 70, 80), 270, 900, 5.0, 1.0), (p_traincar, "train", (-180, -100, 180, 90), 220, 760, -.8, .9), (p_plank, "plank", (-140, -30, 140, 30), 420, 1250, 7.0, 1.0), (p_roof, "roof", (-160, -90, 160, 100), 300, 600, 1.4, .9))):
        x = 1260 - (fr.t + i * .25) * sp; y = y0 + 60 * math.sin(fr.t * 3 + i) - 30 * (fr.t + i * .2) ** 1
        prop(fr, key, fn, bb, x, y, s_, fr.t * rot * 40, 40)
    motes(fr, 8, "#f6d27a", 45, 6, (100, 300, 980, 1400))
def s7(fr):
    cam(fr, (540, 1000, 1.0), (540, 1100, 1.15)); put_set(fr, "dusk", lambda: set_street(False))
    prop(fr, "dim", lambda: f'<rect width="1080" height="1920" fill="#12162a" fill-opacity=".45"/>', (0, 0, 1080, 1920), 540, 960, 1.0, 0, 6)
    for i in range(21):
        r_, c_ = i // 7, i % 7; x = 150 + c_ * 130 + (r_ % 2) * 30; y = 1000 + r_ * 190
        k = max(.01, spring(fr.t - .15 * (i % 7) - .08 * r_ - .3, 2.0, 7))
        prop(fr, "gl", lambda: p_glow(110, "#ffd98a", .6), (-115, -115, 115, 115), x, y - 50, k * (1 + .05 * math.sin(fr.t * 8 + i)), 0, 39)
        prop(fr, "cd", p_candle, (-70, -10, 70, 220), x, y - 40, .34 * k, 0, 40)
        fk = int(fr.t * 12 + i) % 6; prop(fr, f"fl{fk}", lambda fk=fk: p_flame(fk), (-40, -90, 40, 60), x, y - 52 + 2 * math.sin(fr.t * 20 + i), .36 * k, 3 * math.sin(fr.t * 9 + i), 42)
    lbl(fr, "21", 330, 540, 560, 62, spring(fr.t - .4, 2.0, 6), "#f6d27a")
    person(fr, "nora", "sad", 540, 1700, .5, "rest", 36, look=(0, .3))
def s8(fr):
    cam(fr, (540, 1000, 1.0), (540, 1030, 1.16)); put_set(fr, "office", set_office)
    tp = cq(fr, "anarchists", 0, 1.0)
    person(fr, "boss", "anger" if fr.t > tp - .3 else "smug", 440, 1000, .82, "point", 30, look=(.4, 0), flap=tp - .3 < fr.t < tp + 1.0, hrot=-3 * math.sin(fr.t * 6))
    lbl(fr, "IT WAS ANARCHISTS!", 82, 540, 330, 60, spring(fr.t - tp + .3, 2.2, 6), "#f6d27a", -4)
    prop(fr, "bomb", lambda: fill(blob(0, 0, 54, 54, .03, 12, "bm"), "#14110f", .4, "bmf") + outline(blob(0, 0, 54, 54, .03, 12, "bm"), 4, "bmo", 1) + ink([(0, -54), (14, -86), (40, -96)], w=4, seed="bmf2") + sparkle(46, -102, 14, "#f6d27a", "bms"), (-60, -110, 60, 60), 860, 1500 + 10 * math.sin(fr.t * 4), 1.0, 8 * math.sin(fr.t * 3), 40)
    lbl(fr, "?", 130, 860, 1330, 60, spring(fr.t - tp, 2.0, 6), P["cream_l"], 6)
def s9(fr):
    cam(fr, (540, 960, 1.0), (540, 1010, 1.15)); put_set(fr, "court", set_court)
    prop(fr, "bp", p_blueprint, (-310, -210, 310, 210), 540, 640, 1.0, 0, 20)
    k = ease((fr.t - .5) / 1.2); w_ = 14 + 100 * (1 - k)
    prop(fr, f"wallx{int(k * 12)}", lambda: rc(-280, -120, -280 + 560, 120, "#5c82bf", 4, "bpw") + rc(-200, -120, -200 + w_, 120, "#fff7e0", 4, "bpt") + rc(180 - w_, -120, 180, 120, "#fff7e0", 4, "bpt2"), (-290, -130, 290, 130), 540, 640, 1.0, 0, 21)
    lbl(fr, "TOO THIN!", 120, 540, 940, 62, spring(fr.t - 1.3, 2.2, 6), "#f6d27a", -4)
    person(fr, "judge", "shock" if fr.t > 1.4 else "neutral", 540, 1470, .62, "rest", 30, look=(0, .15))
def s10(fr):
    cam(fr, (540, 980, 1.0), (540, 1020, 1.14)); put_set(fr, "court", set_court)
    tg = cq(fr, "pay", 0, 1.0)
    person(fr, "judge", "anger" if fr.t > tg - .6 else "neutral", 540, 1000, .85, "rest", 30, look=(0, .1), flap=tg - .6 < fr.t < tg + .7)
    g = abs(math.sin(max(0, fr.t - tg + .6) * 6)) if fr.t > tg - .6 and fr.t < tg + 1.0 else 0
    prop(fr, "gavel", p_gavel, (-30, -55, 30, 160), 800, 1350 - 60 * g, 1.2, -50 + 50 * g, 41)
    for i in range(16):
        kk = (fr.t * .7 + i / 16) % 1; x = 120 + (i * 97) % 840; prop(fr, f"coin{i % 3}", lambda i=i: p_coin(i % 3), (-30, -30, 30, 30), x, 240 + kk * 1200, 1.0, fr.t * 200 + i * 40, 44)
    person(fr, "boss", "sad", 200, 1700, .46, "rest", 33, look=(.3, .3))
    lbl(fr, "PAY!", 200, 540, 400, 62, spring(fr.t - tg + .3, 2.2, 6), "#f6d27a", 4)
def s11(fr):
    cam(fr, (540, 1000, 1.0), (540, 1060, 1.14)); put_set(fr, "office", set_office); ts = cq(fr, "sign", 0, 1.4)
    prop(fr, "bp2", p_blueprint, (-310, -210, 310, 210), 540, 1500, .9, 0, 20)
    d = max(0, min(1, (fr.t - ts + .5) / .5)); y = 1200 + 160 * d if fr.t < ts else 1360
    prop(fr, "stamp", p_stamp, (-210, -80, 210, 80), 540, y - 160 * (fr.t < ts - .5) * 0, 0.9, -6, 42, 1.0 if fr.t < ts else 0)
    if fr.t >= ts: prop(fr, "stamped", p_stamp, (-210, -80, 210, 80), 540, 1450, .9 * max(.01, spring(fr.t - ts, 2.6, 5)), -6, 42)
    person(fr, "pip", "joy" if fr.t > ts else "smug", 540, 900, .8, "hold", 30, look=(0, .3))
def s12(fr):
    cam(fr, (540, 960, 1.0), (540, 1010, 1.16)); put_set(fr, "tankwall", set_tankwall); tf = cq(fr, "Fix", 0, 1.6)
    prop(fr, "crack", lambda: I.crack(0, -300, 640, 90, 4.0, "ckm", 3) + I.crack(0, -300, 420, 100, 3.0, "ckm2", 2), (-400, -420, 400, 420), 540, 800, 1.0, 0, 12)
    k = max(.01, spring(fr.t - tf, 2.2, 6))
    prop(fr, "patch", lambda: rc(-260, -90, 260, 90, "#9aa6bc", 6, "pat") + "".join(fill(blob(sx_, sy_, 11, 11, .05, 8, f"pb{sx_}{sy_}"), P["cob_l"], .2, f"pbf{sx_}{sy_}") for sx_ in (-230, 230) for sy_ in (-60, 60)), (-270, -100, 270, 100), 540, 800, k, 0, 14, 1.0 if fr.t >= tf else 0)
    person(fr, "pip", "joy" if fr.t > tf else "smug", 540, 1580, .55, "hold", 30, look=(0, .3))
    lbl(fr, "Lantern Tales", 92, 540, 1780, 60, spring(fr.t - 1.2, 2.0, 6), "#f6d27a")
    if fr.t < tf: prop(fr, "brushx", p_brush, (-40, -260, 40, 140), 860, 1100, .8, -15, 40, .9)
SHOTS = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12]
L.SHOTS = SHOTS

def shot_table():
    n = len(SHOTS); st = [0.0] + [max(0.0, L.SE[i]["t0"] - .12) for i in range(1, n)]; en = st[1:] + [L.VO["total"] + .25]
    return [dict(n=i + 1, t0=st[i], dur=en[i] - st[i], nf=int(round((en[i] - st[i]) * 30)), f0=int(round(st[i] * 30))) for i in range(n)]
def render_shot2(sh, path):  # animation on twos: compose every 2nd frame, re-grain each frame
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", path + ".tmp.mp4"], stdin=subprocess.PIPE)
    base = None
    for fi in range(sh["nf"]):
        if fi % 2 == 0 or base is None: base = L.frame_img(sh, fi)
        img = finish(base.copy(), fi / 30.0, sh["f0"] + fi); w = 3
        if fi < w: img = motion_blur(img, 90 * (1 - fi / w), 0)
        elif fi >= sh["nf"] - w: img = motion_blur(img, 90 * (fi - (sh["nf"] - w) + 1) / w, 0)
        ff.stdin.write(img.tobytes())
    ff.stdin.close(); ff.wait(); os.replace(path + ".tmp.mp4", path)
if __name__ == "__main__":
    ST = shot_table(); mode = sys.argv[1]
    if mode == "preview":
        sel = [int(a) for a in sys.argv[2:]] or range(1, len(ST) + 1)
        for n in sel:
            sh = ST[n - 1]; cv2.imwrite(f"{L.OUT}/pv{n:02d}.jpg", finish(L.frame_img(sh, int(sh["nf"] * .6)), 1.0, 7)); print("pv", n, flush=True)
    elif mode == "render":
        w = int(sys.argv[2])
        for sh in ST:
            if sh["n"] % 2 == w % 2:
                p = f"{L.OUT}/s{sh['n']:02d}.mp4"
                if not os.path.exists(p): render_shot2(sh, p); print("done", sh["n"], flush=True)
