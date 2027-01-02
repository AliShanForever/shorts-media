from score import *
# C major, running pulse; bar 2.0
C=[[48,55,60,64],[43,55,59,62],[45,57,60,64],[41,53,57,60]]
sad=lambda t:28.2<t<43
compose(2.0,C,lambda t:'soft' if sad(t) else 'pluck',lambda t:.65 if t<11 else .9 if t<25 else .6 if t<28.3 else .5 if sad(t) else 1,[(26.9,28.6),(32.4,34),(36.4,37.4)],
 [tune(11.7,'72:.4 74:.4 76:.8 79:.4 76:.4 74:.9'),tune(28.6,'67:.7 72:.7 76:1.5 74:1'),tune(41,'72:.5 76:.5 79:1.3'),tune(43.3,'79:.4 81:.4 84:1.1 83:.4 81:.4 79:.9'),tune(50,'76:.5 79:.5 84:1.6 83:.5 81:.5 79:1.5 77:.5 76:.5 74:.5 72:1.5')],[[41,53,57,60],[43,55,59,62],[48,55,60,72]],(0,2,3,2,1,2,3,2))
for a in(.7,.95):add(F,a,sfx.thud(1),.14)
steps(11.7,7,.35,.10);steps(16.4,16,.28,.10);steps(43.25,14,.27,.09);steps(50,13,.32,.09);steps(54,15,.34,.06)
add(F,16.4,fade(sum(np.sin(2*np.pi*f*np.arange(int(5.4*SR))/SR) for f in(52,78,104)),.4,.5),.022)
hiss(14.2,1.9,1500,6000,.03);add(F,26.55,sfx.noise(.18,500,5000)*E(.18,22),.3);add(F,26.6,sfx.thud(1),.15);sparkle(28.7,79,.022)
def cheer(a,d,g):
    x=sum(sfx.noise(d,f,f*1.6)*(.6+.4*np.sin(2*np.pi*(2+i*.7)*np.arange(int(d*SR))/SR+i)) for i,f in enumerate((450,800,1300,2100)));add(F,a,fade(x,.4,.8),g)
cheer(25,3.3,.012);cheer(43.2,3.7,.03);cheer(46.2,4.0,.04);heart(36.6,37.1,41.2);birds(11.7,14,.012);birds(50.5,59,.013);done()
