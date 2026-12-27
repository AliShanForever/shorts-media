#!/usr/bin/env python3
"""C++ looks: NAME.cpp (one scene file) drawn in any of ten looks.
  python3 film.py still NAME LOOK 1,3.5,6        -> NAME.LOOK.sheet.jpg (540 wide frames, no captions)
  python3 film.py looks NAME 3                    -> NAME.looks.jpg, the same moment in all ten looks
  python3 film.py cover NAME LOOK 3               -> NAME.art.jpg, 1080x1920, no words; then cover.py --img NAME.art.jpg --text ... --out NAME.cover.jpg
  python3 film.py video NAME LOOK [NAME LOOK ...] -> NAME.mp4 and NAME.check.jpg (needs NAME.json from voices.py and NAME.mix.wav from the sound script)
LOOKS: night day clay pixel felt origami woodblock comic voxel neon.  Optional NAME.labels.json: [[t0,t1,x,y,"TEXT",size], ...] with x,y 0..1."""
import sys,os,json,shutil,subprocess as sp,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
K=os.path.dirname(os.path.abspath(__file__));FPS=24;W,H=1080,1920
LOOKS='night day clay pixel felt origami woodblock comic voxel neon'.split()
FONT=os.path.join(K,'LilitaOne.ttf')
def build(n):
    D=json.load(open(n+'.json')) if os.path.exists(n+'.json') else dict(sents=[],env=[],total=6)
    q=D['sents'];f=lambda a:','.join(f'{x:.3f}f' for x in a) or '0'
    open(n+'.talk.hpp','w').write('#pragma once\n#include <vector>\nconstexpr float TOTAL=%.3ff;const int NQ=%d;const float Q[]={%s};const float QE[]={%s};const char*const WHO[]={%s};const float ENV[]={%s};const int NE=%d;\n'
      'inline float talk(const char*w,float t){for(int i=0;i<NQ;i++)if(!strcmp(WHO[i],w)&&t>=Q[i]&&t<=QE[i]+.05f){int k=int(t*30);return k<NE?ENV[k]:0;}return 0;}\n'
      '// shot number for time t from a list of start times; u = seconds since that shot began\ninline int shot(float t,std::initializer_list<float> a,float&u){int k=0,i=0;for(float x:a){if(t>=x){k=i;u=t-x;}i++;}return k;}\n'%(D['total'],len(q),f([s[1] for s in q]),f([s[2] for s in q]),','.join(json.dumps(s[0]) for s in q) or '""',f(D['env']),len(D['env'])))
    r=sp.run([shutil.which('clang++') or 'g++','-std=c++20','-O3','-march=native','-fno-math-errno','-ffp-contract=fast','-w','-I',K,'-I',os.getcwd(),n+'.cpp','-o',n+'.bin'],capture_output=True,text=True)
    if r.returncode:sys.exit('\n'.join(l for l in r.stderr.splitlines() if 'error' in l)[:1800])
    return D
def frame(n,look,t,w,h):
    b=sp.run(['./'+n+'.bin',look,str(w),str(h),f't:{t}'],capture_output=True).stdout
    if len(b)!=w*h*3:sys.exit(f'{n} {look}: no picture at {t}')
    return Image.frombytes('RGB',(w,h),b)
def sheet(I,out,cols):
    w,h=I[0].size;r=-(-len(I)//cols);S=Image.new('RGB',(w*cols,h*r))
    for i,a in enumerate(I):S.paste(a,(w*(i%cols),h*(i//cols)))
    S.save(out,quality=88);print(out)
def caps(D,m=3):
    o=[];c=None
    for w in D.get('words',[]):
        if not c or c['who']!=w[3] or len(c['w'])>=m or c['done'] or len(' '.join(c['w']+[w[0]]))>18:c=dict(who=w[3],t0=w[1],w=[],done=0);o.append(c)
        c['w'].append(w[0]);c['t1']=w[2];c['done']=w[0][-1] in '.,!?'
    for i,k in enumerate(o):k['t1']=min(k['t1']+.35,o[i+1]['t0'] if i+1<len(o) else 1e9)
    return o
def word(s,z,hot=()):
    f=ImageFont.truetype(FONT,z);w=int(f.getlength(s));
    if w>960:f=ImageFont.truetype(FONT,int(z*960/w));w=960
    im=Image.new('RGBA',(w+60,int(z*1.5)),(0,0,0,0));d=ImageDraw.Draw(im);d.text((im.width/2,im.height/2),s,font=f,anchor='mm',fill='#fffaf0',stroke_width=max(4,z//8),stroke_fill='#2a1530')
    x=im.width/2-f.getlength(s)/2
    for q in s.split(' '):
        d.text((x,im.height/2),q,font=f,anchor='lm',fill='#ffc531' if q.lower().strip('.,!?') in hot else '#fffaf0');x+=f.getlength(q+' ')
    return np.array(im)
def put(F,a,cx,cy,k=1):
    if k!=1:a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
    h,w=a.shape[:2];x,y=int(cx-w/2),int(cy-h/2);x0,y0=max(0,x),max(0,y);x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0:return
    a=a[y0-y:y1-y,x0-x:x1-x];m=a[...,3:].astype(np.uint16);R=F[y0:y1,x0:x1];R[:]=((a[...,:3]*m+R*(255-m)+127)//255).astype(np.uint8)
def part(n,look,a,c,out):
    D=json.load(open(n+'.json'));hot=set(D.get('hot',[])) | set(json.load(open(n+'.spec.json')).get('hot',[]) if os.path.exists(n+'.spec.json') else [])
    C=[(k['t0'],k['t1'],word(' '.join(k['w']),104,hot)) for k in caps(D)];L=[(*l[:4],word(l[4],int(l[5]) if len(l)>5 else 80)) for l in (json.load(open(n+'.labels.json')) if os.path.exists(n+'.labels.json') else [])]
    p=sp.Popen(['./'+n+'.bin',look,str(W),str(H),str(a),str(c)],stdout=sp.PIPE,bufsize=1<<24)
    q=sp.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-framerate',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','18','-preset','medium','-threads','1','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',out],stdin=sp.PIPE)
    for i in range(a,a+c):
        b=p.stdout.read(W*H*3)
        if len(b)<W*H*3:break
        F=np.frombuffer(b,np.uint8).reshape(H,W,3).copy();t=i/FPS
        for t0,t1,x,y,im in L:
            if t0<=t<t1:put(F,im,x*W,y*H,min(1,.7+(t-t0)*2.5))
        for t0,t1,im in C:
            if t0<=t<t1:put(F,im,W/2,1470,min(1,.82+(t-t0)*1.5))
        q.stdin.write(F.tobytes())
    q.stdin.close();q.wait();p.wait()
def video(n,look):
    D=build(n);N=int(D['total']*FPS);h=N//2;P=[sp.Popen([sys.executable,os.path.abspath(__file__),'_part',n,look,str(a),str(c),f'{n}.{i}.mp4']) for i,(a,c) in enumerate(((0,h),(h,N-h)))];[p.wait() for p in P]
    open(n+'.txt','w').write(f'file {n}.0.mp4\nfile {n}.1.mp4\n')
    au=['-i',n+'.mix.wav','-map','0:v','-map','1:a','-af','loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000','-c:a','aac','-b:a','192k','-shortest'] if os.path.exists(n+'.mix.wav') else []
    sp.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',n+'.txt',*au,'-c:v','copy','-movflags','+faststart',n+'.mp4'],check=True)
    g=int(sp.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',n+'.mp4'],capture_output=True,text=True).stdout.strip().strip(',') or 0)
    sp.run(['ffmpeg','-y','-loglevel','error','-i',n+'.mp4','-vf',f"select='not(mod(n,{max(1,N//16)}))',scale=220:-1,tile=8x2",'-frames:v','1','-fps_mode','vfr',n+'.check.jpg']);print(n,look,'OK' if N-g<=2 else 'BAD',g,'of',N,'frames',flush=True)
if __name__=='__main__':
    a=sys.argv[1:]
    if not a:sys.exit(__doc__)
    if a[0]=='_part':part(a[1],a[2],int(a[3]),int(a[4]),a[5])
    elif a[0]=='still':build(a[1]);T=a[3].split(',');sheet([frame(a[1],a[2],t,540,960).resize((324,576)) for t in T],f'{a[1]}.{a[2]}.sheet.jpg',min(6,len(T)))
    elif a[0]=='looks':build(a[1]);sheet([frame(a[1],l,a[2],540,960).resize((324,576)) for l in LOOKS],a[1]+'.looks.jpg',5)
    elif a[0]=='cover':build(a[1]);frame(a[1],a[2],a[3],W,H).save(a[1]+'.art.jpg',quality=94);print(a[1]+'.art.jpg')
    elif a[0]=='video':[video(a[i],a[i+1]) for i in range(1,len(a),2)]
    else:sys.exit(__doc__)
