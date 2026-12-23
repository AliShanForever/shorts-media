"""Sets and props for the toon kit. Sets draw a world a little wider/taller than the frame (x -160..1240, y -160..2080)."""
from toon import *
def wall(g, c='#3f7fa0', floor='#6a4a44', fy=1430, base=None, tiles=True):
    vgrad(g, -200, -200, 1480, fy+200, mul(c, 1.08), mul(c, .92)); base = base or mul(c, .78); g.rectangle(-200, fy-190, 1480, 190); fill(g, base); line(g, [(-200, fy-190), (1280, fy-190)], 6, sm=False)
    vgrad(g, -200, fy, 1480, 800, mul(floor, 1.05), mul(floor, .8)); line(g, [(-200, fy), (1280, fy)], 7, sm=False)
    if tiles:
        for i in range(-6, 13): line(g, [(540+(i-3)*150, fy), (540+(i-3)*330, 2100)], 3, mul(floor, .6), .7, False)
        for y in (60, 150, 280, 460): line(g, [(-200, fy+y), (1280, fy+y)], 3, mul(floor, .6), .7, False)
def window(g, x, y, w, h, sky=('#0c1c5a', '#1c3a80'), arch=True, frame='#e8dcc0', curtain='#d8583a', stars=False, sun=None):
    def p(e=0):
        if arch: g.move_to(x-e, y+h+e); g.line_to(x-e, y+w/2); g.arc(x+w/2, y+w/2, w/2+e, math.pi, 0); g.line_to(x+w+e, y+h+e); g.close_path()
        else: g.rectangle(x-e, y-e, w+2*e, h+2*e)
    p(22); ink(g, frame, 7); g.save(); p(); g.clip(); vgrad(g, x, y, w, h, *sky)
    if stars: [ell(g, x+(i*97 % w), y+(i*53 % int(h*.6)), 3, 3) or fill(g, '#ffffff', .8) for i in range(16)]
    if sun: glow(g, x+w*.7, y+h*.4, 160, sun, .9); ell(g, x+w*.7, y+h*.4, 40, 40); fill(g, sun)
    g.restore(); p(); ink(g, None, 6); line(g, [(x+w/2, y), (x+w/2, y+h)], 11, frame, 1, False); [line(g, [(x, yy), (x+w, yy)], 11, frame, 1, False) for yy in (y+h*.4, y+h*.72)]
    rr(g, x-44, y+h+18, w+88, 26, 6); ink(g, frame, 6)
    if curtain:
        rr(g, x-90, y-66, w+180, 16, 8); ink(g, '#c89a40', 5)
        for k, xx in ((-1, x-40), (1, x+w+40)): smooth(g, [(xx-46, y-50), (xx+46, y-50), (xx+30+k*10, y+h*.45), (xx+44, y+h+60), (xx-44, y+h+60), (xx-30+k*10, y+h*.45)], True, .35); ink(g, curtain, 6); [line(g, [(xx+q, y-40), (xx+q*.6, y+h*.45), (xx+q, y+h+40)], 4, mul(curtain, .65)) for q in (-18, 14)]
def rain(g, x, y, w, h, t, n=60, a=.5, sp=1500):
    g.save(); g.rectangle(x, y, w, h); g.clip()
    for i in range(n): xx = x+(i*137.5 % (w+60))-20; yy = y+((i*211.3+t*sp*(.8+.4*(i % 5)/5)) % (h+80))-40; line(g, [(xx, yy), (xx-7, yy+38)], 3, '#bcd8ff', a, False)
    g.restore()
def clock(g, x, y, r=66, h=9, m=0): ell(g, x, y, r, r); ink(g, '#f6efd8', 7); ell(g, x, y, r-9, r-9); ink(g, None, 4, '#c86a4a'); a = h/12*6.283-1.571+m/720*6.283; b = m/60*6.283-1.571; line(g, [(x, y), (x+r*.42*math.cos(a), y+r*.42*math.sin(a))], 8, sm=False); line(g, [(x, y), (x+r*.66*math.cos(b), y+r*.66*math.sin(b))], 5, sm=False)
def shelf(g, x, y, w=330, plant=True):
    rr(g, x, y, w, 22, 5); ink(g, '#a0623a', 6); xx = x+20
    for c, h, ww in (('#d8483a', 120, 34), ('#f0b83a', 138, 30), ('#3a9a5a', 108, 36), ('#3a62b8', 130, 34), ('#a84a8a', 112, 36)):
        if xx < x+w-130: rr(g, xx, y-h, ww, h, 4); ink(g, c, 5); xx += ww+3
    if plant:
        px = x+w-60
        for a in (-.7, -.25, .2, .65): line(g, [(px, y-66), (px+math.sin(a)*50, y-120), (px+math.sin(a)*100, y-150)], 7, '#4aa860')
        smooth(g, [(px-30, y-70), (px+30, y-70), (px+22, y-2), (px-22, y-2)], True, .3); ink(g, '#c86a3a', 6)
def frame_pic(g, x, y, w=150, h=180, draw=None, c='#a0623a'):
    rr(g, x, y, w, h, 6); ink(g, c, 7); g.rectangle(x+16, y+16, w-32, h-32); ink(g, '#f2e6c8', 4)
    if draw: g.save(); g.rectangle(x+16, y+16, w-32, h-32); g.clip(); draw(); g.restore()
def door(g, x, y, w=420, h=900, c='#8a5430', op=0., light='#ffdc8a', arch=False):
    """door in the wall, bottom at y+h. op 0 closed..1 open (warm light behind)"""
    rr(g, x-26, y-26, w+52, h+26, 10); ink(g, mul(c, .75), 7); g.rectangle(x, y, w, h); fill(g, light if op else '#1a1420'); g.rectangle(x, y, w, h); ink(g, None, 6); dw = w*(1-.86*ease(op)); poly(g, [(x, y), (x+dw, y+op*26), (x+dw, y+h-op*8), (x, y+h)]); ink(g, c, 7)
    for a, b in ((.08, .44), (.52, .92)): poly(g, [(x+dw*.14, y+h*a), (x+dw*.86, y+h*a+op*14), (x+dw*.86, y+h*b), (x+dw*.14, y+h*b)]); ink(g, mul(c, 1.14), 5)
    ell(g, x+dw*.92, y+h*.5, 13, 13); ink(g, '#e8c050', 5)
def lamp(g, x, y, on=True): line(g, [(x, -200), (x, y)], 6, sm=False); on and glow(g, x, y+80, 420, '#ffd87a', .5); smooth(g, [(x-30, y), (x+30, y), (x+80, y+66), (x-80, y+66)], True, .2); ink(g, '#d8583a', 6); ell(g, x, y+72, 26, 18); ink(g, '#fff4c0' if on else '#8a8a90', 5)
def room(g, c='#3f7fa0', floor='#6a4a44', win=True, sky=('#0c1c5a', '#1c3a80'), curtain='#d8583a', clk=(9, 0), books=True, fy=1430):
    wall(g, c, floor, fy)
    if win: window(g, 60, 210, 420, 780, sky, curtain=curtain)
    if clk: clock(g, 860, 400, 78, *clk)
    if books: shelf(g, 720, 800)
def classroom(g, board=None, c='#d8c890', night=False, fy=1430):
    wall(g, c, '#7a5a44', fy); rr(g, 110, 330, 860, 560, 10); ink(g, '#8a5430', 8); g.rectangle(138, 358, 804, 504); ink(g, '#1f5a48', 6)
    if board: board()
    rr(g, 420, 892, 240, 18, 4); ink(g, '#8a5430', 5)
    if night: lamp(g, 540, 120)
def lane(g, sky=('#1a2a6a', '#5a5aa0'), walls=('#c88a5a', '#7a9aa0', '#c8a860'), fy=1430, lit=True, moon=True, ground='#6a5a5a'):
    """street (gali) with houses"""
    vgrad(g, -200, -200, 1480, fy+200, *sky)
    if moon: glow(g, 800, 230, 240, '#fff4d0', .5); ell(g, 800, 230, 62, 62); fill(g, '#fff4d0')
    for i, (x, w, top) in enumerate(((-190, 430, 380), (240, 360, 560), (600, 330, 470), (930, 360, 340))):
        cc = walls[i % len(walls)]; g.rectangle(x, top, w, fy-top); ink(g, cc, 7); rr(g, x-14, top-24, w+28, 40, 6); ink(g, mul(cc, .8), 6)
        for r in range(2):
            wy = top+90+r*290
            if wy+170 < fy-120: rr(g, x+w*.3, wy, 130, 170, 8); ink(g, '#ffd878' if lit and (i+r) % 2 == 0 else '#2a3460', 6); line(g, [(x+w*.3+65, wy), (x+w*.3+65, wy+170)], 6, mul(cc, .6), 1, False)
    vgrad(g, -200, fy, 1480, 800, ground, mul(ground, .7)); line(g, [(-200, fy), (1280, fy)], 7, sm=False); [line(g, [(-200, fy+y), (1280, fy+y)], 3, mul(ground, .6), .6, False) for y in (70, 190, 370)]
def ward(g, c='#b4c4d0', fy=1430): wall(g, c, '#8a9a9a', fy); window(g, 90, 260, 360, 560, ('#0c1c5a', '#2c4a90'), arch=False, curtain=None, frame='#eef2f0', stars=True); line(g, [(820, 260), (820, 1430)], 10, '#c8d0d4', 1, False); smooth(g, [(786, 300), (854, 300), (854, 420), (820, 446), (786, 420)], True, .3); ink(g, '#d8f0f8', 6); line(g, [(820, 446), (824, 620), (780, 760)], 5, '#eef6fa')
def park(g, sky=('#6ac0f0', '#d8f0ff'), fy=1300, ground='#6ab85a'):
    vgrad(g, -200, -200, 1480, fy+200, *sky); [(ell(g, x+dx, y+dy, r, r*.7), fill(g, '#ffffff', .9)) for x, y in ((200, 300), (820, 220)) for dx, dy, r in ((-70, 10, 60), (0, -14, 84), (74, 12, 62))]
    for x, r in ((-60, 190), (180, 150), (900, 170), (1130, 210)): rr(g, x-20, fy-320, 40, 330, 8); ink(g, '#7a4a30', 6); B_ = [(x-r*.5, fy-400, r*.58), (x+r*.5, fy-400, r*.58), (x, fy-540, r*.66), (x, fy-400, r*.5)]; [(ell(g, a, b, c+7, c+7), fill(g, INK)) for a, b, c in B_]; [(ell(g, a, b, c, c), fill(g, '#3f9a52')) for a, b, c in B_]; ell(g, x-r*.2, fy-600, r*.3, r*.2, -.4); fill(g, '#6ac070', .8)
    vgrad(g, -200, fy, 1480, 900, ground, mul(ground, .7)); line(g, [(-200, fy), (1280, fy)], 7, sm=False)
# ---------- props (x,y = centre) ----------
def paper(g, x, y, w=560, h=740, rot=0, old=False, lines=True, draw=None):
    """sheet of paper; draw(g) is called with origin at the top-left of the sheet (w x h units)"""
    g.save(); g.translate(x, y); g.rotate(rot); g.translate(-w/2, -h/2); c = '#f0d890' if old else '#fbfbf4'; g.save(); g.translate(10, 14); g.rectangle(0, 0, w, h); fill(g, (0, 0, 0), .25); g.restore()
    r = random.Random(3); j = 9 if old else 4; P = [(r.uniform(-j, j)+w*i/4, r.uniform(-j, j)) for i in range(5)]+[(w+r.uniform(-j, j), h*i/4) for i in range(1, 5)]+[(w-w*i/4, h+r.uniform(-j, j)) for i in range(1, 5)]+[(r.uniform(-j, j), h-h*i/4) for i in range(1, 4)]; poly(g, P); ink(g, c, 7)
    if lines: [line(g, [(8, yy), (w-8, yy)], 2.5, '#9ab8dc', .7, False) for yy in range(int(h*.16), int(h)-12, int(h*.085))]; line(g, [(w*.13, 6), (w*.13, h-6)], 3, '#e88a8a', .8, False)
    if draw: draw(g)
    g.restore()
def table(g, y, c='#9a5f38', x0=-200, x1=1280, th=60): rr(g, x0, y, x1-x0, th, 8); ink(g, c, 7); g.rectangle(x0+30, y+th, x1-x0-60, 900); ink(g, mul(c, .8), 7); [line(g, [(x0+20, y+yy), (x1-20, y+yy)], 3, mul(c, .7), .8, False) for yy in (20, 40)]
def phone(g, x, y, s=1., rot=0, ring=0., name='', sub='', on=True, t=0):
    g.save(); g.translate(x+(math.sin(t*70)*5*ring), y); g.rotate(rot); g.scale(s, s); on and glow(g, 0, 0, 420, '#9ad0ff', .35); rr(g, -120, -225, 240, 450, 30); ink(g, '#1c1c28', 8); rr(g, -104, -200, 208, 400, 16); fill(g, '#24407a' if on else '#0c0c14')
    if on: ell(g, 0, -90, 44, 44); fill(g, '#e8eef8'); ell(g, 0, -102, 16, 16); fill(g, '#6a7a9a'); smooth(g, [(-28, -58), (0, -82), (28, -58)], True, .8); fill(g, '#6a7a9a'); text(g, name, 0, 0, 24, '#ffffff', 'Nunito'); text(g, sub, 0, 34, 21, '#bcd0f0', 'Nunito'); [(ell(g, k*50, 130, 30, 30), fill(g, c)) for k, c in ((-1, '#e84a4a'), (1, '#3ac070'))]
    g.restore()
def gullak(g, x, y, s=1., rot=0, c='#c8643a'):
    """clay money pot"""
    g.save(); g.translate(x, y); g.rotate(rot); g.scale(s, s); p = lambda g: (g.move_to(-62, 130), g.curve_to(-190, 90, -190, -80, -40, -132), g.curve_to(-20, -140, 20, -140, 40, -132), g.curve_to(190, -80, 190, 90, 62, 130), g.close_path()); shaded(g, p, c); rr(g, -46, -108, 92, 15, 7); fill(g, '#1c0c0c')
    for i in range(-4, 5): ell(g, i*31, 6+abs(i)*-2.5, 10, 10); fill(g, '#ffe08a')
    line(g, [(-150, -28), (0, -14), (150, -28)], 6, '#fff0c0'); line(g, [(-150, 34), (0, 48), (150, 34)], 6, '#fff0c0'); ell(g, 0, -146, 22, 14); ink(g, c, 6); g.restore()
def coin(g, x, y, r=26, spin=1., txt='5'): ell(g, x, y, r*max(.15, abs(spin)), r); ink(g, '#ffd24a', 5); abs(spin) > .6 and text(g, txt, x, y+r*.38, r*1.1, '#a86a10', 'Nunito')
def note(g, x, y, w=150, rot=0, txt='100', c='#e88a7a'): g.save(); g.translate(x, y); g.rotate(rot); rr(g, -w/2, -w*.25, w, w*.5, 6); ink(g, c, 5); ell(g, 0, 0, w*.14, w*.17); fill(g, mul(c, 1.25)); text(g, txt, -w*.32, w*.18, w*.16, '#5a1a2a', 'Nunito'); g.restore()
def tiffin(g, x, y, s=1., c='#c8d4dc'):
    g.save(); g.translate(x, y); g.scale(s, s); line(g, [(-86, 90), (-94, -100), (0, -170), (94, -100), (86, 90)], 12, '#8a98a4'); [(rr(g, -80, -84+i*62, 160, 58, 12), ink(g, mul(c, 1.05-.08*i), 6)) for i in range(3)]; rr(g, -70, -108, 140, 26, 12); ink(g, c, 6); g.restore()
def bat(g, x, y, s=1., rot=0): g.save(); g.translate(x, y); g.rotate(rot); g.scale(s, s); rr(g, -17, -260, 34, 170, 12); ink(g, '#d83a3a', 6); [line(g, [(-16, yy), (16, yy+12)], 4, '#ffffff', .8, False) for yy in range(-240, -100, 28)]; smooth(g, [(-20, -96), (20, -96), (54, -50), (56, 220), (0, 240), (-56, 220), (-54, -50)], True, .5); ink(g, '#ecc88a', 7); line(g, [(0, -50), (0, 215)], 4, '#b88a4a', .8, False); rr(g, -40, 10, 80, 56, 8); fill(g, '#3a7ad8'); g.restore()
def ball(g, x, y, r=34, rot=0): ell(g, x, y, r, r); ink(g, '#d8342e', 6); g.save(); g.translate(x, y); g.rotate(rot); line(g, [(-r*.3, -r*.9), (-r*.05, 0), (-r*.3, r*.9)], 4, '#ffffff'); g.restore()
def bed(g, y=1180, sheet='#a8c8d8', pillow=True, c='#c8d0d4'): rr(g, 60, y-420, 960, 480, 30); ink(g, c, 8); [line(g, [(x, y-400), (x, y)], 8, mul(c, .75), 1, False) for x in range(180, 1000, 150)]; pillow and (smooth(g, [(250, y-250), (540, y-290), (830, y-250), (850, y), (540, y+30), (230, y)], True, .8), ink(g, '#ffffff', 7))
def blanket(g, y=1240, c='#7ab0c0'): smooth(g, [(-20, y+40), (240, y-20), (540, y-46), (840, y-20), (1100, y+40), (1140, 2100), (-60, 2100)], True, .6); ink(g, c, 8); smooth(g, [(-20, y+40), (240, y-20), (540, y-46), (840, y-20), (1100, y+40), (1100, y+130), (840, y+70), (540, y+44), (240, y+70), (-20, y+130)], True, .6); ink(g, '#ffffff', 7)
def desk(g, y=1250, c='#b0713e', x0=140, x1=940): rr(g, x0, y, x1-x0, 44, 8); ink(g, c, 7); rr(g, x0+30, y+44, x1-x0-60, 170, 4); ink(g, mul(c, .8), 7); [(rr(g, x, y+214, 40, 700, 4), ink(g, mul(c, .7), 7)) for x in (x0+40, x1-80)]
def dust(g, t, n=26, c='#fff0b0', a=.8): [(ell(g, (i*173.7+22*math.sin(t*.6+i)) % 1080, (i*311.9-t*(18+i % 5*8)) % 1500, 2.5+i % 3, 2.5+i % 3), fill(g, c, a*(.4+.6*abs(math.sin(t*1.3+i))))) for i in range(n)]
def heart(g, x, y, s=1., a=1.): g.save(); g.translate(x, y); g.scale(s, s); g.move_to(0, 30); g.curve_to(-60, -10, -30, -50, 0, -20); g.curve_to(30, -50, 60, -10, 0, 30); fill(g, '#ff5a6a', a); g.restore()

def pov_phone(g, skin, sleeve, x=540, y=760, s=1.55, name='Unknown Number', sub='', ring=0., t=0, on=True):
    """phone held in one hand towards the viewer"""
    limb(g, [(x+300, 2050), (x+230, y+620), (x+150, y+250)], 100, 66, sleeve); hand(g, x+105*s, y+110*s, 1.7, math.pi, skin, 'palm', 1); phone(g, x, y, s, .03, ring, name, sub, on, t)
    for i in range(3): rr(g, x+88*s, y+(40+i*38)*s, 46*s, 32*s, 16*s); ink(g, skin, 7)
def pen(g, x, y, s=1., rot=.6, c='#2a4ab8'):
    """pen with its tip at (x,y)"""
    g.save(); g.translate(x, y); g.rotate(rot); g.scale(s, s); poly(g, [(0, 0), (-13, -36), (13, -36)]); ink(g, '#e8e0d0', 5); rr(g, -14, -230, 28, 196, 8); ink(g, c, 6); rr(g, -14, -240, 28, 60, 8); ink(g, mul(c, .7), 5); g.restore()
def thumb(g, x, y, s=1., a=1., c='#2a3a9a'): g.save(); g.translate(x, y); g.rotate(-.15); g.scale(s, s); [(ell(g, 0, i*2, 12+i*9, 16+i*11), g.set_source_rgba(*hx(c), a), g.set_line_width(4.5), g.set_dash([30+i*7, 5]), g.stroke()) for i in range(6)]; g.set_dash([]); g.restore()
