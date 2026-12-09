"""Post-score fermionic Fock-space audit of the local SU(3) representation."""
import itertools
import json
import math
from pathlib import Path
import numpy as np
basis=[v for v in range(64) if v.bit_count()==3]
index={v:i for i,v in enumerate(basis)}
def bilinear(to,frm):
    op=np.zeros((20,20))
    for col,v in enumerate(basis):
        if not v&(1<<frm):continue
        sign=(-1)**((v&((1<<frm)-1)).bit_count())
        emptied=v^(1<<frm)
        if emptied&(1<<to):continue
        sign*=(-1)**((emptied&((1<<to)-1)).bit_count())
        op[index[emptied|(1<<to)],col]=sign
    return op
gens=[]
for i,j in itertools.combinations(range(3),2):
    x=np.zeros((3,3),complex);x[i,j]=x[j,i]=.5;gens.append(x)
    y=np.zeros((3,3),complex);y[i,j]=-.5j;y[j,i]=.5j;gens.append(y)
gens+=[np.diag([.5,-.5,0]),np.diag([1,1,-2])/(2*math.sqrt(3))]
def generator(t,orbits):
    return sum(t[i,j]*bilinear(2*i+o,2*j+o) for i,j in itertools.product(range(3),repeat=2) for o in orbits)
local=[generator(t,[0,1]) for t in gens]
end=[generator(t,[1]) for t in gens]
casimir=sum(x@x for x in end)
hop=sum(bilinear(2*i+1,2*i) for i in range(3))
states=[]
for k in range(4):
    psi=np.zeros(20)
    for r in itertools.combinations(range(3),k):
        bits=sum(1<<(2*i+(i in r)) for i in range(3))
        psi[index[bits]]=1
    states.append(psi/np.linalg.norm(psi))
results=[]
for k,psi in enumerate(states):
    expected=0 if k in (0,3) else 4/3
    gauss=max(float(np.linalg.norm(g@psi)) for g in local)
    cas=float(np.linalg.norm((casimir-expected*np.eye(20))@psi))
    hopping=float(np.linalg.norm(hop@psi-(math.sqrt((k+1)*(3-k))*states[k+1] if k<3 else 0.)))
    assert max(gauss,cas,hopping)<1e-12
    results.append(dict(k=k,end_C2=expected,Gauss_max=gauss,casimir_residual=cas,hopping_residual=hopping))
Path('algebra-results.json').write_text(json.dumps(results,indent=2)+'\n')
