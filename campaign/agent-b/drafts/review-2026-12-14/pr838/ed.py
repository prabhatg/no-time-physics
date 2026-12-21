# Agent B independent check for LAW-0396: exact Heisenberg / J1-J2 ring ground states.
# (1) Bisognano-Wichmann fit of the exact target state (what the ions tried to prepare).
# (2) Qi-Ranard covariance null space: does one vacuum fix the local Hamiltonian?
import sys, numpy as np, scipy.sparse.linalg as sla, scipy.linalg as la
N=int(sys.argv[1]); J2=float(sys.argv[2]); OPEN=len(sys.argv)>3 and sys.argv[3]=='open'
D=1<<N; s=np.arange(D,dtype=np.int64)
bits=[(s>>i)&1 for i in range(N)]
def SS(i,j,v):
    bi,bj=bits[i],bits[j]; same=(bi==bj)
    return np.where(same,0.25,-0.25)*v+np.where(same,0.0,0.5)*v[s^((1<<i)|(1<<j))]
def ham(v):
    out=np.zeros_like(v)
    for i in range(N):
        if not (OPEN and i+1>=N): out+=SS(i,(i+1)%N,v)
        if J2 and not (OPEN and i+2>=N): out+=J2*SS(i,(i+2)%N,v)
    return out
# start in Sz=0 sector
pop=sum(bits); v0=np.where(pop==N//2,1.0,0.0)*np.random.default_rng(1).standard_normal(D)
A=sla.LinearOperator((D,D),matvec=ham,dtype=float)
w,V=sla.eigsh(A,k=1,which='SA',v0=v0,tol=1e-12)
psi=V[:,0]; print("N",N,"J2",J2,"open" if OPEN else "ring","E0/N %.10f"%(w[0]/N))
if OPEN: names=[]
# (2) covariance matrix of candidate translation-invariant terms
def tsum(f):
    out=np.zeros_like(psi)
    for j in range(N): out+=f(j,psi)
    return out
ops={
 'h1':lambda j,v:SS(j,(j+1)%N,v),
 'h2':lambda j,v:SS(j,(j+2)%N,v),
 'h3':lambda j,v:SS(j,(j+3)%N,v),
 'P0':lambda j,v:SS(j,(j+1)%N,SS((j+2)%N,(j+3)%N,v)),
 'P1':lambda j,v:SS(j,(j+2)%N,SS((j+1)%N,(j+3)%N,v)),
 'P2':lambda j,v:SS((j+1)%N,(j+2)%N,SS(j,(j+3)%N,v)),
}
names=list(ops) if not OPEN else []
if names:
  Ov=[tsum(ops[k]) for k in names]
  mean=np.array([psi@o for o in Ov]); G=np.array([[a@b for b in Ov] for a in Ov])
  M=(G+G.T)/2-np.outer(mean,mean)
  ev,evec=np.linalg.eigh(M/N)
  print("covariance eigenvalues per site:"," ".join("%.3e"%e for e in ev))
  for r in range(2):
    c=evec[:,r]; c=c/c[0]
    print("null vector %d (h1=1):"%r," ".join("%s %.5f"%(n,x) for n,x in zip(names,c)))
# (1) BW fit for contiguous intervals
v=np.pi/2*(1.0 if J2==0 else np.nan)   # des Cloizeaux-Pearson velocity, Heisenberg only
for L in (4,6,8,10):
    if L>N//2 and not OPEN: continue
    if OPEN and L>N-6: continue
    a0=(N-L)//2 if OPEN else 0
    m=psi.reshape(1<<(N-L-a0),1<<L,1<<a0)   # sites a0..a0+L-1 in the middle bits
    rho=np.einsum('ajb,akb->jk',m,m)
    # bond operators on L sites
    dL=1<<L; t=np.arange(dL)
    def bondmat(i):
        bi=(t>>i)&1; bj=(t>>(i+1))&1; same=bi==bj
        Mb=np.diag(np.where(same,0.25,-0.25)); fl=t^((1<<i)|(1<<(i+1)))
        Mb[t[~same],fl[~same]]+=0.5
        return Mb
    Bs=[bondmat(i) for i in range(L-1)]
    target=np.array([np.trace(rho@b) for b in Bs])
    beta=np.full(L-1,2.0)
    for it in range(60):
        Hm=sum(b*x for b,x in zip(Bs,beta)); e,U=la.eigh(Hm); p=np.exp(-(e-e.min())); p/=p.sum()
        Bd=[U.T@b@U for b in Bs]; mu=np.array([np.sum(p*np.diag(b)) for b in Bd])
        # exact Hessian (Kubo-Mori) approximated by covariance in eigenbasis with divided differences
        de=e[:,None]-e[None,:]; pe=p[:,None]; pf=p[None,:]
        with np.errstate(divide='ignore',invalid='ignore'):
            K=np.where(np.abs(de)>1e-12,(pf-pe)/de,pe)
        Hs=np.array([[np.sum(a*b.T*K) for b in Bd] for a in Bd])-np.outer(mu,mu)
        g=target-mu   # dD/dbeta = <B>_rho - <B>_sigma
        step=np.linalg.solve(Hs,g)
        lam=1.0
        while np.max(np.abs(lam*step))>1.0: lam/=2
        beta=beta-lam*step   # Newton on D(rho||sigma_beta)
        if np.max(np.abs(g))<1e-11: break
    # verify sign: D should be decreasing; compute D
    Hm=sum(b*x for b,x in zip(Bs,beta)); e,U=la.eigh(Hm); lz=np.log(np.sum(np.exp(-(e-e.min()))))-e.min()
    er=np.clip(la.eigvalsh(rho),1e-300,None); Drel=np.sum(er*np.log(er))+np.sum(beta*target)+lz
    j=np.arange(1,L)
    xline=(2/np.pi)*j*(L-j)/L
    xring=(2/np.pi)*(N/np.pi)*np.sin(np.pi*j/N)*np.sin(np.pi*(L-j)/N)/np.sin(np.pi*L/N)
    y=beta  # J=1
    th_line=(xline@y)/(xline@xline); th_ring=(xring@y)/(xring@xring)
    print("L %d iters %d maxgrad %.1e D %.5f beta %s theta_line %.4f theta_ring %.4f center/ideal_ring %.4f"%(
        L,it,np.max(np.abs(g)),Drel," ".join("%.4f"%b for b in beta),th_line,th_ring,y[L//2-1]/(2*np.pi*xring[L//2-1])))
