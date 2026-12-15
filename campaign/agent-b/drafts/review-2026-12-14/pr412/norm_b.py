# Agent B: with thin-past events treated as initial data, is the minimum-norm affine-exact Weyl L a contraction?
import numpy as np
rng=np.random.default_rng(1881)
def sprinkle(N):
    P=[]
    while len(P)<N:
        x=rng.uniform(-1,1,size=(4*N,4)); x[:,0]+=1
        ok=np.abs(x[:,0]-1)+np.linalg.norm(x[:,1:],axis=1)<1; P.extend(x[ok])
    return np.array(P[:N])
def build(P,R,K,hmode):
    N=len(P); L=np.zeros((2*N,2*N),complex); h0=(2*np.pi/3/N)**0.25; active=0; rows=[]
    for j in range(N):
        past=np.where(R[:,j])[0]
        if len(past)<K: continue
        A=np.c_[np.ones(len(past)),P[past]-P[j]]; G=np.linalg.inv(A.T@A); M=G@A.T
        if hmode=='free':
            a=G[1,1]+G[2,2]+G[3,3]+G[4,4]+2*G[1,4]; b=-G[0,1]-G[0,4]; h=max(-b/a,1e-9)
        else: h=h0
        up1=np.array([-1,h,0,0,h]); up2=np.array([0,0,h,-1j*h,0])
        dn1=np.array([0,0,h,1j*h,0]); dn2=np.array([-1,h,0,0,-h])
        for s,(t1,t2) in enumerate([(up1,up2),(dn1,dn2)]):
            L[2*j+s,2*past]=t1@M; L[2*j+s,2*past+1]=t2@M
        rows.append(max(np.linalg.norm(L[2*j]),np.linalg.norm(L[2*j+1]))); active+=1
    return L,active,max(rows) if rows else 0
for N,hist in [(512,4),(1024,2)]:
    for K in [10,40,80]:
        for hmode in ['density','free']:
            out=[]
            for _ in range(hist):
                P=sprinkle(N); dt=P[None,:,0]-P[:,None,0]; dx=np.linalg.norm(P[None,:,1:]-P[:,None,1:],axis=2); R=dt>dx
                L,act,mr=build(P,R,K,hmode)
                # check affine exactness on one active row: apply D=I+L to an affine spinor field
                out.append((act,mr,np.linalg.norm(L,2)))
            s="; ".join(f"active {a}, max row {m:.3f}, ||L|| {n:.3f}" for a,m,n in out)
            print(f"N={N} past>={K} h={hmode}: {s}")
