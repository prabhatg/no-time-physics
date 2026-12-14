"""Agent B independent checks of LAW-0142 (PR #317).
Built from the block rules stated in gravity.md and matter.md, in my own orthonormal basis:
 photon a_k (3), traceless symmetric h with norm tr(h^2)/2 (5), optional scalar chi (1).
 1) M^2 = (2/3) tr(T^2) I for random T; branch counts 8 / 2 / 3 / 5 at T = diag(1,2,-3).
 2) General coefficients (c1,c2,c5): two branches iff 2c2=-c1 and 12c5^2=c1^2.
 3) Conversion: small-angle 1:1:4 for ANY coefficients; at finite angle only for the susy values.
 4) Sign structure: shifts +-tau, so half the modes lie outside the background cone for either sign of alpha.
 5) Spin-3/2 quadrupole squares to a multiple of I; spin content of 3/2 x j.
 6) 4D analogue: SO(2)-equivariant maps linear in a helicity-2 tide. Photon-graviton block forced to zero;
    graviton + two scalars admits exactly two branches.
"""
import numpy as np, itertools
rng=np.random.default_rng(7)
eps=np.zeros((3,3,3))
for i,j,k in itertools.permutations(range(3)):
    eps[i,j,k]=np.linalg.det(np.eye(3)[[i,j,k]])
# orthonormal basis of traceless symmetric 3x3 under <h,g>=tr(hg)/2
Hb=[]
for (i,j) in [(0,1),(0,2),(1,2)]:
    E=np.zeros((3,3));E[i,j]=E[j,i]=1;Hb.append(E)        # tr(E^2)/2=1
Hb.append(np.diag([1,-1,0.]));Hb.append(np.diag([1,1,-2.])/np.sqrt(3))
for A in Hb: assert abs(np.trace(A@A)/2-1)<1e-12
def tl(X): return X-np.eye(3)*np.trace(X)/3
def M(T,c1=1.,c2=-.5,c5=1/(2*np.sqrt(3))):
    # stated maps with general coefficients, common factor 4 removed:
    # photon diag -2 c2 T ; graviton block c1 [Th+hT]_0 ; mixing (Xh)_k = -2 c5 eps^{ijk} T_ir h_jr
    m=np.zeros((8,8))
    m[:3,:3]=-2*c2*T
    for b,Hc in enumerate(Hb):
        Lh=c1*tl(T@Hc+Hc@T)
        for a,Ha in enumerate(Hb): m[3+a,3+b]=np.trace(Ha@Lh)/2
        Xh=-2*c5*np.einsum('ijk,ir,jr->k',eps,T,Hc)
        m[:3,3+b]=Xh;m[3+b,:3]=Xh
    return m
def rT():
    A=rng.normal(size=(3,3));A=A+A.T;return tl(A)
def distinct(ev,tol=1e-9):
    ev=np.sort(ev);out=[ev[0]]
    for x in ev[1:]:
        if x-out[-1]>tol:out.append(x)
    return out
print('1) max |M^2-(2/3)trT^2 I| over 200 random T:',max(np.abs(M(T)@M(T)-(2/3)*np.trace(T@T)*np.eye(8)).max() for T in [rT() for _ in range(200)]))
T=np.diag([1.,2,-3])
print('   T=(1,2,-3) distinct shifts, mixing off:',len(distinct(np.linalg.eigvalsh(M(T,c5=0)))),' full:',len(distinct(np.linalg.eigvalsh(M(T)))))
def addscalar(m,T,gam):
    v=np.array([0,0,0]+[-np.trace(T@H) for H in Hb])*gam
    n=np.zeros((9,9));n[:8,:8]=m;n[:8,8]=v;n[8,:8]=v;return n
print('   + free scalar:',len(distinct(np.linalg.eigvalsh(addscalar(M(T),T,0)))),' + scalar with GB coupling gamma=0.7:',len(distinct(np.linalg.eigvalsh(addscalar(M(T),T,.7)))))
# 2) inverse test
def two(c1,c2,c5):
    return all(len(distinct(np.linalg.eigvalsh(M(T,c1,c2,c5))))<=2 for T in [rT() for _ in range(20)])
print('2) two branches at (1,-1/2,1/(2sqrt3)):',two(1,-.5,1/(2*np.sqrt(3))),' at (1,-1/2,0.3):',two(1,-.5,.3),' at (1,-0.4,1/(2sqrt3)):',two(1,-.4,1/(2*np.sqrt(3))))
# 3) conversion
from scipy.linalg import expm
def conv(T,theta,c=(1,-.5,1/(2*np.sqrt(3)))):
    m=M(T,*c);tau=np.sqrt(2*np.trace(T@T)/3);U=expm(-1j*theta*m/tau)
    return [np.sum(abs(U[3:,k])**2) for k in range(3)]
T=np.diag([1.,-1,0])
for c in [(1,-.5,1/(2*np.sqrt(3))),(1,.3,.2),(2,-1.7,.05)]:
    s=conv(T,1e-3,c);f=conv(T,1.0,c)
    print('3) coeffs',np.round(c,4),' small-angle ratio',np.round(np.array(s)/s[0],6),' angle 1 ratio',np.round(np.array(f)/f[0],4))
print('   susy weights at theta=1 / sin^2(1):',np.round(np.array(conv(T,1.0))/np.sin(1)**2,6))
# 4) signs
ev=distinct(np.linalg.eigvalsh(M(np.diag([1.,2,-3]))))
print('4) shifts in units of tau:',np.round(np.array(ev)/np.sqrt(2*14/3),6),'-> one branch advanced for either sign of alpha')
# 5) spin 3/2 quadrupoles
j=1.5;mvals=np.arange(j,-j-1,-1);d=len(mvals)
Jp=np.zeros((d,d))
for a in range(1,d): Jp[a-1,a]=np.sqrt(j*(j+1)-mvals[a]*(mvals[a]+1))
Jx=(Jp+Jp.T)/2;Jy=(Jp-Jp.T)/(2j);Jz=np.diag(mvals);J=[Jx,Jy,Jz]
def Q(T): return sum(T[a,b]*(J[a]@J[b]) for a in range(3) for b in range(3))
print('5) max |Q(T)^2 - c tr(T^2) I| / |T|^2 over random T:',max(np.abs((lambda q:q-q[0,0]*np.eye(4))(Q(T)@Q(T))).max()/np.trace(T@T) for T in [rT() for _ in range(50)]),
      ' ratio Q^2/trT^2 =',np.round((Q(np.diag([1.,-1,0]))@Q(np.diag([1.,-1,0])))[0,0]/2,6))
for jj in (0.5,1.5,2.5):
    print('   spin 3/2 x',jj,'->',[abs(1.5-jj)+k for k in range(int(min(1.5,jj)*2)+1)])
# 6) 4D: transverse SO(2). Tide T=(Tp,Tc) has helicity 2. Find all equivariant symmetric M linear in T.
def R2(phi,h):  # real 2x2 rotation by h*phi
    c,s=np.cos(h*phi),np.sin(h*phi);return np.array([[c,-s],[s,c]])
def equivariant(blocks):
    # blocks: list of helicities h>0 (2-dim real) or 0 (1-dim real scalar)
    dims=[2 if h else 1 for h in blocks];n=sum(dims)
    def RV(phi):
        out=np.zeros((n,n));o=0
        for h,dd in zip(blocks,dims):
            out[o:o+dd,o:o+dd]=R2(phi,h) if dd==2 else 1;o+=dd
        return out
    # unknowns: symmetric M1, M2 (coefficients of Tp, Tc)
    iu=np.triu_indices(n);nv=len(iu[0])
    def build(x):
        Ms=[]
        for k in range(2):
            A=np.zeros((n,n));A[iu]=x[k*nv:(k+1)*nv];A=A+A.T-np.diag(np.diag(A));Ms.append(A)
        return Ms
    rows=[]
    for phi in rng.uniform(0,2*np.pi,6):
        for k in range(2):
            cols=[]
            for e in np.eye(2*nv):
                Ms=build(e);t=np.eye(2)[k];tr=R2(phi,2)@t
                lhs=RV(phi)@(t[0]*Ms[0]+t[1]*Ms[1])@RV(phi).T
                rhs=tr[0]*Ms[0]+tr[1]*Ms[1]
                cols.append((lhs-rhs).ravel())
            rows.append(np.array(cols).T)
    A=np.vstack(rows);u,s,vt=np.linalg.svd(A);null=vt[s.size-(s<1e-9).sum():] if (s<1e-9).any() else np.zeros((0,2*nv))
    null=vt[np.sum(s>1e-9):]
    return [build(x) for x in null],n,dims
for name,blocks in [('photon+graviton',[1,2]),('graviton+one scalar',[2,0]),('graviton+two scalars',[2,0,0])]:
    sols,n,dims=equivariant(blocks)
    print('6) 4D',name,': equivariant maps',len(sols))
    if name=='photon+graviton':
        print('   max |photon-graviton block| over all solutions:',max(abs(Ms[k][:2,2:]).max() for Ms in sols for k in range(2)))
    if sols:
        x=rng.normal(size=len(sols))
        for trial in range(3):
            if name=='graviton+two scalars':
                # pick the combination that couples the graviton to both scalars equally (axion-dilaton)
                pass
        Ms=[sum(c*S[k] for c,S in zip(x,sols)) for k in range(2)]
        t=rng.normal(size=2);m=t[0]*Ms[0]+t[1]*Ms[1]
        print('   random equivariant M: distinct shifts',len(distinct(np.linalg.eigvalsh(m),1e-7)))
# explicit axion-dilaton example: graviton (h+,hx) coupled to (phi, a) with B = c[[Tp,Tc],[Tc,-Tp]]
for t in rng.normal(size=(3,2)):
    B=np.array([[t[0],t[1]],[t[1],-t[0]]]);m=np.block([[np.zeros((2,2)),B],[B.T,np.zeros((2,2))]])
    sols,n,dims=equivariant([2,0,0])
print('   explicit graviton+dilaton+axion M: M^2 - |T|^2 I max',max(np.abs((lambda B:np.block([[np.zeros((2,2)),B],[B.T,np.zeros((2,2))]]))(np.array([[a,b],[b,-a]]))@(lambda B:np.block([[np.zeros((2,2)),B],[B.T,np.zeros((2,2))]]))(np.array([[a,b],[b,-a]]))-(a*a+b*b)*np.eye(4)).max() for a,b in rng.normal(size=(20,2))))
def isequiv(fun,blocks):
    dims=[2 if h else 1 for h in blocks];n=sum(dims)
    def RV(phi):
        out=np.zeros((n,n));o=0
        for h,dd in zip(blocks,dims):
            out[o:o+dd,o:o+dd]=R2(phi,h) if dd==2 else 1;o+=dd
        return out
    err=0
    for phi in rng.uniform(0,6,5):
        t=rng.normal(size=2);err=max(err,np.abs(RV(phi)@fun(t)@RV(phi).T-fun(R2(phi,2)@t)).max())
    return err
fun=lambda t:np.block([[np.zeros((2,2)),np.array([[t[0],t[1]],[t[1],-t[0]]])],[np.array([[t[0],t[1]],[t[1],-t[0]]]).T,np.zeros((2,2))]])
print('   that M is SO(2)-equivariant, error',isequiv(fun,[2,0,0]),'; shifts +-|T|, each twofold')
