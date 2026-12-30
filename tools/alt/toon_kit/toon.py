"""TOON KIT (Style 3, "anime family story"): thick-ink 2D anime characters, sets and props drawn with cairo.
World = 1080x1920. Characters: Char(...).draw(g, x, y, s, t, ...) with (x,y) = middle of the FACE, s = scale
(1.55 close-up, 1.15 medium, 0.7 two-shot far, 0.45 full body). See README.md for the full guide."""
import math, random
import cairocffi as C
INK = (.09, .06, .09)
def hx(c):
    if isinstance(c, str): c = c.lstrip('#'); c = c if len(c) == 6 else ''.join(x+x for x in c); return tuple(int(c[i:i+2], 16)/255 for i in (0, 2, 4))
    return c
def mul(c, k): c = hx(c); return tuple(max(0, min(1, v*k)) for v in c)
def mixc(a, b, k): a, b = hx(a), hx(b); return tuple(x+(y-x)*k for x, y in zip(a, b))
def cl(x, a=0., b=1.): return max(a, min(b, x))
def ease(x): x = cl(x); return x*x*(3-2*x)
def back(x): x = cl(x); return 1+2.7*(x-1)**3+1.7*(x-1)**2
def lerp(a, b, k): return a+(b-a)*k
def seg(t, a, b): return ease((t-a)/(b-a))
# ---------- path helpers ----------
def poly(g, pts, close=True):
    g.move_to(*pts[0]); [g.line_to(*p) for p in pts[1:]]
    if close: g.close_path()
def smooth(g, P, close=True, k=.5, start=True):
    n = len(P); q = (lambda i: P[i % n]) if close else (lambda i: P[cl(i, 0, n-1)])
    if start: g.move_to(*P[0])
    for i in range(n if close else n-1):
        a, b, c, d = q(i-1), q(i), q(i+1), q(i+2)
        g.curve_to(b[0]+(c[0]-a[0])*k/3, b[1]+(c[1]-a[1])*k/3, c[0]-(d[0]-b[0])*k/3, c[1]-(d[1]-b[1])*k/3, *c)
    if close: g.close_path()
def rr(g, x, y, w, h, r=20):
    r = min(r, w/2, h/2); g.new_sub_path(); g.arc(x+w-r, y+r, r, -math.pi/2, 0); g.arc(x+w-r, y+h-r, r, 0, math.pi/2); g.arc(x+r, y+h-r, r, math.pi/2, math.pi); g.arc(x+r, y+r, r, math.pi, 1.5*math.pi); g.close_path()
def ell(g, x, y, a, b, rot=0):
    g.save(); g.translate(x, y); g.rotate(rot); g.scale(max(a, .01), max(b, .01)); g.new_sub_path(); g.arc(0, 0, 1, 0, 2*math.pi); g.restore()
def fill(g, c, a=1., keep=False): g.set_source_rgba(*hx(c), a); (g.fill_preserve if keep else g.fill)()
def ink(g, c=None, lw=7, line=INK, a=1.):
    """fill (optional) + ink outline of the current path"""
    if c is not None: fill(g, c, a, True)
    g.set_line_width(lw); g.set_line_join(C.LINE_JOIN_ROUND); g.set_line_cap(C.LINE_CAP_ROUND); g.set_source_rgba(*hx(line), 1); g.stroke()
def line(g, pts, lw=5, c=INK, a=1., sm=True):
    (smooth(g, pts, False) if sm and len(pts) > 2 else poly(g, pts, False)); g.set_line_width(lw); g.set_line_cap(C.LINE_CAP_ROUND); g.set_line_join(C.LINE_JOIN_ROUND); g.set_source_rgba(*hx(c), a); g.stroke()
def shaded(g, path, c, shade=.72, sx=.35, x0=-150, x1=150, lw=7):
    """fill, cel-shadow on the right side, outline. path = function that adds the path"""
    path(g); fill(g, c); g.save(); path(g); g.clip(); xs = lerp(x0, x1, 1-sx)
    smooth(g, [(xs, -2000), (xs-18, 0), (xs+10, 400), (xs-10, 2500), (3000, 2500), (3000, -2000)], True, .3); fill(g, (.10, .04, .16), 1-shade); g.restore(); path(g); ink(g, None, lw)
TEXT = {}  # on-screen writing translated by run_toon.py from the story's TR[lang]['text']
def text(g, s, x, y, size, c=INK, font='Kalam', bold=True, center=True, rot=0, a=1.):
    s = TEXT.get(s, s); g.save(); g.translate(x, y); g.rotate(rot); g.select_font_face(font, C.FONT_SLANT_NORMAL, C.FONT_WEIGHT_BOLD if bold else C.FONT_WEIGHT_NORMAL); g.set_font_size(size)
    w = g.text_extents(s)[4]; g.move_to(-w/2 if center else 0, 0); g.set_source_rgba(*hx(c), a); g.show_text(s); g.restore(); return w
def glow(g, x, y, r, c, a=.6):
    p = C.RadialGradient(x, y, 0, x, y, r); p.add_color_stop_rgba(0, *hx(c), a); p.add_color_stop_rgba(1, *hx(c), 0); g.set_source(p); ell(g, x, y, r, r); g.fill()
def vgrad(g, x, y, w, h, c0, c1):
    p = C.LinearGradient(0, y, 0, y+h); p.add_color_stop_rgb(0, *hx(c0)); p.add_color_stop_rgb(1, *hx(c1)); g.set_source(p); g.rectangle(x, y, w, h); g.fill()
def spikes(g, x0, x1, n, yv, yt, lean=.25, seed=1, start=True):
    """jagged hair edge from x0 to x1: n tips at ~yt, valleys at ~yv (continues the current path)"""
    r = random.Random(seed); w = (x1-x0)/n
    for i in range(n):
        a = x0+i*w; b = a+w; tx = a+w*(.5+lean); ty = yt+r.uniform(-14, 14); vy = yv+r.uniform(-12, 12) if i < n-1 else yv
        cx, cy = g.get_current_point(); g.curve_to(cx+w*.06, lerp(cy, ty, .45), tx-w*.3, lerp(cy, ty, .85), tx, ty); g.curve_to(tx+w*.02, lerp(ty, vy, .3), b-w*.12, lerp(ty, vy, .6), b, vy)
# ---------- hands ----------
def hand(g, x, y, s, rot, skin, kind='grip', flip=1, lw=6):
    g.save(); g.translate(x, y); g.rotate(rot); g.scale(s*flip, s); sk = hx(skin)
    if kind == 'grip':   # fist holding something, fingers toward +x
        smooth(g, [(-38, -30), (0, -40), (36, -30), (44, 0), (34, 32), (-4, 40), (-40, 28)]); ink(g, sk, lw)
        for k in (-15, 3, 21): line(g, [(12, k), (28, k+1), (42, k+1)], 4)
        smooth(g, [(-20, -34), (6, -52), (30, -46), (26, -28), (0, -24)]); ink(g, sk, lw)
    elif kind == 'palm':  # open flat hand, fingers toward +x
        for i, (yy, L) in enumerate(((-25, 60), (-8, 72), (9, 68), (25, 52))):
            g.save(); g.translate(26, yy); g.rotate((i-1.5)*.07); rr(g, -14, -10, L, 20, 10); ink(g, sk, lw); g.restore()
        smooth(g, [(-46, -26), (0, -36), (38, -34), (44, 0), (38, 34), (0, 36), (-46, 26)]); fill(g, sk); line(g, [(-46, -26), (0, -36), (34, -36)], lw); line(g, [(-46, 26), (0, 36), (34, 36)], lw)
        smooth(g, [(-14, -30), (10, -58), (32, -64), (36, -50), (16, -34)]); ink(g, sk, lw)
    elif kind == 'point':
        rr(g, 14, -28, 80, 22, 11); ink(g, sk, lw); smooth(g, [(-40, -28), (0, -38), (34, -28), (40, 2), (30, 32), (-6, 36), (-40, 26)]); ink(g, sk, lw)
        for k in (-4, 12): line(g, [(12, k), (38, k)], 4)
    g.restore()
def limb(g, pts, w0, w1, c, lw=7):
    """sleeve/arm: shoulder -> elbow -> wrist, half widths w0 (upper) and w1 (wrist), flat cuff at the wrist"""
    a, b, d = pts; an = math.atan2(d[1]-b[1], d[0]-b[0]); g.save(); g.set_line_join(C.LINE_JOIN_ROUND); wm = (w0+w1)/2
    def fore(e): nx, ny = -math.sin(an), math.cos(an); poly(g, [(b[0]+nx*(wm+e), b[1]+ny*(wm+e)), (d[0]+nx*(w1+e)+math.cos(an)*e, d[1]+ny*(w1+e)+math.sin(an)*e), (d[0]-nx*(w1+e)+math.cos(an)*e, d[1]-ny*(w1+e)+math.sin(an)*e), (b[0]-nx*(wm+e), b[1]-ny*(wm+e))]); g.fill()
    for col, e in ((INK, lw), (c, 0)):
        g.set_source_rgb(*hx(col)); g.set_line_cap(C.LINE_CAP_ROUND); g.set_line_width(2*(wm+e)); poly(g, [a, b], False); g.stroke(); ell(g, a[0], a[1], w0+e, w0+e); g.fill(); fore(e)
    g.restore(); return an
def ik(a, d, l1, l2, bend=1):
    dx, dy = d[0]-a[0], d[1]-a[1]; D = math.hypot(dx, dy) or 1; D2 = min(D, (l1+l2)*.995); x = (l1*l1-l2*l2+D2*D2)/(2*D2); h = math.sqrt(max(0, l1*l1-x*x)); ux, uy = dx/D, dy/D
    return (a[0]+ux*x-uy*h*bend, a[1]+uy*x+ux*h*bend)
GEO = dict(  # W half face, jaw, chin y, eye y, eye dx, eye rx, ry, shoulder half width, brow y
    kid=dict(W=150, J=122, H=205, ey=66, ex=77, rx=44, ry=50, sh=165, by=-8),
    teen=dict(W=146, J=120, H=222, ey=54, ex=74, rx=41, ry=42, sh=185, by=-14),
    adult=dict(W=146, J=130, H=246, ey=38, ex=68, rx=36, ry=27, sh=240, by=-22),
    elder=dict(W=146, J=128, H=240, ey=42, ex=68, rx=33, ry=23, sh=215, by=-14))
class Char:
    """age kid|teen|adult|elder; sex m|f; hair: spiky|side|short|curly|pigtails|braid|long|bun|bald ; beard None|full|mustache|stubble|goatee
    outfit: school|tshirt|kurta|shirt|hoodie|kameez|frock|sweater ; c1 main, c2 second, c3 trim ; cover = dupatta colour over the hair ; shawl colour ; cap colour (topi) ; glasses bool"""
    def __init__(s, age='kid', sex='m', skin='#f0b886', hair='spiky', hc='#2a1a2e', outfit='school', c1='#1f7a55', c2='#f4f2f8', c3='#e8c14a', beard=None, glasses=False, cover=None, shawl=None, cap=None, iris='#8a4a14', grey=False, seed=1, flower=None):
        s.__dict__.update({k: v for k, v in locals().items() if k != 's'}); s.G = dict(GEO[age])
        if sex == 'f' and age in ('adult', 'elder'): s.G.update(rx=s.G['rx']+(4 if age == 'adult' else 0), ry=s.G['ry']+(7 if age == 'adult' else 1), sh=s.G['sh']-42, J=118, H=s.G['H']-12)
    # ---- head
    def face(s, g):
        G = s.G; W, J, H = G['W'], G['J'], G['H']; y1 = lerp(40, H, .42); g.move_to(-W, -70); g.curve_to(-W-3, 0, -W-1, 50, -J-6, y1); g.curve_to(-J+10, lerp(40, H, .72), -J*.52, H, 0, H)
        g.curve_to(J*.52, H, J-10, lerp(40, H, .72), J+6, y1); g.curve_to(W+1, 50, W+3, 0, W, -70); g.curve_to(W, -190, -W, -190, -W, -70); g.close_path()
    def eye(s, g, sx, op, look, happy, wide):
        G = s.G; rx, ry = G['rx'], G['ry']*(1+.18*wide); old = s.age in ('adult', 'elder'); g.save(); g.translate(sx*G['ex'], G['ey'])
        if happy or op < .1:
            k = -1 if happy else 1; line(g, [(-rx, 6*-k), (-rx*.5, k*16), (0, k*22), (rx*.5, k*16), (rx, 6*-k)], 9)
            if s.sex == 'f': line(g, [(sx*rx, -4), (sx*(rx+13), -13)], 6)
            g.restore(); return
        lid = lerp(ry*.75, -ry, cl(op)); shape = lambda: smooth(g, [(-rx, 4), (-rx*.72, max(-ry*.72, lid)), (0, max(-ry, lid)), (rx*.72, max(-ry*.72, lid)), (rx, 4), (rx*.62, ry*.8), (0, ry), (-rx*.62, ry*.8)], True, 1)
        shape(); fill(g, '#ffffff'); g.save(); shape(); g.clip(); ix, iy = look[0]*rx*.42, look[1]*ry*.35+(2 if old else 4); ir = ry*(.66 if not old else .82)*(1-.22*wide)
        ell(g, ix, iy, ir*.86, ir); fill(g, mul(s.iris, .55)); ell(g, ix, iy+ir*.18, ir*.74, ir*.78); fill(g, s.iris); ell(g, ix, iy+ir*.45, ir*.5, ir*.38); fill(g, mixc(s.iris, '#ffd890', .5), .8)
        ell(g, ix, iy, ir*.4, ir*.5); fill(g, INK); ell(g, ix-ir*.32, iy-ir*.4, ir*.27, ir*.3); fill(g, '#ffffff'); ell(g, ix+ir*.3, iy+ir*.42, ir*.13, ir*.14); fill(g, '#ffffff', .9)
        g.rectangle(-rx-5, max(-ry, lid)-10, 2*rx+10, 10+ry*.42); fill(g, (.35, .28, .5), .28); g.restore()
        top = [(-rx-2, 6), (-rx*.72, max(-ry*.72, lid)-1), (0, max(-ry, lid)-2), (rx*.72, max(-ry*.72, lid)-1), (rx+2, 6)]; line(g, top, 7 if old and s.sex == 'm' else 11)
        if s.sex == 'f': line(g, [(sx*(rx-2), -6), (sx*(rx+15), -20)], 7); line(g, [(sx*(rx-9), -18), (sx*(rx+4), -34)], 5)
        line(g, [(-rx*.5, ry*.92), (0, ry+1), (rx*.55, ry*.86)], 4); 
        if op > .5: line(g, [(-rx*.7, max(-ry, lid)-13), (0, max(-ry, lid)-18), (rx*.7, max(-ry, lid)-13)], 3, mul(s.skin, .6), .8)
        g.restore()
    def mouth(s, g, kind, m):
        H = s.G['H']; y = lerp(s.G['ey']+s.G['ry'], H, .54 if s.age in ('kid', 'teen') else .58); g.save(); g.translate(0, y)
        if kind == 'talk': kind = 'open' if m > .14 else 'soft'
        if kind == 'soft': line(g, [(-20, 0), (0, 5), (20, 0)], 6)
        elif kind == 'sad': line(g, [(-26, 9), (0, -5), (26, 9)], 7)
        elif kind == 'wavy': line(g, [(-30, 6), (-15, -4), (0, 5), (15, -4), (30, 6)], 7)
        elif kind == 'flat': line(g, [(-20, 0), (20, 0)], 6)
        elif kind == 'smile': line(g, [(-34, -6), (-16, 9), (0, 12), (16, 9), (34, -6)], 7)
        else:
            w, h = dict(open=(24+8*m, 9+30*m), grin=(46, 36), o=(20, 27))[kind]
            def p():
                if kind == 'grin': g.move_to(-w, -10); g.curve_to(-w*.4, -4, w*.4, -4, w, -10); g.curve_to(w*.75, h, -w*.75, h, -w, -10); g.close_path()
                else: ell(g, 0, 4, w, h)
            p(); fill(g, '#5a1420'); g.save(); p(); g.clip(); ell(g, 0, 4+h*.85, w*.75, h*.6); fill(g, '#e8707a')
            if kind == 'grin' or m > .3: g.rectangle(-w, -h-4 if kind != 'grin' else -14, 2*w, h*.55 if kind != 'grin' else 17); fill(g, '#ffffff')
            g.restore(); p(); ink(g, None, 6)
        g.restore()
    def hairback(s, g, sway):
        c = s.hc; W = s.G['W']
        if s.cover: return
        if s.hair in ('long',): shaded(g, lambda g: smooth(g, [(-W-30, -60), (-W-46+sway, 160), (-W-20+sway, 330), (-60, 350), (60, 350), (W+20+sway, 330), (W+46+sway, 160), (W+30, -60), (0, -200)], True, .9), mul(c, .85))
        if s.hair == 'pigtails':
            for k in (-1, 1): 
                shaded(g, lambda g: smooth(g, [(k*(W+4), 20), (k*(W+66), 10+abs(sway)), (k*(W+92)+sway, 90), (k*(W+62)+sway*1.6, 196), (k*(W+34)+sway, 120), (k*(W+6), 70)], True, .95), c, x0=k*(W+50)-50, x1=k*(W+50)+50); ell(g, k*(W+12), 42, 17, 19); ink(g, s.flower or '#ff5a7a', 5)
        if s.hair == 'bun': ell(g, 0, -222, 66, 58); ink(g, c, 7)
        if s.hair == 'curly': 
            for i in range(11): a = math.pi*(1.08+i*.084-.0); a = math.pi*(.93+i*.114); ell(g, math.cos(a)*(W+14), -40+math.sin(a)*178, 52, 52); ink(g, c, 7)
    def hairfront(s, g, turn):
        c = s.hc; W = s.G['W']; st = s.hair; d = turn*9; hl = mixc(c, '#c9a8d8', .38)
        def cap(top=-206, side=66, tuft=False):
            g.move_to(-W-14, side); g.curve_to(-W-34, -40, -W-22, -170, -70, top+14)
            if tuft: g.curve_to(-40, top, -14, top-8, 22, top-46); g.curve_to(20, top-22, 30, top-8, 38, top+2); g.curve_to(56, top-6, 76, top-14, 96, top-16); g.curve_to(84, top+2, 84, top+12, 92, top+24)
            else: g.curve_to(-20, top-6, 40, top-6, 92, top+24)
            g.curve_to(W+18, -170, W+34, -40, W+14, side)
        if s.cover: g.save(); g.translate(d, 0); g.move_to(-W+4, 10); g.curve_to(-W+16, -90, -60, -128, 0, -134); g.curve_to(60, -128, W-16, -90, W-4, 10); g.line_to(W+22, -40); g.curve_to(130, -232, -130, -232, -W-22, -40); g.close_path(); ink(g, c, 6); line(g, [(0, -134), (3, -165)], 4); g.restore(); return
        def path(g):
            if st == 'spiky': cap(tuft=True); g.curve_to(W+4, 40, W-8, 10, W-12, -26); g.line_to(W-14, -34); spikes(g, W-14, -W+14, 5, -52, 18+0*d, -.0, s.seed); g.curve_to(-W+8, 10, -W-2, 40, -W-14, 66); g.close_path()
            elif st in ('side', 'long'):
                L = 66 if st == 'side' else 120; cap(side=L); g.curve_to(W+2, 40, W-6, 0, W-12, -40); g.curve_to(W-30, -96, 40, -128, -34+d, -150); g.curve_to(-50, -96, -98, -52, -W+12, -34); g.curve_to(-W+6, 0, -W-2, 40, -W-14, L); g.close_path()
            elif st in ('pigtails', 'braid', 'bun'): cap(side=52); g.curve_to(W+2, 20, W-8, -10, W-12, -34); g.line_to(W-12, -38)
            if st == 'pigtails': spikes(g, W-12, -W+12, 7, -34, -6, 0, s.seed); g.curve_to(-W+6, 0, -W-2, 30, -W-14, 52); g.close_path()
            if st in ('braid', 'bun'): g.curve_to(W-24, -100, 50, -140, d, -162); g.curve_to(-50, -140, -W+24, -100, -W+12, -38); g.curve_to(-W+6, 0, -W-2, 30, -W-14, 52); g.close_path()
            if st in ('short', 'curly'): cap(top=-214, side=30); g.curve_to(W, 10, W-6, -30, W-14, -66); g.curve_to(W-24, -112, 60, -122, 0, -118); g.curve_to(-60, -122, -W+24, -112, -W+14, -66); g.curve_to(-W+6, -30, -W, 10, -W-14, 30); g.close_path()
        if st == 'bald':
            for k in (-1, 1): smooth(g, [(k*(W-6), -60), (k*(W+16), -40), (k*(W+14), 30), (k*(W-4), 20)]); ink(g, c, 6)
            return
        path(g); fill(g, c); g.save(); path(g); g.clip(); smooth(g, [(95, -400), (80, -100), (120, 100), (400, 100), (400, -400)]); fill(g, (.05, .0, .1), .28)
        for i, x in enumerate((-118, -72, -28, 30, 82, 122)):
            y = -150+abs(x)*.5; smooth(g, [(x+8, y), (x+2, y+34), (x-10, y+74), (x-6, y+34)]); fill(g, '#c8c4c8' if s.grey else hl, .95 if s.grey else .55)
        for x in (-50, 8, 60): line(g, [(x*.7, -205), (x*1.05, -140), (x*1.25, -70)], 3.5, INK, .7)
        g.restore(); path(g); ink(g, None, 7.5)
        if st == 'braid': line(g, [(d*.3, -196), (d, -162)], 4)
        if s.flower and st in ('bun', 'long', 'braid'):
            for i in range(5): ell(g, 118+16*math.cos(i*1.257), -128+16*math.sin(i*1.257), 12, 12); ink(g, s.flower, 4)
            ell(g, 118, -128, 8, 8); fill(g, '#ffe27a')
    def beardd(s, g):
        G = s.G; W, J, H, c = G['W'], G['J'], G['H'], ('#efe9e6' if s.grey == 'white' else s.hc); my = lerp(G['ey']+G['ry'], H, .58)
        if s.beard == 'stubble': g.save(); s.face(g); g.clip(); smooth(g, [(-W-10, 60), (-70, my-42), (0, my-50), (70, my-42), (W+10, 60), (W, H+20), (-W, H+20)], True, .8); fill(g, mixc(s.skin, s.hc, .6), .30); g.restore()
        if s.beard == 'full':
            smooth(g, [(-W-2, 34), (-W+12, 78), (-92, my-30), (-50, my-44), (0, my-38), (50, my-44), (92, my-30), (W-12, 78), (W+2, 34), (J+8, my+6), (J*.6, H+14), (0, H+34), (-J*.6, H+14), (-J-8, my+6)], True, .8); ink(g, c, 7); r = random.Random(4)
            for i in range(26): x = r.uniform(-84, 84); y = r.uniform(my+34, H+8); line(g, [(x, y), (x+x*.03, y+13)], 3, '#d8d0c8' if s.grey else mixc(c, '#ffffff', .25), .8)
            ell(g, 0, my+3, 42, 21); fill(g, s.skin)
        if s.beard == 'goatee': smooth(g, [(-34, H-32), (0, H-38), (34, H-32), (22, H+16), (0, H+26), (-22, H+16)]); ink(g, c, 6)
        if s.beard in ('full', 'mustache'): smooth(g, [(0, my-32), (34, my-40), (70, my-18), (84, my-4), (48, my-6), (12, my-13), (0, my-16), (-12, my-13), (-48, my-6), (-84, my-4), (-70, my-18), (-34, my-40)], True, .9); ink(g, c, 6)
    def head(s, g, t, look=(0, 0), op=1., brow=0., wide=0., mouth='soft', m=0., tear=0., blush=0., sweat=0., turn=0., happy=False, back=False, browy=0.):
        G = s.G; W, H, sk = G['W'], G['H'], hx(s.skin); sway = 5*math.sin(t*1.7+s.seed); old = s.age in ('adult', 'elder')
        s.hairback(g, sway)
        if s.cover:  # dupatta behind the head
            shaded(g, lambda g: smooth(g, [(-W-26, 40), (-W-34, -80), (-110, -200), (0, -236), (110, -200), (W+34, -80), (W+26, 40), (W+44, 190), (W+20, 330), (-W-20, 330), (-W-44, 190)], True, .95), s.cover, .75)
        for k in (-1, 1):
            if not s.cover: smooth(g, [(k*(W-8), 14), (k*(W+24), 6), (k*(W+30), 46), (k*(W+8), 94), (k*(W-10), 88)]); ink(g, sk, 7); line(g, [(k*(W+14), 32), (k*(W+6), 54), (k*(W+10), 68)], 3.5, mul(sk, .6))
        if back:
            if s.cover: shaded(g, lambda g: smooth(g, [(-W-26, 40), (-W-34, -80), (-110, -200), (0, -236), (110, -200), (W+34, -80), (W+26, 40), (W+30, 190), (0, 260), (-W-30, 190)], True, .95), s.cover); return
            shaded(g, lambda g: smooth(g, [(-W-14, 40), (-W-24, -80), (-100, -205), (0, -230), (100, -205), (W+24, -80), (W+14, 40), (W-20, 130), (60, 165), (0, 158), (-60, 165), (-W+20, 130)], True, .95), s.hc)
            for x in (-90, -45, 10, 70): line(g, [(x*.6, -190), (x, -90), (x*1.1, 40)], 4, mixc(s.hc, '#c9a8d8', .4), .6)
            if s.hair == 'braid': [(ell(g, sway*i*.25, 170+i*46, 30-i*2, 30), ink(g, s.hc, 6)) for i in range(6)]
            return
        s.face(g); fill(g, sk); g.save(); s.face(g); g.clip()
        smooth(g, [(W*.62, -200), (W*.55, 60), (W*.70, H*.6), (W*.3, H+30), (400, H+30), (400, -200)], True, .6); fill(g, mul(sk, .8), .75)
        g.rectangle(-300, -300, 600, 300+(-18 if s.hair in ('spiky',) else -70)); fill(g, mul(sk, .72), .55)
        d = turn*24
        for k in (-1, 1): ell(g, k*98+d, G['ey']+G['ry']+22, 34, 19); fill(g, '#f0605a', .16+.38*blush)
        g.restore(); s.face(g); ink(g, None, 8); s.beardd(g); g.save(); g.translate(d, look[1]*3)
        if blush > .5: [line(g, [(k*98+i*13+4, G['ey']+G['ry']+14), (k*98+i*13-4, G['ey']+G['ry']+30)], 3.5, '#e0483e', .8) for k in (-1, 1) for i in (-1, 0, 1)]
        blink = ((t*.31+s.seed*.37) % 1) < .035; o = 0 if blink and op > .3 and not happy else op
        for k in (-1, 1): s.eye(g, k, o, look, happy, wide)
        for k in (-1, 1):  # brows: brow>0 worried, <0 angry
            bx = k*G['ex']; by = G['by']-10*wide-browy; ln = 40 if not old else 44; a = [(bx-k*ln, by-16*brow), (bx, by-9-4*brow), (bx+k*ln, by+10*brow+2)]; line(g, a, (9 if s.sex == 'f' else 13) if old else 9, '#e6e0dc' if s.grey == 'white' else mul(s.hc, .9))
        ny = lerp(G['ey'], H, .36)
        if old and s.sex == 'm': line(g, [(8, G['ey']-8), (20, ny), (24, ny+22), (2, ny+27), (-14, ny+20)], 5)
        elif old: line(g, [(10, ny-14), (15, ny+10), (-2, ny+15)], 5)
        else: line(g, [(5, ny-3), (9, ny+7), (0, ny+11)], 5)
        if s.age == 'elder' or (s.age == 'adult' and s.grey):
            wc = mul(sk, .62)
            for y in ((-66, -50, -82) if not s.cover else (-62, -46)): line(g, [(-52, y), (0, y-6), (52, y)], 3, wc, .7)
            for k in (-1, 1): line(g, [(k*36, G['ey']+36), (k*68, G['ey']+46), (k*98, G['ey']+36)], 3, wc, .8); line(g, [(k*44, ny+24), (k*62, ny+50), (k*60, ny+72)], 3.5, wc, .8 if s.beard != 'full' else 0)
        if s.glasses:
            for k in (-1, 1): ell(g, k*G['ex'], G['ey']+2, G['rx']+16, G['rx']+12); fill(g, '#dff2ff', .16, True); ink(g, None, 7, '#3a2a2a')
            line(g, [(-G['ex']+G['rx']+15, G['ey']-4), (0, G['ey']-12), (G['ex']-G['rx']-15, G['ey']-4)], 7, '#3a2a2a')
        s.mouth(g, mouth, m)
        if tear > 0:
            for k in ((1,) if tear < .6 else (1, -1)):
                f = (t*.45+k*.25) % 1; x = k*(G['ex']+12); y0 = G['ey']+G['ry']+2; y = y0+f*78; line(g, [(x-6, y0), (x, y)], 6, '#cfeeff', .7); g.move_to(x, y-14); g.curve_to(x+15, y+8, x+9, y+20, x, y+20); g.curve_to(x-9, y+20, x-15, y+8, x, y-14); ink(g, '#d8f2ff', 3, '#6aa8d8')
        g.restore(); s.hairfront(g, turn)
        if s.cap:
            shaded(g, lambda g: (g.move_to(-W-12, -84), g.curve_to(-W, -262, W, -262, W+12, -84), g.curve_to(80, -112, -80, -112, -W-12, -84), g.close_path()), s.cap); [ell(g, x, -128+abs(x)*.06, 7, 7) or fill(g, mul(s.cap, .7)) for x in range(-120, 121, 40)]
        if sweat > 0: y = -40+10*math.sin(t*3); x = W+6; g.move_to(x, y-18); g.curve_to(x+20, y+10, x+12, y+26, x, y+26); g.curve_to(x-12, y+26, x-20, y+10, x, y-18); ink(g, '#d8f2ff', 4, '#6aa8d8')
    # ---- body. Local origin = face middle
    def torso(s, g, H0, L, t, back):
        w = s.G['sh']; n = 46 if s.age in ('kid', 'teen') else 62; y = H0+26; c1, c2, c3 = s.c1, s.c2, s.c3; o = s.outfit; f = o in ('frock', 'kameez') or s.sex == 'f' and o == 'kurta'; bw = w*(1.02 if not f else 1.2)
        rr(g, -n, H0-60, 2*n, 120, 20); fill(g, s.skin); g.save(); rr(g, -n, H0-60, 2*n, 120, 20); g.clip(); ell(g, 0, H0-40, 90, 62); fill(g, mul(s.skin, .68), .8); g.restore(); line(g, [(-n, H0-30), (-n, y+22)], 7, sm=False); line(g, [(n, H0-30), (n, y+22)], 7, sm=False)
        bd = lambda g: smooth(g, [(-n-14, y), (-w*.72, y+34), (-w*.9, y+130), (-w*.80, y+300), (-bw*.86, y+L*.7), (-bw*.88, y+L), (bw*.88, y+L), (bw*.86, y+L*.7), (w*.80, y+300), (w*.9, y+130), (w*.72, y+34), (n+14, y), (0, y+(6 if back else 30))], True, .75)
        shaded(g, bd, c2 if o == 'school' else c1, .74, .36, -w, w); g.save(); bd(g); g.clip()
        if o == 'school':
            v = lambda g: poly(g, [(-w*.62, y+10), (-w*.30, y-10), (0, y+(150 if not back else 10)), (w*.30, y-10), (w*.62, y+10), (w*.66, y+L), (-w*.66, y+L)]); shaded(g, v, c1, .7, .33, -w*.7, w*.7); 
            if not back: line(g, [(-w*.33, y-8), (0, y+146), (w*.33, y-8)], 11, c3, sm=False)
        if o in ('kurta', 'kameez') and not back:
            smooth(g, [(-n-10, y-4), (0, y+66), (n+10, y-4), (n+30, y+8), (0, y+96), (-n-30, y+8)], True, .4); ink(g, c3 if o == 'kameez' else mul(c1, .93), 5); rr(g, -15, y+88, 30, 190, 4); ink(g, mul(c1, .95), 5); [ell(g, 0, y+118+i*52, 5, 5) or fill(g, INK) for i in range(3)]
        if o == 'kameez': [ell(g, x, yy, 8, 8) or fill(g, c3, .8) for yy in range(int(y+130), int(y+L), 90) for x in range(-int(w)+((yy//90) % 2)*45, int(w), 90) if abs(x) > 40]
        if o == 'tshirt': g.rectangle(-w*1.2, y+170, w*2.4, 44); fill(g, c2); smooth(g, [(-n-14, y-8), (0, y+44), (n+14, y-8), (n+24, y), (0, y+62), (-n-24, y)], True, .5); ink(g, c2, 5)
        if o == 'sweater': [line(g, [(-w*1.2, y+yy), (0, y+yy+14), (w*1.2, y+yy)], 9, c3, .8) for yy in (170, 200)]; smooth(g, [(-n-10, y-20), (0, y+22), (n+10, y-20), (n+16, y+14), (0, y+52), (-n-16, y+14)], True, .5); ink(g, mul(c1, 1.12), 6)
        if o == 'frock': rr(g, -w, y+230, 2*w, 40, 4); ink(g, c3, 5); [ell(g, x, yy, 11, 11) or fill(g, c2, .9) for yy in range(int(y+310), int(y+L), 80) for x in range(-int(bw)+((yy//80) % 2)*45, int(bw), 90)]
        if o == 'hoodie' and not back: line(g, [(-24, y+60), (-28, y+150)], 6, c2); line(g, [(24, y+60), (28, y+150)], 6, c2); smooth(g, [(-w*.5, y+330), (w*.5, y+330), (w*.62, y+470), (-w*.62, y+470)], True, .2); ink(g, mul(c1, .92), 6)
        if o == 'shirt' and not back: line(g, [(0, y+30), (0, y+L)], 5); [ell(g, 11, y+90+i*80, 5, 5) or fill(g, INK) for i in range(6)]
        if o == 'hoodie': pass
        g.restore()
        if o in ('school', 'shirt', 'frock') and not back:
            if o == 'school': poly(g, [(-15, y+34), (15, y+34), (11, y+58), (22, y+130), (0, y+158), (-22, y+130), (-11, y+58)]); ink(g, '#8f2238', 6)
            for k in (-1, 1): poly(g, [(0, y+34), (k*(n+8), y-26), (k*(n+36), y+6), (k*40, y+74)]); ink(g, c2 if o != 'shirt' else mul(c1, 1.12), 6)
        if o == 'hoodie': smooth(g, [(-n-30, y-34), (0, y+36), (n+30, y-34), (n+44, y+18), (0, y+88), (-n-44, y+18)], True, .7); ink(g, mul(c1, .85), 7)
        if s.shawl:
            for k in (-1, 1): shaded(g, lambda g: smooth(g, [(k*(n+4), y-14), (k*w*.8, y+20), (k*w*1.1, y+180), (k*w*1.16, y+L), (k*w*.48, y+L), (k*w*.42, y+300), (k*w*.36, y+120)], True, .7), s.shawl, .74, .3, k*w*.8-60, k*w*.8+60); [line(g, [(k*w*.52, y+L*.62+i*24), (k*w*1.12, y+L*.62-12+i*24)], 5, '#e8b860', .8, False) for i in (0, 1)]
        if s.cover or (s.outfit == 'kameez' and s.shawl is None and s.sex == 'f'):
            dc = s.cover or s.c3; smooth(g, [(-w*.74, y+22), (-n, y-4), (0, y+62), (n, y-4), (w*.74, y+22), (w*.5, y+110), (0, y+160), (-w*.5, y+110)], True, .8); ink(g, dc, 7); line(g, [(-w*.5, y+40), (0, y+100), (w*.5, y+40)], 4, mul(dc, .6), .7)
    def draw(s, g, x, y, sc, t, tilt=0., back=False, L=None, legs=False, armL=None, armR=None, handL='grip', handR='grip', arms=True, bob=1., talk=None, sit=False, handrot=None, hide=(), bend=(1, 1), **ex):
        """armL/armR: world point the hand goes to (None = hanging). legs=True for full body (L default 430). talk = 0..1 voice level.
        Arms that must be in front of a prop: draw with hide=(1,) (or arms=False for both), draw the prop, then call .arm(...)."""
        if talk is not None and talk >= 0: ex.setdefault('mouth', 'talk'); ex['m'] = talk
        br = 5*math.sin(t*2.1+s.seed*2)*bob; G = s.G; H0 = G['H']; g.save(); g.translate(x, y+br*.5); g.scale(sc, sc); L = L or (430 if legs else 1100); yb = H0+26
        if legs:
            pc = mul(s.c2 if s.outfit in ('kurta', 'kameez') else '#3a4668', .95)
            for k in (-1, 1): rr(g, k*62-44, yb+L-40, 88, 250, 26); ink(g, pc if s.outfit != 'frock' else s.skin, 7); smooth(g, [(k*62-48, yb+L+206), (k*62-44, yb+L+246), (k*62+k*26+40, yb+L+248), (k*62+44, yb+L+206)], True, .5); ink(g, '#5a3524', 7)
        s._x = (x, y+br*.5, sc)
        if arms:
            for k, a in ((-1, armL), (1, armR)):
                if a is None and k not in hide: s._arm(g, k, None, 'grip', legs, L)
        s.torso(g, H0, L, t, back); g.save(); g.translate(0, H0-10); g.rotate(tilt+.012*math.sin(t*1.3+s.seed)); g.translate(0, -H0+10+br*.4)
        if s.hair == 'braid' and not back and not s.cover: [(ell(g, G['W']-20+i*3, 190+i*48, 30-i*2, 31), ink(g, s.hc, 6)) for i in range(6)]; ell(g, G['W']-3, 470, 18, 14); ink(g, s.flower or '#ff5a7a', 5)
        s.head(g, t, back=back, **ex); g.restore(); g.restore()
        if arms:
            for k, a, h in ((-1, armL, handL), (1, armR, handR)):
                if a is not None: s.arm(g, k, a, h, handrot, bend[0 if k < 0 else 1])
    def arm(s, g, k, target, kind='grip', rot=None, bend=1, fold=None):
        """draw arm k (-1 screen left, 1 screen right) in front, hand at world point target. Call after draw(). fold=0..1 shortens the arm so it stays nearly straight (0.05 = use for a pat on someone's head)"""
        x, y, sc = s._x; g.save(); g.translate(x, y); g.scale(sc, sc); s._arm(g, k, ((target[0]-x)/sc, (target[1]-y)/sc), kind, rot=rot, bend=bend, fold=fold); g.restore()
    def _arm(s, g, k, tg, kind, legs=False, L=1100, rot=None, bend=1, fold=None):
        G = s.G; w = G['sh']; H0 = G['H']+26; o = s.outfit; c = s.shawl or (s.c2 if o == 'school' else s.c1); a = (k*w*.76, H0+84); big = s.age in ('adult', 'elder'); r0 = 58 if big else 46; r1 = 38 if big else 32; l = 250 if big else 205
        if tg is not None and tg[1] < a[1]-20: bend = -bend  # raised hand: elbow points down and out
        if tg is not None and fold is not None: l = math.hypot(tg[0]-a[0], tg[1]-a[1])/2*(1+fold)
        if tg is None: d = (k*w*1.02, H0+(470 if big else 400)); e = (k*w*1.12, H0+250)
        else: e = ik(a, tg, l, l, -k*bend); D = math.hypot(tg[0]-a[0], tg[1]-a[1]); m = min(1, 2*l/D*1.3); d = (a[0]+(tg[0]-a[0])*m, a[1]+(tg[1]-a[1])*m)
        an = math.atan2(d[1]-e[1], d[0]-e[0]); hs = 1.0 if big else .82
        hand(g, d[0]+math.cos(an)*26, d[1]+math.sin(an)*26, hs, an if rot is None else rot, s.skin, kind, 1) if tg is None else None
        if o in ('tshirt', 'frock') and not s.shawl:
            limb(g, [a, e, d], r1*.9, r1*.72, s.skin); m2 = (lerp(a[0], e[0], .75), lerp(a[1], e[1], .75)); limb(g, [a, (lerp(a[0], m2[0], .5), lerp(a[1], m2[1], .5)), m2], r0*.95, r1*1.25, c)
        else: limb(g, [a, e, d], r0, r1, c)
        if tg is not None: hand(g, d[0]+math.cos(an)*24, d[1]+math.sin(an)*24, hs, an if rot is None else rot, s.skin, kind, 1, 7)
def hold(g, skin, sleeve, x, y, side, sc=1.5, y2=2000, dx=170):
    """POV hand holding the side of an object at (x,y); sleeve comes from the bottom corner. side -1 left, 1 right"""
    limb(g, [(x+side*dx*1.3, y2), (x+side*dx*.7, (y+y2)/2), (x+side*30, y+30)], 90*sc/1.5, 52*sc/1.5, sleeve); hand(g, x, y, sc, 0 if side < 0 else math.pi, skin, 'grip', 1)

def ear(g, c, S, x, y, sc, k, **e):
    """character talking on the phone; k = -1/1 hand side. Keep the other keyword args as in draw()"""
    c.draw(g, x, y, sc, S.t, hide=(k,), tilt=k*.05, **e); px, py = x+k*172*sc, y+62*sc; g.save(); g.translate(px, py); g.rotate(k*.12); rr(g, -26*sc, -84*sc, 52*sc, 172*sc, 12*sc); ink(g, '#1c1c28', 6); g.restore(); c.arm(g, k, (px+k*10*sc, py+62*sc), 'grip', rot=-1.57)
def scribble(g, s, x, y, size, c, u, font='Kalam', rot=0):
    """handwriting that appears from left to right, u 0..1; returns the pen tip (x, y)"""
    g.save(); g.select_font_face(font); g.set_font_size(size); w = g.text_extents(s)[4]; g.rectangle(x-20, y-size*1.3, (w+30)*cl(u)+(20 if u > 0 else 0), size*2); g.clip(); text(g, s, x, y, size, c, font, True, False, rot); g.restore(); return x+w*cl(u), y-size*.25+math.sin(u*40)*size*.22*(0 < u < 1)
