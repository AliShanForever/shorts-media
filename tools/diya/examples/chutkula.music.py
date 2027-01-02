from score import *
# G major, playful plucks, then piano. bar 2.4
C=[[43,55,59,62],[48,55,60,64],[45,57,60,64],[50,57,62,66]]
compose(2.4,C,lambda t:'pluck' if t<19 or 51.5<t else 'piano' if t<28 else 'soft',lambda t:.7 if t<19 else .5 if t<28 else .45 if t<43 else .75 if t<52 else .95,[(21,23),(30.5,32.3),(42.2,43.3)],
 [tune(4.4,'74:.4 76:.4 79:.9 78:.4 76:.4 74:1'),tune(37.4,'71:.7 74:.7 76:1.2'),tune(46.9,'76:.7 79:.7 81:1.4 79:.6 78:.5 74:1.4'),tune(53,'79:.5 81:.5 83:1.4 81:.5 79:.5 76:1.2'),tune(61.2,'74:.5 79:.6 78:.5 79:2.4')],[[48,55,60,64],[50,57,62,66],[43,55,59,67]],(0,2,3,1,3,2,1,3))
add(F,0,fade(crickets(4),.5,.5),.003);add(F,57.3,fade(crickets(8.5),.5,.8),.004)
for a in(1.2,7.5,12.9,54):add(F,a,sfx.pluck(hz(96),.5),.02,.3)
t=np.arange(int(8.1*SR))/SR;k=np.clip((t-.2)/1.6,0,1)*np.clip((8.1-t)/.5,0,1);add(F,19.5,(np.sin(2*np.pi*(2300+120*k)*t+2*np.sin(2*np.pi*23*t))+.5*np.sin(2*np.pi*3100*t))*k*(.55+.45*np.sin(2*np.pi*23*t)),.011,.3);hiss(19.5,8.1,2500,8000,.03,.3)
for i in range(9):tick(23.2+i*.52,.06,400,2500)
for a in(28.8,29.4,30.0):add(F,a,sfx.noise(.05,700,4000)*E(.05,70),.22)
steps(39.75,5,.2);heart(42.4,51.0)
for a in(5.4,5.75,6.1,6.45,53.4,53.75,54.1,54.5):add(F,a,sfx.pop(.5),.03,R.random()-.5)
done()
