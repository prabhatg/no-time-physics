"""Shared local instrument operators. Basis of internal spaces is recorded in protocol.md."""
import numpy as np
from functools import lru_cache
from itertools import product

I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1.,-1.]).astype(complex)
UP=np.array([1.,0.],complex)
PLUS=np.ones(2,complex)/np.sqrt(2)
SWAP=np.eye(4,dtype=complex)[[0,2,1,3]]
SING=np.array([0.,1.,-1.,0.],complex)/np.sqrt(2)
PLUSOP=X+1j*Y
PPLUS=np.outer(PLUS,PLUS.conj())
def rot(axis,angle):
    return np.cos(angle/2)*I-1j*np.sin(angle/2)*axis
def frame(x,change):
    return rot(Y,.23+.27*x)@rot(Z,-.11*x) if change else I
def init(exp,n,gauge=False):
    if exp in ('T135','T136'):return np.kron(PLUS,UP)
    if exp=='G199':return np.kron(SING,frame(n//2,gauge)@UP)
    return UP.copy() if exp=='G200' else np.ones(1,complex)
def variants(exp):
    return {'T135':['ratio','susceptible'],'T136':['clear','marked'],
            'G198':['spread','sharp'],'G199':['active','decoupled'],
            'G200':['slabs','vacuum']}[exp]
def scalar_flux(e):return (int(e)+2)%5-2
def scatter(x,n,theta):
    if x in (0,n//2):
        return np.eye(3,dtype=complex)+np.ones((3,3))*np.expm1(1j*theta)/3
    return X
def field_initial(exp,variant):
    if exp=='G198' and variant=='sharp':return {0:1.}
    return {w:1/np.sqrt(5) for w in range(5)}
@lru_cache(maxsize=12000)
def local(exp,n,x,s,e0,e1,theta,kappa,variant,gauge=False):
    """Outward hop from x; e0,e1 are centered pre/post electric link values."""
    y=(x+s)%n;edge=x if s==1 else y
    field=np.exp(-.5j*kappa*(e0*e0+e1*e1))
    exposure=.23*theta*(1+.35*abs(e1))
    d=np.diag([1,np.exp(1j*exposure)])
    if exp=='T135':
        scale=1+.36*(variant=='susceptible' and edge==0)
        U=np.kron(d,rot(X,2*scale*exposure))
    elif exp=='T136':
        U=np.kron(d,X if variant=='marked' and edge==n-1 else I)
    elif exp=='G198':U=np.ones((1,1),complex)
    elif exp=='G199':
        rx,rz=rot(X,.88*theta),rot(Z,.73*theta)
        L=(rx,rz,rx.conj().T,rz.conj().T)[edge] if edge<4 else I
        if s==-1:L=L.conj().T
        L=frame(y,gauge)@L@frame(x,gauge).conj().T
        delta=.49*theta if variant=='active' and x==n//2 else 0.
        M=np.cos(delta)*np.eye(4)-1j*np.sin(delta)*SWAP
        U=np.kron(I,np.kron(L,I)@M)
    else:
        # Neutral internal flavour experiences the carrier's locally chosen slab.
        alpha=.41*theta
        vac=rot(.78*X+np.sqrt(1-.78**2)*Z,alpha)
        matter=.47*theta*(1+abs(e1)) if variant=='slabs' and edge%2==0 else 0.
        U=rot(Z,matter)@vac
        # Distinguishable absorption records on this edge in the ±X mass modes.
        P=(I+X)/2;Q=I-P
        root1,root2=np.exp(-.5*np.array([.035,.14]))
        sinks=[np.sqrt(1-root1**2)*P@U,np.sqrt(1-root2**2)*Q@U]
        return field*(root1*P+root2*Q)@U, sinks
    return field*U, []
def measure(exp,port,rho,flux_moment,n,gauge=False):
    tr=lambda A: np.trace(A@rho)
    p=float(np.trace(rho).real)
    if exp=='T135':
        a=tr(np.kron(PLUSOP,I));b=tr(np.kron(I,Z-1j*Y))
        exch=tr(np.kron(PLUSOP.conj().T,Z-1j*Y))
        return dict(A=a/p,B=b/p,exchange=exch/p)
    if exp=='T136':
        ans={'port_probability':p}
        for key,P in [('plus',PPLUS),('minus',I-PPLUS)]:
            pm=tr(np.kron(I,P)).real
            ans[key+'_mass']=pm
            if pm>=1e-9:ans[key+'_clock']=tr(np.kron(PLUSOP,P))/pm
        return ans
    if exp=='G198':return dict(delivered_charge=p,electric_energy_mass=flux_moment)
    if exp=='G199':
        basis=frame(n//2,gauge);P=basis@np.diag([0,1])@basis.conj().T
        ans=dict(yield_mass=p,impurity_flip_mass=tr(np.kron(np.eye(4),P)))
        if port=='home':ans['returned_singlet_mass']=tr(np.kron(np.outer(SING,SING.conj()),I))
        return ans
    return dict(survival_yield=p,converted_mass=rho[1,1].real,converted_fraction=rho[1,1].real/p)
