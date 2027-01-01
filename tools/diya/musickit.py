"""Instruments, natural sounds and the final mix. In NAME.music.py: from musickit import *  ... add(M, second, piano(74), .1, pan) ... done()
M = music bus (ducks under the voice, gets reverb), F = sound effects bus. T = length. Writes NAME.mix.wav at -15 LUFS."""
import sys,json,subprocess,numpy as np,soundfile as sf,sfx
from scipy.signal import fftconvolve,butter,sosfilt
SR=48000;NAME=sys.argv[0].split('/')[-1].split('.')[0];D=json.load(open(NAME+'.json'));T=D['total'];N=int(T*SR);R=np.random.default_rng(2)
M=np.zeros((N,2));F=np.zeros((N,2))
def add(B,t,x,g=1,p=0):
    i=int(t*SR);x=x[:max(0,N-i)]
    if i>=0 and len(x):B[i:i+len(x),0]+=x*g*np.cos((p+1)*np.pi/4);B[i:i+len(x),1]+=x*g*np.sin((p+1)*np.pi/4)
hz=lambda m:440*2**((m-69)/12)
def piano(m,d=4.5):
    t=np.arange(int(d*SR))/SR;f=hz(m);return sum(np.sin(2*np.pi*f*k*(1+.0003*k*k)*t)*np.exp(-t*(.75+.55*k))/k**1.9 for k in range(1,9))*np.clip(t/.006,0,1)*np.clip((d-t)/.4,0,1)
def pad(ms,d):
    t=np.arange(int(d*SR))/SR;o=0
    for m in ms:
        for c in(-.07,.0,.08):
            f=hz(m+c);o=o+sum(np.sin(2*np.pi*f*k*t+R.random()*6)/k**2.1 for k in range(1,7))
    return o*np.clip(t/1.6,0,1)*np.clip((d-t)/1.6,0,1)*(1+.08*np.sin(2*np.pi*.23*t))
def tan(m,d=5):
    t=np.arange(int(d*SR))/SR;f=hz(m);return sum(np.sin(2*np.pi*f*k*t+k)*np.exp(-t*(.5+.12*k))*(1+.6*np.sin(2*np.pi*.9*t+k))/k**1.15 for k in range(1,16))*np.clip(t/.02,0,1)*np.clip((d-t)/.5,0,1)
def flute(notes):
    # [(start, dur, midi)] one legato phrase with glides, vibrato and breath
    a=notes[0][0];e=notes[-1][0]+notes[-1][1]+.4;n=int((e-a)*SR);t=np.arange(n)/SR;p=np.zeros(n);v=np.zeros(n)
    for s,d,m in notes:
        i,j=int((s-a)*SR),n;p[i:j]=m
        q=np.arange(i,min(n,int((s-a+d)*SR)));u=(q-i)/SR;v[q]=np.clip(u/.14,.35,1)*np.clip((d-u)/.25,0,1)
    k=np.hanning(int(.13*SR));k/=k.sum();p=np.convolve(np.pad(p,len(k)//2,mode='edge'),k,'valid')[:n];v=np.convolve(v,k[::2]/k[::2].sum(),'same')
    p=p+.22*np.sin(2*np.pi*5.1*t)*np.clip(np.convolve(v,np.ones(9600)/9600,'same')-.3,0,1)
    ph=2*np.pi*np.cumsum(hz(p))/SR;x=(np.sin(ph)+.32*np.sin(2*ph)+.13*np.sin(3*ph)+.04*np.sin(4*ph))*v;return a,x+sfx.noise(n/SR+.01,1500,6000)[:n]*.05*v
def fade(x,a=.4,b=.4):
    n=len(x);t=np.arange(n)/SR;return x*np.clip(t/a,0,1)*np.clip((n/SR-t)/b,0,1)
def crickets(d):
    t=np.arange(int(d*SR))/SR;return sum(np.sin(2*np.pi*f*t)*(np.sin(2*np.pi*r*t)>.1)*(np.sin(2*np.pi*q*t+f)>-.1) for f,r,q in((4300,31,.9),(3850,27,.63)))
def wind(d):
    x=sfx.noise(d,120,520);t=np.arange(len(x))/SR;return fade(x*(.5+.5*np.sin(t*1.3)**2),.5,.5)
def done():
    global M
    n=int(2.6*SR);ir=np.stack([R.standard_normal(n),R.standard_normal(n)],1)*np.exp(-np.arange(n)/SR*2.6)[:,None];ir/=np.sqrt((ir**2).sum(0));M=M+.32*np.stack([fftconvolve(M[:,i],ir[:,i])[:N] for i in(0,1)],1)
    v,_=sf.read(NAME+'.vo.wav');v=v[:N] if v.ndim==1 else v[:N,0];v=np.pad(v,(0,N-len(v)))
    env=np.convolve(np.abs(v),np.ones(9600)/9600,'same');env=np.clip(env/(env.max()*.25),0,1);du=np.convolve(env,np.hanning(14400)/np.hanning(14400).sum(),'same')
    wet=np.stack([fftconvolve(v,ir[:int(.5*SR),i]*.5)[:N] for i in(0,1)],1)
    t=np.arange(N)/SR;end=np.clip((T-t)/1.2,0,1)[:,None]
    mix=(v[:,None]*.95+wet*.035+M*(1-.48*du)[:,None]*1.25+F*(1-.25*du)[:,None]+sfx.air(T)[:N][:,None]*.6 if len(sfx.air(T))>=N else 0)*end
    def db(x):return 20*np.log10(np.sqrt((x**2).mean())+1e-9)
    q=env>.5;print('voice',db(v[q]),'music under voice',db((M*1.25*(1-.48*du)[:,None])[q]),'music alone',db((M*1.25)[~q]),'fx',db(F))
    sf.write(NAME+'.mix0.wav',mix/np.abs(mix).max()*.9,SR);subprocess.run(['ffmpeg','-y','-loglevel','error','-i',NAME+'.mix0.wav','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000',NAME+'.mix.wav'],check=True)
