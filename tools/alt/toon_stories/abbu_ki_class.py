"""Style 3 example: a father secretly learns to write his daughter's name (Meher, Abbu Yusuf)."""
from toon import *; from sets import *
VOICES = dict(n=('hf_beta:0.6,bf_isabella:0.25,af_bella:0.15', .9), meher=('hf_alpha:0.6,af_nova:0.4', .92), abbu=('hm_psi:0.6,bm_george:0.4', .88))
LINES = [
 ('n', 'हर रात दस बजे, मेहर के अब्बू चुपके से निकल जाते।', 'Har raat das baje, Meher ke Abbu chupke se nikal jaate.', .35),
 ('meher', 'अब्बू, कहाँ जा रहे हो?', 'Abbu, kahan ja rahe ho?', .3),
 ('abbu', 'बस बेटा, थोड़ा काम है।', 'Bas beta, thoda kaam hai.', .45),
 ('n', 'पर उनके थैले में औज़ार नहीं, एक कॉपी थी।', 'Par unke thaile mein auzaar nahi, ek copy thi.', .4),
 ('n', 'एक रात, मेहर उनके पीछे चल पड़ी।', 'Ek raat, Meher unke peeche chal padi.', .45),
 ('n', 'बच्चों की छोटी सी कुर्सी पर बैठे, अब्बू लिखना सीख रहे थे।', 'Bachchon ki chhoti si kursi par baithe, Abbu likhna seekh rahe the.', .5),
 ('abbu', 'पहला लफ़्ज़ यही सीखना था। मेहर।', 'Pehla lafz yahi seekhna tha. Meher.', .6),
 ('n', 'क्योंकि उसके हर रिपोर्ट कार्ड पर, अब्बू का सिर्फ़ अंगूठा लगता था।', 'Kyunki uske har report card par, Abbu ka sirf angootha lagta tha.', .5),
 ('n', 'इस बार, अब्बू ने स्याही नहीं माँगी।', 'Is baar, Abbu ne syahi nahi maangi.', .3),
 ('abbu', 'पेन देना, बेटा।', 'Pen dena, beta.', .5),
 ('n', 'और पहली बार, उन्होंने अपना नाम लिखा।', 'Aur pehli baar, unhone apna naam likha.', .7),
 ('meher', 'अब्बू, आप पास हो गए!', 'Abbu, aap pass ho gaye!', .9)]
TR = dict(en=dict(voices=dict(n=('af_heart:0.6,af_sarah:0.4', .9), meher=('af_aoede:0.55,bf_lily:0.45', .93), abbu=('bm_fable:0.5,am_fenrir:0.5', .88)),
 text={'Raat Ki Class': 'Night School', 'Meri Copy': 'My Notebook', 'Naam: Yusuf': 'Name: Yusuf', 'Naam: Meher': 'Name: Meher', 'Walid ke dastakhat': 'Father\'s signature'}, lines=[
 'Every night at ten, Meher\'s father slipped out of the house.', 'Papa, where are you going?', 'Just a little work, my dear.', 'But his bag had no tools in it. Only a notebook.', 'One night, Meher followed him.',
 'There, on a tiny chair made for children, her father was learning to write.', 'This was the first word I had to learn. Meher.', 'Because on every report card, he could only leave his thumbprint.',
 'This time, he did not ask for the ink.', 'Hand me a pen, dear.', 'And for the first time, he signed his own name.', 'Papa, you passed!']))
TAIL = 2.6
ME = Char('teen', 'f', hair='braid', hc='#2c1a20', outfit='kameez', c1='#3a8ac0', c2='#ffffff', c3='#ffe0ea', skin='#d99a68', seed=4, flower='#ff7a9a', iris='#6a3c18')
AB = Char('adult', 'm', hair='short', hc='#2c2422', beard='mustache', outfit='shirt', c1='#8a9a5a', c2='#5a4a3a', skin='#bd8050', seed=8, grey=True, iris='#5a3414')
def home(g): wall(g, '#a8705a', '#5a4038'); window(g, 90, 260, 340, 600, stars=True, curtain='#3a8a8a'); clock(g, 820, 380, 84, 10, 0); shelf(g, 700, 800, 340)
def bag(g, x, y, s=1., open_=0.): g.save(); g.translate(x, y); g.scale(s, s); line(g, [(-90, -90), (0, -300), (90, -90)], 16, '#7a4a2a'); smooth(g, [(-130, -100), (130, -100), (160, 140), (0, 165), (-160, 140)], True, .4); ink(g, '#b07a44', 7); line(g, [(-130, -60), (130, -60)], 5, '#7a4a2a', 1, False); rr(g, -50, 10, 100, 80, 10); ink(g, '#c89258', 6); g.restore()
def s_leave(g, T, u, S): door(g, 330, 420, 440, 1010, '#7a5236', 1, '#1c2c6a'); k = ease(u); AB.draw(g, lerp(520, 640, k), lerp(760, 800, k)-abs(math.sin(T*5))*8, lerp(.62, .55, k), S.t, legs=True, back=T < 1.2, look=(-.8, .1), brow=.5, mouth='flat', tilt=-.03); bag(g, lerp(520, 640, k)-100, lerp(1180, 1150, k)-abs(math.sin(T*5))*8, .5)
def s_ask(g, T, u, S): ME.draw(g, 540, 690, 1.45, S.t, look=(.3, -.1), brow=.7, talk=S.m('meher'), mouth='flat')
def s_lie(g, T, u, S): AB.draw(g, 540, 660, 1.36, S.t, look=(.7 if (T*.8) % 1.6 > .7 else -.6, .2), brow=.8, talk=S.m('abbu'), mouth='smile', sweat=1, arms=False); bag(g, 540, 1270, 1.05); AB.arm(g, -1, (385, 1270), 'grip', 0); AB.arm(g, 1, (695, 1270), 'grip', 3.14)
def cop(g): text(g, 'Meri Copy', 270, 210, 62, '#2a3a9a'); text(g, 'Naam: Yusuf', 270, 330, 44, '#2a3a9a')
def s_bag(g, T, u, S):
    y = lerp(1000, 640, S.after(3.55, .8)); g.save(); g.rectangle(-200, -200, 1480, 1310); g.clip(); paper(g, 540, y+100, 540, 700, -.05+.02*math.sin(T*2), draw=cop); g.restore(); hand(g, 790, y+20, 1.5, 3.0, AB.skin, 'grip') if S.after(3.5, .1) > .5 else None; g.save(); g.translate(540, 1330); g.scale(2.4, 2.4); smooth(g, [(-150, -110), (150, -110), (175, 340), (-175, 340)], True, .2); ink(g, '#b07a44', 4); line(g, [(-150, -76), (150, -76)], 3, '#7a4a2a', 1, False); g.restore()
def s_follow(g, T, u, S):
    x, sc = lerp(620, 700, u), lerp(.40, .33, u); AB.draw(g, x, lerp(980, 1010, u)-abs(math.sin(T*6))*7, sc, S.t, legs=True, back=True, bob=0); bag(g, x-72, lerp(1255, 1245, u), .32); g.rectangle(-200, -200, 330, 2300); ink(g, '#5a3a4a', 9); ME.draw(g, 235+18*math.sin(T*1.2), 900, 1.0, S.t, look=(.9, .1), brow=.5, mouth='flat', wide=.2, tilt=.06, arms=False); g.rectangle(-200, -200, 320, 2300); ink(g, '#5a3a4a', 9); hand(g, 128, 1230, 1.0, -.1, ME.skin, 'palm')
def bd(g): text(g, 'A  B  C  D  E', 540, 520, 92, '#f4f4e8'); text(g, 'Raat Ki Class', 540, 680, 70, '#ffe27a'); line(g, [(300, 720), (780, 720)], 5, '#f4f4e8', .8, False)
cls = lambda g: classroom(g, lambda: bd(g), '#c8a878', True)
def s_class(g, T, u, S):
    AB.draw(g, 540, 850, .82, S.t, L=330, look=(0, .9), op=.75, brow=.5, mouth='flat', arms=False, tilt=.03*math.sin(T*2)); desk(g, 1240, x0=240, x1=840); g.save(); g.translate(540, 1236); g.scale(1, .3); paper(g, 0, 0, 300, 220, 0, lines=False); g.restore(); q = 12*math.sin(T*9); pen(g, 590+q, 1232, .7, .5); AB.arm(g, 1, (640+q, 1185), 'grip', 2.8); AB.arm(g, -1, (420, 1225), 'palm', .1); [desk(g, 1330, '#9a6034', x, x+260) for x in (-120, 940)]
def s_write(g, T, u, S):
    paper(g, 540, 780, 800, 900, -.02); [text(g, 'Meher', 400+dx, y, sz, '#2a3a9a', rot=r) for dx, y, sz, r in ((-30, 540, 80, .12), (20, 680, 92, -.09), (0, 830, 100, .04))]; px, py = scribble(g, 'Meher', 300, 1040, 150, '#1a2ab0', S.after(6.25, 1.7)); pen(g, px, py, 1.5, .5); limb(g, [(1150, 1900), (1010, 1500), (px+150, py+60)], 90, 60, AB.c1); hand(g, px+95, py-30, 1.6, 3.5, AB.skin, 'grip')
def s_abn(g, T, u, S): AB.draw(g, 540, 690, 1.42, S.t, look=(0, .6), op=.9, brow=.5, talk=S.m('abbu'), mouth='smile', blush=.4)
def s_mcry(g, T, u, S): ME.draw(g, 500, 720, 1.42, S.t, look=(.2, .2), brow=1, mouth='wavy', tear=.9, wide=.2, blush=.3); g.rectangle(850, -200, 500, 2400); ink(g, '#7a5236', 9)
def card(g, y, n=0, sign=0, th=1.):
    text(g, 'REPORT CARD', 320, y, 58, '#7a2a3a'); text(g, 'Naam: Meher', 320, y+80, 44, '#2a3a9a')
    for i, (a, b) in enumerate((('Maths', '88'), ('Urdu', '91'), ('Science', '85'))): text(g, a, 90, y+170+i*66, 42, INK, center=False); text(g, b, 500, y+170+i*66, 46, '#c8342e')
    line(g, [(90, y+530), (550, y+530)], 4, INK, .8, False); text(g, 'Walid ke dastakhat', 320, y+575, 30, INK)
def s_thumb(g, T, u, S):
    [paper(g, 540+dx, 760+dy, 640, 840, r, old=o, lines=False, draw=lambda g: (card(g, 100), thumb(g, 320, 545, 1.0))) for dx, dy, r, o, a in ((-90, -40, -.16, True, 0), (70, -10, .12, True, 7.25)) if S.after(a, .01) > .5]
    k = S.after(7.6, .25); k > 0 and paper(g, 540, lerp(500, 800, k), 640, 840, -.02, lines=False, draw=lambda g: (card(g, 100), S.after(7.8, .1) > .5 and thumb(g, 320, 545, 1.15)))
def s_noink(g, T, u, S):
    AB.draw(g, 540, 650, 1.25, S.t, L=800, look=(-.3, .7) if T < 1 else (.1, .1), brow=.4, mouth='smile', arms=False, blush=.3); table(g, 1260, '#8a5a3a'); k = S.after(8.5, .6); g.save(); g.translate(lerp(740, 1010, k), 1205); rr(g, -80, -30, 160, 66, 12); ink(g, '#3a4a9a', 7); ell(g, 0, -28, 62, 16); ink(g, '#1a2060', 5); g.restore(); AB.arm(g, 1, (lerp(560, 860, k), 1200), 'palm', .05); AB.arm(g, -1, (380, 1230), 'palm', .2)
def s_pen(g, T, u, S): AB.draw(g, 480, 680, 1.4, S.t, look=(.4, .2), brow=.3, talk=S.m('abbu'), mouth='smile', blush=.6, hide=(1,)); k = back(T/.4); AB.arm(g, 1, (lerp(800, 880, k), lerp(1250, 1130, k)), 'palm', -.35, fold=.35)
def s_sign(g, T, u, S):
    paper(g, 540, 700, 860, 1130, .0, lines=False, draw=lambda g: (g.scale(1.34, 1.34), card(g, 90))); px, py = scribble(g, 'Yusuf', 330, 948, 150, '#1a2ab0', S.after(10.3, 1.9)); pen(g, px, py, 1.5, .5); limb(g, [(1150, 1800), (1010, 1400), (px+150, py+60)], 90, 60, AB.c1); hand(g, px+95, py-30, 1.6, 3.5, AB.skin, 'grip')
def s_pass(g, T, u, S): ME.draw(g, 540, 700, 1.42, S.t, look=(0, 0), brow=.5, talk=S.m('meher'), mouth='grin', blush=.8, tear=.8, happy=S.t > S.T(11.7)); dust(g, S.t)
def s_end(g, T, u, S):
    k = back(T/.6); AB.draw(g, 350, 620, 1.03, S.t, happy=T > .4, mouth='smile', blush=.8, tear=.8, tilt=.06, hide=(1, -1)); ME.draw(g, lerp(900, 770, k), 900, .95, S.t, happy=True, mouth='grin', blush=.9, tilt=-.08, arms=False); AB.arm(g, 1, (lerp(800, 725, k), 712+6*math.sin(T*5)), 'palm', .1, fold=.06); paper(g, 330, 1190, 330, 420, -.06, lines=False, draw=lambda g: (g.scale(.5, .5), card(g, 110), text(g, 'Yusuf', 320, 625, 110, '#1a2ab0'))); AB.arm(g, -1, (180, 1230), 'grip', 0); dust(g, S.t, 34)
SHOTS = [(0, s_leave, dict(bg=lambda g: (wall(g, '#a8705a', '#5a4038'), clock(g, 870, 300, 80, 10, 0)), cam=(540, 960, 1, 560, 900, 1.12))), (1, s_ask, dict(bg=home, blur=8)), (2, s_lie, dict(bg=home, blur=8)), (3, s_bag, dict(bg=home, blur=12)), (4, s_follow, dict(bg=lane, blur=0, cam=(540, 960, 1, 560, 940, 1.06))), (5, s_class, dict(bg=cls, blur=2, mood=('night', 'warm', 5.2, 1.2), cam=(540, 960, 1, 540, 900, 1.14))), (6, s_abn, dict(bg=cls, blur=8, mood='warm')), (6.45, s_write, dict(bg=lambda g: table(g, -200, '#a86a3e', th=2300), mood='warm', cam=(540, 860, 1.0, 540, 880, 1.08))), (6.99, s_mcry, dict(bg=lane, blur=9, mood=('night', 'warm', 7.0, 1.5))),
 (7.22, s_thumb, dict(bg=lambda g: table(g, -200, '#7a4e3a', th=2300), mood='dusk')), (8, s_noink, dict(bg=home, blur=8, mood='warm')), (9, s_pen, dict(bg=home, blur=8, mood='warm')), (10, s_sign, dict(bg=lambda g: table(g, -200, '#a86a3e', th=2300), mood=('warm', 'gold', 10.4, 1.5), cam=(540, 860, 1.0, 540, 800, 1.12))), (11, s_pass, dict(bg=home, blur=7, mood='gold')), (11.99, s_end, dict(bg=home, blur=4, mood='gold'))]
MUSIC = dict(a='sad', b='tender', turn=6, bpm=74, key=-3, seed=21)
SFX = [(0.2, 'creak', .3), (3.5, 'quill', .8), (4, 'crickets', .9, 3.2), (5.4, 'write', 1, 2.4), (6.5, 'write', 1, 1.6), (7.22, 'slap', .3), (7.6, 'slap', .3), (7.8, 'hit', .35), (8.5, 'scrape', .3), (10.3, 'write', 1, 1.8), (11, 'chime', .5)]
