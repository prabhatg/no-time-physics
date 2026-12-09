"""Hidden apparatus, with complex amplitudes, explicit measurement operators and terminal Born readout."""
import numpy as np
from scipy.linalg import expm
import math

I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1.,-1.])
PAULI={'X':X,'Y':Y,'Z':Z}

def apparatus(kind,case,source,cal,refined=False):
    if kind.startswith('dimer_'): return observed_dimer(kind,case,source,cal,refined)[0]
    if kind.startswith('marker_'): return observed_marker(kind,case,source,refined)
    x,y,z=source
    rho=np.array([[(1+z)/2,(x-1j*y)/2],[(x+1j*y)/2,(1-z)/2]],complex)
    if np.linalg.eigvalsh(rho).min() < -1e-12: raise ValueError('Nonphysical preparation')
    # Bench supply known to the hidden evaluator. Forecast uses the one-contact count standard.
    def contact(g):
        axis,area=g
        H=PAULI[axis] * area*(0.37 if axis!='Z' else 0.53)
        if refined:
            w,v=np.linalg.eigh(H)
            return (v*np.exp(-1j*w))@v.conj().T
        return expm(-1j*H)
    if kind in ('ramsey','order','fullramsey'):
        rho=np.kron(np.ones((2,2))/2,rho)
        for g in case['contacts']:
            u=contact(g)
            gate=np.block([[I,0*I],[0*I,u]])
            rho=gate@rho@gate.conj().T
        return np.trace(np.kron(Y,I)@rho).real.item()
    for j,g in enumerate(case['contacts'],1):
        u=contact(g);rho=u@rho@u.conj().T
        if kind=='tag' and j==case['tag_after']:
            eta=case['tag_strength'];rw=np.zeros((2,2),complex)
            for sign in (-1,1):
                m=np.diag(np.sqrt((1+sign*eta*np.array([1,-1]))/2))
                rw+=m@rho@m.conj().T
            rho=rw
    return rho[0,0].real.item()

def observed_marker(kind,case,source,refined):
    """Branch 0 leaves the marker alone; branch 1 applies all the signed contacts."""
    z=source[2]
    rho=np.kron(np.ones((2,2))/2,np.diag([(1+z)/2,(1-z)/2]))
    for axis,area in case['contacts']:
        H=PAULI[axis]*area*(.53 if axis=='Z' else .37)
        Hfull=np.block([[0*I,0*I],[0*I,H]])
        if refined:
            w,v=np.linalg.eigh(Hfull);U=(v*np.exp(-1j*w))@v.conj().T
        else:
            U=expm(-1j*Hfull)
        rho=U@rho@U.conj().T
    if kind=='marker_echo':O=np.kron(X,I)
    if kind=='marker_phase':O=np.kron(Y,I)
    if kind=='marker_joint':O=np.kron((I+X)/2,(I+PAULI[case['marker_analyzer']])/2)
    if kind=='marker_energy':O=np.kron(I,np.diag([0,1.7]))
    return np.trace(O@rho).real.item()

def observed_dimer(kind,c,source,cal,refined):
    """Fermionic exact diagonalization; independent position servo and charge-trigger event."""
    from scipy.optimize import brentq
    U=c['U'];L0,k,alpha,t0=source
    two=[q for q in range(16) if q.bit_count()==2]
    K=np.zeros((6,6))
    for j,bits in enumerate(two):
        for src,dst in ((0,2),(2,0),(1,3),(3,1)):
            if not bits>>src&1 or bits>>dst&1: continue
            removed=bits^(1<<src);added=removed|(1<<dst)
            sign=(-1)**((bits&((1<<src)-1)).bit_count()+(removed&((1<<dst)-1)).bit_count())
            K[two.index(added),j]=-sign
    D=np.diag([int((b&3)==3)+int((b&12)==12) for b in two])
    def H(x):return (t0-alpha*x)*K + U*D
    def matter_force(x):
        if c['state']!='singlet':return 0.
        if refined:
            h=1e-5
            return (np.linalg.eigvalsh(H(x+h))[0]-np.linalg.eigvalsh(H(x-h))[0])/(2*h)
        _,v=np.linalg.eigh(H(x));return float(-alpha*v[:,0]@K@v[:,0])
    def equilibrium(f):
        return brentq(lambda x:k*x+matter_force(x)-f,-2.7,2.7,xtol=1e-12)
    x=c['clamp_extension'] if kind in ('dimer_clock','dimer_quench') else equilibrium(c['load'])
    t=t0-alpha*x
    h1=np.array([[0,-t],[-t,0]]); e1,v1=np.linalg.eigh(h1)
    def amplitude(u):
        if refined:return expm(-1j*h1*u)[0,0].real
        return ((v1[0,:]**2)@np.exp(-1j*e1*u)).real
    # Positive first amplitude zero; step bound below 1/4 of the shortest period on registered cases.
    hi=.125
    while amplitude(hi)>0:
        hi+=.125
        if hi>250:raise ValueError('charge trigger failed')
    trigger=brentq(amplitude,hi-.125,hi,xtol=1e-12)
    eig,vec=np.linalg.eigh(H(x));J=-float(eig[0]);aux={'marked_span':L0+x,'charge_trigger_parameter':trigger,'exchange_gap':J,'bond_hopping':t}
    if kind in ('dimer_span','dimer_scale'):return L0+x,aux
    if kind=='dimer_compliance':
        delta=cal['dither']
        return (equilibrium(c['load']+delta)-equilibrium(c['load']-delta))/(2*delta),aux
    init=np.linalg.eigh(H(c['initial_clamp']))[1][:,0] if kind=='dimer_quench' else vec[:,0]
    triplet=np.zeros(6);triplet[two.index(5)]=1
    psi=(init+triplet)/math.sqrt(2)
    psi=(vec*np.exp(-1j*eig*trigger))@vec.conj().T@psi if refined else expm(-1j*H(x)*trigger)@psi
    obs=-1j*np.outer(triplet,init)+1j*np.outer(init,triplet)
    return (psi.conj()@obs@psi).real.item(),aux
