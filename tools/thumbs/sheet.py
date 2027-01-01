"""python3 sheet.py A.jpg B.jpg ...   -> covers.jpg: each cover, and under it the part and size the profile grid shows"""
import sys
from PIL import Image
I=[Image.open(f).convert('RGB') for f in sys.argv[1:]];S=Image.new('RGB',(sum(int(i.width*520/i.height)+12 for i in I),760),'#15151c');x=0
for i in I:
    w=int(i.width*520/i.height);S.paste(i.resize((w,520)),(x,0))
    if i.height>i.width:S.paste(i.crop((0,(i.height-i.width*4//3)//2,i.width,(i.height+i.width*4//3)//2)).resize((165,220)),(x,530))
    else:S.paste(i.resize((320,180)),(x,530))
    x+=w+12
S.save('covers.jpg',quality=88);print('covers.jpg')
