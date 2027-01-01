from musickit import *
# B minor / D. bar = 3.6 s
bar=3.6;C=[[47,54,62,66],[43,55,59,66],[50,57,62,66],[45,57,61,64]]
b=0;t=.2
while t<T-3:
    c=C[b%4]
    if t>64.5:c=[[43,55,59,66],[45,57,61,64],[50,57,62,66],[50,57,62,66]][min(3,int((t-64.5)//bar))]
    lv=.5 if t<12 else .34 if t<21 else .6 if t<26 else .36 if t<35 else .5 if t<50 else .85
    add(M,t,pad(c,bar+1.6),.030*lv*1.4)
    if not 45<t<50:
        for i,k in enumerate([0,2,3,2,1,3] if b%2 else [0,1,2,3,2,3]):add(M,t+i*bar/6+R.random()*.02,piano(c[k]+(12 if k and i%2 else 0)),.10*lv*(1 if i==0 else .75),(-.35,.35)[i%2])
    add(M,t,tan(38 if b%2 else 42),.018*lv);b+=1;t+=bar
for ph in [[(.3,.9,78),(1.2,.6,76),(1.8,1.6,74)],[(21.4,.9,71),(22.3,.6,74),(22.9,1.3,76),(24.2,.5,74),(24.7,1.4,71)],[(31.0,.8,66),(31.8,.8,69),(32.6,1.9,71)],[(49.7,1.3,74),(51,.01,73)],
 [(54.2,.8,71),(55,.7,74),(55.7,1.8,78),(57.5,.6,76),(58.1,.6,74),(58.7,2.0,76)],[(60.9,.6,74),(61.5,.5,76),(62.0,1.9,78),(63.9,.5,81),(64.4,1.4,79),(65.8,.5,78),(66.3,.6,76),(66.9,2.1,74)],[(70.9,.7,78),(71.6,.5,76),(72.1,2.4,74)]]:
    a,x=flute(ph);add(M,a,x,.085)
# sounds
for a,e in((2.05,4.5),(24.8,42.7),(45.3,50.3),(61.6,70)):add(F,a,fade(crickets(e-a),.6,.6),.0045)
t=np.arange(int(.7*SR))/SR;add(F,.72,sfx.noise(.7,1200,7000)*np.exp(-t*6)*np.clip(t/.03,0,1),.13);add(F,1.0,sfx.pluck(hz(86),.5),.05)
for a,e,g in((28.4,31.5,.06),(31.4,35.2,.05),(35.2,42.7,.10),(23.7,24.9,.06),(50.3,54.7,.03)):add(F,a,wind(e-a),g)
add(F,37.5,fade(sfx.noise(1.3,250,1100),.6,.6),.08)
add(F,21.35,fade(sfx.noise(1.3,700,7000),.08,.25),.07);add(F,12.4,fade(sfx.noise(4.3,60,260),.3,.3),.05)
for i in range(14):add(F,12.6+i*.17+R.random()*.04,sfx.noise(.03,1500,5000)*np.exp(-np.arange(int(.03*SR))/SR*160),.035)
for a in(14.95,15.75):
    t=np.arange(int(.45*SR))/SR;add(F,a,np.sign(np.sin(2*np.pi*152*t))*.5*np.clip(t/.02,0,1)*np.clip((.45-t)/.03,0,1),.03,-.5)
# train: rolling, clacks and a far horn
x=sfx.noise(3.4,60,500);add(F,25.9,fade(x,.2,1.8),.15);
for i in range(9):
    for k in(0,.13):add(F,26.1+i*.42*(1-.03*i)+k,sfx.thud(1),.10/(1+i*.18),.2)
t=np.arange(int(1.5*SR))/SR;add(F,26.0,fade(sum(np.sin(2*np.pi*f*t) for f in(311,370,466)),.15,.7),.022,.5)
i=0;ph=.3
while 28.45+ph<31.4:add(F,28.45+ph,sfx.noise(.13,300,2400)*np.exp(-np.arange(int(.13*SR))/SR*28),.06);ph+=np.pi/5.2
for a in(40.5,41.1):add(F,a,sfx.step(1),.10,.3)
# heart beats before the answer
for a in(49.9,50.6,54.3):
    for k,g in((0,1),(.26,.7)):add(F,a+k,sfx.sweep(.22,70,42)*np.exp(-np.arange(int(.22*SR))/SR*14),.22*g)
for k in range(9):add(F,65.6+k*.22,sfx.pluck(hz(81+[0,2,5,7,9,12,9,12,14][k]),.5),.02,(-1)**k*.5)
t=np.arange(int(1.0*SR))/SR
for a in(71.3,73.2):add(F,a,fade(np.sin(2*np.pi*425*t)*(.6+.4*np.sin(2*np.pi*25*t)),.03,.05),.035)
done()
