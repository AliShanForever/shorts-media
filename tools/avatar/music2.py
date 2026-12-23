from synth import *
# quick beds. groove(tr,t0,t1,bpm,style,root)  styles: dhol (Jungle), pizz (Lantern), none
def groove(tr,t0,t1,bpm,style='dhol',root=38,scale=(0,3,5,7,10)):
    b=60/bpm;t=t0;i=0
    while t<t1:
        if style=='dhol':
            tr.add(t,dha(),.8);tr.add(t+b*.5,tak(),.26,.2);tr.add(t+b*.75,dha(95,.25),.3)
            if i%2:tr.add(t,tak(520),.4,-.2)
            tr.add(t,bass(root+[0,0,5,3][(i//2)%4]),.4);tr.add(t+b*.5,bass(root+12,.2),.2)
            for q in range(2):tr.add(t+q*b*.5,pluck(root+24+scale[(i+q*2)%5],.5),.26,.3-.6*q)
        elif style=='pizz':
            c=[60,64,67,64,57,60,64,60][(i//2)%8];tr.add(t,pluck(c+[0,4,7,12][i%4],.4,.3),.3,(-.3,.3)[i%2])
            if i%4==0:tr.add(t,pluck(c-24,.7),.45)
            if i%2:tr.add(t,shk(),.14)
        i+=1;t+=b
def sfx(tr,L):
    for e in L:
        t,k=e[0],e[1];g=e[2] if len(e)>2 else .4
        {'pop':lambda:tr.add(t,pop(),g),'whoosh':lambda:tr.add(t,whoosh(.5),g),'thud':lambda:tr.add(t,thud(),g),'up':lambda:tr.add(t,slide(300,1500,.4),g),'down':lambda:tr.add(t,slide(1400,200,.5),g),'boing':lambda:tr.add(t,slide(200,900,.3),g),
         'ding':lambda:tr.add(t,pluck(88,1.2),g),'tada':lambda:[tr.add(t+q*.07,pluck(m,1.4),g) for q,m in enumerate((72,76,79,84))],'tak':lambda:tr.add(t,tak(),g),'dha':lambda:tr.add(t,dha(60,.5),g),'sparkle':lambda:[tr.add(t+q*.06,pluck(81+[0,3,7,10,12][q%5],1),g*.5,(-.6,.6)[q%2]) for q in range(10)]}[k]()
