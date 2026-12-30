"""Who stars next, from the 145 avatars in roster.json. Every original is used once before any remix; then remix 1 of each, remix 2, and so on.
usage: python3 pick_cast.py REPO BRAND COUNT "VIDEO TITLE" [--want funny|danger|cute|person|animal|wonder] [--dry]
Picks, records in ledgers/cast-used.json and prints make('id', n). --want asks for one avatar of that kind first (a villain, a comic, a baby); the rest follow the brand's usual mix.
BRAND: jungle-ka-boss (animals) | dil-ki-dhun (people) | lantern-tales (everyone)"""
import json,sys,os,datetime,random
raw=sys.argv[1:];want=raw[raw.index('--want')+1] if '--want' in raw else None;dry='--dry' in raw;a=[x for x in raw if not x.startswith('--') and x!=want];repo,brand,k,title=a[0],a[1],int(a[2]),a[3]
R=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'roster.json')))
if datetime.date.today().isoformat()<='2026-12-23':R=[r for r in R if r.get('first')];want=None   # a run was in progress when the big cast was added
f=os.path.join(repo,'ledgers/cast-used.json');U=json.load(open(f)) if os.path.exists(f) else [];n={r['id']:0 for r in R}
for u in U:
    if u['id'] in n:n[u['id']]=max(n[u['id']],u['n']+1)
def fit(r):
    if brand=='jungle-ka-boss':return r['type']=='animal'
    if brand=='dil-ki-dhun':return r['type']=='person' and r['tag'] in('','cute')
    return True
seq=R[:];random.Random(brand).shuffle(seq);first=lambda L:sorted(L,key=lambda r:(n[r['id']],not r.get('first')))
P=[]
if want:P=first([r for r in seq if want in(r['tag'],r['type']) and (fit(r) or brand=='jungle-ka-boss')])[:1]
P+=[r for r in first([r for r in seq if fit(r)]) if r not in P][:k-len(P)]
for r in P[:k]:
    i=r['id'];print(f"make('{i}', {n[i]})  {r['who']}; voice: {r['voice']}"+(f"; {r['tag']}" if r['tag'] else '')+('' if n[i]==0 else f"  (remix {n[i]}: give a new name)"));U.append(dict(id=i,n=n[i],brand=brand,date=str(datetime.date.today()),video=title))
left=sum(1 for r in R if not any(u['id']==r['id'] for u in U));print(f"originals still unused: {left} of {len(R)}")
if not dry:json.dump(U,open(f,'w'),ensure_ascii=False,indent=0)
