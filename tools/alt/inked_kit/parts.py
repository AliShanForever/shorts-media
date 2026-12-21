"""Reusable anatomy kit: eyes with hooded lids, brows, mouths with teeth, hands with padded fingers, jaw-drop warp."""
import numpy as np, math
from ink import *

P = PAL

def jaw_warp(pts, y_line, drop, width=None, cx=0.0):
    """push every point below y_line down by drop (smoothly), so chin/jowls/beard follow an opening jaw"""
    A = np.asarray(pts, float).copy()
    below = A[:, 1] > y_line
    t = np.clip((A[:, 1] - y_line) / 60.0, 0, 1)
    k = t * t * (3 - 2 * t)
    if width is not None:
        k = k * np.clip(1.2 - np.abs(A[:, 0] - cx) / width, 0, 1)
    A[:, 1] += drop * k * below
    return A

# ---------------- eyes ----------------
def eye(cx, cy, w=34, h=24, look=(0, 0), mode="normal", side=1, skin="skin", seed="eye", lid_tilt=0.0, bags=2):
    """small eye, hooded lid, lilac white, thick lash line. side=+1 right eye(screen right), -1 left.
    modes: normal, blink, angry, shock, smug, fear, sad"""
    o = []
    sk = P[skin]
    if mode == "blink" or mode == "smug_closed":
        # closed lid: skin lid shape + heavy lash curve
        lid = [(cx - w * .6, cy - h * .1), (cx, cy - h * .5), (cx + w * .6, cy - h * .1), (cx + w * .5, cy + h * .25), (cx, cy + h * .38), (cx - w * .5, cy + h * .25)]
        o.append(fill(lid, sk, 0.4, seed + "bl"))
        o.append(ink([(cx - w * .62, cy + h * .05), (cx - w * .2, cy + h * .34), (cx + w * .25, cy + h * .34), (cx + w * .62, cy + h * .02)], w=4.4, seed=seed + "lash", ti=.2, to=.25))
        o.append(fine([(cx - w * .45, cy - h * .38), (cx, cy - h * .62), (cx + w * .45, cy - h * .38)], seed=seed + "crease"))
    else:
        if mode == "shock":
            ew, eh = w * 1.55, h * 1.9
        elif mode == "fear":
            ew, eh = w * 1.3, h * 1.5
        else:
            ew, eh = w, h
        white = blob(cx, cy, ew / 2, eh / 2, 0.04, 12, seed + "wh")
        o.append(fill(white, P["lilac"], 0.5, seed + "w"))
        # pupil
        if mode in ("shock",):
            pr = 2.6
        elif mode in ("angry", "fear"):
            pr = 3.4
        else:
            pr = 5.2
        px, py = cx + look[0] * ew * .25, cy + look[1] * eh * .22 + (eh * .08 if mode not in ("shock", "fear") else 0)
        o.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{pr:.1f}" fill="{INK}"/>')
        if mode not in ("shock", "fear"):
            o.append(f'<circle cx="{px - pr*.35:.1f}" cy="{py - pr*.4:.1f}" r="{pr*.28:.1f}" fill="{P["lilac"]}"/>')
        # hooded lid covering top
        if mode == "shock":
            cover = 0.0
        elif mode == "fear":
            cover = 0.12
        elif mode == "smug":
            cover = 0.62
        elif mode == "angry":
            cover = 0.5
        elif mode == "sad":
            cover = 0.5
        else:
            cover = 0.42
        lidy = cy - eh / 2 + eh * cover
        tilt = lid_tilt
        if mode == "angry":
            tilt = -0.55 * side  # inner corner lower
        if mode == "sad":
            tilt = 0.45 * side
        # lid line endpoints: inner corner is toward face center (x - side*...)
        xi, xo = cx - side * ew * .62, cx + side * ew * .62
        yi, yo = lidy + tilt * eh * .5 * (-1) * -1, lidy - tilt * eh * .5
        if cover > 0:
            lid = [(xi, yi), ((xi + xo) / 2, min(yi, yo) - eh * .08), (xo, yo), (xo, cy - eh), (xi, cy - eh)]
            o.append(fill(lid, sk, 0.3, seed + "lid"))
        # lash line (thick) along lid edge
        lx = [(xi - side * 2, yi + 2), ((xi * .7 + xo * .3), (yi * .7 + yo * .3) - eh * .07), ((xi * .3 + xo * .7), (yi * .3 + yo * .7) - eh * .06), (xo + side * 3, yo + 1)]
        if cover == 0:
            lx = [(cx - ew * .55, cy - eh * .15), (cx - ew * .3, cy - eh * .48), (cx + ew * .3, cy - eh * .48), (cx + ew * .55, cy - eh * .15)]
        o.append(ink(lx, w=4.6, seed=seed + "lash", ti=.15, to=.3))
        # lid crease above
        o.append(fine([(cx - ew * .45, min(yi, yo) - eh * .32), (cx, min(yi, yo) - eh * .5), (cx + ew * .45, min(yi, yo) - eh * .32)], seed=seed + "cr"))
        # lower lid
        o.append(fine([(cx - ew * .5, cy + eh * .25), (cx, cy + eh * .52), (cx + ew * .48, cy + eh * .22)], w=1.9, op=.8, seed=seed + "low"))
    # stacked bags
    for b in range(bags):
        yy = cy + h * (0.85 + 0.42 * b)
        ww = w * (0.55 + 0.12 * b)
        o.append(fine([(cx - ww, yy - 2), (cx - ww * .2, yy + 5), (cx + ww * .5, yy + 3), (cx + ww * .9, yy - 3)], w=1.6, op=.6, seed=seed + f"bag{b}"))
    return "".join(o)

def brow(cx, cy, w=46, mode="normal", side=1, col=INK, thick=7, seed="brow", pale=False):
    """bushy barbed brow. angry: driven down at inner end; shock: up high and arched"""
    inner = -side
    if mode == "angry":
        pts = [(cx + inner * w * .55, cy + 12), (cx, cy - 2), (cx - inner * w * .55, cy - 10)]
    elif mode in ("shock", "fear"):
        pts = [(cx + inner * w * .5, cy - 14), (cx, cy - 26), (cx - inner * w * .55, cy - 14)]
    elif mode == "sad":
        pts = [(cx + inner * w * .55, cy - 12), (cx, cy - 4), (cx - inner * w * .55, cy + 4)]
    elif mode == "smug":
        pts = [(cx + inner * w * .5, cy - 2), (cx, cy - 12), (cx - inner * w * .55, cy - 8)]
    else:
        pts = [(cx + inner * w * .5, cy), (cx, cy - 7), (cx - inner * w * .55, cy - 2)]
    o = [ink(pts, w=thick, col=col, seed=seed, ti=.25, to=.5, pv=.5)]
    # barbs
    rr = R(seed + "barb")
    C = catmull(pts, step=6)
    for i, (x, y) in enumerate(C[::2]):
        a = -math.pi / 2 + rr.n(.5) - inner * .5
        l = rr.u(5, 10)
        o.append(ink([(x, y), (x + math.cos(a) * l, y + math.sin(a) * l)], w=2.4, col=col, seed=seed + f"b{i}", ti=0, to=.9))
    return "".join(o)

# ---------------- mouths ----------------
def mouth_open(cx, cy, w, h, smile=0.0, teeth="cream", seed="mo", gums=False, tongue=True, lower_teeth=True, gap=None, rim="skin_d"):
    """fully drawn open mouth: lip rim, dark interior, tongue, both rows of teeth one by one, gums on grin.
    smile>0 corners up; smile<0 corners down"""
    o = []
    cu = -smile * h * 0.5
    outer = [(cx - w / 2, cy + cu), (cx - w * .3, cy - h * .45), (cx, cy - h * .5), (cx + w * .3, cy - h * .45), (cx + w / 2, cy + cu),
             (cx + w * .34, cy + h * .45), (cx, cy + h * .55), (cx - w * .34, cy + h * .45)]
    inner = [(cx - w * .44, cy + cu * .9), (cx - w * .27, cy - h * .33), (cx, cy - h * .37), (cx + w * .27, cy - h * .33), (cx + w * .44, cy + cu * .9),
             (cx + w * .3, cy + h * .36), (cx, cy + h * .44), (cx - w * .3, cy + h * .36)]
    o.append(fill(outer, P[rim], 0.5, seed + "rim"))
    body = [fill(inner, P["mouth"], 0.3, seed + "in")]
    if gums:
        body.append(fill([(cx - w * .5, cy - h * .6), (cx + w * .5, cy - h * .6), (cx + w * .5, cy - h * .18), (cx, cy - h * .12), (cx - w * .5, cy - h * .18)], P["ox_l"], 0.3, seed + "gum"))
    if tongue:
        body.append(fill(blob(cx + w * .05, cy + h * .38, w * .26, h * .2, .05, 10, seed + "tg"), P["tongue"], .3, seed + "tgf"))
        body.append(fine([(cx + w * .02, cy + h * .25), (cx + w * .05, cy + h * .4)], seed=seed + "tgl"))
    tcol = P["gold"] if teeth == "gold" else P["cream"]
    tcol_d = P["gold_d"] if teeth == "gold" else P["cream_d"]
    rr = R(seed + "teeth")
    # upper row, one by one
    nt = max(4, int(w / 22))
    top_y = cy - h * .37 + (h * .1 if gums else 0)
    for i in range(nt if teeth != "none" else 0):
        x0 = cx - w * .42 + i * (w * .84 / nt)
        x1 = x0 + w * .84 / nt - 1.5
        yb = top_y + h * rr.u(.2, .26) + abs(i - nt / 2) * -1.5
        tooth = [(x0, top_y - 8), (x1, top_y - 8), (x1, yb - 3), ((x0 + x1) / 2, yb + 1.5), (x0, yb - 3)]
        c = tcol if (teeth != "mixed" or rr.u() > .4) else P["gold"]
        if teeth == "gap" and i == nt // 2:
            continue
        body.append(fill(tooth, c, .3, seed + f"t{i}"))
        body.append(fine([(x1, top_y), (x1 - 0.5, yb - 3)], w=1.3, seed=seed + f"tl{i}"))
        if teeth == "gold":
            body.append(fill([(x0 + 2, top_y), (x0 + 5, top_y), (x0 + 4, yb - 6), (x0 + 2, yb - 6)], P["gold_l"], .2, seed + f"tg{i}"))
    if teeth == "none":
        body.append(fill([(cx - w * .5, cy - h * .6), (cx + w * .5, cy - h * .6), (cx + w * .5, cy - h * .2), (cx, cy - h * .1), (cx - w * .5, cy - h * .2)], P["ox_l"], 0.3, seed + "gum2"))
        body.append(fill([(cx - w * .5, cy + h * .6), (cx + w * .5, cy + h * .6), (cx + w * .5, cy + h * .25), (cx, cy + h * .2), (cx - w * .5, cy + h * .25)], P["ox_l"], 0.3, seed + "gum3"))
        lower_teeth = False
    if lower_teeth:
        bot_y = cy + h * .36
        for i in range(nt - 1):
            x0 = cx - w * .36 + i * (w * .72 / (nt - 1))
            x1 = x0 + w * .72 / (nt - 1) - 1.5
            yt = bot_y - h * rr.u(.14, .2)
            tooth = [(x0, bot_y + 8), (x0, yt + 2), ((x0 + x1) / 2, yt - 1), (x1, yt + 2), (x1, bot_y + 8)]
            body.append(fill(tooth, P["cream"] if teeth != "gold" else P["gold"], .3, seed + f"b{i}"))
            body.append(fine([(x1, bot_y), (x1, yt + 2)], w=1.2, seed=seed + f"bl{i}"))
    o.append(clip(f"mc{seed_of(seed)}", inner, "".join(body), 0.3, seed + "in"))
    # lip rim ink
    o.append(ink([outer[0], outer[1], outer[2], outer[3], outer[4]], w=3.6, seed=seed + "ul", ti=.2, to=.2))
    o.append(ink([outer[4], outer[5], outer[6], outer[7], outer[0]], w=3.0, seed=seed + "ll", ti=.25, to=.25))
    o.append(fine([inner[0], inner[1], inner[2], inner[3], inner[4]], w=1.6, seed=seed + "il"))
    return "".join(o)

def mouth_line(cx, cy, w, curve=0.0, seed="ml", tilt=0.0, w_ink=4.0):
    pts = [(cx - w / 2, cy - curve * 10 + tilt), (cx - w * .2, cy + curve * 4), (cx + w * .2, cy + curve * 4), (cx + w / 2, cy - curve * 10 - tilt)]
    o = [ink(pts, w=w_ink, seed=seed, ti=.2, to=.2)]
    # corner ticks
    o.append(fine([(pts[0][0] - 4, pts[0][1] - 5), (pts[0][0] + 1, pts[0][1] + 3)], seed=seed + "c1"))
    o.append(fine([(pts[-1][0] + 4, pts[-1][1] - 5), (pts[-1][0] - 1, pts[-1][1] + 3)], seed=seed + "c2"))
    return "".join(o)

# ---------------- hands ----------------
def finger(x, y, ang, segs, wid, col, seed, nail=True, bend=0.0):
    """chain of padded segments; open outline (base hidden under palm). returns fill_svg, ink_svg, joint pts"""
    pts = [(x, y)]
    a = ang
    for i, L in enumerate(segs):
        a += bend * (0.6 + 0.3 * i)
        x2, y2 = x + math.cos(a) * L, y + math.sin(a) * L
        pts.append((x2, y2)); x, y = x2, y2
    pts = np.array(pts)
    n = len(segs)
    ws = []
    for i in range(n):
        ws += [wid * (1 - .07 * i), wid * (1.1 - .07 * i)]
    ws += [wid * .86 * (1 - .05 * n)]
    poly = stroke_poly(pts, widths=ws, ti=0, to=0.0, wob=0.15, pv=0.04, seed=seed + "tube", endw=1.0)
    tip = pts[-1]; d = pts[-1] - pts[-2]; d /= np.linalg.norm(d)
    nrm = np.array([-d[1], d[0]])
    r = ws[-1] / 2
    cap = [tuple(tip + nrm * r), tuple(tip + d * r * .75 + nrm * r * .72), tuple(tip + d * r * 1.05), tuple(tip + d * r * .75 - nrm * r * .72), tuple(tip - nrm * r)]
    L = len(poly) // 2
    left = list(map(tuple, poly[:L])); right = list(map(tuple, poly[L:]))
    ol = left + cap + right
    f = fill(ol, col, 0.15, seed + "f")
    k = [ink(ol[::max(1, len(ol) // 40)], w=3.0, seed=seed + "o", ti=.05, to=.05, wob=.3)]
    for j in range(1, n):
        p = pts[j]; dd = pts[j] - pts[j - 1]; dd /= np.linalg.norm(dd); nn = np.array([-dd[1], dd[0]])
        k.append(fine([tuple(p + nn * wid * .42), tuple(p + nn * wid * .1 + dd * 2), tuple(p - nn * wid * .15)], w=1.5, seed=seed + f"k{j}"))
        k.append(fine([tuple(p + nn * wid * .3 + dd * 5), tuple(p + nn * wid * .05 + dd * 6)], w=1.1, seed=seed + f"k2{j}"))
    if nail:
        nb = tip - d * r * 1.25
        npts = [tuple(nb + nrm * r * .5), tuple(tip + d * r * .45 + nrm * r * .42), tuple(tip + d * r * .45 - nrm * r * .42), tuple(nb - nrm * r * .5)]
        k.append(fill(npts, P["skin_d"], .15, seed + "nail"))
        k.append(fine(npts, w=1.3, seed=seed + "nl"))
    return f, "".join(k), pts

def hand(pose="open", lit=True, ring=False, scale=1.0, seed="hand"):
    """back of hand, wrist at (0,0), fingers toward +y. pose: open, fist, grip, point, splay."""
    base = P["skin"] if lit else P["skin_d"]
    edge = P["skin_d"] if lit else P["ox_d"]
    s = scale
    behind, front = [], []
    if pose == "fist":
        body = [(-27, 0), (27, 0), (40, 26), (44, 58), (36, 84), (8, 92), (-22, 90), (-40, 74), (-40, 40), (-34, 16)]
        body = [(x * s, y * s) for x, y in body]
        front.append(fill(body, base, .5, seed + "pf"))
        front.append(outline(body, 3.6, seed + "po", 2))
        for i in range(4):
            x = (-25 + i * 17) * s
            front.append(fine([(x - 7 * s, 62 * s), (x, 57 * s), (x + 8 * s, 61 * s)], w=2.2, op=.95, seed=seed + f"kb{i}"))  # knuckle bump
            if i:
                front.append(fine([(x - 8.5 * s, 64 * s), (x - 9 * s, 88 * s)], w=1.8, seed=seed + f"kd{i}"))
            front.append(fine([(x - 3 * s, 74 * s), (x + 3 * s, 75 * s)], w=1.3, seed=seed + f"kc{i}"))
        th = [(-40 * s, 30 * s), (-14 * s, 44 * s), (8 * s, 50 * s), (16 * s, 58 * s), (4 * s, 64 * s), (-20 * s, 58 * s), (-42 * s, 50 * s)]
        front.append(fill(th, base, .3, seed + "th"))
        front.append(ink([th[0], th[1], th[2], th[3], th[4], th[5]], w=3.0, seed=seed + "tho", ti=.1, to=.3))
        nailp = [(6 * s, 52 * s), (14 * s, 56 * s), (10 * s, 60 * s), (3 * s, 58 * s)]
        front.append(fill(nailp, P["skin_d"], .2, seed + "thn")); front.append(fine(nailp, w=1.2, seed=seed + "thnl"))
        ringxy = (8 * s, 72 * s)
    else:
        cfg = {
            "open":  ([98, 92, 86, 79], .06, [[19, 16, 13], [22, 18, 14], [21, 17, 13], [16, 13, 11]], 150),
            "splay": ([122, 101, 80, 58], -.02, [[19, 16, 13], [23, 18, 14], [22, 17, 13], [17, 13, 11]], 160),
            "grip":  ([98, 92, 86, 80], .62, [[17, 14, 11], [19, 15, 12], [18, 14, 11], [14, 12, 9]], 120),
            "point": ([94, 98, 92, 86], .7, [[25, 20, 16], [16, 13, 10], [15, 12, 10], [12, 10, 8]], 130),
        }[pose]
        angs, bend, lens, thang = cfg
        for i in range(4):
            bx = (-21 + i * 14.5) * s
            b = bend if not (pose == "point" and i == 0) else 0.03
            f, k, _ = finger(bx, 46 * s, math.radians(angs[i]), [l * s for l in lens[i]], 17.5 * s * (0.9 if i == 3 else 1), base, seed + f"f{i}", True, b)
            behind.append(f + k)
        palm = [(-24 * s, 0), (24 * s, 0), (32 * s, 22 * s), (33 * s, 48 * s), (18 * s, 56 * s), (0, 58 * s), (-20 * s, 56 * s), (-32 * s, 46 * s), (-32 * s, 20 * s)]
        front.append(fill(palm, base, .4, seed + "pf"))
        front.append(ink([palm[0], palm[8], palm[7]], w=3.4, seed=seed + "ps1", ti=.1, to=.3))
        front.append(ink([palm[1], palm[2], palm[3]], w=3.4, seed=seed + "ps2", ti=.1, to=.3))
        for i in range(4):  # knuckle bumps on the back of the hand
            x = (-21 + i * 14.5) * s
            front.append(fine([(x - 5 * s, 44 * s), (x, 41 * s), (x + 5 * s, 44 * s)], w=1.6, seed=seed + f"kb{i}"))
        front.append(fine([(-10 * s, 14 * s), (-4 * s, 30 * s)], w=1.2, op=.5, seed=seed + "tend1"))
        front.append(fine([(6 * s, 14 * s), (9 * s, 30 * s)], w=1.2, op=.5, seed=seed + "tend2"))
        f, k, _ = finger(-28 * s, 20 * s, math.radians(thang), [19 * s, 16 * s], 18 * s, base, seed + "th", True, .12)
        front.append(f + k)
        ringxy = (-6.5 * s, 62 * s)
    if ring:
        rx, ry = ringxy
        front.append(fill([(rx - 9 * s, ry - 3 * s), (rx + 9 * s, ry - 3 * s), (rx + 9 * s, ry + 4 * s), (rx - 9 * s, ry + 4 * s)], P["gold"], .3, seed + "ring"))
        front.append(fine([(rx - 9 * s, ry - 3 * s), (rx + 9 * s, ry - 3 * s)], w=1.6, seed=seed + "rl"))
        front.append(fill(blob(rx, ry - 4 * s, 6 * s, 5 * s, .05, 8, seed + "gem"), P["ox"], .2, seed + "gemf"))
        front.append(sparkle(rx + 3 * s, ry - 8 * s, 9 * s))
    front.append(dots([(-20 * s, 6 * s), (20 * s, 6 * s), (24 * s, 36 * s), (-24 * s, 36 * s)], 0.5, 1.0, FINE, .5, seed + "pt"))
    return "".join(behind) + "".join(front)


def lit_shape(pts, base, shade, p0, p1, shade_side_pt, w=4.0, seed="ls", light=None, parts=2, extra_inside=""):
    """flat fill + hard diagonal shade split, optional light patches, then ink outline"""
    cid = f"ls{seed_of(seed)}"
    inside = fill(halfplane(p0, p1, shade_side_pt), shade, 0, seed + "hp", smooth=False)
    if light:
        for i, lp in enumerate(light):
            inside += fill(lp, light_col(base), .4, seed + f"lt{i}")
    inside += extra_inside
    return fill(pts, base, .6, seed) + clip(cid, pts, inside, .6, seed) + (outline(pts, w, seed, parts) if w else "")

def light_col(base):
    for k, v in PAL.items():
        if v == base and k + "_l" in PAL:
            return PAL[k + "_l"]
    return base

def tube(pts, widths, col, shade=None, w=4.0, seed="tb", cuff=True, cap_end=True, ink_ends=False):
    """sleeve/leg as variable-width tube with side outlines (ends open so a hand/shoe can sit on them)"""
    poly = stroke_poly(pts, widths=widths, ti=0, to=0, wob=0.6, pv=0.03, seed=seed + "t", endw=1.0)
    L = len(poly) // 2
    left, right = poly[:L], poly[L:]
    o = [fill(list(map(tuple, poly)), col, .3, seed + "f")]
    if shade:
        # shade the right-hand (screen) side strip
        C = catmull(pts, step=2.0)
        inner = np.vstack([right[::-1][:len(C)]])  # placeholder simple: darken one side band
        N = len(left)
        mid = (left + right[::-1]) / 2
        band = np.vstack([right, (mid*0.45 + right[::-1]*0.55)[::-1]])
        o.append(fill(list(map(tuple, band[::3])), shade, .3, seed + "sh"))
    o.append(ink(list(map(tuple, left[::4])), w=w, seed=seed + "l", ti=.1, to=.15))
    o.append(ink(list(map(tuple, right[::4])), w=w, seed=seed + "r", ti=.15, to=.1))
    if ink_ends:
        o.append(ink([tuple(left[-1]), tuple(right[0])], w=w * .8, seed=seed + "e", ti=.2, to=.2))
    return "".join(o), left, right


def plaid(x0, y0, x1, y1, ground, bands, seed="pl"):
    """real plaid: ground + crossing bands (list of (col, width, spacing, offset, opacity))"""
    o = [f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="{ground}"/>']
    for col, w, sp, off, op in bands:
        x = x0 + off
        while x < x1:
            o.append(f'<rect x="{x:.1f}" y="{y0}" width="{w}" height="{y1-y0}" fill="{col}" fill-opacity="{op}"/>')
            x += sp
        y = y0 + off
        while y < y1:
            o.append(f'<rect x="{x0}" y="{y:.1f}" width="{x1-x0}" height="{w}" fill="{col}" fill-opacity="{op}"/>')
            y += sp
    return "".join(o)

def stubble(region, density=1.2, seed="stb", col=INK):
    return ticks(region, density, 5, 1.7, None, col, .85, seed, angj=0.4)

def skin_ticks(region, density=0.25, seed="skt"):
    return ticks(region, density, 5, 1.4, None, FINE, .6, seed)
