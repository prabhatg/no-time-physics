"""Synthetic three-flavor coherent forward scattering, with independently metered interventions."""
import math
import numpy as np
from scipy.linalg import expm
TITLE={'T448':'Flavor-tag reciprocity under a complex mixing phase','G510':'Extrinsic order asymmetry from a three-layer matter wedge','T449':'Reciprocity of a phase-conjugated and reversed medium','G511':'A lossy tau-channel sheet inside a flavor clock','G512':'A controlled flavor-selective measurement changes phase-odd appearance'}
DETAIL={'T448':'Run both e→mu and mu→e in vacuum at a programmed complex phase. Score their signed difference. The rival uses the real mixing matrix with delta=0, consistent with the calibrated electron-disappearance fringe. Unlike two flavors, ordinary flavor tags may distinguish source/detector exchange.',
'G510':'Launch electron flavor through three unequal real-density layers at delta=0 and compare e→mu after reversal of the material order. The rival uses a uniform equal-column potential, predicting no difference. No intrinsic CP phase enters.',
'T449':'Compare e→mu through a prescribed stack with mu→e through its reversed copy with conjugated complex mixing phase. Score the ordinary appearance difference. The rival reverses the slab sequence but uses the same intrinsic phase for the second propagation. The transported states and read directions are independently changed.',
'G511':'Place a tau-selective absorber between two matter slabs. Count mu→e appearances per incident returned event, including absorbed states in the negative outcome. The rival moves the same filter to the detector end, where it cannot affect an electron tag. Single pure-tau filter calibrations agree.',
'G512':'Insert a partial unread mu-flavor measurement between matter slabs. Compare positive-delta versus negative-delta electron→tau appearance, at equal density. The rival treats the read-and-discard channel as idle. The observation is a signed CP-phase setting contrast in a supplied medium.'}
CAL="Prescribe illustrative mixing angles (0.62,0.31,0.79 radians) and measure two vacuum line spacings 0.48 and 1.39 rad/exposure relative to the lightest channel. The electron-disappearance calibration is exactly insensitive to the complex phase. One known electron forward-scattering shift at unit density fixes the material coefficient to 0.94."
ASSUME="Three orthogonal flavor and mass eigenstates, a synthetic unitary PMNS-form mixing matrix, line spacings, adjustable complex phase, external propagation exposures, ideal flavor preparation and charged-current-style tags. Synthetic inputs intentionally enhance resolved phase effects. In real neutrinos the intrinsic phase is a fixed parameter; conjugating it on demand is an analogue device. Matter density and layer order are prescribed, with ℏ=c=1. No independently calibrated distance, flight-time law, gravitational coupling, Standard Model production rates or measured parameters enter."
METHOD="The forecast composes spectral propagators and density-matrix channels. The independent benchmark constructs the three mixing rotations as separate factors, exponentiates each complex Hamiltonian by scaling and squaring, and propagates explicit Kraus branches as state vectors. No spatial or temporal integration mesh is used."
SOURCE="https://arxiv.org/abs/hep-ph/0105029"
def fixtures(eid):
    return [dict(index=i,x=x,phase=phase,density=d) for i,(x,phase,d) in enumerate([(0,0,0),(.9,.8,.7),(1.6,-1.2,1.15),(2.5,1.55,1.8),(3.4,-.95,.28),(4.2,1.2,1.4),(5.1,-1.48,.8),(5.8,1.57,2.1)])]
def mixing(delta,raw):
    a,b,c=.62,.31,.79
    if raw:
        def rotate(i,j,theta,phi=0):
            m=np.eye(3,dtype=complex);m[i,i]=m[j,j]=np.cos(theta)
            m[i,j]=np.sin(theta)*np.exp(-1j*phi);m[j,i]=-m[i,j].conj()
            return m
        return rotate(1,2,c)@rotate(0,2,b,delta)@rotate(0,1,a)
    sa,sb,sc=map(math.sin,(a,b,c));ca,cb,cc=map(math.cos,(a,b,c))
    z=np.exp(1j*delta)
    return np.array([[ca*cb,sa*cb,sb/z],[-sa*cc-ca*sc*sb*z,ca*cc-sa*sc*sb*z,sc*cb],[sa*sc-ca*cc*sb*z,-ca*sc-sa*cc*sb*z,cc*cb]])
def designs(eid,r,rival):
    x,d,ph=r['x'],r['density'],r['phase']
    if eid=='T448':
        return [(0,1,0 if rival else ph,[(0,x)],None),(1,0,0 if rival else ph,[(0,x)],None)]
    if eid=='G510':
        seq=[(.06,.43*x),(d,1.04*x),(2.1*d,.68*x)]
        if rival:seq=[(sum(v*t for v,t in seq)/(2.15*x) if x else 0,2.15*x)]
        return [(0,1,0,seq,None),(0,1,0,seq[::-1],None)]
    if eid=='T449':
        seq=[(.75*d,.73*x),(.1,.41*x),(1.5*d,.87*x)]
        return [(0,1,ph,seq,None),(1,0,ph if rival else -ph,seq[::-1],None)]
    if eid=='G511':
        seq=[(.26*d,.87*x),(1.1*d,1.15*x)]
        return [(1,0,ph,seq,('filter',2 if rival else 1,.22))]
    return [(0,2,delta,[(1.23*d,.92*x),(.32*d,1.18*x)],None if rival else ('dephase',1,.72)) for delta in [ph,-ph]]
def outcomes(eid,r,raw=False,rival=False):
    got=[]
    for src,dst,delta,seq,event in designs(eid,r,rival):
        u=mixing(delta,raw); h0=(u*np.array([0.,.48,1.39]))@u.conj().T
        ket=np.eye(3,dtype=complex)[:,src]
        branches=[ket];rho=np.outer(ket,ket.conj())
        for i,(n,t) in enumerate(seq,1):
            h=h0+np.diag([.94*n,0,0])
            if raw:
                op=expm(-1j*t*h);branches=[op@v for v in branches]
            else:
                val,vec=np.linalg.eigh(h);op=(vec*np.exp(-1j*val*t))@vec.conj().T;rho=op@rho@op.conj().T
            if event and event[1]==i:
                label,_,v=event
                if label=='filter':ks=[np.diag([1,1,math.sqrt(v)])]
                else:
                    p=np.diag([0,1,0]);ks=[math.sqrt(1-v)*np.eye(3),math.sqrt(v)*p,math.sqrt(v)*(np.eye(3)-p)]
                if raw:branches=[k@b for b in branches for k in ks]
                else:rho=sum(k@rho@k.conj().T for k in ks)
        prob=sum(abs(b[dst])**2 for b in branches) if raw else rho[dst,dst].real
        got.append(float(prob))
    return got
def reduced(eid,r,rival=False):
    p=outcomes(eid,r,rival=rival);return p[0] if len(p)==1 else p[0]-p[1]
def records(eid,r,fineness=0):return [(p,1) for p in outcomes(eid,r,raw=True)]

def absorption(r):
    src,_,delta,seq,event=designs('G511',r,False)[0]
    # Missing norm immediately after the independently specified tau sheet.
    n,t=seq[0]
    v=mixing(delta,True)
    h=(v*np.array([0.,.48,1.39]))@v.conj().T + np.diag([.94*n,0,0])
    pre=expm(-1j*t*h)@np.eye(3,dtype=complex)[:,src]
    return (1-event[2])*abs(pre[2])**2
