"""Conflict graph freedom, a prepared-state check and the cost of a joint operation."""
import numpy as np
from itertools import combinations
from math import comb
rng=np.random.default_rng(43301)
for n in (3,4,5,6):
    pairs=list(combinations(range(n),2))
    for pattern in range(1<<len(pairs)):
        z=[0]*n
        for k,(i,j) in enumerate(pairs):
            if pattern>>k&1:z[j]|=1<<i
        # X_i times Z on all earlier neighbors.
        rec=sum((((z[j]>>i)^(z[i]>>j))&1)<<k for k,(i,j) in enumerate(pairs))
        assert rec==pattern
    print('vertices',n,'all conflict graphs',1<<len(pairs))
I=np.eye(2)
X=np.array([[0,1],[1,0.]])
Z=np.diag([1.,-1])
H=np.array([[1,1],[1,-1.]])/np.sqrt(2)
def local(a,b):return np.kron(a,b)
# Bob receives |+>, Alice chooses 0 or 1.
Q=np.diag([0.,0.,0.,1.])
F=np.eye(4)-Q
E=local(I,(I+X)/2)
def direct(r):return r
def joint(r):return Q@r@Q+F@r@F
def separate(r):return sum(np.diag(v)@r@np.diag(v) for v in np.eye(4))
for policy in (direct,joint,separate):
    probs=[]
    for i in (0,1):
        a=np.kron(I[:,i],H[:,0])
        probs.append(np.trace(E@policy(np.outer(a,a))))
    print(policy.__name__,'Pplus %.6f %.6f guess %.6f'%(*probs,.5+.5*abs(probs[0]-probs[1])))
# A controls first two qubits, B the next two, plus spectator. No restriction on state.
def rand(m,n):
    return rng.normal(size=(m,n))+1j*rng.normal(size=(m,n))
for _ in range(100):
    r=rand(32,9);r=r@r.conj().T;r/=np.trace(r)
    V=np.linalg.qr(rand(12,4))[0].reshape(3,4,4)
    K=[np.kron(v,np.eye(8)) for v in V]
    y=sum(k@r@k.conj().T for k in K)
    def trA(z):return np.trace(z.reshape(4,8,4,8),axis1=0,axis2=2)
    assert np.linalg.norm(trA(y)-trA(r))<1e-12
print('100 entangled-environment channel checks')
# A gate conditioned on the logical bit that acts at B defeats commutativity of endpoints alone.
assert np.linalg.norm(local(X,I)@E-E@local(X,I))<1e-15
# Verify the sharpness of the matrix pairing on random mixed settings.
for r in [2,3,4,7]:
    for _ in range(300):
        h=rand(r,r);h=(h+h.conj().T)/2
        eig,V=np.linalg.eigh(h)
        a=V[:,0];p=np.outer(a,a.conj())
        assert abs(np.trace(h@p)-eig[0])<1e-10
        if r==2:
            t=np.trace(h).real/2
            R=np.linalg.norm([h[0,1].real,h[0,1].imag,h[0,0].real-t])
            assert abs(np.linalg.det(h)-(t*t-R*R))<1e-10
    print('dual probes',r,300)
