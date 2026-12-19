# Exploratory: does a matter effective action that depends on the full order induce Benincasa-Dowker-like terms?
# 2D orders from random permutations, fixed n. Matter: Johnston massive retarded propagator, Pauli-Jordan Delta=K-K^T.
# Gamma = 1/2 tr log(1 + mu * Delta^T Delta). Regress Gamma on interval abundances N0..N3 at fixed n.
import numpy as np, sys
rng=np.random.default_rng(1)
def order(n):
    u=rng.random(n);v=rng.random(n)
    C=((u[:,None]<u[None,:])&(v[:,None]<v[None,:])).astype(float)  # C[i,j]=1 if i<j causally
    return C
def abund(C):
    I=C@C  # number of elements strictly between
    N=[int(((C>0)&(I==k)).sum()) for k in range(4)]
    return N
def gamma(C,m2,mu):
    n=len(C);K=0.5*C@np.linalg.inv(np.eye(n)+0.5*m2*C)
    D=K-K.T
    s=np.linalg.svd(D,compute_uv=False)
    return 0.5*np.sum(np.log1p(mu*s**2))
n=int(sys.argv[1]) if len(sys.argv)>1 else 40
for m2 in [0.0,0.5]:
  for mu in [1.0]:
    X=[];y=[]
    for t in range(1500):
        C=order(n);X.append(abund(C));y.append(gamma(C,m2,mu))
    X=np.array(X,float);y=np.array(y)
    A=np.c_[np.ones(len(y)),X]
    coef,res,*_=np.linalg.lstsq(A,y,rcond=None)
    pred=A@coef;R2=1-((y-pred)**2).sum()/((y-y.mean())**2).sum()
    c=coef[1:]
    print(f"n={n} m2={m2} mu={mu}: R2={R2:.4f} coeffs N0..N3={np.round(c,5)} ratio to -N0 coeff: {np.round(c/(-c[0])*-2,3)} (BD 2D pattern -2,4,-2,0)")
    # also single-variable: correlation with BD action
    S=n-2*X[:,0]+4*X[:,1]-2*X[:,2]
    print("   corr(Gamma, S_BD)=",round(np.corrcoef(y,S)[0,1],4),"corr(Gamma,N0 links)=",round(np.corrcoef(y,X[:,0])[0,1],4))
