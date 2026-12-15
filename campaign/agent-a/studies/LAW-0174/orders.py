from itertools import permutations,combinations
import numpy as np
from collections import Counter
from loop import trial,e,kernel
angles=kernel(e)
loopsynth=[trial(i)[0] for i in range(4)]
from math import sqrt,sin,cos
c=4/sqrt(6);w=[1,-9,16,-8];s=sin(c)
def catalogue(n):
    pairs=list(combinations(range(n),2))
    for bits in range(1<<len(pairs)):
        r=np.zeros((n,n),dtype=np.int64)
        for i,(a,b) in enumerate(pairs):r[b,a]=(bits>>i)&1
        z=r@r
        if np.any((z>0)&(r==0)):continue
        yield bits,r,z
def full(n,r,z,order):
    # Two copies, first read out. For the impulse, use interaction-picture fields.
    # Inactive labels retain their tail kick but have no head readout.
    a=np.zeros((n,n,n,2))
    b=np.zeros_like(a)
    active=np.zeros((n,n),int)
    made=set()
    synth=np.zeros((n,n))
    for j in order:
        for i in range(n):
            if i==j:continue
            a[j,j,i,0]=1
            b[j,j,i,0]=1
            if r[j,i]:
                assert i in made
                layer=sum(r[j,k]*r[k,i] for k in made)
                assert layer==z[j,i]
                synth[i,j]=loopsynth[layer]
                b[j,i,j,1]=angles[layer]/angles[0]
                angle=w[layer]
                active[i,j]=angle
                if z[j,i]==0:a[j,i,j]=[cos(c),s]
        made.add(j)
    a=a.reshape(n,n*n,2)/sqrt(s)
    D=a[:,:,0]@a[:,:,1].T-a[:,:,1]@a[:,:,0].T
    V=a.reshape(n,-1)@a.reshape(n,-1).T/2
    R=np.zeros_like(V)
    for k,j in enumerate(order):
        for i in order[:k]:R[j,i]=-D[j,i]
    assert np.linalg.eigvalsh(V+1j*D/2).min()>-1.e-10
    assert np.max(abs(synth.T+angles[z]*r))<1e-10
    X=b[:,:,:,0].reshape(n,-1)
    P=b[:,:,:,1].reshape(n,-1)
    D=X@P.T-P@X.T
    U=(X@X.T+P@P.T)/2
    assert np.linalg.eigvalsh(U+1j*D/2).min()>-1.e-10
    L=np.zeros_like(U)
    for k,j in enumerate(order):
        for i in order[:k]:L[j,i]=-D[j,i]
    assert np.max(abs(L-angles[z]*r/angles[0]))<1.e-10
    return R,V,active,synth,L,U
def legacy(n,r,z,order):
    # apply incoming gates in label order at each head
    U=np.eye(n,dtype=complex)
    for j in order:
        for i in np.flatnonzero(r[j]):
            v=(U[i]-U[j])*(np.exp(-1j*c*w[z[j,i]])-1)/2
            U[i]+=v
            U[j]-=v
    return U
def loopCheck(n,r,order,mode):
    # path with up to four hits. Include every one-chain and two disjoint shafts
    # (two directed pairs). Noise set includes initially squeezed inputs.
    idx=np.argsort(order)
    for seq in mode:
        assert all(idx[i]<idx[j] for i,j in seq)
def checks(n,bits,r,z):
    pairs=list(zip(*np.nonzero(r)))
    loops=[[(a,b),(b,d),(d,e)] for a,b,d,e in combinations(range(n),4) if r[b,a] and r[d,b] and r[e,d]]
    shafts=[[(b,a),(e,d)] for (a,b),(d,e) in combinations(pairs,2) if len({a,b,d,e})==4]
    out=Counter()
    R0,V0,U0,S0,A0,B0=full(n,r,z,range(n))
    out['central']=n-np.linalg.matrix_rank(A0-A0.T,tol=1e-10)
    H=legacy(n,r,z,range(n))
    L=r*(z==0)
    assert np.max(abs(R0-L))<1.e-10
    assert np.max(abs(V0-(np.diag(n-1+L.sum(1))+cos(c)*(L+L.T))/(2*s)))<1e-10
    for o in permutations(range(n)):
        if any(o.index(i)>o.index(j) for j,i in pairs):continue
        R,V,U,S,A,B=full(n,r,z,o)
        out['extensions']+=1
        out['races']+=int(max(np.max(abs(A-A0)),np.max(abs(B-B0)),np.max(abs(R-R0)),np.max(abs(V-V0)),np.max(abs(U-U0)),np.max(abs(S-S0)))>1e-10)
        out['forbidden']+=int(np.max(abs(R*(1-r)))>1.e-10)
        loopCheck(n,r,o,loops+shafts)
        out['loops']+=len(loops)
        out['paired']+=len(shafts)
        h=legacy(n,r,z,o)
        out['oldorder']|=int(np.max(abs(h-H))>1.e-10)
        out['oldspace']|=int(np.max(abs(h*(1-r-r.T-np.eye(n))))>1.e-10)
        out['oldback']|=int(np.max(abs(h*r.T))>1.e-10)
    assert out['extensions'] and not out['forbidden'] and not out['races']
    return out
keys='extensions races forbidden loops paired oldorder oldspace oldback central'.split()
print("n orders",*keys)
with open('orders.dat','w') as f:
    print("n bits",*keys,file=f)
    for n in range(1,6):
        t=Counter()
        for k,(bits,r,z) in enumerate(catalogue(n)):
            stats=checks(n,bits,r,z)
            print(n,bits,*(stats[x] for x in keys),file=f)
            t.update(stats)
        print(n,k+1,*(t[x] for x in keys))
# Post hoc Gaussian conditioning on the commuting radical of the response algebra.
def entropy(R,V):
    D=R-R.T
    P,sing,_=np.linalg.svd(D)
    B=P[:,sing>1.e-10]
    Z=P[:,sing<=1.e-10]
    if B.shape[1]==0:return 0.
    C=V-V@Z@np.linalg.pinv(Z.T@V@Z,rcond=1.e-12)@Z.T@V
    X=np.linalg.eigvals(1j*np.linalg.solve(B.T@D@B,B.T@C@B))
    assert max(abs(X.imag))<1.e-8
    y=X.real[X.real>0]
    assert min(y)>.5-1.e-8
    u=np.maximum(y-.5,1.e-15)
    return sum(np.log1p(u)+u*np.log1p(1/u))
with open("centers.dat","w") as f:
    print('n bits signed center conditional-nats',file=f)
    for n in range(1,6):
        a=[]
        for bits,r,z in catalogue(n):
            *_,R,V=full(n,r,z,range(n))
            y=entropy(R,V)
            a.append(y)
            print(n,bits,n-np.linalg.matrix_rank(R-R.T,tol=1.e-10),'%.8f'%y,file=f)
        print("full event algebra conditional S mean and max",n,'%.8f %.8f'%(np.mean(a),max(a)))
