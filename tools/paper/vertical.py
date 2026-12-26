#!/usr/bin/env python3
"""Full-length vertical (1080x1920) version of a wide film, with title and captions, under 95 MB.
usage: python3 vertical.py FILM.mp4 OUT.mp4 "LINE ONE" "LINE TWO" [CAPTIONS.srt]   (needs cairocffi, opencv, ffmpeg)"""
import sys,subprocess,json,os,tempfile
import cairocffi as c,cv2,numpy as np
film,out,l1,l2=sys.argv[1:5]; srt=sys.argv[5] if len(sys.argv)>5 else None
s=c.ImageSurface(c.FORMAT_ARGB32,1080,1920);x=c.Context(s)
g=c.RadialGradient(540,900,100,540,960,1150);g.add_color_stop_rgb(0,.13,.23,.19);g.add_color_stop_rgb(1,.05,.09,.08);x.set_source(g);x.paint()
x.select_font_face('Cardo',0,1)
for t,y,col in((l1,290,(.98,.95,.84)),(l2,405,(.95,.80,.36))):
    z=96
    while True:
        x.set_font_size(z);w=x.text_extents(t)[2]
        if w<960:break
        z-=2
    x.move_to(540-w/2,y);x.set_source_rgb(*col);x.show_text(t)
x.set_source_rgb(.96,.90,.75);x.rectangle(0,550,1080,620);x.fill()
d=tempfile.mkdtemp();bg=d+'/bg.png'
cv2.imwrite(bg,np.ndarray((1920,1080,4),np.uint8,bytearray(s.get_data()))[...,:3])
dur=float(json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','json',film]))['format']['duration'])
kb=int(min(1500,90e6*8/dur/1000-136))
f="[1:v]fps=24,scale=1080:608[v];[0:v][v]overlay=0:556:shortest=1"
if srt:
    import re
    H='[Script Info]\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 0\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV\nStyle: D,Cardo,66,&H00D6F2FA,&H00000000,&H00000000,1,1,0,0,8,90,90,1235\n[Events]\nFormat: Start,End,Style,Text\n'
    tc=lambda t:re.sub(r'^0(\d:.*)\d$',r'\1',t.strip().replace(',','.'))
    for b in re.split(r'\n\s*\n',open(srt,encoding='utf-8-sig').read().strip()):
        q=b.split('\n');k=next(n for n,z in enumerate(q) if '-->' in z);a,e=q[k].split('-->')
        H+=f"Dialogue: {tc(a)},{tc(e)},D,{' '.join(q[k+1:])}\n"
    open(d+'/c.ass','w',encoding='utf-8').write(H);f+=f",subtitles={d}/c.ass"
subprocess.run(['ffmpeg','-y','-v','error','-loop','1','-framerate','24','-i',bg,'-i',film,'-filter_complex',f+',format=yuv420p','-map','1:a','-c:v','libx264','-preset','veryfast','-crf','21','-maxrate',f'{kb}k','-bufsize',f'{kb*2}k','-g','48','-c:a','aac','-b:a','128k','-ar','48000','-movflags','+faststart',out],check=True)
mb=os.path.getsize(out)/1e6;print(f'{out} {mb:.1f} MB {dur:.0f}s');assert mb<98,'too large for GitHub'
