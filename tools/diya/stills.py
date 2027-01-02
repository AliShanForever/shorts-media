import json,subprocess,sys
for n in sys.argv[1:]:
    subprocess.run(['python3','pauses.py',n],check=True);c=json.load(open(n+'.pauses.json'));Z=json.load(open(n+'.json'))['sents']
    for i,q in c.items():
        b=[Z[int(i)][1],*q,Z[int(i)][2]+.35];m=min(y-x for x,y in zip(b,b[1:]))
        if m<.55:print('SHORT caption piece',n,'line',i,round(m,2))
    r=subprocess.run(['node','-e',f"const P=require('./parts.js');P.st.D=require('./{n}.json');console.log(JSON.stringify(require('./{n}.js').SC.map(s=>[s[0],s[1]])))"],capture_output=True,text=True)
    if r.returncode:print(n,r.stderr[-700:]);continue
    o=r.stdout.splitlines();t=json.loads(o[-1]);print(n,o[:-1],' '.join(str(round(b-a,1)) for a,b in t));r=subprocess.run(['node','engine.js',n,'sheet',','.join(f'{a+(b-a)*.62:.2f}' for a,b in t),'7'],capture_output=True,text=True);print(r.stdout[-200:],r.stderr[-600:])
