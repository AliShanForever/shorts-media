# usage: copy to WORK next to synth.py, then python3 it
import re;src=open('examples/music_example.py').read();exec(src[:src.index("b=60/76")].replace('stand_next_to','small_domino'))   # reuses key(), sub(), boom(), tick(), pad2() from the first example
b=60/72;P=[[52,59,64,67],[48,55,60,64],[43,55,59,62],[50,57,62,66]];t=0;i=0;hit=S[5]+1.55  # Em C G D
while t<E-1:
    c=P[(i//4)%4]
    if i%4==0:pad2(t,c,b*5,.34);tr.add(t,sub(c[0]-12,b*4.1),.45)
    tr.add(t,key(c[[0,3,2,1][i%4]]+12),.36,(-.25,.25)[i%2]);tr.add(t+b/2,key(c[[2,1,3,2][i%4]]+12,2.4),.17,(.3,-.3)[i%2])
    if t<hit:tr.add(t,tick(),.22,.2)
    t+=b;i+=1
for q in(1,4):tr.add(S[q]-.1,boom(),.55)
for q in range(7):tr.add(hit+.3+q*.2,tak(520-q*60,.16),.35+q*.06);tr.add(hit+.3+q*.2,key(64+[0,3,7,10,12,15,19][q],1.8),.16)
tr.add(hit+.3+6*.2+.2,boom(),1);tr.add(hit+1.6,whoosh(.5),.15);finish('small_domino',tr,D,.55,.5)
