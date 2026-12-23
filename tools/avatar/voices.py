"""Voices for one or more videos.  usage: python3 voices.py NAME [NAME ...]   reads NAME.spec.json, writes NAME.vo.wav (48 kHz) and NAME.json
spoken: {"lead":0.4,"tail":1.8,"voices":{"N":"hf_alpha:.6,ff_siwis:.4","S":"hm_omega:1"},"lines":[["N",0.9,"hi","tts text","Caption text",0.45], ...]}   (last value = pause after the line)
song:   {"song":true,"speed":0.8,"voices":{"F":"hf_alpha:.6,if_sara:.4"},"lines":[["F","hindi text for tts","urdu line","roman line"], ...]}   (one bar per line, one bar before, one after)
NAME.json: words [[word,t0,t1,who]], sents [[who,t0,t1,caption(,urdu)]], total, env (loudness per video frame, for lip-sync), bar (songs)"""
import numpy as np,os,soundfile as sf,json,sys
from kokoro_onnx import Kokoro
kd=os.environ.get('KOKORO_DIR',os.path.expanduser('~/.cache/story-shorts'));k=Kokoro(kd+'/kokoro.onnx',kd+'/voices.bin');B=np.load(kd+'/voices.bin');SR=24000
def mix(r):return sum(B[a.strip()]*float(w) for a,w in (p.split(':') for p in r.split(','))).astype(np.float32)
def syn(t,vo,sp,lang):
    a,_=k.create(t,voice=vo,speed=sp,lang=lang);a=a.astype(np.float32);e=np.abs(a)>.01;return a[max(0,e.argmax()-240):len(a)-e[::-1].argmax()+600]
def words(cap,t,d,who):
    T=cap.split();w=np.array([len(x.strip('.,!?'))+1.5 for x in T]);w/=w.sum();o=[];c=t+.02
    for x,f in zip(T,w):o.append([x,round(c,3),round(c+f*(d-.04),3),who]);c+=f*(d-.04)
    return o
for n in sys.argv[1:]:
    s=json.load(open(n+'.spec.json'));V={a:mix(b) for a,b in s['voices'].items()};W=[];Z=[];m={}
    if s.get('song'):
        A=[syn(l[1],V[l[0]],s.get('speed',.8),'hi') for l in s['lines']];bar=max(map(len,A))/SR/.8;y=np.zeros(int((len(A)+2)*bar*SR),np.float32);m['bar']=bar
        for i,(a,l) in enumerate(zip(A,s['lines'])):
            t=bar*(1+i)+.12;y[int(t*SR):int(t*SR)+len(a)]+=a;d=len(a)/SR;Z.append([l[0],round(t,3),round(t+d,3),l[3],l[2]]);W+=words(l[3],t,d,l[0])
    else:
        t=s.get('lead',.4);ch=[np.zeros(int(SR*t),np.float32)]
        for who,sp,lang,tts,cap,gap in s['lines']:
            a=syn(tts,V[who],sp,lang);d=len(a)/SR;W+=words(cap,t,d,who);Z.append([who,round(t,3),round(t+d,3),cap]);ch+=[a,np.zeros(int(SR*gap),np.float32)];t+=d+gap
        ch.append(np.zeros(int(SR*s.get('tail',1.8)),np.float32));y=np.concatenate(ch)
    y=y/np.abs(y).max()*.85;sf.write(n+'.24.wav',y,SR);os.system(f'ffmpeg -y -loglevel error -i {n}.24.wav -ar 48000 {n}.vo.wav && rm {n}.24.wav')
    f=SR//30;e=[float(np.sqrt((y[i*f:(i+1)*f]**2).mean())) for i in range(len(y)//f)];q=max(e);m.update(words=W,sents=Z,total=round(len(y)/SR,3),env=[round(min(1,v/q*1.5),2) for v in e]);json.dump(m,open(n+'.json','w'),ensure_ascii=False)
    print(n,m['total'],[(z[0],z[1],z[2],z[3][:24]) for z in Z])
