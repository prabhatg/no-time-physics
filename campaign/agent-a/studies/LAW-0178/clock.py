from pathlib import Path
import json,numpy as np,subprocess,sys,tempfile,shutil
from math import log
N=65536
rng=np.random.default_rng(178099)
cases=[(n,int(rng.binomial(N,16.**(-n)))) for n in range(9) for i in range(48)]
rng.shuffle(cases)
with tempfile.TemporaryDirectory() as d:
    shutil.copy('duration.py',d)
    txt=''.join(json.dumps([k,N])+'\n' for n,k in cases)
    est=list(map(int,subprocess.check_output([sys.executable,'-I','duration.py'],cwd=d,text=True,input=txt).splitlines()))
assert len(est)==len(cases)
out=np.zeros((9,9),dtype=int)
with open('clock.tsv','w') as f:
    print('returns','survived','lost','estimate',sep='\t',file=f)
    for (n,k),m in zip(cases,est):
        print(n,k,N-k,m,sep='\t',file=f)
        out[n,m]+=1
print('rows true and columns reported',out,sep='\n')
print('correct',np.trace(out),'of',len(est),'shots',N*len(est))
assert out[:3,:3].trace()==3*48
for n in range(1,9):
    p=16.**(-n)
    err=1-(1-p)**N
    assert p==16.**(-(n-1))/16
    print(n,'ideal mean %.9g probability of any survivor %.11g'%(N*p,err))
# Split a retained port after the first face. Reverse a phase on one of two equal copies.
# A calibrated symmetric splitter and combiner are extra controls.
for sign in [1,-1]:
    branch=np.array([1.,sign])*.5/np.sqrt(2)
    port=np.array([[1.,1.],[1.,-1.]])@branch/np.sqrt(2)
    print('control',sign,'readout',np.round(port**2,9).tolist(),'other exits .75')
    assert abs(port@port-.25)<1e-14
