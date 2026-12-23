"""Instruments and the final mix. T(seconds).add(time, sound, gain, pan); finish(name, track, data, duck, music_gain)"""
import numpy as np,json,soundfile as sf
sr=48000;rng=np.random.default_rng(5);tt=lambda d:np.arange(int(d*sr))/sr;mf=lambda m:440*2**((m-69)/12)
class T:
    def __init__(s,d):s.n=int(d*sr);s.a=np.zeros((s.n+sr*4,2))
    def add(s,t,x,g=1,p=0):
        i=int(max(0,t)*sr);x=x[:max(0,len(s.a)-i)];s.a[i:i+len(x),0]+=x*g*(1-max(0,p));s.a[i:i+len(x),1]+=x*g*(1+min(0,p))
def nz(d,lo,hi):
    n=int(d*sr);F=np.fft.rfft(rng.standard_normal(n));f=np.fft.rfftfreq(n,1/sr);F[(f<lo)|(f>hi)]=0;x=np.fft.irfft(F,n);return x/np.abs(x).max()
def pluck(m,d=1.2,b=.5):
    f=mf(m);t=tt(d);return sum(np.sin(2*np.pi*f*k*t*(1+.0003*k*k))*np.exp(-(2.2+k*1.5/b*.6)*t)/k**1.25 for k in range(1,8))*np.minimum(1,t/.002)*.5
def pad(m,d):
    f=mf(m);t=tt(d);x=sum(np.sin(2*np.pi*f*(1+q)*k*t+q*900)/k**2 for k in(1,2,3) for q in(-.003,0,.003));return x*np.minimum(1,t/(d*.3))*np.minimum(1,(d-t)/(d*.35))*.2
def flute(m,d):
    f=mf(m);t=tt(d);vib=1+.006*np.sin(2*np.pi*5*t)*np.minimum(1,t/.4);ph=2*np.pi*np.cumsum(f*vib)/sr;return (np.sin(ph)+.18*np.sin(2*ph)+.05*nz(d,1500,5000))*np.minimum(1,t/.09)*np.minimum(1,(d-t)/.16)*.5
def dha(f=70,d=.42):t=tt(d);return np.sin(2*np.pi*(f*t+(f*1.1/22)*(1-np.exp(-22*t))))*np.exp(-8*t)
def tak(f=420,d=.13):t=tt(d);return (np.sin(2*np.pi*f*t)+.6*np.sin(2*np.pi*f*1.52*t))*np.exp(-34*t)*.6+nz(d,1500,8000)*np.exp(-60*t)*.35
def bass(m,d=.35):t=tt(d);f=mf(m);return np.tanh(2*np.sin(2*np.pi*f*t))*np.exp(-4*t)*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.03)
def shk():return nz(.07,6000,14000)*np.exp(-55*tt(.07))
def whoosh(d):x=nz(d,300,4500);return x*np.sin(np.pi*np.linspace(0,1,len(x))**1.5)**2
def slide(a,b,d):t=tt(d);return np.sin(2*np.pi*np.cumsum(a+(b-a)*t/d)/sr)*np.sin(np.pi*t/d)**.6
def pop():t=tt(.12);return np.sin(2*np.pi*(380*t+1500*t*t))*np.exp(-28*t)
def thud():t=tt(.35);return np.sin(2*np.pi*(46*t+4*(1-np.exp(-20*t))))*np.exp(-9*t)+nz(.35,80,700)*np.exp(-25*t)*.4
def finish(n,tr,D,duck=.6,mg=.5):
    m=tr.a[:tr.n];vo,_=sf.read(n+'.vo.wav');vo=np.pad(vo,(0,max(0,tr.n-len(vo))))[:tr.n];e=np.abs(vo);k=int(sr*.12);e=np.convolve(e,np.ones(k)/k,'same');e=np.clip(e/.05,0,1);e=np.convolve(e,np.ones(k*2)/(k*2),'same')
    m=m/np.abs(m).max();y=m*(1-duck*e)[:,None]*mg+vo[:,None]*.95;f=int(.45*sr);y[-f:]*=np.linspace(1,0,f)[:,None];sf.write(n+'.mix.wav',np.tanh(y*1.05),sr,subtype='PCM_16')
