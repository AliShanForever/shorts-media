from synth import *
import json,sys
def song(n,ch,mel,perc,wind):
    D=json.load(open(n+'.json'));B=D['bar'];tr=T(D['total']);N=len(D['sents'])
    tr.add(0,nz(D['total'],*wind[:2])*wind[2])
    for k in range(N+2):
        c=ch[k%len(ch)];t0=k*B
        for mm in c:tr.add(t0,pad(mm,B*1.25),.4)
        tr.add(t0,pluck(c[0]-12,3),.35)
        for q in range(8):tr.add(t0+q*B/8,pluck([c[1],c[2],c[3],c[1]+12,c[3],c[2],c[1]+12,c[3]][q]+(12 if k>=N else 0),1.6),.17,(-.4,.4)[q%2])
        if perc and 1<=k<=N:
            tr.add(t0,dha(62,.5),.22);tr.add(t0+B*.5,tak(300,.15),.08);tr.add(t0+B*.75,dha(80,.3),.12)
    for k,s in enumerate(D['sents']):
        for q,m in enumerate(mel[k%len(mel)]):tr.add(s[2]+.1+q*.18,flute(m,.7),.2,.2)
    return D,tr
