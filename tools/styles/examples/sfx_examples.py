import numpy as np,wave
from scipy.signal import butter,sosfilt
S=48000;N=5*S;T=np.arange(N)/S;r=np.random.default_rng(3)
def bp(x,a,b):
    return sosfilt(butter(2,[max(a,15),min(b,23000)],'band',fs=S,output='sos'),x)
ns=lambda d:r.standard_normal(int(d*S))
def ev(d,a,k): 
    t=np.arange(int(d*S))/S;return np.minimum(1,t/max(a,1e-4))*np.exp(-t*k)
def add(m,t,x,g=1,pan=0):
    i=int(t*S)
    if i>=N:return
    x=x[:N-i];m[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2);m[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)
hit=lambda d,a,b,k,at=.001:(lambda y:y/abs(y).max())(bp(ns(d),a,b)*ev(d,at,k))
def tone(d,f0,f1,k,h=(1,),at=.003):
    t=np.arange(int(d*S))/S;f=f0*(f1/f0)**(t/d);p=2*np.pi*np.cumsum(f)/S;return sum(a*np.sin(p*(i+1)) for i,a in enumerate(h))*ev(d,at,k)
def swell(d,a,b,pk=.5):
    x=bp(ns(d),a,b);t=np.linspace(0,1,len(x));e=np.where(t<pk,t/pk,(1-t)/(1-pk))**1.6;x=x*e;return x/abs(x).max()
def bed(m,a,b,g,lf=0):
    for c in(0,1):
        x=bp(r.standard_normal(N),a,b);x/=x.std();m[:,c]+=x*g*(1+lf*np.sin(2*np.pi*.35*T+c))
def out(n,m,lufs_peak=.7):
    f=int(.04*S);m[:f]*=np.linspace(0,1,f)[:,None];g=int(.25*S);m[-g:]*=np.linspace(1,0,g)[:,None];m=np.tanh(m*1.1);m=m/abs(m).max()*lufs_peak
    w=wave.open(f'a{n}.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(S);w.writeframes((m*32767).astype('<i2').tobytes());w.close()
Z=lambda:np.zeros((N,2))
hoof=lambda:hit(.12,90,420,38)+.35*hit(.12,900,2600,70)
paper=lambda d=.22:swell(d,1400,9000,.35)*.8+.3*np.pad(hit(.05,2500,11000,80),(0,int(d*S)-int(.05*S)))
tap=lambda:hit(.07,300,1800,80)+.5*hit(.07,120,300,55)
# 1 rain
m=Z();bed(m,900,9000,.045,.1);bed(m,150,600,.02)
for i in range(170):add(m,r.random()*4.95,tone(.05,r.uniform(900,2600),r.uniform(1500,3800),110),r.uniform(.02,.09),r.uniform(-.9,.9))
for i in range(5):add(m,.1+i*.35,hit(.2,300,3500,24),.26,-.6+i*.12)
add(m,1.55,swell(.5,400,3000),.25);
for i,k in enumerate((3.15,3.37,3.59)):add(m,k,tone(.35,520*1.25**i,560*1.25**i,11,(1,.3)),.2,.1)
out(1,m)
# 2 savanna
m=Z();bed(m,120,700,.03,.4);x=bp(r.standard_normal(N),4300,5600);x*=.5+.5*np.sign(np.sin(2*np.pi*23*T));m+=(x/x.std()*.006)[:,None]
for i in range(6):add(m,.05+i*.33,swell(.3,1500,7000),.13,-.3)
for i in range(3):add(m,.5+i*.12,tone(.09,2900,3500,30),.04,.6)
P=2*np.pi/14.5
for z,(g,o,p) in enumerate([(.5,0,-.3),(.42,.13,.3),(.25,.05,.5),(.2,.27,.7),(.2,.33,.1)]):
    k=2.0+o
    while k<4.95:
        for q in(0,.07,.15,.21):add(m,k+q,hoof(),g*r.uniform(.7,1),p)
        k+=P
d=1.5;t=np.arange(int(d*S))/S;f=78*(1+.35*np.sin(np.pi*t/d))*(1+.03*np.sin(2*np.pi*27*t));saw=2*((np.cumsum(f)/S)%1)-1
ro=(bp(saw,90,420)+.7*bp(saw,500,1100))*(1+.6*np.sin(2*np.pi*31*t))+.5*bp(ns(d),200,1500)*(.6+.4*np.sin(2*np.pi*31*t));ro*=np.sin(np.pi*np.clip(t/d,0,1))**.7;add(m,2.0,ro/abs(ro).max(),.75,-.3)
sn=bp(ns(.35),700,3000)*np.sin(np.pi*np.linspace(0,1,int(.35*S)))*(1+np.sin(2*np.pi*38*np.arange(int(.35*S))/S));add(m,2.75,sn/abs(sn).max(),.22,.5)
bed(m,300,1800,.008);out(2,m)
# 3 bouncy music + fx
m=Z();b=.3125;mi=lambda n:440*2**((n-69)/12)
def pluck(n,d=.35,k=11):return tone(d,mi(n),mi(n),k,(1,.5,.22,.1))
for i,n in enumerate([60,None,64,67,72,None,67,None]):   # 0..2.45 sneaky build
    if n:add(m,i*b,pluck(n),.24,-.2);add(m,i*b,pluck(n+12,.2,20),.07,.3)
for i in range(8):add(m,i*b,pluck(36+(7 if i%2 else 0),.3,9),.22)
for i in range(16):add(m,i*b/2,hit(.05,6000,14000,90),.03+.004*i,.4)
for i,n in enumerate([72,76,79,84,None,79,84,88]):
    q=2.5+i*b
    if n:add(m,q,pluck(n),.24,-.2);add(m,q,pluck(n-5,.3),.12,.3)
    add(m,q,pluck([48,43,41,43,48,43,41,48][i],.35,8),.26);add(m,q,hit(.1,60,160,35) if i%2==0 else hit(.1,900,6000,40),.22);add(m,q+b/2,hit(.05,6000,14000,90),.07,.4)
for k in(.75,1.95):add(m,k,tone(.45,330,520,2,(1,.4,.3),.08)*(1+.4*np.sin(np.arange(int(.45*S))/S*2*np.pi*24)),.1,-.2)
for i in range(5):add(m,1.05+i*.13,hit(.1,100,500,45),.12,.7)
add(m,2.45,tone(.18,180,900,14,(1,.3)),.75);add(m,2.45,hit(.35,300,3000,14),.35);add(m,2.55,tone(.75,500,1100,1.5,(1,),.1),.1);add(m,3.31,hit(.3,40,200,16),.85);add(m,3.31,tone(.3,140,60,12),.5)
out(3,m,.75)
# 4 papercraft
m=Z();bed(m,150,900,.006)
for i,k in enumerate((.05,.3,.35,.45,.5,.55,.62,.75,.8,.85,.9,.95,1.0,1.1,1.2)):add(m,k,paper(.24),.42*r.uniform(.6,1),r.uniform(-.7,.7));add(m,k+.22,tap(),.3,r.uniform(-.6,.6))
for i in range(28):add(m,1.5+i*.121,paper(.16),.09+.05*(i%4==0),r.uniform(-.5,.5))
for i in range(4):add(m,1.7+i*1.2/1.0*.85,tap(),.16,-.1)
out(4,m,.6)
# 5 space rumble
m=Z();bed(m,28,90,.16,.3);bed(m,90,240,.025,.5)
for f,g in((55,.09),(82.5,.06),(110.4,.035),(165.3,.02)):
    m[:,0]+=g*np.sin(2*np.pi*f*T)*(.7+.3*np.sin(.9*T));m[:,1]+=g*np.sin(2*np.pi*f*1.003*T)*(.7+.3*np.cos(.8*T))
add(m,0,swell(3.4,200,1800,.45),.1,-.4);out(5,m,.6)
# 6 knights
m=Z();bed(m,200,900,.006)
for k in(.2,.9,1.6,4.2,4.5):
    for j in range(3):add(m,k+j*.09,tone(.07,3000+j*300,3800,30),.05,.6)
k=0
while k<2.05:add(m,k,hit(.09,500,1500,55)+.6*hit(.09,150,400,45),.5,-.1);add(m,k+.09,hit(.09,650,1800,60),.32,-.4);k+=.2417
add(m,2.1,swell(.4,500,3500,.2),.55);d=.8;t=np.arange(int(d*S))/S;f=(900-420*t/d)*(1+.06*np.sin(2*np.pi*11*t));ph=2*np.pi*np.cumsum(f)/S;ne=(np.sin(ph)+.6*np.sin(2*ph)+.4*np.sin(3*ph)+.3*np.sin(4*ph))*np.sin(np.pi*t/d)**.6*(.7+.3*np.sin(2*np.pi*22*t));add(m,2.15,ne,.13,.1)
add(m,2.35,swell(.95,400,2400,.8),.3,.3);add(m,3.32,hit(.45,80,900,11),.9,.5);add(m,3.33,hit(.5,900,5000,12),.35,.5)
for i in range(5):add(m,3.45+i*.07,tone(.08,500+i*90,900,40),.12,.5)
for k,g in((3.7,.3),(3.86,.16),(3.95,.09)):add(m,k,sum(np.sin(2*np.pi*q*np.arange(int(.5*S))/S) for q in(1250,1930,2870))*ev(.5,.001,11),g,.3)
add(m,4.15,bp(ns(.6),250,1400)*np.sin(np.pi*np.linspace(0,1,int(.6*S)))*(1+np.sign(np.sin(2*np.pi*19*np.arange(int(.6*S))/S))),.35);out(6,m)
# 7 posture
m=Z();bed(m,150,700,.004)
k=.05
while k<4.7:add(m,k,hit(.05,1500,7000,110),r.uniform(.05,.1),r.uniform(-.3,.3));k+=r.uniform(.08,.17)
add(m,.3,tone(.9,160,120,1,(1,.6,.5,.4),.2)*(.5+.5*np.sign(np.sin(2*np.pi*31*np.arange(int(.9*S))/S))),.07);add(m,1.5,swell(.6,300,5000,.65),.5,.3);add(m,2.35,tone(.4,220,620,5,(1,.2),.03),.3,.4)
for f in(150,157):add(m,3.15,tone(.38,f,f*.93,3,(1,.7,.5,.4)),.17,-.4)
for i,f in enumerate((784,1175)):add(m,3.55+i*.1,tone(.9,f,f,5,(1,.3,.12)),.27,.4)
out(7,m,.65)
# 8 collage
m=Z();bed(m,150,900,.006)
add(m,0,swell(.45,900,8000,.6),.5);add(m,.4,tap(),.35);add(m,.42,swell(.55,700,7000,.7),.55,.4);add(m,.93,tap(),.4,.2)
for k,p in((.75,.7),(2.5,-.1)):add(m,k,hit(.04,2500,9000,120),.5,p);add(m,k,hit(.08,250,700,70),.35,p)
for k in(1.05,1.45):add(m,k,paper(.2),.45,.4);add(m,k+.12,tap(),.4,.4)
for i in range(16):add(m,1.05+i*.09,hit(.06,1800,6000,60),.07,.5-i*.05)
add(m,2.3,swell(.45,700,7000,.7),.55,-.5);add(m,2.7,tap(),.45,-.5);add(m,3.33,hit(.4,45,260,14),1.1);add(m,3.33,hit(.12,600,3500,45),.6);add(m,3.5,paper(.25),.2);add(m,3.6,swell(.9,300,1800,.4),.12)
out(8,m,.75)
