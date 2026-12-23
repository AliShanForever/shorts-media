"""Who stars next. Every avatar is used once before any is remixed; then remix 1 of each, then remix 2, and so on.
usage: python3 pick_cast.py REPO BRAND COUNT "VIDEO TITLE"   picks, writes ledgers/cast-used.json, prints make('id', n) and who they are
       add --dry to look without writing.   BRAND: jungle-ka-boss | dil-ki-dhun | lantern-tales"""
import json,sys,os,datetime
WHO=dict(zara='curious schoolgirl, 9',bilal='easy-going young man, 24',dada='wise grandfather, 72',nani='loving grandmother, 68',sameer='cricket-mad boy, 10',noor='gentle dreamer, woman, 25',ustad='proud music teacher, man, 45',rania='cheerful scientist, woman, 30',gajju='big soft-hearted elephant, man',mintu='mischievous monkey, boy',bholu='hungry bear cook, man',laila='clever fox, woman',kuku='nervous little rabbit, child',professor='know-it-all owl, old man',dheeru='slow calm tortoise, old man')
A=['gajju','mintu','laila','bholu','kuku','professor','dheeru'];P=['noor','bilal','nani','ustad','zara','dada','sameer','rania']
POOL={'jungle-ka-boss':A,'dil-ki-dhun':P,'lantern-tales':['rania','sameer','professor','zara','kuku','dada','laila','ustad','mintu','noor','dheeru','bilal','gajju','nani','bholu']}
a=[x for x in sys.argv[1:] if x!='--dry'];repo,brand,k,title=a[0],a[1],int(a[2]),a[3]
f=os.path.join(repo,'ledgers/cast-used.json');U=json.load(open(f)) if os.path.exists(f) else [];n={i:0 for i in WHO}
for u in U:n[u['id']]=max(n[u['id']],u['n']+1)
order=sorted(POOL[brand],key=lambda i:(n[i],POOL[brand].index(i)))[:k]
for i in order:
    print(f"make('{i}', {n[i]})  {WHO[i]}"+('' if n[i]==0 else f'  (remix {n[i]}: give a new name)'));U.append(dict(id=i,n=n[i],brand=brand,date=str(datetime.date.today()),video=title))
if '--dry' not in sys.argv:json.dump(U,open(f,'w'),ensure_ascii=False,indent=0)
