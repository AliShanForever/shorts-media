"""Voices for one or more videos.  usage: python3 voices.py NAME [NAME ...]   reads NAME.spec.json, writes NAME.vo.wav (48 kHz) and NAME.json
spoken: {"lead":0.4,"tail":1.8,"voices":{"N":"hf_alpha:.6,ff_siwis:.4","S":"hm_omega:1"},"lines":[["N",0.9,"hi","tts text","Caption text",0.45], ...]}   (last value = pause after the line)
song:   {"song":true,"speed":0.8,"voices":{"F":"hf_alpha:.6,if_sara:.4"},"lines":[["F","hindi text for tts","urdu line","roman line"], ...]}   (one bar per line, one bar before, one after)
voices, since 2026-12-30 (Ali): Supertonic 3, recipe "st:ID" or a blend of two "st:6:.6,st:9:.4"; 0-4 women, 5-9 men, any language code ("en","hi"). Supertonic talks faster than Kokoro at the same number: use 0.72 to 0.80. Rules: tools/styles/README.md, "Voices".
Kokoro recipes ("hf_alpha:.6,ff_siwis:.4") still work and are the fallback when Supertonic cannot be set up; one spec can hold both kinds. Songs stay on Kokoro.
NAME.json: words [[word,t0,t1,who]], sents [[who,t0,t1,caption(,urdu)]], total, env (loudness per video frame, for lip-sync), bar (songs)"""
import numpy as np,os,soundfile as sf,json,sys
from kokoro_onnx import Kokoro
kd=os.environ.get('KOKORO_DIR',os.path.expanduser('~/.cache/story-shorts'));k=Kokoro(kd+'/kokoro.onnx',kd+'/voices.bin');B=np.load(kd+'/voices.bin');SR=24000
ST=os.environ.get('SUPERTONIC_DIR',kd+'/supertonic3')
class Super:
    """Supertonic 3 through sherpa-onnx; blends are written as extra speakers of a temporary voice file"""
    def __init__(s,recipes):
        import sherpa_onnx as S,tempfile
        raw=open(ST+'/voice.bin','rb').read();H=48;d=np.frombuffer(raw[:H],'<i8');n1=int(d[0]*d[1]*d[2]);v=np.frombuffer(raw[H:],'<f4');a=v[:n1].reshape(d[0],-1);b=v[n1:].reshape(d[3],-1);A=list(a);C=list(b);s.id={}
        for r in recipes:
            q=[x.split(':')[1:] for x in r.replace(' ','').split(',')];w=[(int(x[0]),float(x[1]) if len(x)>1 else 1.) for x in q];t=sum(y for _,y in w)
            if len(w)==1:s.id[r]=w[0][0];continue
            s.id[r]=len(A);A.append(sum(a[i]*(y/t) for i,y in w));C.append(sum(b[i]*(y/t) for i,y in w))
        d=d.copy();d[0]=d[3]=len(A);f=tempfile.mktemp('.bin');open(f,'wb').write(d.tobytes()+np.array(A,'<f4').tobytes()+np.array(C,'<f4').tobytes())
        m=S.OfflineTtsSupertonicModelConfig(**{k:f'{ST}/{k}.int8.onnx' for k in('duration_predictor','text_encoder','vector_estimator','vocoder')},tts_json=ST+'/tts.json',unicode_indexer=ST+'/unicode_indexer.bin',voice_style=f)
        s.S=S;s.t=S.OfflineTts(S.OfflineTtsConfig(model=S.OfflineTtsModelConfig(supertonic=m,num_threads=2)));os.remove(f)
    def say(s,t,r,sp,lang):
        from scipy.signal import resample_poly
        g=s.S.GenerationConfig();g.sid=s.id[r];g.speed=float(sp);g.num_steps=16;g.extra={'lang':lang.split('-')[0]}
        o=s.t.generate(t,g);a=np.array(o.samples,np.float32);a=resample_poly(a,SR//300,o.sample_rate//300).astype(np.float32)
        a=a/np.sqrt((a**2).mean()+1e-9)*.09;e=np.abs(a)>.01;return a[max(0,e.argmax()-240):len(a)-e[::-1].argmax()+600]
SUP=None
def mix(r):return sum(B[a.strip()]*float(w) for a,w in (p.split(':') for p in r.split(','))).astype(np.float32)
def syn(t,vo,sp,lang):
    a,_=k.create(t,voice=vo,speed=sp,lang=lang);a=a.astype(np.float32);e=np.abs(a)>.01;return a[max(0,e.argmax()-240):len(a)-e[::-1].argmax()+600]
def words(cap,t,d,who):
    T=cap.split();w=np.array([len(x.strip('.,!?'))+1.5 for x in T]);w/=w.sum();o=[];c=t+.02
    for x,f in zip(T,w):o.append([x,round(c,3),round(c+f*(d-.04),3),who]);c+=f*(d-.04)
    return o
for n in sys.argv[1:]:
    s=json.load(open(n+'.spec.json'));R=[b for b in s['voices'].values() if b.startswith('st:')];SUP=Super(R) if R else None;V={a:b if b.startswith('st:') else mix(b) for a,b in s['voices'].items()};W=[];Z=[];m={}
    if s.get('song'):
        A=[syn(l[1],V[l[0]],s.get('speed',.8),'hi') for l in s['lines']];bar=max(map(len,A))/SR/.8;y=np.zeros(int((len(A)+2)*bar*SR),np.float32);m['bar']=bar
        for i,(a,l) in enumerate(zip(A,s['lines'])):
            t=bar*(1+i)+.12;y[int(t*SR):int(t*SR)+len(a)]+=a;d=len(a)/SR;Z.append([l[0],round(t,3),round(t+d,3),l[3],l[2]]);W+=words(l[3],t,d,l[0])
    else:
        t=s.get('lead',.4);ch=[np.zeros(int(SR*t),np.float32)]
        for who,sp,lang,tts,cap,gap in s['lines']:
            a=SUP.say(tts,V[who],sp,lang) if isinstance(V[who],str) else syn(tts,V[who],sp,lang);d=len(a)/SR;W+=words(cap,t,d,who);Z.append([who,round(t,3),round(t+d,3),cap]);ch+=[a,np.zeros(int(SR*gap),np.float32)];t+=d+gap
        ch.append(np.zeros(int(SR*s.get('tail',1.8)),np.float32));y=np.concatenate(ch)
    y=y/np.abs(y).max()*.85;sf.write(n+'.24.wav',y,SR);os.system(f'ffmpeg -y -loglevel error -i {n}.24.wav -ar 48000 {n}.vo.wav && rm {n}.24.wav')
    f=SR//30;e=[float(np.sqrt((y[i*f:(i+1)*f]**2).mean())) for i in range(len(y)//f)];q=max(e);m.update(words=W,sents=Z,total=round(len(y)/SR,3),env=[round(min(1,v/q*1.5),2) for v in e]);json.dump(m,open(n+'.json','w'),ensure_ascii=False)
    print(n,m['total'],[(z[0],z[1],z[2],z[3][:24]) for z in Z])
