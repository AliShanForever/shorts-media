#!/usr/bin/env python3
"""Split a full-length vertical film into Instagram parts, each under 3 minutes (Instagram does not suggest longer reels to non-followers).
usage: python3 split_parts.py VERTICAL.mp4 COVER.jpg|- "TITLE" CAPTION.txt OUTDIR URLBASE
Cuts only in pauses of the narration. Marks every part "PART 2 OF 5", tells viewers at the end what comes next, makes a cover per part.
Writes OUTDIR/<slug>-partN.mp4, OUTDIR/<slug>-partN.jpg and OUTDIR/parts.json: [{"url","cover","caption","id":null}], the queue's "instagram_parts"."""
import sys,subprocess as S,json,os,re,math
from PIL import Image,ImageDraw,ImageFont
film,cover,title,capf,out,base=sys.argv[1:7]
MAX=172;AIM=160;os.makedirs(out,exist_ok=True);base=base.rstrip('/')
FONT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','styles','Anton-Regular.ttf')
slug=re.sub(r'[^A-Za-z0-9]+','-',os.path.splitext(os.path.basename(film))[0].replace('-vertical','').replace('-full-length','')).strip('-')
dur=float(S.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',film]))
def pauses(db):
    e=S.run(['ffmpeg','-hide_banner','-nostats','-i',film,'-vn','-af',f'silencedetect=n={db}dB:d=0.25','-f','null','-'],capture_output=True,text=True).stderr
    a=[float(v) for v in re.findall(r'silence_start: ([\d.]+)',e)];b=[float(v) for v in re.findall(r'silence_end: ([\d.]+)',e)]
    return [((x+y)/2,y-x) for x,y in zip(a,b)]
def plan(P,n):
    """best cuts: every part under MAX, long pauses first, parts of similar length"""
    pts=[(0,0)]+[p for p in P if 5<p[0]<dur-5]+[(dur,0)];ideal=dur/n;best=[{0:(0,None)}]
    for k in range(1,n+1):
        row={}
        for i,(t,l) in enumerate(pts):
            if (k==n)!=(i==len(pts)-1): continue
            for j,(c,_) in best[-1].items():
                d=t-pts[j][0]
                if 0<d<=MAX:
                    s=c+((d-ideal)/20)**2-min(l,1.5)*2
                    if i not in row or s<row[i][0]: row[i]=(s,j)
        best.append(row)
    i=len(pts)-1
    if i not in best[n]: return None
    r=[]
    for k in range(n,-1,-1): r.append(pts[i][0]);i=best[k][i][1]
    return r[::-1]
n0=max(1,math.ceil(dur/AIM));cuts=None
for db in(-38,-32,-27,-23):
    P=pauses(db)
    for n in(n0,n0+1):
        cuts=plan(P,n)
        if cuts: break
    if cuts: break
if not cuts: sys.exit('no pauses found to cut at: not split, do not post')
n=len(cuts)-1;cap=open(capf,encoding='utf-8').read().strip();res=[]
F=lambda z:ImageFont.truetype(FONT,z)
def pill(d,cx,cy,t,z,fill,ink):
    f=F(z);x0,y0,x1,y1=d.textbbox((0,0),t,font=f);w,h=x1-x0,y1-y0;p=z*.34
    d.rounded_rectangle([cx-w/2-p*1.4,cy-h/2-p,cx+w/2+p*1.4,cy+h/2+p],z*.22,fill=fill);d.text((cx-w/2-x0,cy-h/2-y0),t,font=f,fill=ink)
for k in range(1,n+1):
    a,b=cuts[k-1],cuts[k];L=b-a;f=f'{out}/{slug}-part{k}'
    for nm,t,y in(('tag',f'PART {k} OF {n}',165),('end',f'PART {k+1} IS ON OUR PAGE' if k<n else 'FOLLOW FOR THE NEXT STORY',1480)):
        im=Image.new('RGBA',(1080,1920));pill(ImageDraw.Draw(im),540,y,t,46 if nm=='tag' else 58,'#ffe11f','#111');im.save(f'{out}/{nm}.png')
    fl=f"[0:v][1:v]overlay[v];[v][2:v]overlay=enable='gte(t,{max(0,L-4):.2f})',format=yuv420p[o]"
    S.run(['ffmpeg','-y','-v','error','-ss',f'{a:.3f}','-t',f'{L:.3f}','-i',film,'-i',f'{out}/tag.png','-i',f'{out}/end.png','-filter_complex',fl,'-map','[o]','-map','0:a','-af',f'afade=t=in:d=0.08,afade=t=out:st={L-.15:.2f}:d=0.15','-c:v','libx264','-preset','veryfast','-crf','21','-maxrate','4M','-bufsize','8M','-g','48','-c:a','aac','-b:a','128k','-ar','48000','-movflags','+faststart',f+'.mp4'],check=True)
    c=None
    if cover!='-':
        im=Image.open(cover).convert('RGB').resize((1080,1920));pill(ImageDraw.Draw(im),540,1560,f'PART {k} OF {n}',92,'#ffffff','#111');im.save(f+'.jpg',quality=90);c=f'{base}/{os.path.basename(f)}.jpg'
    nx=f'Part {k+1} is on our page.' if k<n else 'This is the last part.'
    res.append({'url':f'{base}/{os.path.basename(f)}.mp4','cover':c,'caption':f'Part {k} of {n}: {title}\n{nx}\n\n{cap}'[:2150],'id':None})
    print(f'part {k}/{n} {L:.0f}s {os.path.getsize(f+".mp4")/1e6:.1f} MB, cut at {b:.1f}s')
for x in('tag','end'): os.remove(f'{out}/{x}.png')
json.dump(res,open(f'{out}/parts.json','w'),ensure_ascii=False,indent=1)
