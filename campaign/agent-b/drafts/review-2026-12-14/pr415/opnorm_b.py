# Agent B: is ANY affine-exact retarded Weyl stencil a contraction on interior rows?
# LAW-0189 tested the minimum-Frobenius rows. Here the free nullspace of every row is optimized
# to minimise the operator norm (Schatten-2p descent), keeping affine exactness to machine precision.
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 7)
N=int(sys.argv[1]) if len(sys.argv)>1 else 256
def sprinkle(N):
    P=[]
    while len(P)<N:
        x=rng.uniform(-1,1,size=(4*N,4)); x[:,0]+=1
        ok=np.abs(x[:,0]-1)+np.linalg.norm(x[:,1:],axis=1)<1; P.extend(x[ok])
    return np.array(P[:N])
P=sprinkle(N); dt=P[None,:,0]-P[:,None,0]; dx=np.linalg.norm(P[None,:,1:]-P[:,None,1:],axis=2); R=dt>dx
h=(2*np.pi/3/N)**0.25; K=int(sys.argv[3]) if len(sys.argv)>3 else N//8
rows=[]   # (j, s, past, proj, list of particular vectors per component, targets per unit h)
for j in range(N):
    past=np.where(R[:,j])[0]
    if len(past)<K: continue
    A=np.c_[np.ones(len(past)),P[past]-P[j]]; G=np.linalg.inv(A.T@A); Pi=A@G@A.T
    T={0:(np.array([-1,h,0,0,h]),np.array([0,0,h,-1j*h,0])),1:(np.array([0,0,h,1j*h,0]),np.array([-1,h,0,0,-h]))}
    for s in (0,1):
        ell=[t@G@A.T for t in T[s]]
        rows.append([j,s,past,Pi,ell,A,T[s]])
def build():
    L=np.zeros((len(rows),2*N),complex)
    for r,(j,s,past,Pi,ell,A,T) in enumerate(rows):
        L[r,2*past]=ell[0]; L[r,2*past+1]=ell[1]
    return L
L=build(); s0=np.linalg.norm(L,2)
print(f"N={N} K={K} active events {len(rows)//2}; minimum-Frobenius stencil ||L|| = {s0:.4f}")
best=s0; eta=0.02; p=16
for it in range(1500):
    U,S,Vh=np.linalg.svd(L,full_matrices=False)
    w=(S/S[0])**(2*p-1); Gm=(U*w)@Vh
    for ri,r in enumerate(rows):
        j,s,past,Pi,ell,A,T=r
        for c in (0,1):
            g=Gm[ri,2*past+c]; g=g-Pi@g
            ell[c]=ell[c]-eta*g
    L=build(); sm=np.linalg.norm(L,2)
    if sm<best: best=sm
    if it%300==0: print(f"  iteration {it}: ||L|| = {sm:.4f}")
    if it in (600,1100): eta*=0.4
# verify affine exactness is untouched
err=max(np.abs(np.r_[r[4][0]@r[5]-r[6][0],r[4][1]@r[5]-r[6][1]]).max() for r in rows)
U,S,Vh=np.linalg.svd(L,full_matrices=False)
print(f"after optimisation: ||L|| = {S[0]:.4f} (best seen {best:.4f}); singular values above 1: {(S>1).sum()}; max affine residual {err:.1e}")
