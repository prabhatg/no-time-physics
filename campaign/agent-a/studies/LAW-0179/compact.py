from itertools import combinations,product
import numpy as np
from math import sqrt,comb
from scipy.linalg import eigh
def root(H):
    l,U=eigh(H)
    assert min(l)>-1e-10
    l[abs(l)<1e-12]=0
    return (U*np.sqrt(l))@U.T
for m in [4,8,16,64,256]:
    j=m//2
    E=lambda s:-2*sqrt(s*(s+1))
    print('m',m,'energy/site %.10g gap %.10g trace degeneracy'%(E(j)/m,E(j-1)-E(j)),comb(m,j))
    if m in (4,8):
        data=list(combinations(range(m),j))
        M=np.array([[float(len(set(x)&set(y))==j-1) for x in data] for y in data])
        H=-2*root(M+j*np.eye(len(M)))
        eig=np.linalg.eigvalsh(H)
        bands=np.concatenate([[E(s)]*(comb(m,j-s)-(comb(m,j-s-1) if s<j else 0)) for s in range(j+1)])
        print('offdiagonal %.10g'%H[0,1])
        assert abs(H[0,1])>1e-5 and np.max(abs(np.sort(bands)-eig))<1e-10
# cube corner vertex bits
faces=[[0,1,3,2],[0,1,5,4],[0,2,6,4]]
states=list(product(*faces))
U=np.zeros((64,64))
edges={}
for i,f in enumerate(faces):
    for p,q in zip(f,f[1:]+f[:1]):
        x,y=sorted((p,q))
        S=edges.setdefault((x,y),np.zeros_like(U))
        for j,state in enumerate(states):
            if state[i]==x:
                end=list(state)
                end[i]=y
                S[states.index(tuple(end)),j]+=1
for e,S in edges.items():
    G=(S.T@S+S@S.T)/2
    phase=np.exp(.731j)
    T=phase*S
    assert np.max(abs((T.conj().T@T+T@T.conj().T)/2-G))<1e-12
    U-=2*root(G)
for a in range(8):
    charge=np.diag([s.count(a) for s in states])
    assert np.max(abs(U@charge-charge@U))<1e-10
idx=[i for i,s in enumerate(states) if sorted(s)==[0,1,2]]
print('sector',[states[i] for i in idx])
assert len(idx)==3
H=U[np.ix_(idx,idx)]
print('H',np.round(H,9))
e,V=eigh(H)
print('energies',np.round(e,10))
source=next(i for i,j in enumerate(idx) if states[j][0]==1)
recv=next(i for i,j in enumerate(idx) if states[j][0]==2)
v=V[:,0].copy()
v[source]*=-1
work=v@H@v-e[0]
print('pulse work %.10g'%work)
peak=0
for t in [0,.25,1,2]:
    psi=V@(np.exp(-1j*t*e)*(V.T@v))
    d=abs(psi[recv])**2-V[recv,0]**2
    print(t,'undriven %.9f driven %.9f change %.9f'%(V[recv,0]**2,abs(psi[recv])**2,d))
    assert abs(psi.conj()@psi-1)<1e-10 and abs(psi.conj()@H@psi-e[0]-work)<1e-10
    if t==0:assert abs(d)<1e-10
    peak=max(peak,abs(d))
assert peak>.01
