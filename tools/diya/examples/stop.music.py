from musickit import *
# E minor / G, bar 3.2 s
bar=3.2;C=[[52,59,64,67],[48,55,64,67],[43,55,59,67],[50,57,62,66]];E=lambda d,k:np.exp(-np.arange(int(d*SR))/SR*k)
b=0;t=.3
while t<T-3:
    c=C[b%4]
    if t>T-10:c=[[48,55,64,67],[50,57,62,66],[43,55,59,67]][min(2,int((t-T+10)//bar))]
    lv=.45 if t<20 else .36 if t<30 else .5 if t<44 else .7 if t<49.5 else .95
    add(M,t,pad(c,bar+1.5),.042*lv)
    P=[0,2,1,3,2,1,3,2]
    if not 43<t<47:
        for i,k in enumerate(P if t>49 else P[::2]):
            n=8 if t>49 else 4;add(M,t+i*bar/n+R.random()*.02,piano(c[k]+(12 if i%2 and t>49 else 0)),.095*lv*(1 if i==0 else .72),(-.3,.3)[i%2])
    if t>49:add(M,t,piano(c[0]-12),.07)
    b+=1;t+=bar
for ph in [[(3.2,.8,76),(4.0,.8,79),(4.8,1.4,78)],[(20.6,.7,71),(21.3,1.4,69)],[(30.2,.8,71),(31.0,.8,74),(31.8,.9,76),(32.7,2.0,79)],[(40.2,.5,76),(40.7,.5,74),(41.2,1.4,71)],[(47.5,.9,76),(48.4,1.2,78)],
 [(49.8,.6,79),(50.4,.6,78),(51.0,.6,79),(51.6,1.8,83),(53.6,.6,81),(54.2,1.8,79)],[(56.9,.6,74),(57.5,.6,76),(58.1,1.8,79),(60.0,.8,78),(60.8,.6,74),(61.4,.6,76),(62.0,2.2,83)],[(66.8,.8,81),(67.6,.6,79),(68.2,1.8,76)],[(71.9,.7,79),(72.6,.5,78),(73.1,2.6,79)]]:
    a,x=flute(ph);add(M,a,x,.08)
def eng(d,f0,f1):
    t=np.arange(int(d*SR))/SR;ph=2*np.pi*np.cumsum(np.linspace(f0,f1,len(t)))/SR;return fade((np.sin(ph)+.6*np.sin(2*ph)+.4*np.sin(3*ph+1))*(1+.3*np.sin(ph/4))+.5*sfx.noise(d+.01,50,400)[:len(t)],.5,.5)
def click(a,g=.12):add(F,a,sfx.noise(.03,1200,6000)*E(.03,150),g);add(F,a+.5,sfx.noise(.03,900,4500)*E(.03,170),g*.7)
add(F,.3,eng(3.2,70,42),.06,-.3);add(F,2.4,fade(sfx.noise(.9,2500,7000),.05,.7),.05)
for a,e in((3.3,16.3),(20.2,29.9),(48,52)):add(F,a,eng(e-a,38,38),.020)
for a,e in((0,10),(30,35.8),(67,T-.5)):add(F,a,fade(crickets(e-a),.6,.6),.004)
for a in(16.68,17.68,18.68,42.05,42.77,43.49,67.58,68.58,69.58):click(a)
for i,a in enumerate((16.7,17.7,18.7,32.95,33.8,34.65,7.25,8.1,8.95)):add(F,a,sfx.pluck(hz(88 if i>2 else 76),.5),.05 if i<6 else .02,.3)
for i in range(4):add(F,20.5+i*.52,sfx.step(1),.09)
for a in(43.2,43.9,47.2):
    for k,g in((0,1),(.26,.7)):add(F,a+k,sfx.sweep(.22,70,42)*E(.22,14),.2*g)
for i in range(9):add(F,49.95+i*.2,sfx.pluck(hz(79+[0,3,7,12,10,7,12,15,19][i]),.5),.035,(-1)**i*.5)
for i in range(16):add(F,58.2+i*.37+R.random()*.15,sfx.sweep(.09,3200+R.random()*900,4300)*np.hanning(len(sfx.sweep(.09,1,2))),.02,(-1)**i*.6)
add(F,58.1,eng(2.3,60,40),.045,-.3);add(F,60.1,fade(sfx.noise(.6,2500,7000),.03,.5),.04)
for k in range(10):add(F,71.1+k*.2,sfx.pluck(hz(79+[0,4,7,9,12,7,12,16,12,19][k]),.5),.028,(-1)**k*.5)
add(F,71,eng(4,38,60),.02)
done()
