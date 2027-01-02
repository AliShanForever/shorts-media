"""Casting for the diya stories (Ali, 2027-01-02: 100 characters, different ones in every video).
python3 pick_people.py REPO "TITLE" "old m" "child f" "adult m:doctor,driver" ...   one wish per role: age (child teen adult mid old any), sex (m f any), optional :words found in the person's job
Prints id, name, job, sex, age per role and writes REPO/ledgers/people-used.json. Takes people never used first, then those used longest ago, never one used in the last 40 castings.
--dry prints without saving.   --fix id,id casts these ids (still saved)   --left  shows how many were never used."""
import json,sys,re,datetime,random
A=sys.argv[1:];dry='--dry' in A;A=[a for a in A if a!='--dry']
import os;H=os.path.dirname(os.path.abspath(__file__));L=json.loads('['+open(H+'/people.list.js').read().split('[',1)[1].rsplit(']',1)[0]+']');B={p['id']:p for p in L}
R=A[0];F=R+'/ledgers/people-used.json';U=json.load(open(F)) if os.path.exists(F) else []
last={}
for i,u in enumerate(U):last[u['id']]=i
if '--left' in A:print(sum(p['id'] not in last for p in L),'of',len(L),'never used');sys.exit()
T=A[1];W=A[2:];recent={u['id'] for u in U[-40:]};out=[];taken=set()
if W and W[0]=='--fix':out=[B[i] for i in W[1].split(',')]
else:
    for w in W:
        q,_,words=w.partition(':');age,sex=q.split();ok=lambda p,a=True:(sex in('any',p['sex'])) and (age in('any',p['age']) or (a and {age,p['age']}=={'adult','mid'})) and p['id'] not in taken
        ws=[x.strip().lower() for x in words.split(',') if x.strip()];C=[p for p in L if ok(p) and p['id'] not in recent] or [p for p in L if ok(p)]
        if not C:sys.exit('nobody fits: '+w)
        random.seed(T+w);C.sort(key=lambda p:(last.get(p['id'],-1),-sum(x in p['role'].lower() for x in ws),p['age']!=age,random.random()))
        out.append(C[0]);taken.add(C[0]['id'])
for p in out:print(p['id'],'|',p['name'],'|',p['role'],'|',p['sex'],p['age'])
if not dry:
    U+=[dict(id=p['id'],title=T,date=str(datetime.date.today())) for p in out];json.dump(U,open(F,'w'),ensure_ascii=False,indent=0)
