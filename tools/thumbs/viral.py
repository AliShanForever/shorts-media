"""Layered covers in the way the most-watched videos build them: one huge subject, glow behind it, depth, 0 to 3 words.
from viral import *   ;  c=Cover(1080,1920); c.glow(...); c.put(img,...); c.text(...); c.save(path)"""
import numpy as np,os,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance,ImageChops
_h=os.path.dirname(os.path.abspath(__file__));_a=[f for f in('/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf',_h+'/Anton-Regular.ttf',_h+'/../styles/Anton-Regular.ttf') if os.path.exists(f)]
F={'anton':_a[0],'black':'/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf'}
H=lambda c:tuple(int((c if len(c)>4 else '#'+''.join(q*2 for q in c[1:]))[i:i+2],16) for i in(1,3,5))
class Cover:
    def __init__(s,w,h,a='#101030',b=None):
        s.w,s.h=w,h;y=np.linspace(0,1,h)[:,None,None];A=np.array(H(a));B=np.array(H(b or a));s.im=Image.fromarray(np.broadcast_to(A*(1-y)+B*y,(h,w,3)).astype(np.uint8)).convert('RGB')
    def _add(s,a,k,mode='screen'):   # a: float mask h,w ; k colour
        L=np.asarray(s.im).astype(np.float32)/255;C=np.array(H(k))/255.;m=a[...,None]
        s.im=Image.fromarray((np.clip(1-(1-L)*(1-C*m) if mode=='screen' else L*(1-m)+C*m,0,1)*255).astype(np.uint8))
    def grid(s):return np.meshgrid(np.arange(s.w),np.arange(s.h))
    def glow(s,x,y,r,k,p=1.6,a=1,mode='screen'):
        X,Y=s.grid();d=np.hypot(X-x*s.w,Y-y*s.h)/(r*s.w);s._add(a*np.clip(1-d,0,1)**p,k,mode)
    def rays(s,x,y,k,n=16,a=.35,rot=0,r=1.6):
        X,Y=s.grid();dx,dy=X-x*s.w,Y-y*s.h;t=np.arctan2(dy,dx)+rot;v=np.clip(np.sin(t*n)*6,-1,1)*.5+.5;d=np.hypot(dx,dy)/(r*s.w);s._add(a*v*np.clip(1-d,0,1)**.7,k,'mix')
    def put(s,im,x,y,w,rot=0,out=None,ow=0,glow=None,gr=40,ga=1.,dark=0,tint=None,ta=.3,blur=0,flip=False,bright=1,shadow=0):
        """im: file or RGBA; x,y centre 0..1 of its visible part; w: its visible width as a part of the cover"""
        a=Image.open(im).convert('RGBA') if isinstance(im,str) else im;bb=a.getchannel('A').point(lambda v:255 if v>20 else 0).getbbox();a=a.crop(bb)
        if flip:a=a.transpose(Image.FLIP_LEFT_RIGHT)
        k=w*s.w/a.width;a=a.resize((max(1,int(a.width*k)),max(1,int(a.height*k))),Image.LANCZOS)
        if k>1.05:a=Image.merge('RGBA',(*a.convert('RGB').filter(ImageFilter.UnsharpMask(4,90,2)).split(),a.getchannel('A')))
        pad=int(gr*2.5+ow+20);b=Image.new('RGBA',(a.width+2*pad,a.height+2*pad));b.paste(a,(pad,pad));a=b.rotate(rot,expand=True,resample=Image.BICUBIC) if rot else b
        rgb,al=a.convert('RGB'),a.getchannel('A')
        if bright!=1:rgb=ImageEnhance.Brightness(rgb).enhance(bright)
        if tint:rgb=Image.blend(rgb,Image.composite(Image.new('RGB',a.size,H(tint)),rgb,Image.new('L',a.size,255)),ta)
        if dark:rgb=ImageEnhance.Brightness(rgb).enhance(1-dark)
        if blur:rgb=rgb.filter(ImageFilter.GaussianBlur(blur));al=al.filter(ImageFilter.GaussianBlur(blur))
        px,py=int(x*s.w-a.width/2),int(y*s.h-a.height/2)
        if shadow:
            sh=al.filter(ImageFilter.GaussianBlur(28)).point(lambda v:int(v*shadow));s.im.paste((0,0,10),(px+14,py+30),sh)
        big=al.filter(ImageFilter.MaxFilter(3))
        if glow:
            g=Image.new('L',(s.w,s.h));g.paste(al.filter(ImageFilter.GaussianBlur(gr)),(px,py));s._add(np.asarray(g).astype(np.float32)/255*1.0*ga,glow);g2=Image.new('L',(s.w,s.h));g2.paste(al.filter(ImageFilter.GaussianBlur(gr/3)),(px,py));s._add(np.asarray(g2).astype(np.float32)/255*.8*ga,glow)
        if out and ow:
            m=al.resize((al.width//2,al.height//2)).filter(ImageFilter.GaussianBlur(ow/4)).point(lambda v:255 if v>10 else int(v*25)).filter(ImageFilter.GaussianBlur(.8)).resize(al.size);s.im.paste(H(out),(px,py),m)
        s.im.paste(rgb,(px,py),al);return a
    def text(s,t,x,y,w,c='#ffffff',stroke='#08060f',sw=.07,font='anton',rot=0,shadow=.6,grad=None,h=None):
        f=ImageFont.truetype(F[font],400);l=f.getlength(t);z=int(400*w*s.w/l)
        if h:z=min(z,int(h*s.h/.9))
        f=ImageFont.truetype(F[font],z);q=int(z*sw);b=f.getbbox(t,stroke_width=q);W,G=b[2]-b[0]+80,b[3]-b[1]+80;L=Image.new('RGBA',(W,G));d=ImageDraw.Draw(L);o=(40-b[0],40-b[1]);d.text(o,t,font=f,fill=stroke if sw else c,stroke_width=q,stroke_fill=stroke)
        m=Image.new('L',(W,G));ImageDraw.Draw(m).text(o,t,font=f,fill=255)
        if grad:
            g=np.linspace(0,1,G)[:,None,None];fc=Image.fromarray(np.broadcast_to(np.array(H(c))*(1-g)+np.array(H(grad))*g,(G,W,3)).astype(np.uint8))
        else:fc=Image.new('RGB',(W,G),H(c))
        L.paste(fc,(0,0),m);L=L.rotate(rot,expand=True,resample=Image.BICUBIC);px,py=int(x*s.w-L.width/2),int(y*s.h-L.height/2)
        if shadow:s.im.paste((0,0,0),(px+int(z*.04),py+int(z*.06)),L.getchannel('A').filter(ImageFilter.GaussianBlur(z*.03)).point(lambda v:int(v*shadow)))
        s.im.paste(L,(px,py),L)
    def save(s,p,sat=1.15,con=1.06,vig=.35):
        im=ImageEnhance.Contrast(ImageEnhance.Color(s.im).enhance(sat)).enhance(con);X,Y=s.grid();d=((X/s.w-.5)**2+(Y/s.h-.5)**2)*2;L=np.asarray(im).astype(np.float32)*(1-vig*d[...,None]**1.3);Image.fromarray(np.clip(L,0,255).astype(np.uint8)).filter(ImageFilter.UnsharpMask(2,60,2)).save(p,quality=93);print(p)
def bolt(s,x1,y1,x2,y2,seed=1,w=16,k='#6cf0ff'):
    R=np.random.default_rng(seed);n=9;P=[(x1*s.w,y1*s.h)]
    for i in range(1,n+1):
        u=i/n;j=0 if i==n else R.normal()*s.w*.045;P.append(((x1+(x2-x1)*u)*s.w+j,(y1+(y2-y1)*u)*s.h))
    L=Image.new('L',(s.w,s.h));d=ImageDraw.Draw(L);d.line(P,fill=255,width=w*2,joint='curve')
    for i in(2,4,6):q=P[i];d.line([q,(q[0]+R.normal()*s.w*.14,q[1]+s.h*.08)],fill=255,width=w)
    for b,a in((60,1.),(22,1.)):s._add(np.asarray(L.filter(ImageFilter.GaussianBlur(b))).astype(np.float32)/255*a*1.6,k)
    s.im.paste(H(k),(0,0),L);M=Image.new('L',(s.w,s.h));ImageDraw.Draw(M).line(P,fill=255,width=max(4,w),joint='curve');s.im.paste((255,255,255),(0,0),M)
def water(s,x,y,w,h,seed=2):
    """a falling splash: bright drops and sheets"""
    R=np.random.default_rng(seed);L=Image.new('RGBA',(s.w*2,s.h*2));d=ImageDraw.Draw(L)
    for i in range(46):
        u=R.random();a=x+w*(R.random()-.5)*(.5+u*1.2);b=y+h*u;l=h*(.05+.16*R.random());r=s.w*(.006+.022*R.random()**2);c=[(190,236,255,235),(120,208,250,225),(240,252,255,245)][i%3]
        X,Y=a*s.w*2,b*s.h*2;lx=(a-x)*.35*l*s.h*2;d.polygon([(X-r*2,Y),(X+r*2,Y),(X-lx,Y-l*s.h*2)],fill=c);d.ellipse([X-r*2,Y-r*2,X+r*2,Y+r*2],fill=c);d.ellipse([X-r*.9,Y-r*1.0,X-r*.1,Y-r*.1],fill=(255,255,255,255))
    L=L.resize((s.w,s.h),Image.LANCZOS);s.im.paste(L.convert('RGB'),(0,0),L.getchannel('A'))
def eye(D,pupil,seed=3,cols=((60,150,70),(150,190,60),(20,70,60)),lid=.62):
    """a glossy eye, D pixels wide, pupil 0..1 of the iris"""
    h=int(D*.66);X,Y=np.meshgrid(np.linspace(-1,1,D),np.linspace(-.66,.66,h));r=np.hypot(X,Y);t=np.arctan2(Y,X);R=np.random.default_rng(seed);I=.50
    f=np.zeros_like(r)
    for n in(23,41,67,97,151):f+=np.sin(t*n+R.random()*6+np.sin(r*18+n)*.8)/len((1,)*5)
    u=np.clip((r/I-pupil)/(1-pupil),0,1)[...,None];a,b,c=[np.array(q,float) for q in cols];base=b*(1-u)**1.2+a*(1-(1-u)**1.2);base=base*(.95+.42*f[...,None])+20;edge=np.clip((r/I-.86)/.14,0,1)[...,None];base=base*(1-edge)+c*.5*edge
    sc=np.array((250,246,240.))*(1-.35*np.clip((r-.5)/.5,0,1)[...,None]**1.3);sc=sc-np.array((0,40,44))*np.clip((np.abs(X)-.66)/.34,0,1)[...,None]
    for k in range(9):
        y0=(R.random()-.5)*.7;sg=1 if k%2 else -1;ln=np.exp(-((Y-y0-.05*np.sin(X*9+k))/.006)**2)*np.clip((X*sg-.58)/.25,0,1);sc=sc-np.array((30,120,120))*ln[...,None]*.5
    s_=lambda e0,e1,v:np.clip((v-e0)/(e1-e0),0,1)
    im=np.where((s_(I+.004,I-.004,r)[...,None])>.5,base,sc);pm=s_(I*pupil+.008,I*pupil-.008,r)[...,None];im=im*(1-pm)+np.array((8,6,14))*pm
    for(hx,hy,hr,w) in((-.17,-.19,.10,1.),(.17,.15,.04,.8)):m=s_(hr,hr*.75,np.hypot((X-hx),(Y-hy)*1.15))[...,None]*w;im=im*(1-m)+255*m
    up=lid*(1-np.abs(X)**2.2)**.9*.98;dn=.56*(1-np.abs(X)**2.)**1.0;up=np.nan_to_num(up);dn=np.nan_to_num(dn)
    sh=np.clip((Y+up)/.22,0,1)[...,None];im=im*(.45+.55*sh);al=(np.clip((Y+up)*D/3,0,1)*np.clip((dn-Y)*D/3,0,1))
    return Image.fromarray(np.dstack([np.clip(im,0,255),al*255]).astype(np.uint8),'RGBA')

def arrow(s,x1,y1,x2,y2,bend=.25,w=.030,k='#ff1f2d',o='#ffffff'):
    X1,Y1,X2,Y2=x1*s.w,y1*s.h,x2*s.w,y2*s.h;D_=math.hypot(X2-X1,Y2-Y1);nx,ny=-(Y2-Y1)/D_,(X2-X1)/D_;cx,cy=(X1+X2)/2+nx*D_*bend,(Y1+Y2)/2+ny*D_*bend;S=w*min(s.w,s.h);hd=S*3.5
    def sh(e):
        m=Image.new('L',(s.w,s.h));d=ImageDraw.Draw(m);g=math.atan2(Y2-cy,X2-cx);q=[((1-u)**2*X1+2*u*(1-u)*cx+u*u*(X2-hd*.7*math.cos(g)),(1-u)**2*Y1+2*u*(1-u)*cy+u*u*(Y2-hd*.7*math.sin(g))) for u in np.linspace(0,1,70)]
        for i,(a,b) in enumerate(q):r=S*(.40+.62*i/69)+e;d.ellipse([a-r,b-r,a+r,b+r],fill=255)
        bx,by=X2-hd*math.cos(g),Y2-hd*math.sin(g);P=[(X2,Y2),(bx-math.sin(g)*hd*.72,by+math.cos(g)*hd*.72),(bx+math.sin(g)*hd*.72,by-math.cos(g)*hd*.72)];d.polygon(P,fill=255)
        if e:d.line(P+[P[0],P[1]],fill=255,width=int(e*2),joint='curve')
        return m
    a=sh(S*.42);s.im.paste((0,0,0),(8,16),a.filter(ImageFilter.GaussianBlur(14)).point(lambda v:int(v*.6)));s.im.paste(H(o),(0,0),a);s.im.paste(H(k),(0,0),sh(0))
def ring(s,x,y,r,k='#ff1f2d',w=.016,sq=1.):
    X,Y=x*s.w,y*s.h;R=r*s.w
    for e,c_ in((w*s.w*.5,'#ffffff'),(0,k)):ImageDraw.Draw(s.im).ellipse([X-R-e,Y-R*sq-e,X+R+e,Y+R*sq+e],outline=c_,width=int(w*s.w+e*2))
def tag(s,t,x,y,w,bg='#ff1f2d',c='#ffffff',rot=0,font='anton'):
    f=ImageFont.truetype(F[font],300);b=f.getbbox(t);W,G=b[2]-b[0]+150,b[3]-b[1]+110;L=Image.new('RGBA',(W+40,G+40));d=ImageDraw.Draw(L);d.rounded_rectangle([20,20,W+20,G+20],34,fill='#ffffff');d.rounded_rectangle([36,36,W+4,G+4],22,fill=bg);d.text((20+75-b[0],20+55-b[1]),t,font=f,fill=c);k=w*s.w/L.width;L=L.resize((int(L.width*k),int(L.height*k)),Image.LANCZOS).rotate(rot,expand=True,resample=Image.BICUBIC);p=(int(x*s.w-L.width/2),int(y*s.h-L.height/2));s.im.paste((0,0,0),(p[0]+8,p[1]+14),L.getchannel('A').filter(ImageFilter.GaussianBlur(10)).point(lambda v:int(v*.6)));s.im.paste(L,p,L)
def bar(s,x,y,w,v,name,k,left=True):
    """a game style health bar"""
    W,G=int(w*s.w),int(.032*s.h);X,Y=int(x*s.w),int(y*s.h);d=ImageDraw.Draw(s.im);d.rounded_rectangle([X-10,Y-10,X+W+10,Y+G+10],20,fill='#ffffff');d.rounded_rectangle([X-3,Y-3,X+W+3,Y+G+3],14,fill='#1a0f1f');q=max(26,int(W*v));d.rounded_rectangle([X,Y,X+q,Y+G] if left else [X+W-q,Y,X+W,Y+G],12,fill=k);d.rounded_rectangle([X+6,Y+5,X+q-6,Y+G//3] if left else [X+W-q+6,Y+5,X+W-6,Y+G//3],6,fill=tuple(min(255,c+70) for c in H(k)))
    f=ImageFont.truetype(F['anton'],int(.030*s.h));l=f.getlength(name);d.text((X if left else X+W-l,Y-int(.047*s.h)),name,font=f,fill='#ffffff',stroke_width=7,stroke_fill='#0a0610')
def skyline(s,y,k,win,seed=1,hmax=.34,lit=.5,n=11,tilt=0):
    R=np.random.default_rng(seed);d=ImageDraw.Draw(s.im)
    for i in range(n):
        w=s.w*(.09+.05*R.random());x=s.w*(i/(n-1))-w/2;h=s.h*hmax*(.45+.55*R.random());t=y*s.h-h;d.rectangle([x,t,x+w,s.h],fill=k);d.line([x+w*.5,t,x+w*.5,t-34],fill=k,width=7)
        for a in range(3):
            for b in range(int(h/58)):
                on=R.random()<lit;d.rectangle([x+w*(.14+.28*a),t+22+b*58,x+w*(.14+.28*a)+w*.17,t+22+b*58+30],fill=win if on else tuple(int(v*.72) for v in H(k)))
def embers(s,n,k,seed=1,y0=0,y1=1,r=(3,13)):
    R=np.random.default_rng(seed);L=Image.new('L',(s.w,s.h));d=ImageDraw.Draw(L)
    for i in range(n):x,y=R.random()*s.w,(y0+(y1-y0)*R.random())*s.h;q=r[0]+(r[1]-r[0])*R.random()**2;d.ellipse([x-q,y-q,x+q,y+q],fill=255)
    s._add(np.asarray(L.filter(ImageFilter.GaussianBlur(12))).astype(np.float32)/255*2,k);s.im.paste((255,250,225),(0,0),L)
def debris(s,files,n,cx,cy,seed=1,r0=.25,r1=.75,w=(.04,.17),gap=.34,**o):   # gap: keeps the middle, where the faces are, free
    R=np.random.default_rng(seed)
    for i in range(n):
        a=6.283*(i+R.random()*.7)/n;q=r0+(r1-r0)*R.random();
        if abs(math.cos(a)*q)<gap:q=(gap+.06*R.random())/max(.35,abs(math.cos(a)))
        z=w[0]+(w[1]-w[0])*((q-r0)/(r1-r0))**1.5*(.7+.5*R.random());s.put(files[i%len(files)],cx+math.cos(a)*q,cy+math.sin(a)*q*s.w/s.h*1.15,z,rot=R.random()*360,blur=5 if z>.14 else 0,**o)
