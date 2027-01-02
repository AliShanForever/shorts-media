"""Quick score on top of musickit: from score import *; compose(bar,chords,style,level,quiet,phrases,end)
style(t) -> 'piano' | 'pluck' | 'soft'; level(t) -> 0..1; quiet = [(from,to)] without notes; phrases for the flute; end = the 3 last chords"""
from musickit import *
E=lambda d,k:np.exp(-np.arange(int(d*SR))/SR*k)
def compose(bar,C,style,level,quiet=(),phrases=(),end=None,pat=(0,2,1,3,2,1),t0=.2,oct=12):
    b=0;t=t0;n=len(pat)
    while t<T-bar*.9:
        c=C[b%len(C)]
        if end and t>T-3.3*bar:c=end[min(len(end)-1,int((t-T+3.3*bar)//bar))]
        lv=level(t);s=style(t);add(M,t,pad(c,bar+1.5),.040*lv)
        for i,k in enumerate(pat):
            a=t+i*bar/n+R.random()*.018
            if any(p<a<q for p,q in quiet):continue
            g=(1 if i==0 else .74)*lv;p=(-.35,.35)[i%2]
            if s=='pluck':add(M,a,sfx.pluck(hz(c[k]+oct),1,.9),.10*g,p)
            elif s=='piano':add(M,a,piano(c[k]+(12 if i%2 else 0)),.095*g,p)
            elif i%2==0:add(M,a,piano(c[k]),.10*g,p)
        if s!='soft' and not any(p<t<q for p,q in quiet):add(M,t,piano(c[0]-12),.055*lv)
        b+=1;t+=bar
    for ph in phrases:
        a,x=flute([tuple(z) for z in ph]);add(M,a,x,.08)
def tune(t0,s,g=.0):
    """'72:1 74:.5 76:2' -> notes one after another"""
    o=[];t=t0
    for z in s.split():
        m,d=z.split(':');o.append((t,float(d)*.97,int(m)));t+=float(d)
    return o
def heart(*A):
    for a in A:
        for k,g in((0,1),(.26,.7)):add(F,a+k,sfx.sweep(.22,70,42)*E(.22,14),.2*g)
def steps(a,n,d,g=.08):
    for i in range(n):add(F,a+i*d,sfx.step(1),g,(-.15,.15)[i%2])
def birds(a,e,g=.018):
    while a<e:
        x=sfx.sweep(.09,3000+R.random()*1200,4400);add(F,a,x*np.hanning(len(x)),g,R.random()*1.4-.7);a+=.12 if R.random()<.5 else .5+R.random()*.7
def sparkle(a,root,g=.027):
    for k,m in enumerate((0,4,7,9,12,7,12,16,19)):add(F,a+k*.22,sfx.pluck(hz(root+m),.5),g,(-1)**k*.5)
def hiss(a,d,lo,hi,g,p=0):add(F,a,fade(sfx.noise(d,lo,hi),min(.3,d*.3),min(.5,d*.4)),g,p)
def horn(a,d=.9,g=.05,p=0,f=(277,349,415)):
    t=np.arange(int(d*SR))/SR;add(F,a,fade(sum(np.sin(2*np.pi*q*t)+.4*np.sin(4*np.pi*q*t) for q in f),.06,.25),g,p)
def tick(a,g=.07,lo=1500,hi=6000):add(F,a,sfx.noise(.03,lo,hi)*E(.03,150),g)
Z=D['sents']
def at(i,a=0):z=Z[i];return z[2]+a-1 if a>=1 else z[1]-.3+a*(z[2]-z[1]+.3)
def auto(bar,C,first,turn,answer,motifs,end,pat=(0,2,1,3,2,1),hush=()):
    """whole score from the script: first = style before line `turn`, soft until `answer` ends, piano after; motifs (flute, 'midi:len ...') go into the longest gaps and over the end"""
    a=at(turn);b=at(answer,1);compose(bar,C,lambda t:first if t<a else 'soft' if t<b-.3 else 'piano',lambda t:.72 if t<a else .5 if t<b-.3 else .95,[(at(answer)-1.1,at(answer)+.1),*hush],(),end,pat)
    gaps=sorted(range(len(Z)-1),key=lambda i:-(Z[i+1][1]-Z[i][2]));S=[answer]+[i for i in gaps if i!=answer and i!=answer-1][:len(motifs)-2];S=sorted(S);T_=[Z[i][2]-.35 for i in S]+[Z[-1][2]-.2]
    for t,m in zip(T_,motifs):
        x,y=flute([tuple(z) for z in tune(t,m)]);add(M,x,y,.078)
    heart(at(answer)-.9,b-.2)
