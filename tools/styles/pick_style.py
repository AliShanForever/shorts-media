"""Which Drive style each video uses. Least-used first, never one of the brand's last 3, no style twice in a day while others are free.
usage: python3 pick_style.py REPO BRAND "VIDEO TITLE" ["TITLE 2" ...] [--dry]     prints one style per title and records it in ledgers/style-used.json"""
import json,sys,os,datetime,random
a=[x for x in sys.argv[1:] if x!='--dry'];dry='--dry' in sys.argv;repo,brand,titles=a[0],a[1],a[2:]
S=[s for s in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'styles.json'))) if s['ready'] and brand in s['brands']]
if not S:sys.exit('unknown brand '+brand)
f=os.path.join(repo,'ledgers/style-used.json');U=json.load(open(f)) if os.path.exists(f) else [];day=str(datetime.date.today());random.Random(brand).shuffle(S)
for t in titles:
    mine=[u['id'] for u in U if u['brand']==brand];today=[u['id'] for u in U if u['date']==day];last=mine[-min(3,len(S)-1):]
    s=min(S,key=lambda s:(s['id'] in last,s['id'] in today,mine.count(s['id'])));U.append(dict(id=s['id'],brand=brand,date=day,video=t))
    print(f"\n{t}\n  STYLE {s['id']} | engine {s['engine']} | looks {s['look']} | sets {s['set']} | palette {s['pal']} | finish {s['finish']} | audio {s['audio']}\n  {s['rule']}")
if not dry:json.dump(U,open(f,'w'),ensure_ascii=False,indent=0)
