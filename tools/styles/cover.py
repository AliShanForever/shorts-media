#!/usr/bin/env python3
"""Poster-style thumbnail for one video. A cover is a poster, not a leftover frame.
  python3 cover.py NAME --t 3.2 --text "WHY DO WE|YAWN?" [--focus .5,.55] [--zoom 1.3] [--ring .5,.6,.16] [--pos top|bottom] [--hot 2] [--slab #ffe11f]
  python3 cover.py --img art.jpg --text ... --out cover.jpg [--size 1280x720 --side left|right]
NAME: draws NAME.js at --t seconds without captions (node r.js NAME cover T) and writes NAME.cover.jpg, 1080x1920.
--text: 2 to 5 words, lines split by |. --hot: which line sits on the colour slab (default last, 0 none).
--focus: the face or main object in the source frame (0..1), not the body; it lands just below the words. --ring: circle in the finished cover (x,y,radius, 0..1).
Text stays inside the middle 3:4 that Instagram's profile grid shows. --arrow x1,y1,x2,y2: one curved red arrow from the first point to the second (0..1). --plain: no words, for a picture that says it alone. --split B.jpg: two worlds, first picture left (top on a tall cover), B right (bottom); use --focus and --focus2.
Several covers at once: python3 cover.py --sheet A.cover.jpg B.cover.jpg ... writes covers.jpg at phone size."""
import argparse,subprocess,sys,os
from PIL import Image,ImageDraw,ImageFont,ImageEnhance,ImageFilter,ImageOps
def font(z):
    for f in('/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf',os.path.join(os.path.dirname(os.path.abspath(__file__)),'Anton-Regular.ttf'),'Anton-Regular.ttf'):
        if os.path.exists(f): return ImageFont.truetype(f,z)
    sys.exit('Anton-Regular.ttf missing: it is in tools/styles')
if '--old' not in sys.argv:sys.exit('STOP: this cover style is retired (Ali, 2027-01-01). Make the thumbnail with the clickbait kit: read tools/thumbs/README.md in the shorts-media repo. Only if that kit fails after one fix, run this again with --old and say so in the report.')
sys.argv.remove('--old')
a=argparse.ArgumentParser();A=a.add_argument
A('name',nargs='*');A('--t');A('--img');A('--text');A('--focus',default='.5,.5');A('--zoom',type=float,default=1.25);A('--ring');A('--pos',default='top');A('--hot',type=int);A('--slab',default='#ffe11f');A('--out');A('--size',default='1080x1920');A('--side');A('--arrow');A('--plain',action='store_true');A('--split');A('--focus2',default='.5,.5');A('--sheet',action='store_true');a=a.parse_args()
if a.sheet:
    I=[Image.open(f).convert('RGB') for f in a.name];h=300;I=[i.resize((round(i.width*h/i.height),h)) for i in I];s=Image.new('RGB',(sum(i.width+12 for i in I)+12,h+24),'white');x=12
    for i in I: s.paste(i,(x,12));x+=i.width+12
    s.save('covers.jpg',quality=88);print('covers.jpg');sys.exit()
L=[l.strip() for l in (a.text or '').split('|') if l.strip()];n=len(' '.join(L).split())
if not a.plain and not 1<=n<=5: sys.exit(f'{n} words: use 2 to 5, a cover is read in half a second')
W,H=map(int,a.size.split('x'));src=a.img
if not src:
    subprocess.run(f'npx esbuild {a.name[0]}.js --bundle --minify --outfile={a.name[0]}.b.js --log-level=error && node r.js {a.name[0]} cover {a.t or 1}',shell=True,check=True);src=a.name[0]+'.art.jpg'
im=Image.open(src).convert('RGB')
if a.split:
    tall=H>W;cw,ch=(W,H//2) if tall else (W//2,H);o=Image.new('RGB',(W,H))
    for i,(f,c) in enumerate(((im,a.focus),(Image.open(a.split).convert('RGB'),a.focus2))):
        o.paste(ImageOps.fit(f,(cw,ch),Image.LANCZOS,0,tuple(map(float,c.split(',')))),(0,i*ch) if tall else (i*cw,0))
    d=ImageDraw.Draw(o);d.rectangle([0,H//2-7,W,H//2+7] if tall else [W//2-7,0,W//2+7,H],fill='white');im=o;a.focus='.5,.5';a.zoom=1;a.pos='mid' if tall else a.pos
fx,fy=map(float,a.focus.split(','));k=max(W/im.width,H/im.height)*a.zoom;w,h=W/k,H/k
# the subject lands below (or above) the words
tx,ty=(.5,.5) if a.split or a.plain else (.5,.6 if a.pos=='top' else .4) if not a.side else (.7 if a.side=='left' else .3,.5)
l=min(max(fx*im.width-w*tx,0),im.width-w);t=fy*im.height-h*ty
# no room above or below the subject: grow the picture by mirroring its edge, softly blurred, so words never cover the face
u,v=int(max(0,-t)+1),int(max(0,t+h-im.height)+1)
if u>1 or v>1:
    B=Image.new('RGB',(im.width,im.height+u+v));m=ImageOps.flip(im);band=lambda n,top:(m.crop((0,im.height-min(n,max(8,im.height//40)),im.width,im.height)) if top else m.crop((0,0,im.width,min(n,max(8,im.height//40))))).resize((im.width,n))
    B.paste(band(u,1),(0,0));B.paste(band(v,0),(0,u+im.height));S=B.filter(ImageFilter.GaussianBlur(im.width/22));M=Image.new('L',(1,B.height),0);M.putdata([255 if y<u or y>=u+im.height else max(0,int(255*(1-min(y-u if u>1 else 9e9,u+im.height-y if v>1 else 9e9)/(im.height*.05)))) for y in range(B.height)])
    B.paste(im,(0,u));B.paste(S,(0,0),M.resize(B.size));im=B;t+=u
im=im.resize((W,H),Image.LANCZOS,box=(l,t,l+w,t+h));im=ImageEnhance.Color(im).enhance(1.28);im=ImageEnhance.Contrast(im).enhance(1.12).filter(ImageFilter.UnsharpMask(3,70,2))
# shade behind the words so they always read
g=Image.new('L',(1,H) if not a.side else (W,1));N=H if not a.side else W;E=(a.pos=='bottom') if not a.side else a.side=='right'
g.putdata([int((0 if a.plain or a.split else 120)*max(0,1-(i if not E else N-1-i)/(N*.55))) for i in range(N)]);im.paste((8,8,14),(0,0),g.resize((W,H)))
if a.ring:
    x,y,r=map(float,a.ring.split(','));x*=W;y*=H;r*=W;d=ImageDraw.Draw(im)
    for e,c in((8,'#0a0a0c'),(0,'#ffd21f')): d.ellipse([x-r-e,y-r-e,x+r+e,y+r+e],outline=c,width=16+e*2)
if a.arrow:
    import math
    x1,y1,x2,y2=[float(v)*(W if i%2==0 else H) for i,v in enumerate(a.arrow.split(','))];D=math.hypot(x2-x1,y2-y1);nx,ny=-(y2-y1)/D,(x2-x1)/D;cx,cy=(x1+x2)/2+nx*D*.22,(y1+y2)/2+ny*D*.22
    q=[((1-u)**2*x1+2*u*(1-u)*cx+u*u*x2,(1-u)**2*y1+2*u*(1-u)*cy+u*u*y2) for u in [i/40 for i in range(41)]];g=math.atan2(y2-cy,x2-cx);S=min(W,H)*.03;hd=S*3.4;bx,by=x2-hd*math.cos(g),y2-hd*math.sin(g);d=ImageDraw.Draw(im)
    for e,c in((S*.42,'#fff'),(0,'#ff1f1f')):
        for k,(X,Y) in enumerate(q[:-4]): r=S*(.45+.55*k/36)+e;d.ellipse([X-r,Y-r,X+r,Y+r],fill=c)
        f=1+e/S*.75;gx,gy=(x2+bx)/2,(y2+by)/2;P=[(x2,y2),(bx-math.sin(g)*hd*.72,by+math.cos(g)*hd*.72),(bx+math.sin(g)*hd*.72,by-math.cos(g)*hd*.72)];d.polygon([(gx+(X-gx)*f,gy+(Y-gy)*f) for X,Y in P],fill=c)
if a.plain: o=a.out or a.name[0]+'.cover.jpg';im.save(o,quality=90);print(o,im.size);sys.exit()
hot=len(L) if a.hot is None else a.hot;bw=W*(.86 if not a.side else .5);bh=H*(.30 if not a.side else .8);Z=[]
for i,s in enumerate(L,1):
    z=min(430,int(100*(bw-(70 if i==hot else 24))/font(100).getlength(s)));Z.append(z)
q=min(1,bh/sum(z*1.12+30 for z in Z));Z=[int(z*q) for z in Z];tot=int(sum(z*1.12+30 for z in Z));T=Image.new('RGBA',(int(bw)+80,tot+80));y=40
for i,(s,z) in enumerate(zip(L,Z),1):
    d=ImageDraw.Draw(T);f=font(z);b=d.textbbox((0,0),s,font=f);x=(T.width-(b[2]-b[0]))/2-b[0] if not a.side else 40;ch=b[3]-b[1]
    if i==hot:
        d.rectangle([x-22,y+14,x+b[2]+48,y+ch+54],fill=(0,0,0,130));d.rectangle([x-34,y,x+b[2]+34,y+ch+40],fill=a.slab);d.text((x,y+20-b[1]),s,font=f,fill='#111');y+=ch+66
    else: d.text((x,y+10-b[1]),s,font=f,fill='#fff',stroke_width=max(6,z//15),stroke_fill='#0a0a0c');y+=ch+44
T=T.crop((0,0,T.width,min(T.height,int(y)+20))).rotate(2.2,expand=True,resample=Image.BICUBIC)
# keep the words inside the middle 3:4
px=(W-T.width)//2 if not a.side else (30 if a.side=='left' else W-T.width-30);m=int((H-W*4/3)/2)+30 if not a.side else 0
py=(H-T.height)//2 if a.side else m if a.pos=='top' else (H-T.height)//2 if a.pos=='mid' else H-m-T.height
im.paste(T,(px,py),T);o=a.out or a.name[0]+'.cover.jpg';im.save(o,quality=90);print(o,im.size)
