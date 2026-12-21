#!/usr/bin/env python3
"""usage: assemble.py spec.json
spec: {"scenes":[{"mp4":..,"start":T_i}], "end":T_end, "dissolve":0.25, "audio":"mix.m4a|wav",
       "captions":[{"t0":..,"t1":..,"text":"ASS text with {\\c&H..&} tags allowed","style":"main|urdu|roman"}],
       "font":"Montserrat","out":"final.mp4"}
Scene i is rendered with duration (start_{i+1}-start_i)+dissolve (last: end-start). Joined with xfade dissolves, captions burned via ASS, audio muxed."""
import sys, json, subprocess, os
S = json.load(open(sys.argv[1])); d = S.get('dissolve', .25); sc = S['scenes']; n = len(sc)
def ts(t): h = int(t // 3600); m = int(t % 3600 // 60); return f'{h}:{m:02d}:{t % 60:05.2f}'
font = S.get('font', 'Montserrat'); big = S.get('size', 92)
ass = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: main,{font},{big},&H00FFFFFF,&H00FFFFFF,&H00101010,&H80000000,1,0,0,0,100,100,0,0,1,7,3,2,60,60,{S.get('mv',330)},1
Style: urdu,{S.get('ufont','Noto Nastaliq Urdu')},{S.get('usize',70)},&H00FFFFFF,&H00FFFFFF,&H00101010,&H80000000,0,0,0,0,100,100,0,0,1,5,3,2,60,60,{S.get('uv',420)},1
Style: roman,{font},{S.get('rsize',54)},&H0060D8FF,&H00FFFFFF,&H00101010,&H80000000,1,0,0,0,100,100,0,0,1,5,2,2,60,60,{S.get('rv',330)},1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
for c in S['captions']:
    ass += f"Dialogue: 0,{ts(c['t0'])},{ts(c['t1'])},{c.get('style','main')},,0,0,0,,{c['text']}\n"
open('caps.ass', 'w').write(ass)
ins = []; 
for s in sc: ins += ['-i', s['mp4']]
fc = ''
if n == 1: fc = '[0:v]null[v]'
else:
    cum = 0; prev = '[0:v]'
    for i in range(1, n):
        L = (sc[i]['start'] - sc[i - 1]['start']) + d
        cum += L - d
        fc += f"{prev}[{i}:v]xfade=transition=fade:duration={d}:offset={cum:.3f}[x{i}];"; prev = f'[x{i}]'
    fc += f'{prev}null[v]'
fc += ";[v]ass=caps.ass:fontsdir=/usr/share/fonts:shaping=complex[o]" if False else ';[v]ass=caps.ass[o]'
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error'] + ins + ['-i', S['audio'], '-filter_complex', fc, '-map', '[o]', '-map', f'{n}:a', '-t', f"{S['end']:.2f}",
    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-maxrate', '10M', '-bufsize', '20M', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', S['out']], check=True)
print('ok', S['out'], os.path.getsize(S['out']) // 1000, 'KB')
