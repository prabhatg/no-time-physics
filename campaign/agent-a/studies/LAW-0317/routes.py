from itertools import permutations
from fractions import Fraction as F
from collections import Counter
from capacity import graph
import numpy as np
# Empty ports are implicit. Fixed basis on two ordered occupied paths.
U=np.array([[1,1j],[1j,1]])/np.sqrt(2)
H=np.array([[1,1],[1,-1]])/np.sqrt(2)
def paths(p):
    E=list(zip(*graph(p)))
    paths=[[(0,)]]
    for j in range(1,8):
        paths.append([x+(j,) for i,b in E if b==j for x in paths[i]])
    return [set(x[1:-1]) for x in paths[-1]]
def run(left,right,order,gate):
    vec=np.array([1.,0.])
    for v in order:
        if v in left and v in right:vec=gate@vec
    return vec
kdist=Counter();failed=0;tests=0
for p in permutations(range(1,7)):
    A=paths(p)
    if len(A)<2:failed+=1;continue
    for l,r in permutations(A,2):
        k=len(l&r);kdist[k]+=F(1,720*len(A)*(len(A)-1))
        for gate,pred in ((U,[0,.5,1,.5][k%4]),(H,(k%2)/2)):
            x=run(l,r,range(1,7),gate)
            y=run(l,r,np.argsort(p)+1,gate)
            assert max(abs(x-y))<1e-10 and abs(abs(x[1])**2-pred)<1e-10
        tests+=1
print('failed',failed,'of 720, ordered path cases',tests)
assert sum(kdist.values())+F(failed,720)==1
print('per host k',sorted(kdist.items()))
for name,p in [('coherent',lambda k:F([0,1,2,1][k%4],2)),('H',lambda k:F(k%2,2)),('tag',lambda k:F(int(k>0),2))]:
    mean=sum(v*p(k) for k,v in kdist.items())
    print(name,mean,float(mean))
# Full six-letter port alphabet, two simultaneous nontrivial scatterers.
# Labels vacuum,R,L,+,-,spectator. Charge,p+,p- in columns.
labels=np.array([[0,0,0],[0,5,0],[0,0,5],[1,4,1],[-1,1,4],[0,1,1]])
d=len(labels)
g=np.eye(d*d,dtype=complex)
for i,j in [(1*d+2,3*d+4),(2*d+1,4*d+3)]:g[np.ix_([i,j],[i,j])]=U
obs=(labels[:,None]+labels[None,:]).reshape(-1,3)
assert np.max(abs(g.conj().T@g-np.eye(d*d)))<1e-10
for val in obs.T:assert np.max(abs(g*val-val[:,None]*g))<1e-10
swap=np.arange(d*d).reshape(d,d).T.flatten()
assert np.all(g[swap,:][:,swap]==g)
rng=np.random.default_rng(317)
z=rng.normal(size=(d*d,d*d))+1j*rng.normal(size=(d*d,d*d))
z/=np.linalg.norm(z)
assert np.linalg.norm((g@z)@g.T-g@(z@g.T))<1e-10
assert np.linalg.norm(g@z-z)>1e-3 and np.linalg.norm(z@g.T-z)>1e-3
print('full pair port gate Q,P+,P-,swap, two disjoint events on entangled input passed')
