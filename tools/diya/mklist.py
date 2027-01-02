# writes people.list.js. columns: id name role sex age skin jaw fw fl | hair hc | fh fc | head hdc hdc2 | gl | nose brow es ew | cloth c1 c2 c3 st | bw | extras lip
S={'1':'#e6b48c','2':'#d8a077','3':'#c98f66','4':'#b87d55','5':'#a66d47','6':'#90593a','7':'#764631','8':'#f0c6a2'}
B,BR,DB,AU,GR,WH,BL='#211a24','#4a2c20','#33201c','#7a3b22','#8d8792','#dedae0','#1a1a2a'
T='''
ramzan|Ramzan Chacha|mochi (shoe mender)|m|old|5|long|.94|1.06|sides,WH|walrus,WH|karakul,#4a4250||big,thick,60,.9|wrap,#cfc4ac,#6a4a38,#b98a5a||.92|
baldev|Baldev Babu|retired clerk|m|old|3|round|1.1|.96|sides,GR|||square|button,mid,66,.95|vest,#4a5a78,#efe6d2,#e8b64c||1.14|mole
jagat|Jagat Nana|farmer|m|old|7|square|1.04|1|buzz,WH|handle,WH|safa,#c9403a,#f2c14a||wide,thick,64,1|kurta,#efe4cc,,#8a5a34||1.06|earring
ustad|Ustad Rafiq|music teacher|m|old|2|long|.92|1.08|mlong,WH|goatee,WH|||hook,flat,60,.95|kurta,#6a2f4a,#e8b64c,#ffd25e||.9|scarf
haji|Karim Dada|book seller|m|old|4|oval|1|1.02|sides,WH|long,WH|topi,#f2eee2,#3f8f7a|round|line,mid,62,.9|vest,#3a3f4a,#dfe6e2,#c9ced6||1|
mohan|Mohan Mistri|carpenter|m|old|6|wide|1.1|.95|recede,GR|chevron,GR||half|big,thick,68,.95|apron,#a8683a,#7f9a86,||1.12|
dorje|Dorje Dada|mountain guide|m|old|3|round|1.08|.96|buzz,GR||pom,#8f2f3c,#f2d27a||button,thin,70,.8|sweater,#3a5a6c,#f2d27a,#c9503c||1.04|blush
verma|Verma Sahab|retired judge|m|old|8|square|1|1.04|slick,WH|pencil,WH||thick|line,thick,62,.95|jacket,#2f3340,#f2eee6,||1.06|
bhola|Bhola Baba|boatman|m|old|7|point|.9|1.05|curly,WH|stubble,WH|||hook,thin,58,1|tee,#8a9a5c,#e8dfc4,|2|.84|
ganpat|Ganpat Kaka|sweet maker|m|old|4|wide|1.14|.96|bald,GR|handle,GR|||wide,mid,68,.9|apron,#f2ead6,#c9703c,||1.2|chain
sher|Sher Khan Nana|retired soldier|m|old|2|square|1.02|1.04|buzz,GR|walrus,GR|pakol,#8a6f52||hook,thick,62,.95|jacket,#5c6444,#d9cba0,||1.1|
pinto|Pinto Uncle|ship cook|m|old|5|round|1.06|1|classic,GR|full,GR|flat,#3f5a78|round|big,mid,64,1|sweater,#2c3a56,#e9e2d0,#c9503c||1.08|
amma|Zubaida Nani|quilt maker|f|old|2|round|1.06|.96|lowbun,WH||dupatta,#f0ead8,#7fae9a|round|button,thin,64,.92|salwar,#7fae9a,#f0ead8,#3f6f5f||1.06|blush
kamla|Kamla Dadi|vegetable seller|f|old|6|long|.94|1.05|lowbun,GR|||round|hook,thin,60,1|sari,#c9503c,#3f5a3c,#f2c14a|1|.94|nosepin,bindi,earring
shanta|Shanta Aaji|school cook|f|old|5|wide|1.1|.95|topbun,GR||||wide,mid,66,.95|sari,#2f7f6a,#8f2f4a,#f2d27a||1.14|nosepin,bindi,beads
bebe|Bebe Gulab|village healer|f|old|3|oval|1|1|braid,WH||shawlhood,#8a4a6a,#f2d27a||line,mid,62,.95|salwar,#e2b23c,#8a4a6a,#a3262f||1|beads
rosy|Rosy Aunty|piano teacher|f|old|8|heart|1|1|curly,WH|||half|button,arch,62,1|frock,#7a8fc0,#f6f0e4,#e8b64c||1.04|earring,lip
tara_d|Pema Dadi|tea picker|f|old|4|round|1.1|.94|twobraids,GR||band,#c9403a||wide,thin,70,.8|salwar,#3a4f8a,#e07a4a,#f2d27a||1.02|beads,blush
nafisa|Nafisa Khala|perfume seller|f|old|1|point|.94|1.03|lowbun,GR||hijab,#5f4a7a|square|line,arch,62,.95|kurta,#5f4a7a,#c9b0d8,#e8b64c||1|
savitri|Savitri Amma|retired teacher|f|old|3|square|1|1.03|bob,WH|||thick|line,flat,62,.95|sari,#e9e2d0,#2f4f7a,#2f6fa0||1|bindi
laxmi|Laxmi Mausi|flower seller|f|old|7|round|1.04|.98|lowbun,WH||flower,#f4efe2||wide,mid,64,1|sari,#8a3a8a,#e2a83c,#ffe08a|1|1|nosepin,earring
imarti|Imarti Bai|folk singer|f|old|5|long|.96|1.04|braid,GR||dupatta,#e0562c,#f2d23c||big,thin,60,1|salwar,#f2c14a,#e0562c,#3f8f7a|1|.96|nosepin,beads,earring
gulnaz|Gulnaz Dadi|baker|f|old|2|wide|1.12|.95|pixie,WH||||button,mid,68,.9|apron,#e8d8c8,#b04a5a,||1.16|blush
mary|Mary Nani|nurse, retired|f|old|6|oval|.98|1.02|curlybig,GR|||round|wide,arch,62,1|sweater,#8f3f5a,#f2d8c0,#e8b64c||1|earring
vikram|Vikram|police constable|m|adult|4|square|1.04|1|buzz,B|chevron,B|peak,#a88f5c,#8f2f2c||line,thick,62,.95|uniform,#b39a66,#8f2f2c,#e8b64c||1.14|
arjun|Arjun|delivery rider|m|adult|5|oval|.98|1.02|quiff,B|stubble,B|||line,mid,62,1|hivis,#e8642c,#3a3f5a,||1|strap
faizan|Faizan|software worker|m|adult|2|long|.94|1.05|side,BR|||square|line,flat,62,1|hoodie,#5a6f8a,#e9e2d0,||.92|
raju|Raju|auto driver|m|mid|6|round|1.08|.97|curly,B|pencil,B|||wide,thick,66,1|uniform,#a8945c,#6a5a3a,#e8b64c||1.06|chain
kabir|Kabir|painter|m|adult|3|point|.92|1.04|mlong,B|goatee,B|||hook,mid,60,1|overall,#3f5f8a,#e9dfc8,||.9|earring
deepak|Deepak|electrician|m|adult|7|square|1.02|1|classic,B||helmet,#f2c12c||wide,thick,64,1|hivis,#f2a52c,#2f4f6a,||1.08|
imran|Imran|cricketer coach|m|mid|4|long|.96|1.04|recede,B|full,B|sport,#2f5fa0,#f2f0e6||line,thick,62,.95|track,#2f5fa0,#f2f0e6,||1.1|
suraj|Suraj|fruit seller|m|adult|6|wide|1.1|.96|spiky,B||||button,mid,66,1.05|tee,#e0a83c,#a3262f,||1.06|
chef|Anthony|hotel chef|m|mid|5|round|1.1|.98|classic,B|handle,B|chef,#f6f2e8||big,mid,66,.95|apron,#f6f2e8,#8f2f3c,||1.18|blush
yusuf|Yusuf|tailor master|m|mid|3|oval|.98|1.02|slick,B|chevron,B||half|hook,mid,60,.95|vest,#6a3f5c,#e9e4d4,#e8b64c||.98|tape
harpreet|Harpreet|truck driver|m|mid|3|wide|1.08|1|buzz,B|long,B|turban,#2f7f8a||big,thick,66,1|shirt,#c98a3c,,||1.18|
nikhil|Nikhil|young doctor|m|adult|2|oval|1|1|side,B|||round|line,mid,62,1|doctor,#f4f4f0,#6fa8b8,||1|
bilal|Bilal|book delivery boy|m|teen|4|point|.94|1|bowl,B||||button,mid,62,1.1|hoodie,#c9503c,#f2ead6,||.86|strap
rehan|Rehan|guitar player|m|teen|1|heart|.96|1.02|curly,AU||||line,thin,62,1.08|jacket,#3a3f4c,#c9503c,||.88|freckles
gopal|Gopal|milkman|m|mid|7|long|.94|1.05|classic,B|walrus,B|band,#e8dfc4||hook,thick,60,1|kurta,#d9d2bc,#8a5a34,#8a5a34||1|
salim|Salim|fisherman|m|mid|6|square|1.04|1|recede,DB|stubble,B|straw,#e2c27a,#c9403a||wide,flat,64,.95|tee,#5f93a8,#f2ead6,|1|1.06|
om|Om Prakash|shopkeeper|m|mid|4|round|1.12|.96|sides,B|chevron,B||round|button,mid,66,.95|sweater,#7a8a4a,#e9dfc0,#a3462c||1.16|
farhan|Farhan|teacher|m|adult|3|square|1|1.02|classic,DB|full,DB||thick|line,thick,62,1|vest,#4a6a5a,#e6e9ee,#c9ced6||1.04|
tenzin|Tenzin|trekker|m|adult|2|round|1.06|.97|spiky,B|||  |button,flat,70,.82|jacket,#d2642c,#3a4f5a,||1|blush
devraj|Devraj|blacksmith|m|mid|7|square|1.08|1|bald,B|full,B|||big,thick,64,.95|apron,#5a3a2c,#9a9aa4,||1.2|earring
aman|Aman|college boy|m|teen|5|long|.94|1.03|quiff,DB||||line,mid,62,1.05|shirt,#6f9fc4,,||.9|strap,mole
parvez|Parvez|tonga driver|m|mid|5|point|.94|1.04|mlong,GR|pencil,GR|flat,#7a6a4c||hook,thin,60,.95|wrap,#b9a88a,#4a5f6a,#d9c48a||.94|
sunny|Sunny|stand-up comic|m|adult|4|wide|1.1|.97|curly,DB|goatee,B||square|button,thick,66,1.05|tee,#7a4f9a,#f2c14a,|2|1.14|
noor|Noor|nurse|f|adult|3|oval|.98|1|lowbun,B||hijab,#7fb0c0||line,arch,62,1.05|uniform,#dfeef2,#4f8fa8,#e8b64c||.94|lip
priya|Priya|bank officer|f|adult|2|heart|.98|1.01|bob,B|||square|line,flat,62,1|jacket,#3f4a6a,#f2e6e0,||.94|lip,earring
meera|Meera|dance teacher|f|adult|4|oval|.96|1.03|topbun,B||flower,#f6efe2||line,arch,62,1.12|sari,#d23c6a,#2f6f8a,#f2c14a||.92|bindi,nosepin,earring,lip
sana|Sana|photographer|f|adult|1|point|.94|1.02|curlylong,AU|||round|button,mid,62,1.05|jacket,#6f7a4a,#e9dcc0,||.92|freckles
rukhsar|Rukhsar|bangle seller|f|mid|5|round|1.06|.97|braid,B||dupatta,#3fa08a,#f2d23c||wide,mid,64,1.05|salwar,#d2466a,#3fa08a,#f2d23c|1|1.04|nosepin,earring,lip
geeta|Geeta|building worker|f|mid|7|long|.95|1.03|lowbun,B||band,#e0662c||hook,thick,60,1|sari,#3f6fa8,#7a3a2c,#f2a53c||.96|nosepin,bindi
anita|Anita|bus conductor|f|mid|4|square|1.02|1|pony,B||||line,thick,62,1|uniform,#6a7f9a,#2f3f5a,#e8b64c||1.04|strap,bindi
zoya|Zoya|baker girl|f|teen|2|round|1.04|.96|pigtails,BR||||button,thin,64,1.15|apron,#f2c8c8,#7f5a8a,||.9|blush,freckles
ritu|Ritu|runner|f|teen|5|oval|.95|1.02|pony,DB||band,#f2f0e6||line,mid,62,1.08|track,#c9304a,#f2f0e6,||.9|
fatima|Fatima|scientist|f|adult|4|oval|1|1|bob,DB||hijab,#c97a5a|thick|line,arch,62,1|doctor,#f4f4f0,#c97a5a,||.95|
lata|Lata|radio singer|f|mid|3|heart|1|1|wavy,B||||line,arch,62,1.06|sari,#6a3f8a,#e8b64c,#f2d27a|1|1|bindi,earring,beads,lip
jaya|Jaya|farmer|f|mid|6|wide|1.08|.97|braid,B||straw,#e9cf8a,#3f8f5a||wide,mid,66,1|salwar,#5f9a5a,#e9dcb0,#c9503c||1.06|nosepin
simran|Simran|truck mechanic|f|adult|3|square|1|1.02|halfup,BR||||line,thick,62,1.02|overall,#4a5a6a,#d2553f,||1|mole
kavita|Kavita|police inspector|f|mid|5|square|1|1.02|lowbun,B||peak,#a88f5c,#3a3f5a||hook,flat,62,1|uniform,#b39a66,#3a3f5a,#e8b64c||1.04|
nisha|Nisha|call centre worker|f|adult|2|point|.95|1.02|fringe,B|||round|button,mid,62,1.1|sweater,#e0a0a8,#7a3a5a,#f6efe2||.92|lip
amina|Amina|weaver|f|mid|4|long|.95|1.04|loose,B||shawlhood,#2f5f6a,#e8a23c||hook,arch,60,1|salwar,#b0623c,#2f5f6a,#f2d27a||.96|beads,nosepin
pooja|Pooja|bride|f|adult|3|heart|.97|1|lowbun,B||dupatta,#c9203c,#f2c14a||line,arch,62,1.14|sari,#c9203c,#8f1430,#f2c14a|1|.94|bindi,nosepin,earring,beads,lip
leela|Leela|boat owner|f|mid|7|round|1.06|.98|curlybig,B||||wide,thick,66,1|kurta,#e2a53c,#3f5f4a,#7a3a2c||1.04|earring
tanvi|Tanvi|college girl|f|teen|4|oval|.96|1|wavy,DB||||button,mid,62,1.12|tee,#4fa090,#f6efd8,||.86|strap
heena|Heena|henna artist|f|teen|1|heart|.98|.98|twobraids,AU||||line,thin,62,1.14|salwar,#f0a04a,#a83f6a,#f6e2a0||.88|freckles,nosepin
sushma|Sushma|post woman|f|mid|5|oval|1|1|topbun,GR||peak,#7a3a2c,#e8b64c|half|line,mid,62,.95|uniform,#8a6a4a,#7a3a2c,#e8b64c||1.02|strap
ivy|Ivy|music student|f|teen|8|round|1.02|.97|pixie,BR|||round|button,thin,64,1.12|hoodie,#8a7ac0,#f2e6c8,||.88|blush
ruby|Ruby|hotel maid|f|mid|6|point|.95|1.02|lowbun,B||band,#f4efe2||line,arch,60,1.02|apron,#f4efe2,#3f4f5a,||.94|earring
asma|Asma|mother of twins|f|adult|3|round|1.06|.97|loose,BR||dupatta,#e8b0b8,#a83f5a||button,mid,64,1.05|salwar,#a8c0d8,#e8b0b8,#5f7a9a||1.08|blush
chotu|Chotu|tea stall boy|m|child|6|round|1.04|.96|spiky,B||||button,mid,66,1|tee,#e07a3c,#f2e6c8,|1|1|gap
bunty|Bunty|naughty boy|m|child|3|wide|1.1|.94|bowl,DB||||button,thick,68,1|overall,#3f6fa8,#e2b23c,||1.12|freckles,gap
ayaan|Ayaan|bookworm boy|m|child|2|oval|.98|1|side,BR|||thick|line,mid,64,1|sweater,#4f7a5a,#f2e2b0,#a3262f||.94|
golu|Golu|football boy|m|child|5|round|1.12|.95|curly,B||||wide,mid,68,1|track,#c9403a,#f2f0e6,||1.16|blush
veer|Veer|little farmer|m|child|7|square|1.02|.98|buzz,B||straw,#e9cf8a,#c9503c||wide,thick,66,1|kurta,#9ab87a,#5a7a3a,#f2ead6||1|
tashi|Tashi|mountain boy|m|child|3|round|1.1|.94|bowl,B||pom,#3f6fa0,#f2f0e6||button,thin,72,.84|sweater,#c9503c,#f2d27a,#3a5a6c||1.04|blush
sameerk|Zaid|school boy|m|child|4|oval|1|1|classic,B||||line,mid,64,1|school,#f2f2ee,#8f2f3c,||1|strap
jojo|Jojo|little drummer|m|child|8|heart|1|.97|curly,AU||||button,thin,64,1.05|shirt,#e9a0a0,,||.96|freckles
kanha|Kanu|kite boy|m|child|5|point|.96|.99|quiff,B||band,#e2b23c||line,mid,64,1.05|vest,#a83f5a,#f2e6c8,#e8b64c||.92|
adil|Adil|paper boy|m|child|3|long|.95|1.02|side,DB||flat,#6a5a4a||line,flat,62,1|jacket,#5a6a8a,#e9dcc0,||.92|strap
pappu|Pappu|small chef|m|child|6|wide|1.12|.95|buzz,B||chef,#f6f2e8||button,mid,68,1|apron,#f6f2e8,#4f8f8a,||1.1|gap
robin|Robin|new boy in class|m|child|1|heart|.97|1|quiff,BR|||round|button,mid,64,1.02|school,#dfe8f2,#2f4f7a,||.92|
munni|Pinky|balloon girl|f|child|5|round|1.06|.96|pigtails,B||||button,thin,66,1|frock,#f07a9a,#fff0e6,#f2c14a|1|1|gap
chanda|Chanda|flower girl|f|child|7|oval|1|.98|twobraids,B||flower,#f2a53c||wide,mid,66,1.04|frock,#f2c14a,#c9503c,#f6efe2||.94|nosepin
mahi|Mahi|school girl|f|child|3|oval|.98|1|pony,B||||line,thin,64,1.04|school,#f2f2ee,#2f5f4a,||.94|strap
zara|Zara|curly girl|f|child|4|round|1.06|.96|curlybig,DB||||button,mid,66,1.06|overall,#d2a03c,#6a4f8a,||1|blush
guddi|Guddi|doll maker|f|child|2|heart|1|.97|bob,B||band,#c9403a||button,thin,64,1.08|frock,#5fa0b0,#f6efe2,#c9403a||.94|
noori|Noori|lamp girl|f|child|4|oval|.98|1|lowbun,B||hijab,#e9a86a||line,mid,64,1.06|salwar,#7a5a9a,#e9a86a,#f6e2a0||.94|
sia|Sia|little doctor|f|child|1|round|1.04|.96|fringe,AU|||round|button,thin,66,1.06|doctor,#f4f4f0,#e07a9a,||.96|freckles
lhamo|Lhamo|hill girl|f|child|3|wide|1.1|.94|twobraids,B||beanie,#7a4a8a,#f2c14a||button,thin,72,.84|sweater,#3f8f8a,#f2e6c8,#e07a3c||1.02|blush
bulbul|Bulbul|singer girl|f|child|6|point|.96|.99|topbun,B||||line,arch,64,1.1|salwar,#e05a3c,#f2d27a,#3f6f8a|1|.92|earring,nosepin
jugnu|Ginni|night school girl|f|child|5|long|.95|1.02|braid,DB||dupatta,#8fb07a,#4f6a3a||line,mid,62,1.02|kurta,#8fb07a,#f2ead6,#8f2f3c||.92|
bella|Bella|dancer girl|f|child|8|heart|1|.97|halfup,BR||||button,arch,64,1.1|frock,#a88ad0,#f6efe2,#f2c14a||.9|blush,lip
tilak|Tilak|coin collector|m|child|4|square|1.03|.98|slick,B|||square|big,flat,66,.98|vest,#3f5f4a,#e9e2d0,#e8b64c||1.04|mole
hamza|Hamza|wrestler|m|adult|5|wide|1.14|.98|buzz,B|handle,B|||big,thick,68,.92|tee,#b8342c,#2a2430,||1.24|chain
danish|Danish|film student|m|teen|3|wide|1.08|.97|mlong,DB|pencil,B|beanie,#c98a3c,#6a3f2c|round|wide,flat,66,1.04|shirt,#4a7a6a,,||.96|
manu|Manu|swimmer|m|teen|7|heart|.98|1|buzz,B||||hook,thick,62,1.08|track,#2f9ab0,#f2c14a,||1.02|earring
mina|Mina|little reporter|f|child|2|square|1|.99|fringe,B||flat,#b04a5a||hook,flat,64,1|vest,#b04a5a,#f2ecd8,#e8b64c||.96|strap
alok|Alok|night watchman|m|mid|6|long|.94|1.06|recede,GR|walrus,GR|beanie,#4a5a3a,#8a9a6a||hook,flat,60,.95|jacket,#3f4a5c,#a8945c,||.98|scarf
'''
import json
L=[];C=dict(B=B,BR=BR,DB=DB,AU=AU,GR=GR,WH=WH)
for r in T.strip().split('\n'):
    q=r.split('|');assert len(q)==18 or len(q)==17,(len(q),r)
    id,nm,role,sex,age,sk,jaw,fw,fl,h,fh,hd,gl,fc=q[:14];cl=q[14];st=q[15];bw=q[16];ex=q[17] if len(q)>17 else ''
    hs,hc=h.split(',');p=dict(id=id,name=nm,role=role,sex=sex,age=age,skin=S[sk],jaw=jaw,fw=float(fw),fl=float(fl),hair=hs,hc=C[hc])
    if fh.strip():a,b=fh.split(',');p['fh']=a;p['fc']=C[b]
    if hd.strip():
        a=hd.split(',');p['head']=a[0];p['hdc']=a[1]
        if len(a)>2:p['hdc2']=a[2]
    if gl.strip():p['gl']=gl.strip()
    n,b,es,ew=fc.split(',');p.update(nose=n,brow=b,es=float(es),ew=float(ew))
    k=(cl.split(',')+['','',''])[:4];p['cloth']=k[0];p['c1']=k[1]
    for a,b in(('c2',k[2]),('c3',k[3])):
        if b:p[a]=b
    if st:p['st']=int(st)
    p['bw']=float(bw);E=[e for e in ex.split(',') if e]
    if 'lip' in E:E.remove('lip');p['lip']='#b0404a'
    if E:p['ex']=E
    L.append(p)
ids=[p['id'] for p in L];assert len(set(ids))==len(ids);names=[p['name'] for p in L];assert len(set(names))==len(names)
key=[(p['sex'],p['age'],p['hair'],p.get('fh'),p.get('head'),p['cloth']) for p in L];print(len(L),'people',len(set(key)),'different builds');from collections import Counter;print(Counter((p['sex'],p['age']) for p in L))
open('people.list.js','w').write('// written by mklist.py\nmodule.exports=[\n'+',\n'.join(json.dumps(p,ensure_ascii=False) for p in L)+'];\n')
