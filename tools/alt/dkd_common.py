"""Shared Dil Ki Dhun scene builder. In a song file: exec the patang LIB header, then call build(LIB2, SC, prefix).
usage of song files: <song>_scenes.py song_vo.json outdir"""
import json, sys, os
_d = os.path.dirname(os.path.abspath(__file__))
def header():
    ns = {"__file__": os.path.join(_d, "nazm_scenes_patang.py")}
    exec(open(os.path.join(_d, "nazm_scenes_patang.py")).read().split("SC = {}")[0], ns)
    return ns["vo"], ns["out"], ns["BAR"], ns["TOT"], ns["LIB"]
LIB2 = r"""
function room(wall,floor,wall2){g.fillStyle=wall;g.fillRect(0,0,W,1180);if(wall2){g.fillStyle=wall2;for(let i=0;i<8;i++)g.fillRect(i*140+20,0,6,1180);}const gr=g.createLinearGradient(0,1180,0,1920);gr.addColorStop(0,floor);gr.addColorStop(1,'#5a3a22');g.fillStyle=gr;g.fillRect(0,1180,W,740);g.strokeStyle=OUT;g.lineWidth=LW;g.beginPath();g.moveTo(0,1182);g.lineTo(W,1182);g.stroke();}
function win(x,y,w,h,c1,c2){const gr=g.createLinearGradient(0,y,0,y+h);gr.addColorStop(0,c1);gr.addColorStop(1,c2);g.fillStyle=gr;g.fillRect(x,y,w,h);g.lineWidth=LW;g.strokeStyle=OUT;g.strokeRect(x,y,w,h);g.beginPath();g.moveTo(x+w/2,y);g.lineTo(x+w/2,y+h);g.moveTo(x,y+h/2);g.lineTo(x+w,y+h/2);g.stroke();}
function flame(x,y,s,t){for(let k=0;k<3;k++){const f=Math.sin(t*9+k*2)*.1;g.save();g.translate(x+(k-1)*24*s,y);g.scale(1+f,1-f);g.fillStyle=['#ff7a2a','#ffb02a','#ffe27a'][k];g.beginPath();g.moveTo(0,-80*s*(1-k*.2));g.quadraticCurveTo(30*s,-30*s,0,0);g.quadraticCurveTo(-30*s,-30*s,0,-80*s*(1-k*.2));g.fill();g.restore();}}
function steam(x,y,t,n=4){g.strokeStyle='rgba(255,255,255,.55)';g.lineWidth=8;g.lineCap='round';for(let i=0;i<n;i++){const k=(t*.4+i/n)%1;g.globalAlpha=Math.sin(k*3.14)*.8;g.beginPath();g.moveTo(x+i*28-40,y-k*160);g.quadraticCurveTo(x+i*28-40+Math.sin(t*3+i)*18,y-k*160-40,x+i*28-40,y-k*160-80);g.stroke();}g.globalAlpha=1;}
function glowAt(x,y,r,c){const gr=g.createRadialGradient(x,y,5,x,y,r);gr.addColorStop(0,c);gr.addColorStop(1,'rgba(255,200,120,0)');g.fillStyle=gr;g.fillRect(x-r,y-r,2*r,2*r);}
function box2(x,y,w,h,fill,rad=0){g.fillStyle=fill;g.lineWidth=LW;g.strokeStyle=OUT;g.beginPath();if(rad&&g.roundRect)g.roundRect(x,y,w,h,rad);else g.rect(x,y,w,h);g.fill();g.stroke();}
function dots(t,n,seed,col,y0,y1,sp=1){const r=rnd(seed);g.fillStyle=col;for(let i=0;i<n;i++){const x=(r()*W+t*30*sp*(.5+r()))%W,y=y0+(y1-y0)*((r()+t*.05*sp)%1);g.globalAlpha=.7;g.beginPath();g.arc(x,y,3+r()*4,0,7);g.fill();}g.globalAlpha=1;}
"""
def build(vo, out, BAR, TOT, LIB, LIBX, SC, prefix, names="ABCDEF"):
    TIMES = [(names[0], 0, 2 * BAR), (names[1], 2 * BAR, 4 * BAR), (names[2], 4 * BAR, 6 * BAR), (names[3], 6 * BAR, 8 * BAR), (names[4], 8 * BAR, 10 * BAR), (names[5], 10 * BAR, TOT)]
    for n, (k, a, b) in enumerate(TIMES, 1):
        dur = b - a
        html = f"""<!doctype html><html><head><meta charset="utf-8"><title>{prefix}{k}</title></head><body><script>
window.DURATION={dur:.3f}; const E_DUR={dur:.3f};
{LIB}
{LIB2}
{LIBX}
{SC[k]}
window.seek(0);</script></body></html>"""
        open(f"{out}/{prefix}{n}.html", "w").write(html); print(n, k, round(a, 2), round(dur, 2))
