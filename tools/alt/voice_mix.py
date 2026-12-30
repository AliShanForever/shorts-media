import numpy as np,os,sys
f=os.environ.get('KOKORO_DIR',os.path.expanduser('~/.cache/story-shorts'))+'/voices.bin'; v=dict(np.load(f))
for s in sys.argv[1:]:
    n,r=s.split('='); v[n]=sum(v[a]*float(w) for a,w in (p.split(':') for p in r.split(','))).astype(np.float32)
np.savez(open(f,'wb'),**v)
