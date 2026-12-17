import numpy as np
from scipy.optimize import least_squares
from pathlib import Path
print('run E UV omega width Z held_error')
for tag in ['finer','second','wide']:
    f=Path(tag+'.kick')
    t,x=np.loadtxt(f).T[:2]
    _,uv,L=map(float,next(l for l in f.read_text().splitlines() if l.startswith('#')).split()[-3:])
    r=np.loadtxt(tag+'.data')
    assert np.isclose(r[r[:,0]==4800,2].item(),uv)
    def resid(p):
        w,g,z=p
        return z*np.sin(w*t)/w*np.exp(-g*t)-x
    y=least_squares(lambda p:resid(p)[t<=32],[1,.003,1],bounds=([.5,-.1,0],[1.6,.2,3])).x
    print(tag,*['%.8g'%q for q in [_,uv,*y,np.linalg.norm(resid(y)[t>32])/np.linalg.norm(x[t>32])]])
