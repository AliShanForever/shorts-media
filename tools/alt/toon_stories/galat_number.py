"""Style 3 example: a wrong number every night at nine (Hamza, Amma, Zoya)."""
from toon import *; from sets import *
VOICES = dict(n=('hf_beta:0.6,af_sarah:0.4', .9), amma=('hf_alpha:0.6,bf_lily:0.4', .82), hamza=('hm_omega:0.6,am_michael:0.4', .92), zoya=('hf_beta:0.55,af_nova:0.45', .95))
LINES = [
 ('n', 'हर रात नौ बजे, हम्ज़ा को एक गलत नंबर से फ़ोन आता।', 'Har raat nau baje, Hamza ko ek galat number se phone aata.', .3),
 ('amma', 'बेटा, खाना खा लिया?', 'Beta, khana kha liya?', .35),
 ('n', 'पहली रात उसने फ़ोन काट दिया।', 'Pehli raat usne phone kaat diya.', .35),
 ('n', 'दूसरी रात, पता नहीं क्यों, उसने कह दिया,', 'Doosri raat, pata nahi kyun, usne keh diya,', .2),
 ('hamza', 'हाँ अम्मा, खा लिया।', 'Haan Amma, kha liya.', .45),
 ('n', 'फिर ये रोज़ की आदत बन गई।', 'Phir ye roz ki aadat ban gayi.', .45),
 ('n', 'एक रात, नौ बज गए। फ़ोन नहीं आया।', 'Ek raat, nau baj gaye. Phone nahi aaya.', .4),
 ('n', 'हम्ज़ा ने खुद कॉल किया। एक बच्ची बोली,', 'Hamza ne khud call kiya. Ek bachchi boli,', .2),
 ('zoya', 'दादी अस्पताल में हैं।', 'Dadi aspatal mein hain.', .3),
 ('zoya', 'उन्हें पता था, आप उनके बेटे नहीं हो।', 'Unhein pata tha, aap unke bete nahi ho.', .45),
 ('zoya', 'वो कहती थीं, आवाज़ अलग है, पर फ़िक्र वही है।', 'Woh kehti thi, awaaz alag hai, par fikr wahi hai.', .6),
 ('n', 'अगली रात नौ बजे, फ़ोन नहीं बजा। दरवाज़ा खुला।', 'Agli raat nau baje, phone nahi baja. Darwaza khula.', .4),
 ('hamza', 'अम्मा, खाना खा लिया?', 'Amma, khana kha liya?', 1.0)]
TR = dict(en=dict(voices=dict(n=('af_heart:0.55,bf_emma:0.45', .9), amma=('bf_isabella:0.6,af_kore:0.4', .82), hamza=('am_michael:0.6,am_puck:0.4', .9), zoya=('af_nova:0.5,af_aoede:0.5', .95)), text={}, lines=[
 'Every night at nine, Hamza got a call from a wrong number.', 'Son, have you eaten?', 'The first night, he hung up.', 'The second night, he didn\'t know why, but he said,', 'Yes, Amma. I have eaten.',
 'And it became a habit.', 'Then one night, nine o\'clock came. The phone didn\'t ring.', 'So Hamza called back. A little girl answered.', 'Grandma is in the hospital.', 'She knew you were not her son.',
 'She said, the voice is different, but the care is the same.', 'The next night at nine, no phone rang. A door opened.', 'Amma, have you eaten?']))
TAIL = 2.6
B = Char('adult', 'm', hair='side', hc='#241a22', beard='stubble', outfit='hoodie', c1='#c8643a', c2='#fff2dc', skin='#e2a878', seed=3)
AM = Char('elder', 'f', hair='bun', hc='#d8d2d6', cover='#e9dfd0', outfit='kameez', c1='#5a8a7a', c3='#e9dfd0', grey='white', skin='#e8b48a', seed=5)
N = Char('kid', 'f', hair='pigtails', hc='#3a2028', outfit='frock', c1='#8a6ad8', c2='#fff0c8', c3='#f2c04a', skin='#f0ba8c', seed=7, flower='#ffd24a')
flat = lambda g: (room(g, '#4a6a98', '#5a4650', sky=('#0a1650', '#1a3070'), curtain='#d88a3a', clk=(9, 0)))
def ammahome(g): wall(g, '#b0785a', '#6a4638'); window(g, 640, 260, 330, 620, stars=True, curtain='#4a9a7a'); frame_pic(g, 140, 330, 260, 320, lambda: (g.rectangle(140, 330, 260, 320), fill(g, '#a8c8d8'), Char('adult', 'm', hair='short', outfit='shirt', c1='#4a7ad8', seed=2).draw(g, 270, 470, .42, 0, mouth='smile', bob=0)))
def s_phone(g, T, u, S): pov_phone(g, B.skin, B.c1, sub='9:00 PM', ring=1, t=T)
def s_bpuz(g, T, u, S): B.draw(g, 540, 700, 1.5, S.t, look=(.3, .5), brow=.5, mouth='flat', op=.9)
def s_amma(g, T, u, S): ear(g, AM, S, 540, 690, 1.42, 1, look=(-.2, .1), talk=S.m('amma'), mouth='smile' if S.m('amma') is None else 'talk', blush=.3, brow=.3)
def s_cut(g, T, u, S):
    k = S.after(2.55, .25); B.draw(g, 540, 640, 1.2, S.t, look=(0, .8), brow=-.5+.6*k, mouth='flat', op=.75, arms=False); phone(g, 540, 1240, .8, 0, 0, '', '', k < .5, T); B.arm(g, -1, (440, 1300), 'grip', 0); B.arm(g, 1, (640-60*k*(1-k)*4, 1290), 'point', 3.3)
def s_yes(g, T, u, S): ear(g, B, S, 540, 700, 1.5, -1, look=(.35, .1), talk=S.m('hamza'), mouth='soft', brow=.6)
def s_habit(g, T, u, S):  # split screen: both talking and smiling
    for k, c, bgc in ((0, AM, '#b0785a'), (1, B, '#4a6a98')):
        g.save(); g.rectangle(-200, -200 if k == 0 else 760, 1480, 960 if k == 0 else 1400); g.clip(); g.set_source_rgb(*hx(bgc)); g.paint(); glow(g, 540, 420+k*900, 520, '#ffd890', .35); ear(g, c, S, 540, 400+k*830, 1.0, 1 if k == 0 else -1, happy=(T*1.1+k*.5) % 1.6 > .7, mouth='grin' if (T*1.1+k*.5) % 1.6 > .7 else 'smile', blush=.6); g.restore()
    line(g, [(-200, 760), (1280, 760)], 16, '#fff2d0', 1, False); [heart(g, 380+i*160, 760-((T*70+i*40) % 160), .7, .9) for i in range(3)]
def s_wait(g, T, u, S): B.draw(g, 400, 640, 1.2, S.t, L=520, look=(.7, .9), brow=.7, mouth='sad', op=.8, arms=False); table(g, 1230, '#8a5a3a'); g.save(); g.translate(790, 1236); g.scale(1, .32); phone(g, 0, 0, .8, 1.3, 0, '', '', False); g.restore()
def s_clock(g, T, u, S): clock(g, 540, 640, 330, 9, lerp(0, 14, u))
def s_zoya(g, T, u, S): ear(g, N, S, 540, 700, 1.5, 1, look=(-.3, .4), brow=.9, talk=S.m('zoya'), mouth='wavy', tear=.5 if S.t > S.T(8.5) else 0)
def s_shock(g, T, u, S): ear(g, B, S, 540, 700, 1.5+.1*u, -1, look=(0, 0), wide=1, brow=.8, mouth='o' if T < 1.4 else 'wavy', sweat=1 if T < 1.4 else 0, tear=0)
def s_photo(g, T, u, S):  # she knew: Amma looking at her son's photo
    AM.draw(g, 540, 600, 1.2, S.t, look=(0, .9), op=.75, mouth='smile', tear=.4, arms=False, brow=.6); frame_pic(g, 370, 1010, 340, 390, lambda: (g.rectangle(300, 900, 500, 600), fill(g, '#a8c8d8'), Char('adult', 'm', hair='short', outfit='shirt', c1='#4a7ad8', seed=2).draw(g, 540, 1170, .55, 0, mouth='smile', bob=0))); AM.arm(g, -1, (372, 1210), 'grip', 0); AM.arm(g, 1, (708, 1210), 'grip', 3.14); dust(g, S.t)
def s_btear(g, T, u, S): ear(g, B, S, 540, 700, 1.56, -1, look=(.1, .3), brow=1, mouth='wavy' if u < .55 else 'smile', tear=.4, blush=.3); dust(g, S.t, 16)
def s_door(g, T, u, S): k = S.after(11.62, .8); door(g, 290, 420, 500, 1010, '#d8e4e4', k, '#ffe2a0'); k > .15 and (g.save(), g.rectangle(290+500*(1-.86*k), 440, 500*.86*k, 985), g.clip(), glow(g, 560, 900, 500, '#fff0c0', .8), B.draw(g, 575, 790, .58, S.t, legs=True, mouth='smile', armR=(700, 1085)), tiffin(g, 712, 1160, .7), g.restore())
def s_ask(g, T, u, S): B.draw(g, 540, 640, 1.3, S.t, look=(-.1, .3), talk=S.m('hamza'), mouth='smile', brow=.4, blush=.4, arms=False); tiffin(g, 540, 1270, 1.3); B.arm(g, -1, (425, 1290), 'grip', 0); B.arm(g, 1, (655, 1290), 'grip', 3.14); dust(g, S.t)
def s_end(g, T, u, S):
    k = S.after(12.99, .9); bed(g, 1180); B.draw(g, 800, 840, .92, S.t, L=1500, look=(-.8, -.2), mouth='smile', happy=k > .9, blush=.8, tilt=-.05, tear=.4, arms=False); AM.draw(g, 330, 720, 1.0, S.t, L=900, look=(.6, .1), happy=k > .7, mouth='grin' if k > .7 else 'o', blush=.8, tear=.8, tilt=.05, arms=False); blanket(g, 1330); tiffin(g, 300, 1330, .8); AM.arm(g, 1, (lerp(640, 760, k), lerp(1150, 655, k)+8*math.sin(T*5)*k), 'palm', .12, fold=.08); dust(g, S.t, 34)
w = lambda g: ward(g)
SHOTS = [(0, s_phone, dict(bg=flat, blur=14, cam=(540, 960, 1, 540, 860, 1.12))), (0.45, s_bpuz, dict(bg=flat, blur=8)), (1, s_amma, dict(bg=ammahome, blur=7, mood='warm')), (2, s_cut, dict(bg=flat, blur=8)), (3, s_phone, dict(bg=flat, blur=14, cam=(540, 860, 1.15, 540, 860, 1.05))), (3.55, s_yes, dict(bg=flat, blur=8, mood=('night', 'warm', 4, 1.2))),
 (5, s_habit, dict(mood='warm')), (6, s_clock, dict(bg=lambda g: wall(g, '#4a6a98', '#5a4650'), cam=(540, 860, 1, 540, 800, 1.15))), (6.5, s_wait, dict(bg=flat, blur=5)), (7.35, s_zoya, dict(bg=lambda g: wall(g, '#7a9aa8', '#7a8a8a'), blur=4, mood='ward')), (9, s_shock, dict(bg=flat, blur=8, shake=10)), (9.75, s_photo, dict(bg=ammahome, blur=7, mood='warm')),
 (10.45, s_btear, dict(bg=flat, blur=8, mood=('night', 'warm', 10.5, 1.4))), (11, s_door, dict(bg=lambda g: wall(g, '#b4c4d0', '#8a9a9a'), mood=('ward', 'warm', 11.6, .8), cam=(540, 960, 1.0, 560, 860, 1.22))), (12, s_ask, dict(bg=lambda g: (wall(g, '#b4c4d0', '#8a9a9a'), door(g, 300, 330, 480, 1100, '#d8e4e4', .9)), blur=8, mood='gold')), (12.99, s_end, dict(bg=w, blur=3, mood='gold', cam=(540, 960, 1.06, 540, 960, 1.0)))]
MUSIC = dict(a='sad', b='tender', turn=9.75, bpm=70, key=0, seed=4)
SFX = [(0, 'ring', .5, 1.6), (2.55, 'tick', .7), (3, 'ring', .4, 1.4), (6, 'clock', .8, 5), (9, 'hit', .35), (11.62, 'creak', .35), (12.99, 'chime', .5)]
