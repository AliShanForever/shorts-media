import json,numpy as np,soundfile as sf
from scipy.signal import resample_poly,butter,sosfilt
import sys
"""python3 timeline.py NAME   reads NAME.cfg.json and NAME_lines.json/.vo.wav (made by voices.py NAME_lines). Writes NAME.fight.hpp, NAME.json, NAME.vo.wav, NAME.hits.json, NAME.labels.json, NAME.spec.json"""
N=sys.argv[1];C=json.load(open(N+'.cfg.json'));sr=48000;D=json.load(open(N+'_lines.json'));vo,_=sf.read(N+'_lines.vo.wav')
AT=[e[0] for e in C['talk']];PRE=[.05]*len(AT);POST=[e[1] for e in C['talk']];LOW=C['low']
seg=[]
for (w,a,b,c) in [s[:4] for s in D['sents']]:
    x=vo[int((a-.02)*sr):int((b+.06)*sr)].copy()
    if w in LOW:
        dn=(LOW[w],100);x=resample_poly(x,dn[1],dn[0])
        low=sosfilt(butter(2,260,'low',fs=sr,output='sos'),x);x=np.tanh((x+.7*low)*2.0)*.55
        if w=='M':
            y=np.zeros(len(x)+int(.9*sr))
            for k,g in((0,1),(.11,.45),(.23,.32),(.38,.2),(.6,.1)):y[int(k*sr):int(k*sr)+len(x)]+=x*g
            x=y
    x=x/np.sqrt((x[np.abs(x)>.01]**2).mean())*.16;n=int(.01*sr);x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n);seg.append((w,c,x))
H=[tuple(h) for h in C['hits']]
E=[(h[1],0,h[0],h[2]) for h in H]+[(AT[i],i+1,'#%d'%i,PRE[i]+len(s[2])/sr+POST[i]) for i,s in enumerate(seg)]
E.sort();END=C['end'];R={};o=0;ev=[]
for f,_,n,h in E:R[n]=f+o;o+=h;ev.append((n,f,h))
tot=END+o;real=lambda f:f+sum(h for n,g,h in ev if g<f-1e-6)
open(N+'.fight.hpp','w').write('struct Hit_{const char*n;float f,h;};const Hit_ HT[]={%s};const int NH=%d;\nfloat toF(float t){float o=0;for(auto&h:HT){if(t<h.f+o)break;if(t<h.f+o+h.h)return h.f+.0005f;o+=h.h;}return t-o;}\nfloat F_(const char*n){for(auto&h:HT)if(!strcmp(h.n,n))return h.f;return -99;}\nfloat since(const char*n,float t){float o=0;for(auto&h:HT){if(!strcmp(h.n,n))return t-h.f-o;o+=h.h;}return -99;}\n'%(','.join('{"%s",%.3ff,%.3ff}'%h for h in ev),len(ev)))
y=np.zeros(int(tot*sr)+sr);S=[];W=[]
for i,(w,c,x) in enumerate(seg):
    t=R['#%d'%i]+PRE[i];j=int(t*sr);y[j:j+len(x)]+=x;d=len(x)/sr-(.5 if w=='M' else 0);S.append([w,round(t,3),round(t+d,3),c]);T=c.split();q=np.array([len(z.strip('.,!?'))+1.5 for z in T]);q/=q.sum();a=t+.02
    for z,k in zip(T,q):W.append([z,round(a,3),round(a+k*(d-.04),3),w]);a+=k*(d-.04)
y=y[:int(tot*sr)];y=y/np.abs(y).max()*.85;sf.write(N+'.vo.wav',y,sr);g=sr//30;e=[float(np.sqrt((y[i*g:(i+1)*g]**2).mean())) for i in range(len(y)//g)];q=max(e)
json.dump(dict(words=W,sents=S,env=[round(min(1,v/q*1.7),2) for v in e],total=round(tot,3)),open(N+'.json','w'))
json.dump(dict(hits={k:v for k,v in R.items()},H=[(n,f,h) for n,f,h in ev],total=tot),open(N+'.hits.json','w'))
json.dump({"hot":C['hot']},open(N+'.spec.json','w'))
k=len(seg)-1
json.dump([[R[a]+.02,R[a]+.55,.5,yy,w,150] for a,w,yy in C['words']]+[[R['#%d'%k]+PRE[k]+len(seg[k][2])/sr-.3,tot,.5,.64,C['endcard'],104]],open(N+'.labels.json','w'))
print(round(tot,2),[(s[0],s[1],s[2]) for s in S])
