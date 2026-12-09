"""Single resonant cavity. Areas are contact integrals of g in radians."""
import math
import numpy as np
from scipy.linalg import expm
from math import sin, cos, sqrt


def emission(n, a):
    return sin(a * sqrt(n + 1)) ** 2


def forecast(study, x):
    n, a, b, phi, bias = [x[k] for k in ("n", "a", "b", "phi", "bias")]
    p = emission(n, a)
    if study == "T535":
        return [1-p, p], [1-emission(0, a), 0.]
    if study == "T536":
        more, base = emission(n, b), sin(b*sqrt(n))**2
        q = p*more + (1-p)*base
        return [q, p*more-p*q], [base, 0.]
    if study == "T537":
        low, high = cos(n*phi), cos((n+1)*phi)
        X = (1-p)*low + p*high
        return [X, p*(high-X)], [cos((n+p)*phi), 0.]
    if study == "G598":
        return [p*(2*bias-1)*b, p*b*b], [p*(2*bias-1)*b, p*((2*bias-1)*b)**2]
    if study == "G599":
        both = p*(1+2*sqrt(bias*(1-bias))*cos(phi))/4
        return [p/2, both], [p/2,p/4]


def exchange(n, angle, excited):
    """Exponentiate a ladder operator on the full atom x mode space."""
    d = n+3
    annihilate = np.diag(np.sqrt(np.arange(1,d)),1)
    raise_atom = np.array([[0.,0.],[1.,0.]])
    H = np.kron(raise_atom, annihilate)
    H += H.T.copy()
    ket = np.zeros(2*d)
    ket[int(excited)*d+n]=1
    return (expm(-1j*angle*H) @ ket).reshape(2,d)


def observe(study,x):
    n,a,b,phi,bias=[x[k] for k in ("n","a","b","phi","bias")]
    state=exchange(n,a,True)
    w=abs(state)**2
    rows=[]
    if study=="T535":
        p=w[1].sum()
        return [p,w[:,n+1].sum()], {"atom_by_final_photon_number":w.tolist()}
    if study in ("T536","T537"):
        for initial in range(2):
            for m in range(w.shape[1]):
                weight=w[initial,m]
                if weight<1e-20: continue
                if study=="T536":
                    positive=(abs(exchange(m,b,False)[1])**2).sum()
                    signal=positive
                else:
                    ket=np.array([1,np.exp(1j*m*phi)])/sqrt(2)
                    positive=abs(np.array([1.,1.])@ket/sqrt(2))**2
                    signal=2*positive-1
                rows.append([int(initial==0),m,weight,positive,signal])
        first=sum(r[0]*r[2] for r in rows)
        mean=sum(r[2]*r[4] for r in rows)
        joint=sum(r[0]*r[2]*r[4] for r in rows)
        return [mean,joint-first*mean], {"columns":["first_emission","occupation","weight","second_positive_conditional","second_signal"],"record_bins":rows}
    # Bright and two degenerate emission channels. Orthogonal path labels
    # are stored in the field; momentum is anticorrelated with photon direction.
    H=np.array([[0,sqrt(bias),sqrt(1-bias)],[sqrt(bias),0,0],[sqrt(1-bias),0,0]])
    psi=expm(-1j*a*H)[:,0]
    if study=="G598":
        weights=abs(psi)**2
        momenta=np.array([0.,b,-b])
        return [weights@momenta, weights@(momenta**2)], {"momentum_marks":momenta.tolist(),"weights":weights.tolist()}
    entangled=np.diag(psi[1:])
    momentum_plus=np.array([1,np.exp(1j*phi)])/sqrt(2)
    field_plus=np.ones(2)/sqrt(2)
    joint=abs(momentum_plus.conj()@entangled@field_plus)**2
    return [np.linalg.norm(entangled@field_plus)**2,joint], {"emitted_amplitudes_imag":psi[1:].imag.tolist(), "field_plus_momentum_plus":joint,"no_emission":abs(psi[0])**2}
