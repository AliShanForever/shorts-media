from fightsound import *
# music for episode 2: heavy and slow for the giant, fast when the moth joins
def span(a,b,ms,l):[M.add(a,pad(m,max(.6,b-a+.4)),l) for m in ms]
span(0,R(4.6),(29,41),.8)
[M.add(x,dha(50,.5),.3) for x in np.arange(H['land']+.5,R(4.5),.55)]
groove(R(4.7),H['g3']+.05,.15,.9,33)
span(H['g3']+.3,H['swat'],(28,),.9);span(H['fall'],R(9.4),(33,40),.7)
[M.add(x,dha(48,.5),.45) for x in np.arange(R(9.45),H['block'],.3)]
span(H['block'],R(11.0),(28,35),.8);[M.add(x,dha(55,.35),.3) for x in np.arange(H['block']+.3,R(11.0),.25)]
groove(R(11.1),H['eye1'],.15,1,35);span(H['eye1']+.2,H['hit2'],(31,38),.7)
span(H['hit2']+.2,H['catch'],(28,34),.9);[M.add(H['catch']-1.8+i*.15,dha(50,.3),.25+.04*i) for i in range(12)]
span(H['catch'],R(17.1),(33,45,52),.6);[M.add(x,dha(60,.3),.3) for x in np.arange(H['catch']+.3,R(17.0),.3)]
for j,c in enumerate([(50,57,62,65),(46,53,58,62),(53,60,65,69)]):span(R(17.3)+j*1.3,R(17.3)+(j+1)*1.3,c,.22) if R(17.3)+j*1.3<R(18.4) else None
groove(R(18.6),R(21.7),.14,1.15,38);groove(R(22.45),H['final']-.25,.14,1.1,40)
M.add(R(22.5),slide(200,1700,H['final']-R(22.5)),.12)
e0=R(24.2);[span(e0+i*2.2,min(R(27.4),e0+(i+1)*2.2),c,.24) for i,c in enumerate([(50,57,62,66),(55,62,67,71),(57,61,64,69),(50,57,62,66),(55,62,67,71)]) if e0+i*2.2<R(27.2)]
[M.add(e0+i*.28,pluck([74,78,81,86,83,79][i%6],.9),.17,(-1)**i*.4) for i in range(int((R(27.3)-e0)/.28))]
span(R(27.5),TT-.4,(26,32),1.1)
# contact sounds
def stone(w=1.):d=.4;t=tt(d);return (punch()[:int(d*sr)]*.7+sum(np.sin(2*np.pi*f*t)*np.exp(-k*t) for f,k in((310,24),(523,32),(870,45)))*.35+nz(d,1500,6000)*np.exp(-50*t)*.5)*w
def rubble(n=26,d=2.2):
    o=np.zeros(int((d+.3)*sr))
    for i in range(n):x=(nz(.2,150+rng.random()*300,1200+rng.random()*2200)*np.exp(-22*tt(.2)))*(1-.025*i);j=int((i/n)**1.5*d*sr);o[j:j+len(x)]+=x
    return o
S.add(R(.9),slide(1400,110,R(1.8)-R(.9)),.35);S.add(R(.9),nz(R(1.8)-R(.9),80,900)*np.linspace(0,1,int((R(1.8)-R(.9))*sr))**2,.7)
S.add(H['land'],boom(2.),1.7);S.add(H['land'],rubble(),.9);S.add(R(2.15),nz(.6,60,400)*np.sin(np.pi*np.linspace(0,1,int(.6*sr))),.5)
for k,g in dict(g1=.9,g2=.9,g3=1.,knee=1.2,eye1=1.3,g5=1.35,kick=1.45,final=1.7).items():S.add(H[k],stone(),g);S.add(H[k]-.17,whoosh(.2),.5)
for k,g in dict(swat=1.5,fall=1.1,block=1.2,hit2=1.4,catch=1.4,m1=1.3,sw2=1.3,bump=.45).items():
    S.add(H[k],punch(),g)
    if k!='fall':S.add(H[k]-.22,whoosh(.28),.25 if k=='bump' else .7)
for k in('swat','block','eye1','hit2','catch','g5','kick','final'):S.add(H[k],boom(),.9)
S.add(H['eye1']+.05,rubble(8,.6),.6);S.add(H['kick']+.05,rubble(10,.8),.7)
for a,b in((9.45,10.3),(14.9,15.7)):[S.add(x,boom(.6),.7) for x in np.arange(R(a),R(b),.3)]
for a,b in((4.75,5.3),(18.55,19.0),(22.5,22.95)):[S.add(x,thud(),.3) for x in np.arange(R(a),R(b),.19)]
S.add(R(15.35),whoosh(.5),.8,-.3);S.add(R(16.98),whoosh(.35),.8);S.add(R(17.1),nz(.5,80,600)*np.exp(-5*tt(.5)),.6,.3)
g0=H['#9'];g1=next(h[2] for h in J['H'] if h[0]=='#9')
for j,z in enumerate((.25,.5,.75)):S.add(g0+g1*z/1.15,pluck(86+4*j,1.,1.2),.7);S.add(g0+g1*z/1.15,zap(.3),.3)
S.add(H['g5'],zap(.6),.6);S.add(H['kick'],zap(.7),.7);S.add(H['final'],zap(1.3),1.3)
S.add(H['final']+.55,boom(2.),1.5);S.add(H['final']+.55,rubble(44,2.4),1.5)
S.add(H['bump'],pluck(86,1,1.2),.5);S.add(R(27.85),nz(.5,80,500)*np.sin(np.pi*np.linspace(0,1,int(.5*sr))),.6);S.add(R(28.1),boom(),1.2);S.add(TT-2.0,boom(),1.5)
mixdown()
