"""python3 pauses.py NAME   finds the real pause for every caption cut (CAP in NAME.js) -> NAME.pauses.json"""
import json,sys,subprocess,numpy as np
n=sys.argv[1];D=json.load(open(n+'.json'));cap=json.loads(subprocess.run(['node','-e',"const P=require('./parts.js');P.st.D=require('./%s.json');console.log(JSON.stringify(require('./%s.js').CAP))"%(n,n)],capture_output=True,text=True,check=True).stdout.splitlines()[-1]);e=np.array(D['env']);P={}
for i,(q,z) in enumerate(zip(cap,D['sents'])):
    L=[len(c.split('|')[1])+3 for c in q];a=z[1];cuts=[]
    for k in range(len(q)-1):
        a+=(z[2]-z[1])*L[k]/sum(L);lo,hi=int(max(z[1]+.3,a-.7)*30),int(min(z[2]-.3,a+.7)*30)
        if hi-lo<5:cuts.append(round(a,2));continue
        w=np.convolve(e,np.ones(4)/4,'same')[lo:hi];cuts.append(round((lo+int((w+np.abs(np.arange(lo,hi)/30-a)*.12).argmin())+1)/30,2))
    P[i]=sorted(cuts)
json.dump(P,open(n+'.pauses.json','w'))
