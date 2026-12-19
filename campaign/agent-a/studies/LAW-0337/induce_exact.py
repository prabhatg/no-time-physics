"""Post-score analytic witness on connected orders at n=80."""
from math import exp
import numpy as np
from induce import records, all_rules,names,g

def perm(k, motif):
    # Four blocks, with both crossed blocks sharing one branch.
    p=list(range(k))+list(range(40+k,80))+list(range(k,40+k))
    p[:len(motif)]=motif
    return p

motifs=[[0,1,2,3,4],[0,2,1,3,4],[0,2,3,1,4]]
for j,m in enumerate(motifs):
    rows=[]
    for k in [19,20,21]:
        p=perm(k,m if k==20 else motifs[0])
        count,x,E,c,T,S,U,R=records(p)
        assert count==k and c==1 and T==([1,4,5][j] if k==20 else 1)
        assert E==79+int(j>0 and k==20)
        rows.append((x,S,U))
    print('central motif',m,'delta',x)
    for name,r in zip(names,all_rules(rows)):
        print(name,'chi / delta^2',round(r[1]/x**2,12))
    scalar=all_rules(rows)[2,1]
    U1=all_rules(rows)[3,1]
    assert np.isclose(scalar,2*x*x/(2+[1,.5,5**-.5][j]),rtol=1e-12,atol=0)
    assert np.isclose(U1,2*x*x/(2+exp(g*int(j>0))),rtol=1e-12,atol=0)
