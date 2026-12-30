"""Style 3 example: a thief who ADDS money to a boy's gullak (Kabir, Hina). Playful with a warm turn."""
from toon import *; from sets import *
VOICES = dict(n=('hf_alpha:0.6,bf_emma:0.4', .9), kabir=('hf_beta:0.6,af_kore:0.4', .95), hina=('hf_alpha:0.55,af_aoede:0.45', .92))
LINES = [
 ('n', 'कबीर की गुल्लक में चोर घुस गया था।', 'Kabir ki gullak mein chor ghus gaya tha.', .35),
 ('n', 'पर ये चोर अजीब था। पैसे कम नहीं, ज़्यादा हो रहे थे।', 'Par ye chor ajeeb tha. Paise kam nahi, zyada ho rahe the.', .35),
 ('kabir', 'कल तो एक सौ बीस थे! आज एक सौ तीस?', 'Kal toh ek sau bees the! Aaj ek sau tees?', .4),
 ('n', 'कबीर बैट के लिए पैसे जोड़ रहा था।', 'Kabir bat ke liye paise jod raha tha.', .4),
 ('n', 'उस रात, वो कंबल में छुपकर जागता रहा।', 'Us raat, woh kambal mein chhup kar jaagta raha.', .4),
 ('n', 'आधी रात को, दबे पाँव, चोर आया।', 'Aadhi raat ko, dabe paon, chor aaya.', .6),
 ('kabir', 'हिना? तू?', 'Hina? Tu?', .5),
 ('n', 'छोटी बहन के हाथ में, उसकी आइसक्रीम के दस रुपये थे।', 'Chhoti behen ke haath mein, uski ice cream ke das rupaye the.', .45),
 ('hina', 'भैया, आप जल्दी बैट ले लो। फिर मुझे भी खिलाना।', 'Bhaiya, aap jaldi bat le lo. Phir mujhe bhi khilana.', .7),
 ('n', 'अगले हफ़्ते बैट आ गया। और पहली बारी?', 'Agle hafte bat aa gaya. Aur pehli baari?', .3),
 ('kabir', 'चोर की!', 'Chor ki!', .9)]
TR = dict(en=dict(voices=dict(n=('bm_george:0.5,am_michael:0.5', .9), kabir=('af_kore:0.55,af_sarah:0.45', .95), hina=('af_bella:0.5,af_nova:0.5', .93)), text={}, lines=[
 'A thief was breaking into Kabir\'s money pot.', 'But this was a strange thief. The money kept growing.', 'Yesterday it was one twenty! Today, one thirty?', 'Kabir was saving up for a cricket bat.',
 'That night, he hid under his blanket and stayed awake.', 'At midnight, on tiptoe, the thief came in.', 'Hina? You?', 'In his little sister\'s hand was her own ice cream money.',
 'Buy your bat soon, brother. Then let me play too.', 'A week later, the bat arrived. And who got the first turn?', 'The thief!']))
TAIL = 2.4
SA = Char('kid', 'm', hair='curly', hc='#3a2418', outfit='tshirt', c1='#e8b83a', c2='#3a6ad8', skin='#d99a66', seed=2, iris='#5a3a1c')
HI = Char('kid', 'f', hair='long', hc='#4a2c22', outfit='frock', c1='#ff8aa0', c2='#ffffff', c3='#fff0c8', skin='#e4a874', seed=6, flower='#ffffff', iris='#6a4a1c')
def kids(g, lit=False): wall(g, '#6a7ab8', '#6a4e5a'); window(g, 90, 240, 380, 640, stars=True, curtain='#e8b83a'); frame_pic(g, 760, 300, 210, 260, lambda: (g.rectangle(700, 250, 400, 400), fill(g, '#7ac46a'), bat(g, 865, 440, .42, .5), ball(g, 925, 380, 18))); shelf(g, 700, 850, 340)
def tb(g, y=1240): table(g, y, '#a86a44')
def s_pot(g, T, u, S): glow(g, 540, 940, 620, '#ffd890', .35); tb(g, 1180); gullak(g, 540, 1010, 1.55, .05*math.sin(T*22)*math.exp(-T*2)); [text(g, '?', 540+k*330, 700-abs(k)*20+12*math.sin(T*4+k), 170, '#ffd84a', 'Nunito', rot=k*.2, a=S.after(.5, .3)) for k in (-1, 1)]
def s_more(g, T, u, S):
    tb(g, 1180); gullak(g, 540, 1010, 1.45, .03*math.sin(T*18))
    for i in range(7): f = (T*.75-i*.19) % 1.4; f < 1 and T > i*.19 and coin(g, 540+(i-3)*26*(1-f), 380+f*f*400, 40, math.cos(T*9+i))
def s_count(g, T, u, S):
    SA.draw(g, 540, 640, 1.3, S.t, L=760, look=(0, .8) if u < .45 else (.2, 0), wide=0 if u < .45 else 1, brow=.3, talk=S.m('kabir'), mouth='o', arms=False); tb(g, 1230); SA.arm(g, -1, (300, 1200), 'palm', .2); SA.arm(g, 1, (790, 1200), 'palm', 2.95); note(g, 660, 1262, 190, -.08); [coin(g, 400+x*66, 1238-y*17, 31, 1, '') for x, n in enumerate((3, 5, 2)) for y in range(n)]
def s_dream(g, T, u, S):
    SA.draw(g, 400, 860, 1.15, S.t, look=(.7, -.8), mouth='smile', blush=.7, hide=(1,)); k = back(T/.5); g.save(); g.translate(780, 440); g.scale(k, k); [(ell(g, x, y, r, r), ink(g, '#ffffff', 6)) for x, y, r in ((-210, 300, 18), (-160, 250, 30))]; ell(g, 0, 0, 215, 225); ink(g, '#ffffff', 7); bat(g, 0, 10, .72, .45+.08*math.sin(T*3)); ball(g, 110, -70, 34, T*3); g.restore()
def s_hide(g, T, u, S):
    bed(g, 1000, c='#a86a44'); ell(g, 540, 940, 270, 330); fill(g, '#1c3a5a'); SA.draw(g, 540, 900, 1.25, S.t, L=600, look=(math.sin(T*1.6)*.9, .1), wide=.4, brow=.4, mouth='flat', arms=False); smooth(g, [(130, 2100), (150, 1100), (250, 760), (400, 640), (540, 610), (680, 640), (830, 760), (930, 1100), (950, 2100), (760, 2100), (770, 1130), (730, 860), (640, 800), (540, 786), (440, 800), (350, 860), (310, 1130), (320, 2100)], True, .8); ink(g, '#4a9ab0', 8); smooth(g, [(100, 2100), (180, 1240), (540, 1190), (900, 1240), (980, 2100)], True, .6); ink(g, '#4a9ab0', 8); [(ell(g, x, y, 14, 14), fill(g, '#ffffff', .5)) for x, y in ((250, 1000), (840, 1010), (400, 1300), (660, 1380), (520, 1600), (260, 1560), (820, 1600))]
def s_shadow(g, T, u, S):
    k = S.after(5.35, .9); door(g, 330, 420, 440, 1010, '#8a5a3a', .25+.75*k); g.save(); g.rectangle(330+440*(1-.86*ease(.25+.75*k)), 430, 440*.86*ease(.25+.75*k), 990); g.clip(); x = lerp(830, 590, S.after(5.55, 1.2)); y = 960-abs(math.sin(T*6))*14; HI.draw(g, x, y, .52, S.t, legs=True); g.restore()
    g.save(); g.rectangle(330, 420, 440, 1010); g.clip(); g.restore()
def s_put(g, T, u, S): tb(g, 1300); gullak(g, 470, 1130, 1.3); k = ease(u*1.3); y = lerp(560, 880, k); note(g, 480, y, 200, 1.4, '10', '#e8a05a'); limb(g, [(1160, 1500), (980, 1080), (600, y-50)], 72, 44, HI.skin); hand(g, 540, y-60, 1.25, 2.7, HI.skin, 'grip'); 
def s_see(g, T, u, S): glow(g, 540, 800, 700, '#ffe09a', .6*S.after(6, .15)); SA.draw(g, 540, 720, 1.5, S.t, look=(.2, .2), wide=1, brow=.7, talk=S.m('kabir'), mouth='o')
def s_caught(g, T, u, S): HI.draw(g, 540, 680, 1.4, S.t, look=(-.4+.8*(T > 1.2), .1), wide=1 if T < 1 else .2, brow=.9, mouth='wavy', sweat=1, blush=.6, arms=False); note(g, 540, 1240, 360, .06, '10', '#e8a05a'); HI.arm(g, -1, (350, 1255), 'grip', 0); HI.arm(g, 1, (730, 1255), 'grip', 3.14)
def s_say(g, T, u, S): HI.draw(g, 540, 700, 1.45, S.t, look=(-.2, -.2), brow=.4, talk=S.m('hina'), mouth='smile', blush=.8, happy=S.t > S.T(8.92)); dust(g, S.t)
def s_melt(g, T, u, S): SA.draw(g, 540, 720, 1.45, S.t, look=(.2, .3), brow=1, mouth='wavy' if T < .9 else 'smile', tear=.8, blush=.6); dust(g, S.t)
def s_hug(g, T, u, S): k = back(T/.5); SA.draw(g, 350, 640, 1.08, S.t, happy=True, mouth='smile', blush=.8, tilt=.06, hide=(1,)); HI.draw(g, lerp(880, 745, k), 910, .95, S.t, happy=True, mouth='grin', blush=.9, tilt=-.07, arms=False); SA.arm(g, 1, (lerp(780, 700, k), 712+6*math.sin(T*5)), 'palm', .1, fold=.06); [heart(g, 220+i*220, 400-((T*80+i*60) % 220), .9, .9) for i in range(4)]; dust(g, S.t)
def s_batin(g, T, u, S): k = back(T/.45); g.save(); g.translate(540, 800); g.scale(k, k); [(g.save(), g.rotate(i*.524+T*.3), poly(g, [(0, 0), (-50, -900), (50, -900)]), fill(g, '#fff4b0', .35), g.restore()) for i in range(12)]; bat(g, 0, 0, 1.75, .35); ball(g, 250, -230, 74, T*2); g.restore()
def s_turn(g, T, u, S): SA.draw(g, 540, 700, 1.4, S.t, look=(.8, .1), talk=S.m('kabir'), mouth='grin', blush=.6, armR=(850, 1080), handR='point', handrot=0)
def s_play(g, T, u, S):
    sw = ease((T-.35)/.18); q = T-.45; SA.draw(g, 880, 1000, .5, S.t, legs=True, happy=True, mouth='grin', armL=(760, 985-40*abs(math.sin(T*7))), armR=(1000, 985-40*abs(math.sin(T*7))), handL='palm', handR='palm'); HI.draw(g, 400, 720, .98, S.t, happy=T > .5, mouth='grin', blush=.9, tilt=.10*sw, hide=(-1, 1))
    hx_, hy_, r = lerp(250, 560, sw), lerp(1090, 1080, sw), lerp(-.9, .75, sw)+3.14; g.save(); g.translate(hx_, hy_); g.rotate(r); bat(g, 0, 178*1.05, 1.05); g.restore(); HI.arm(g, -1, (hx_-18, hy_+22), 'grip', 0, fold=.25); HI.arm(g, 1, (hx_+14, hy_-20), 'grip', 3.14, fold=.25)
    q > 0 and ball(g, 800+q*110, 860-q*620+q*q*120, 44*max(.4, 1-q*.4), T*12); 0 < q < .3 and [line(g, [(800+math.cos(a)*70, 860+math.sin(a)*70), (800+math.cos(a)*130, 860+math.sin(a)*130)], 10, '#fff4a0') for a in (0, .8, 1.6, 2.4, 3.2, 4, 4.8, 5.6)]
SHOTS = [(0, s_pot, dict(bg=kids, blur=9)), (1.0, s_more, dict(bg=kids, blur=9, cam=(540, 960, 1.08, 540, 900, 1.0))), (2, s_count, dict(bg=kids, blur=6)), (3, s_dream, dict(bg=kids, blur=9, mood='warm')), (4, s_hide, dict(bg=kids, blur=3)), (5, s_shadow, dict(bg=lambda g: wall(g, '#6a7ab8', '#6a4e5a'), cam=(540, 960, 1, 550, 900, 1.12))), (5.99, s_put, dict(bg=kids, blur=9, cam=(500, 900, 1.05, 500, 900, 1.1))), (6.35, s_see, dict(bg=kids, blur=9, shake=12, mood='night')),
 (7, s_caught, dict(bg=kids, blur=7, mood=('night', 'warm', 7.3, 1.2))), (8, s_say, dict(bg=kids, blur=7, mood='warm')), (8.62, s_melt, dict(bg=kids, blur=7, mood='warm')), (8.99, s_hug, dict(bg=kids, blur=5, mood='warm')), (9.3, s_batin, dict(bg=lambda g: vgrad(g, -200, -200, 1480, 2400, '#ffb84a', '#ff7a5a'), mood='day')), (10, s_turn, dict(bg=park, blur=4, mood='day')), (10.99, s_play, dict(bg=park, blur=2, mood='day', cam=(540, 960, 1.0, 560, 920, 1.05)))]
MUSIC = dict(a='playful', b='tender', turn=7.4, bpm=92, key=2, seed=9)
SFX = [(0, 'coin', .7, .6), (.3, 'rattle', .5, .7), (1.2, 'coin', .5, .5), (1.4, 'coin', .5, .5), (1.6, 'coin', .5, .5), (1.8, 'coin', .5, .5), (4, 'crickets', .9, 6), (5.3, 'creak', .4), (5.99, 'coin', .6, .6), (6.3, 'hit', .4), (8.99, 'chime', .4), (9.3, 'chime', .5), (10.99, 'batshot', .8, .2)]
