"""Open SU(3)-invariant quantum-link dimer, in the local color-singlet sector."""
import math
import numpy as np
from scipy.linalg import expm
N=3
J=.46
E=.85
C=4/3
TITLE={
'T445':'A transported color singlet revisits an electric-flux segment',
'G508':'Color occupation after a signed mass-bias quench',
'T446':'Hopping reversal leaves an unreversed electric clock',
'G509':'A flux-Casimir meter preserves coherence inside a degenerate multiplet',
'T447':'A material Ramsey ancilla reads conditional color-flux histories'}
DETAIL={
'T445':'Prepare no transfer at k=0, apply a transport pulse, switch hopping off during electric dwell, and recombine. Read P(k=0). Rival assigns additive flux cost k E C instead of reducing antisymmetric colors into conjugate representations.',
'G508':'Prepare k=1 and change the sign of a matter bias between unequal pulses. Read P(k=2). Rival extends the edge hopping 3J unchanged to the middle bond; singlet multiplicities instead give 4J there.',
'T446':'Prepare k=1 and apply an interval followed by the opposite hopping amplitude. Read P(k=1) on reunion. The rival reverses the electric term as well. Calibrate both on hopping alone at zero electric energy.',
'G509':'Insert an unread meter of the link Casimir between unequal transport pulses. Read final baryon transfer P(k=3). The candidate preserves the (0,3) and (1,2) coherences inside each Casimir block. The rival silently reads k exactly. Both distinguish 0 from 1 on an isolated edge.',
'T447':'A balanced ancilla selects two different electric couplings during coherent transport. Read its +y probability. The rival multiplies a phase based on the initial flux by the common transport amplitude, neglecting the later conditional sampling of flux.'}
CAL="Isolated k=0↔1 spectroscopy gives hopping matrix element 1.38 and fundamental flux energy E C=1.1333333333333333. On the small positive pulse-area branch J=1.38/3=0.46. Rivals keep these edge calibrations. Additional gauge and instrument structure is supplied."
ASSUME="Two open ends, three color modes and three link-end fermionic constituents in total, three particles per vertex, local color singlets, SU(3) quadratic Casimir, Hamiltonian, switched coupling and externally ordered pulse exposures. Equal color orbital weights pick the antisymmetric color determinant. ℏ=1 fixes phase per energy exposure. There is no continuum spatial action, independent rod, propagation speed, active gravity or derived time unit. This one-link invariant sector also respects an additional occupation constraint; it cannot distinguish full SU(3) gauge theory from a larger gauge symmetry with identical restricted dynamics."
METHOD="Forecast: 4-state singlet multiplicity Hamiltonian with off-diagonal J(3−k)(k+1). Benchmark: 20 paired color-occupation configurations; an elementary move chooses one free color independently at each end. The symmetric orbital sums at each k implement the color determinant. Raw-basis evolution uses a matrix exponential. The reduced forecast uses Hermitian diagonalization. Both implement the same prescribed microscopic invariant contraction."
SOURCE="https://arxiv.org/abs/1211.2242"
def fixtures(eid):
    out=[]
    for k,x in enumerate([0,.36,.63,.94,1.25,1.56,1.92,2.31]):
        out.append(dict(k=k,x=x,bias=(-1)**k*.42,exposure=[.94,1.12,.88,1.37,1.16,1.73,1.44,1.91][k]))
    return out
def basis(raw):
    if not raw:
        ks=np.arange(4)
        h=np.diag([3,4,3],1)+np.diag([3,4,3],-1)
        return ks,h.astype(float)
    states=[(a,b) for a in range(8) for b in range(8) if a.bit_count()==b.bit_count()]
    ix={s:i for i,s in enumerate(states)}
    h=np.zeros((len(states),len(states)))
    for i,(a,b) in enumerate(states):
        for ca in range(3):
            for cb in range(3):
                da,db=1<<ca,1<<cb
                if not a&da and not b&db:
                    j=ix[(a|da,b|db)]
                    h[i,j]=h[j,i]=1.
    return np.array([a.bit_count() for a,b in states]),h
def calculation(eid,r,raw=False,rival=False):
    k,h=basis(raw)
    x,t,b=r['x'],r['exposure'],r['bias']
    flux=np.where((k==1)|(k==2),C,0.)
    if rival and eid=='T445':flux=k*C
    if rival and eid=='G508':h[1,2]=h[2,1]=3.
    def state(n):
        v=(k==n).astype(complex);return v/np.linalg.norm(v)
    def u(hop,electric,bias,duration):
        op=J*hop*h+np.diag(electric*flux+bias*k)
        if raw:return expm(-1j*duration*op)
        a,v=np.linalg.eigh(op);return (v*np.exp(-1j*duration*a))@v.conj().T
    def pop(psi,n):return float(sum(abs(psi[k==n])**2))
    if eid=='T445':
        psi=u(1,0,0,.91)@u(0,E,0,x)@u(1,0,0,.91)@state(0)
        return pop(psi,0)
    if eid=='G508':
        psi=u(1,E,-b,1.18*x)@u(1,E,b,.71*x)@state(1)
        return pop(psi,2)
    if eid=='T446':
        psi=u(-1,-E if rival else E,b,x)@u(1,E,-b,x)@state(1)
        return pop(psi,1)
    if eid=='G509':
        psi=u(1,E,.2,x)@state(0)
        end=u(-.86,E,-.35,t)
        masks=[k==j for j in range(4)] if rival else [flux==0,flux>0]
        return sum(pop(end@(m*psi),3) for m in masks)
    psi=state(0)
    left=u(1,E,b,x)@psi
    right=u(1,E+.96,b,x)@psi
    # +y on the balanced two-arm ancilla gives (1+Im <left|right>)/2.
    return .5 if rival else .5*(1+np.vdot(left,right).imag)
def reduced(eid,r,rival=False):return calculation(eid,r,rival=rival)
def records(eid,r,fineness=0):return [(calculation(eid,r,raw=True),1.)]
