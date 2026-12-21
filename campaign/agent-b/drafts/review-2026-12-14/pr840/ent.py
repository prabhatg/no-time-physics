# Agent B: (a) target entanglement entropy estimate from exact rings; (b) does the BW entanglement
# Hamiltonian pick the local energy density that LAW-0397's smoothed rival mimics?
import numpy as np, scipy.sparse.linalg as sla, scipy.linalg as la, os
N=20; D=1<<N; s=np.arange(D,dtype=np.int64); bits=[(s>>i)&1 for i in range(N)]
def SS(i,j,v):
    i%=N; j%=N; same=(bits[i]==bits[j])
    return np.where(same,0.25,-0.25)*v+np.where(same,0.0,0.5)*v[s^((1<<i)|(1<<j))]
f='/home/claude/scratch/b0397/psi20.npy'
if os.path.exists(f): psi=np.load(f)
else:
    ham=lambda v: sum(SS(i,i+1,v) for i in range(N))
    v0=np.where(sum(bits)==N//2,1.0,0.0)*np.random.default_rng(1).standard_normal(D)
    w,V=sla.eigsh(sla.LinearOperator((D,D),matvec=ham,dtype=float),k=1,which='SA',v0=v0,tol=1e-12)
    psi=V[:,0]; np.save(f,psi)
def rhoL(L):
    m=psi.reshape(1<<(N-L),1<<L); return m.T@m
print("(a) entanglement entropy of L contiguous sites, Heisenberg ring N=20")
Ls=np.arange(2,11); S=[]
for L in Ls:
    e=np.clip(la.eigvalsh(rhoL(L)),1e-300,None); S.append(-np.sum(e*np.log(e)))
S=np.array(S)
for L,x in zip(Ls,S): print("L %2d S %.5f"%(L,x))
X=np.log((N/np.pi)*np.sin(np.pi*Ls/N))
for name,sel in (("even L",Ls%2==0),("all L",Ls>0)):
    A=np.vstack([X[sel],np.ones(sel.sum())]).T; (c3,s0),*_=np.linalg.lstsq(A,S[sel],rcond=None)
    print("%s fit S=(c/3)ln chord + s0: c=%.4f s0=%.4f -> infinite chain S(12)=%.4f"%(name,3*c3,s0,c3*np.log(12)+s0))
A=np.vstack([X[Ls%2==0],np.ones((Ls%2==0).sum())]).T
s0c=np.mean(S[Ls%2==0]-X[Ls%2==0]/3); print("c fixed to 1: s0=%.4f -> S(12)=%.4f"%(s0c,np.log(12)/3+s0c))
print("(b) BW fit with true bond density h_b vs smoothed rival h'_b=3/4 h_b+1/8(h_{b-2}+h_{b+2})")
for L in (6,8,10):
    rho=rhoL(L); dL=1<<L; t=np.arange(dL)
    def bond(i):
        bi=(t>>i)&1; bj=(t>>(i+1))&1; same=bi==bj
        M=np.diag(np.where(same,0.25,-0.25)).astype(float); fl=t^((1<<i)|(1<<(i+1))); M[t[~same],fl[~same]]+=0.5; return M
    Bs=[bond(i) for i in range(L-1)]
    xb=np.arange(L-1)+1.0   # bond centre distance from left end (sites at 0.5..L-0.5)
    w=(N/np.pi)*np.sin(np.pi*xb/N)*np.sin(np.pi*(L-xb)/N)/np.sin(np.pi*L/N)
    # rival density: weight on bond c becomes 3/4 w_c + 1/8 (w_{c-2}+w_{c+2}), with w=0 outside (only terms inside A kept)
    wp=0.75*w.copy()
    for c in range(L-1):
        for d in (-2,2):
            if 0<=c+d<L-1: wp[c]+=w[c+d]/8   # h'_{c+d} contains h_c with weight 1/8
    er=np.clip(la.eigvalsh(rho),1e-300,None); negS=np.sum(er*np.log(er))
    tgt=np.array([np.trace(rho@b) for b in Bs])
    for name,ww in (("true ",w),("rival",wp)):
        K0=sum(b*x for b,x in zip(Bs,ww)); e,U=la.eigh(K0); k0=np.trace(rho@K0)
        def Dth(th):
            z=-th*e; m=z.max(); return negS+th*k0+m+np.log(np.sum(np.exp(z-m)))
        ths=np.linspace(0.5,4,3501); Dv=[Dth(x) for x in ths]; i=int(np.argmin(Dv))
        # refine
        a,b=ths[max(i-1,0)],ths[min(i+1,len(ths)-1)]
        for _ in range(60):
            m1,m2=a+(b-a)/3,b-(b-a)/3
            if Dth(m1)<Dth(m2): b=m2
            else: a=m1
        th=(a+b)/2
        print("L %2d %s best 2pi/v-scale %.5f (ideal %.5f)  D %.5f nats"%(L,name,th,2*np.pi/(np.pi/2),Dth(th)))
