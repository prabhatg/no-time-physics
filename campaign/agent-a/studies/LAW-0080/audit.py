"""Post-score checks. Direct charge tracing and an out-of-class rival."""
import numpy as np, json
from itertools import product
p=np.array([.5,.25,.25])
omega=np.exp(2j*np.pi/3)
i,j=np.indices((3,3))
w=np.outer(p,p)
P=omega**(i+j)
for B in [omega**(2*i+j),omega**j]:
    K=np.sum(w*B*P.conj())
    assert abs(K-.25)<1e-12
    print('extra rival K, B',K,np.sum(w*B))
# Launch one internal quantum into R or S and retain the source charge.
def launch(n,charge):
    assert charge>=n
    state=np.zeros((charge+1,2))
    state[charge-n,:]=np.sqrt(.5)
    for q,port in zip(*state.nonzero()):
        assert q+n==charge
    return state
both=np.zeros((3,2,2))
for q,x in zip(*launch(1,2).nonzero()):
    for z,y in zip(*launch(1,q).nonzero()):
        both[z,x,y]=launch(1,2)[q,x]*launch(1,q)[z,y]
        assert z+2==2
A=launch(1,1)
B=launch(2,2)
assert np.allclose(both[0],np.outer(A[0],A[0]))
assert np.allclose(B[0],A[0])
def trace(s):
    u=s.reshape(len(s),-1)
    return u.T@u
assert np.allclose(trace(both),np.kron(trace(A),trace(A)))
assert np.allclose(trace(B),trace(A))
# Distinct local memory charge with orthogonal reference configurations.
assert abs(np.diag(A[0]).dot(np.diag(A[0]).T)[0,1])==0
rows=json.load(open('records.json'))
for z in rows:
    a,b,h,m,k,r,c,n=z['case']
    t=a+b
    q=np.array(z['data']['table'])
    assert np.allclose(q.sum(0),q.sum(1))
    if m=='bath':
        assert np.allclose(q.sum(0),p)
        assert np.allclose([q[(i-j)%3==x].sum() for x in range(3)],[6/16,5/16,5/16])
    if t==0 and h==1 and r==1:
        print('vertex',k,'flags',z['data']['flags'][1],'B',z['data']['H2'])
    if t==0 and not c and m=='bath' and not r and h==1:
        print('first failure',z['failedBranches'],z['data']['flags'][1])
print('echo folds',sum(bool(z['data']['fold']) for z in rows))
print('zero flag failures at T=c=0',sum(a+b==0 and c==0 and z['flagError']>1e-11
      for z in rows for a,b,h,m,k,r,c,n in [z['case']]))
