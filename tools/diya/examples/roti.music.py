from musickit import *
# F major, 6/8, bar 2.6 s, plucked strings first, piano after the truth
bar=2.6;C=[[53,60,65,69],[50,57,62,65],[46,53,58,62],[48,55,60,64]];E=lambda d,k:np.exp(-np.arange(int(d*SR))/SR*k)
b=0;t=.2
while t<T-2.6:
    c=C[b%4]
    if t>T-8.5:c=[[46,53,58,62],[48,55,60,64],[53,60,65,69],[53,60,65,69]][min(3,int((t-T+8.5)//bar))]
    sad=35<t<51;lv=.5 if t<29 else .6 if t<35 else .4 if sad else .9
    add(M,t,pad(c,bar+1.4),.036*lv)
    for i,k in enumerate([0,2,3,1,3,2]):
        a=t+i*bar/6+R.random()*.015
        if 40.3<a<41.6 or 44.4<a<45.6:continue
        if sad:
            if i%2==0:add(M,a,piano(c[k]),.085*lv*1.4,(-.3,.3)[i//2%2])
        else:add(M,a,sfx.pluck(hz(c[k]+12),1,.9),.075*(1.2 if i in(0,3) else .8)*(lv+.35),(-.4,.4)[i%2])
    if not sad and t>25:add(M,t,piano(c[0]-12),.06)
    if t>51:add(M,t+bar/2,piano(c[2]+12),.05)
    b+=1;t+=bar
for ph in [[(13.7,.4,72),(14.1,.4,74),(14.5,.9,77),(15.5,.4,76),(15.9,1.2,72)],[(21.5,.4,77),(21.9,.4,79),(22.3,.8,81),(23.2,.4,79),(23.6,.4,77),(24.0,.5,74),(24.6,1.1,72)],[(34.9,.9,69)],[(44.0,.01,69),(44.3,1.1,70)],
 [(50.2,.7,72),(51,.5,74),(51.5,1.5,77),(53.1,.4,76),(53.6,1.3,72)],[(61.4,.5,77),(62,.5,79),(62.5,1.8,81),(64.4,.5,79),(65,.5,77),(65.6,1.7,74)],[(67.8,.6,72),(68.4,.6,77),(69.0,.5,79),(69.6,2.2,77)]]:
    a,x=flute(ph);add(M,a,x,.075)
def tink(a,g=.05):
    t=np.arange(int(.5*SR))/SR;add(F,a,sum(np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,k in((2150,11),(3380,15),(5230,22)))*np.clip(t/.002,0,1),g,.2)
def slide(a,d=.9,g=.05):add(F,a,fade(sfx.noise(d,500,3000),.2,.35),g)
for a,e in((0,21.9),(21.9,22.85),(40.45,41.5)):add(F,a,fade(sfx.noise(e-a,900,7000),.3,.3),.028)
for a in(.8,5.0,13.9,15.1,22.1,23.05,24.0,24.95,35.6,37.4,62.0,63.1,67.6):tink(a,.035)
for a in(.9,13.9,62.0):slide(a,1.1)
slide(4.45,.8,.04);add(F,16.75,sfx.sweep(.16,300,150)*np.hanning(int(.16*SR)),.10);add(F,41.2,sfx.sweep(.16,300,150)*np.hanning(int(.16*SR)),.10);add(F,40.4,fade(sfx.noise(.5,700,6000),.05,.35),.06)
for i in range(5):add(F,11.0+i*.01,sfx.step(1),.01)
add(F,25.9,fade(crickets(4),.5,.5),.004);add(F,67.3,fade(crickets(5),.5,.5),.004);add(F,26.2,fade(sfx.noise(3.2,60,400)*np.hanning(int(3.2*SR)),.5,.5),.07,-.6)
add(F,29.9,fade(sfx.noise(2.5,300,2600),.2,.3),.03)
for i in range(22):add(F,29.95+R.random()*2.4,sfx.noise(.02,1500,7000)*E(.02,200),.06*R.random(),R.random()-.5)
for a in(30.95,31.55):add(F,a,sfx.bonk(1),.05)
for a in(32.5,32.95,33.4):add(F,a,sfx.step(1),.09)
add(F,33.2,fade(sfx.noise(.5,200,900),.1,.3),.04)
for a in(44.6,45.0,50.6):
    for k,g in((0,1),(.26,.7)):add(F,a+k,sfx.sweep(.22,70,42)*E(.22,14),.2*g)
for i in range(4):add(F,55.2+i*.3,sfx.step(1),.07)
for k in range(9):add(F,68.6+k*.24,sfx.pluck(hz(77+[0,4,7,12,9,7,12,16,19][k]),.5),.026,(-1)**k*.5)
done()
