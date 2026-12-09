"""Single SU(3) plaquette in a truncated orthonormal character basis."""
from functools import lru_cache
import numpy as np
from scipy.linalg import expm

TITLE = "A dynamically driven SU(3) plaquette in a four-character truncation"
MODEL = """A single plaquette stores quantum electric flux. The Hilbert space retains the orthonormal SU(3) characters of 1, 3, conjugate 3, and 8. Characters are class functions, so conjugating the loop by a local gauge change leaves the basis functions invariant. The projected fundamental trace M multiplies a character by χ3 and discards representations outside this set. Its actions in that order are 3, conjugate 3, 1+8, and 3. The conjugate loop is M†. The compression supplies a finite Hamiltonian; discarded 6, conjugate 6 and higher representations can change physical predictions. In units with ℏ=1 the electric term is 0.40 C2 with Casimirs (0,4/3,4/3,3). At each local encounter the external port sets β=0.55+0.65 n from incoming cell occupation and φ=0.40(y−x)s from direction and swap flag. Apply H=0.40 C2−β(exp(iφ)M+exp(−iφ)M†)/2 for 0.65 supplied time units, beginning in the trivial representation. Pulse order matters because the electric and loop terms fail to commute. Calibration uses the stated empty-site Hamiltonian and the supplied port response. Compare Hermitian spectral propagation with matrix-exponential propagation in a rephased basis; norm and complex-conjugate-representation interchange under φ→−φ give internal controls. Observables include the trivial and octet populations, electric energy and real and imaginary parts of the normalized fundamental loop expectation. Electric energy is a dependent check on the populations because 3 and conjugate 3 have the same Casimir. The drive does work and is externally powered. There is no dynamical quark, continuum limit, independently determined action scale, or QCD spectrum in this one-plaquette simulation."""
STUDIES = [
    ("Return to the color-electric vacuum", "probability", "Can a funded local record determine the probability of a trivial-representation return?"),
    ("Population excited into the octet", "probability", "Can the record recover a higher representation reached from vacuum through intermediate flux?"),
    ("Casimir electric energy", "energy", "Does the record identify the electric energy of the driven gauge plaquette?"),
    ("Real fundamental loop quadrature", "normalized trace", "Can the recorded contacts recover the real part of the endpoint loop expectation?"),
    ("Imaginary fundamental loop quadrature", "normalized trace", "Does the record preserve the orientation-sensitive imaginary loop quadrature?"),
]

LOOP = np.array([[0,0,1,0],[1,0,0,1],[0,1,0,0],[0,0,1,0]], dtype=complex)
ELECTRIC = .40*np.array([0.,4/3,4/3,3.])
REPHASE = np.diag(np.exp(1j*np.array([0.,.17,.49,-.26])))


@lru_cache(None)
def pulse(occupied, sign_swap, mode):
    phase = np.exp(.40j*sign_swap)
    h = np.diag(ELECTRIC) - (.55+.65*occupied)*(phase*LOOP + phase.conjugate()*LOOP.conj().T)/2
    if mode:
        return expm(-.65j*(REPHASE@h@REPHASE.conj().T))
    values,vectors = np.linalg.eigh(h)
    return (vectors*np.exp(-.65j*values))@vectors.conj().T


def readings(events, width, mode):
    state = np.array([1.,0.,0.,0.],dtype=complex)
    reversed_source = state.copy()
    for x,y,_,n,_,s,_,_ in events:
        direction_swap = (y-x)*s
        state = pulse(n,direction_swap,mode)@state
        if mode:
            reversed_source = pulse(n,-direction_swap,mode)@reversed_source
    if mode:
        state = REPHASE.conj().T@state
        reversed_source = REPHASE.conj().T@reversed_source
        assert np.max(np.abs(reversed_source-state[[0,2,1,3]])) < 1e-9
    populations = np.abs(state)**2
    assert abs(np.sum(populations)-1) < 1e-9
    loop = np.vdot(state, LOOP@state)/3
    return (float(populations[0]), float(populations[3]),
            float(np.dot(populations,ELECTRIC)), float(loop.real), float(loop.imag))
