"""Process unaveraged measurements before projecting temporal reversal."""
import sys,numpy as np
from pathlib import Path
base=Path(sys.argv[1])
def score(x):
    return np.mean((x-np.roll(x,-1,axis=0))**3)
def gather(file):
    X=np.memmap(file,mode='r',dtype=np.complex128,shape=(384,12,8,8,8,4))
    data=[]
    for field in X:
        js=[]
        for i,j in [(0,1),(0,2),(1,2)]:
            a=field[...,i];b=field[...,j]
            B=(a*np.roll(b,-1,axis=3-i)*np.conj(b*np.roll(a,-1,axis=3-j))).real
            assert abs(score(B)+score(B[::-1]))<1e-14
            js.append(score(B))
        data.append(np.mean(js))
    return np.array(data)
x,y=[gather(base/f'8-12-{j}.bin') for j in [0,1]]
for label,r in [('cold',x),('hot',y),('both',np.r_[x,y])]:
    errors=[np.std(r.reshape(-1,k).mean(1),ddof=1)/np.sqrt(len(r)//k) for k in [16,32,64]]
    print(label,'J err16 err32 err64 ratio',*['%.8g'%v for v in [r.mean(),*errors,r.mean()/max(errors)]])
