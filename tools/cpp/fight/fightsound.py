from synth import *
import json,sys,soundfile as sf
N=sys.argv[1]
J=json.load(open(N+'.hits.json'));H=J['hits'];TT=J['total'];D=json.load(open(N+'.json'))
M=T(TT);S=T(TT)
def R(f):return f+sum(h[2] for h in J['H'] if h[1]<f-1e-6)
def sat_(x,k):return np.tanh(x*k)
def punch(w=1.):   # crack of the contact, then the weight of the body
    d=.5;t=tt(d);k=np.sin(2*np.pi*(48*t+7*(1-np.exp(-30*t))))*np.exp(-8*t);sl=nz(d,500,3800)*np.exp(-42*t);mid=nz(d,120,600)*np.exp(-20*t)
    return sat_(k*1.5+sl*1.1+mid*.9,1.5)*w
def zap(d=.55):
    t=tt(d);x=nz(d,900,9000)*(np.sign(np.sin(2*np.pi*(38+25*np.sin(t*40))*t))*.5+.5);return x*np.exp(-5*t)+.5*slide(1800,120,d)*np.exp(-4*t)
def boom(d=1.3):t=tt(d);return sat_(np.sin(2*np.pi*(34*t+5*(1-np.exp(-14*t))))*np.exp(-3*t)*1.5+nz(d,40,300)*np.exp(-7*t)*.7,1.3)
def wood():
    o=np.zeros(int(1.3*sr))
    for i in range(16):
        x=nz(.16,300+rng.random()*900,2500+rng.random()*2500)*np.exp(-30*tt(.16));j=int((i**1.4)*.016*sr+rng.random()*900);o[j:j+len(x)]+=x*(1-.045*i)
    return o
def groove(a,b,step,lvl,root=33):
    t=a;i=0
    while t<b:
        r=root+[0,0,3,-2][(i//16)%4];M.add(t,bass(r,.2),.34*lvl)
        if i%8 in(0,3,6):M.add(t,dha(62,.4),.75*lvl)
        if i%8 in(2,5,7):M.add(t,tak(),.42*lvl,.2)
        if i%16==12:M.add(t,dha(90,.3),.5*lvl,-.2)
        M.add(t,shk(),.16*lvl,(-1)**i*.5)
        if i%4==0:M.add(t,pluck(r+36+[0,3,5,7,10,7,5,3][(i//4)%8],.5),.20*lvl,-.3)
        t+=step;i+=1
def mixdown():
    M.a=M.a/np.abs(M.a).max()*.34;S.a=np.tanh(S.a/np.abs(S.a).max()*1.7)*.62;S.a+=M.a
    g=np.ones(len(S.a))
    for w,a,b,c in D['sents']:g[int((a-.06)*sr):int((b+.06)*sr)]=.5
    k=int(.06*sr);S.a*=np.convolve(g,np.ones(k)/k,'same')[:,None]
    finish(N,S,D,.86,.74)
