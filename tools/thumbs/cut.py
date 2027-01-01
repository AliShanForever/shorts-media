"""python3 cut.py NAME LOOK t1,t2,...   -> NAME.tN.png with exact transparency (drawn on two greys and on two empty ones)"""
import sys,os,subprocess as sp,numpy as np,film
from PIL import Image
def raw(n,look,t,key,w,h):
    b=sp.run(['./'+n+'.bin',look,str(w),str(h),f't:{t}'],capture_output=True,env={**os.environ,'KEY':str(key)}).stdout;return np.frombuffer(b,np.uint8).reshape(h,w,3).astype(np.float32)
def cut(n,look,ts,w=2160,h=3840):
    film.build(n);P=[raw(n,look,999,k,w,h) for k in(20,150)]
    for t in ts:
        A,B=[raw(n,look,t,k,w,h) for k in(20,150)];a=1-((B-A).mean(2)/np.maximum(1,(P[1]-P[0]).mean(2)));a=np.clip((a-.03)/.94,0,1);c=(A-P[0]*(1-a[...,None]))/np.maximum(.02,a[...,None])
        Image.fromarray(np.dstack([np.clip(c,0,255),a*255]).astype(np.uint8),'RGBA').save(f'{n}.{t}.png')
if __name__=='__main__':cut(sys.argv[1],sys.argv[2],sys.argv[3].split(','));print('ok')
