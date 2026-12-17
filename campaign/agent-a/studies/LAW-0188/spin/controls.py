from weyl import *
from scipy.linalg import expm
from itertools import product
from collections import Counter

for d in shared.D:
    s=d//2
    S=sigma(d)[1:]
    z=np.diag([1.,-1.]);x=np.array([[0,1],[1,0]])
    gamma=np.kron(z,np.eye(s));beta=np.kron(x,np.eye(s))
    def ham(k):
        return np.kron(z,np.einsum('i,iab->ab',np.sin(k),S))
    # Every momentum on the periodic spatial grid, continuous time.
    p=np.indices((16,)*(d-1)).reshape(d-1,-1).T*(2*np.pi/16)
    en=np.linalg.norm(np.sin(p),axis=1)
    w=(1-np.cos(p)).sum(1)
    zero=(en<1e-10)
    assert zero.sum()==2**(d-1) and (np.hypot(en,w)<1e-10).sum()==1
    sign=np.prod(np.sign(np.cos(p[zero])),axis=1)
    assert sign.sum()==0
    radii=np.linspace(.6,1.4,17)*np.pi
    assert min(abs(np.sin(radii)))<.1 and min(np.hypot(np.sin(radii),1-np.cos(radii)))>.1
    H=ham(np.arange(1,d)*.3)
    assert np.linalg.norm(H@gamma-gamma@H)<1e-12
    J=H+.5*beta
    assert np.linalg.norm(J@gamma-gamma@J)>1
    # Finite normalized CAR from one unitary time step. Rank equals initial spin count.
    U=expm(-1j*H)
    D=np.eye(12*s)-np.kron(np.eye(6,k=-1),U)
    K=np.linalg.inv(D)
    C=K+K.conj().T-np.eye(len(D))
    assert np.min(np.linalg.eigvalsh(C))>-1e-10 and np.linalg.matrix_rank(C,tol=1e-9)==2*s
    print(d,'periodic zeros',zero.sum(),'Wilson',1,'orientation sum',int(sign.sum()),'unitary CAR rank',2*s)
# Even exterior occupation basis. First three entries color, last two weak.
reps=Counter()
for bits in product([0,1],repeat=5):
    if sum(bits)%2:continue
    c=sum(bits[:3]);w=sum(bits[3:])
    reps[c,w,-2*c+3*w]+=1
print('color occupancy, weak occupancy, 6Y, multiplicity')
for key,n in sorted(reps.items()):print(*key,n)
assert sum(reps.values())==16
for fam in [1,2,3,4]:
    results=[]
    for power in [1,3]:results.append(sum(n*y**power for (c,w,y),n in reps.items()))
    results+=[sum(n*(1 if c==1 else -1) for (c,w,y),n in reps.items() if c in [1,2]),
              sum(n*y for (c,w,y),n in reps.items() if c in [1,2]),
              sum(n*y for (c,w,y),n in reps.items() if w==1),
              sum(n//2 for (c,w,y),n in reps.items() if w==1)%2]
    assert not any(results)
    print('copies',fam,'left labels',16*fam,'zero tests',len(results))
