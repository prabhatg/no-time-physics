# Agent B independent check of the LAW-0188 Weyl positivity obstruction: where do the bad rows sit?
import numpy as np
rng=np.random.default_rng(188)
# 1) identity D C D^H = I - L L^H for C = K + K^H - I, K = D^-1, D = I + L, L strictly lower
for t in range(20):
    n=12; L=np.tril(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)),-1)*0.3
    D=np.eye(n)+L; K=np.linalg.inv(D); C=K+K.conj().T-np.eye(n)
    assert np.allclose(D@C@D.conj().T,np.eye(n)-L@L.conj().T)
    assert (np.linalg.eigvalsh(C).min()>=-1e-10)==(np.linalg.norm(L,2)<=1+1e-10)
print("identity D C D^H = I - L L^H and (C >= 0 <=> ||L|| <= 1): 20/20")
# 2) own 3+1 sprinkles in the duration-2 diamond, full-past minimum row norm, optimized over h>0
def sprinkle(N):
    P=[]
    while len(P)<N:
        x=rng.uniform(-1,1,size=(4*N,4)); x[:,0]+=1
        ok=np.abs(x[:,0]-1)+np.linalg.norm(x[:,1:],axis=1)<1; P.extend(x[ok])
    return np.array(P[:N])
def rowbound(P,j,R,h=None):
    past=np.where(R[:,j])[0]
    A=np.c_[np.ones(len(past)),P[past]-P[j]]
    G=np.linalg.inv(A.T@A)
    a=G[1,1]+G[2,2]+G[3,3]+G[4,4]+2*G[1,4]; b=-G[0,1]-G[0,4]; c=G[0,0]
    fixed=None if h is None else a*h*h+2*b*h+c
    return len(past), c-min(b,0)**2/a, fixed
bands=[(10,20),(20,40),(40,80),(80,160),(160,10**9)]
for N in [512,2048]:
    tally={bd:[0,0,0] for bd in bands}
    hist=6 if N==512 else 2
    for _ in range(hist):
        P=sprinkle(N); dt=P[None,:,0]-P[:,None,0]; dx=np.linalg.norm(P[None,:,1:]-P[:,None,1:],axis=2); R=dt>dx
        h=(2*np.pi/3/N)**0.25
        for j in range(N):
            k=R[:,j].sum()
            if k<10: continue
            try: n,free,fixed=rowbound(P,j,R,h)
            except np.linalg.LinAlgError: continue
            for bd in bands:
                if bd[0]<=n<bd[1]:
                    tally[bd][0]+=1; tally[bd][1]+=free>1.0001; tally[bd][2]+=fixed>1.0001
    print(f"N={N} ({hist} histories): past-size band: rows tested, rows >1 with free h, rows >1 at density step")
    for bd in bands: print(f"   past {bd[0]}-{bd[1] if bd[1]<10**9 else 'up'}: {tally[bd][0]}, {tally[bd][1]}, {tally[bd][2]}")
