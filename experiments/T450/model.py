"""Three-channel Ramsey system with an explicit mechanical recoil oscillator."""
import math
import numpy as np
from scipy.linalg import expm
TITLE={'T450':'A closed recoil loop rotates a three-channel matter clock','G513':'A zero-mean source still excites a mechanical sideband','T451':'An unread parity meter spoils a mechanical recoil echo','G514':'Joint flavor and one-phonon tags after a quadrature-split impulse','T452':'Thermal recoil changes a clock at fixed displacement history'}
DETAIL={'T450':'Drive an orientation-controlled rectangle in pointer phase space, returning each branch to zero net displacement. Read a complex Fourier-channel flavor tag. The rival keeps only each final displacement and erases the ordered geometric phase.',
'G513':'Apply a branch-resolved impulse followed by a common quadrature offset. Count a single mechanical quantum independent of flavor. The rival replaces all branch impulses with their source-weighted mean. Its vacuum, common-drive and definite-branch calibrations coincide.',
'T451':'At the midpoint of an aligned impulse and its inverse, insert a mechanical parity meter without retaining its outcome. Read return to the initial flavor superposition. The rival treats the unread meter as idle.',
'G514':'Program two non-collinear mass-channel impulses and add a common analysis displacement. Count joint one-phonon and Fourier-flavor positives per return. The rival multiplies the separately correct marginals. At zero coupling the preparation factorizes.',
'T452':'Prepare a thermal recoil oscillator at independently varied mean occupancy before an open conditional displacement pair. Read a real superposition flavor tag. The rival books the thermal energy in an inactive spectator and uses a cold recoil mode. Both fit vacuum calibration.'}
CAL="Single-mode vacuum kick with known sign and quadrature fixes |alpha|=0.5 from P0=exp(-0.25), and an externally supplied phase reference chooses the positive branch. Zero-drive pure-flavor and one-phonon calibrations fix detector bases. Thermal mean occupancy is a specified independently calibrated preparation."
ASSUME="Three coherent internal channels, prescribed conditional force, one harmonic mode, bosonic commutator, canonical displacement with phase fixed in radians, ℏ=1, external pulse order, phase reference, analyzer basis and Born detection. No macroscopic ruler, autonomous emission time, gravitation, continuum strong source or Standard Model weak vertex is generated. This is an engineered mechanical analogue."
METHOD="Closed-form forecasts compose Weyl displacements and coherent-state overlaps, using a thermal characteristic function where needed. The benchmark constructs creation and annihilation matrices in independent 22- and 40-state oscillator truncations, exponentiates each kick on every branch, and traces the joint material state or the requested one-phonon projector. The thermal mean is 0–0.72, so the highest occupations have exponentially small weights."
SOURCE="https://www.nist.gov/publications/experimental-demonstration-robust-high-fidelity-geometric-two-ion-qubit-phase-gate"
Q=np.array([-1.,0.,1.])
WEIGHTS=np.array([.25,.50,.25])
AMP=np.sqrt(WEIGHTS)
def fixtures(eid):
    return [dict(k=i,x=x,turn=sgn,theta=th,temperature=n) for i,(x,sgn,th,n) in enumerate([(0,1,0,0),(.32,1,.15,.18),(.58,-1,.44,.33),(.91,1,.81,.55),(1.13,-1,1.12,.72),(.84,-1,-.57,.24),(1.28,1,-.38,.65),(.69,1,1.51,.4)])]
def setup(eid,r):
    x,s,t=r['x'],r['turn'],r['theta']; n=r['temperature'] if eid=='T452' else 0.
    fourier=np.exp(2j*math.pi*np.arange(3)/3)/math.sqrt(3)
    sensor=(fourier if eid in ('T450','G514') else AMP)
    def seq(q):
        if eid=='T450':
            a=q*x; b=1j*s*.84
            return [a,b,-a,-b]
        if eid=='G513':return [q*x,.27j*np.exp(1j*t)]
        if eid=='T451':return [q*x,-q*x]
        if eid=='G514':return [q*x,.4j*q*x*np.exp(1j*t),.32*np.exp(-1j*t)]
        return [q*x,.34j*q*np.exp(1j*t)]
    return [seq(q) for q in Q],sensor,n
def analytic(eid,r,rival=False):
    seq,sensor,n=setup(eid,r);ks=AMP*sensor.conj()
    if eid=='G513' and rival:
        a=sum(w*sum(s) for w,s in zip(WEIGHTS,seq))
        return abs(a)**2*math.exp(-abs(a)**2)
    def branch(kicks,parity):
        a=0j; angle=0.
        for j,z in enumerate(kicks):
            if parity and j==1:a=-a
            angle+=np.imag(z*a.conjugate());a+=z
        if rival and eid=='T450':angle=0.
        return a,np.exp(1j*angle)
    result=[]
    for parity in ([False,True] if eid=='T451' and not rival else [False]):
        ac=[branch(z,parity) for z in seq];a,f=map(np.array,zip(*ac))
        thermal=0. if rival and eid=='T452' else n
        d=a[:,None]-a[None,:]
        overlap=np.exp(-(.5+thermal)*abs(d)**2+1j*np.imag(a[:,None]*a[None,:].conjugate()))
        coef=ks*f
        flavor=float(np.real(np.sum(coef[:,None]*coef[None,:].conjugate()*overlap)))
        p1=a*np.exp(-abs(a)**2/2)
        mechanical=float(np.dot(WEIGHTS,abs(p1)**2))
        if eid=='G513':read=mechanical
        elif eid=='G514':read=flavor*mechanical if rival else abs(np.dot(coef,p1))**2
        else:read=flavor
        result.append(read)
    return float(np.mean(result))
def reduced(eid,r,rival=False):return analytic(eid,r,rival)
def records(eid,r,fineness=4096):
    ncut=22 if fineness==1024 else 40
    amplitudes,sensor,n=setup(eid,r)
    down=np.diag(np.sqrt(np.arange(1,ncut)),1)
    sign=np.diag((-1.)**np.arange(ncut))
    weights=(n/(1+n))**np.arange(ncut) if n else np.r_[1.,np.zeros(ncut-1)]
    weights/=np.sum(weights)
    reads=[]
    for parity in ([False,True] if eid=='T451' else [False]):
        mats=[]
        for seq in amplitudes:
            u=np.eye(ncut,dtype=complex)
            for j,alpha in enumerate(seq):
                if parity and j==1:u=sign@u
                u=expm(alpha*down.T-complex(alpha).conjugate()*down)@u
            mats.append(u)
        post=sum(c*s.conjugate()*m for c,s,m in zip(AMP,sensor,mats))
        if eid=='G514': read=np.dot(abs(post[1])**2,weights)
        elif eid=='G513':read=sum(w*np.dot(abs(m[1])**2,weights) for w,m in zip(WEIGHTS,mats))
        else:read=np.dot(np.sum(abs(post)**2,axis=0),weights)
        reads.append(float(read))
    return [(sum(reads)/len(reads),1.)]
