"""Which style each video uses. Every video gets one of Ali's ten C++ looks or four cartoon styles (Ali, 2026-12-28); Drive styles are the fallback.
Least-used first, never one of the brand's last 3, no style twice in a day while others are free; on a tie a cartoon style goes first.
usage: python3 pick_style.py REPO BRAND "VIDEO TITLE" ["TITLE 2" ...] [--dry] [--cpp N]     prints one style per title and records it in ledgers/style-used.json
--cpp N: the first N titles use a C++ look or cartoon style (default: all; 0 = Drive styles only, for a video that failed twice)"""
import json,sys,os,datetime,random
a=sys.argv[1:];dry='--dry' in a;a=[x for x in a if x!='--dry'];N=None
if '--cpp' in a:i=a.index('--cpp');N=int(a[i+1]);del a[i:i+2]
repo,brand,titles=a[0],a[1],a[2:];N=len(titles) if N is None else N
S=[s for s in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'styles.json'))) if s['ready'] and brand in s['brands']]
if not S:sys.exit('unknown brand '+brand)
f=os.path.join(repo,'ledgers/style-used.json');U=json.load(open(f)) if os.path.exists(f) else [];day=str(datetime.date.today());random.Random(brand).shuffle(S)
for k,t in enumerate(titles):
    P=[s for s in S if (s['engine'] in('cpp','cartoon'))==(k<N)] or S
    mine=[u['id'] for u in U if u['brand']==brand];today=[u['id'] for u in U if u['date']==day];ids={s['id'] for s in P};last=[i for i in mine if i in ids][-min(3,len(P)-1):]
    s=min(P,key=lambda s:(s['id'] in last,s['id'] in today,mine.count(s['id']),s['engine']!='cartoon'));U.append(dict(id=s['id'],brand=brand,date=day,video=t))
    print(f"\n{t}\n  STYLE {s['id']} | engine {s['engine']} | looks {s['look']} | sets {s['set']} | palette {s['pal']} | finish {s['finish']} | audio {s['audio']}\n  {s['rule']}")
if not dry:json.dump(U,open(f,'w'),ensure_ascii=False,indent=0)
