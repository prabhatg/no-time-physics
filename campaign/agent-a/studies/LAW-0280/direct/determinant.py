"""Finite-amplitude determinant, partial Fourier transform on spectator sites."""
from itertools import product
from math import fsum
import numpy as np

I = np.eye(2)
X = np.array([[0, 1], [1, 0]])
Z = np.diag([1, -1])
Y = 1j*X@Z
G = [np.kron(X, M) for M in (X, Y, Z)] + [np.kron(Y, I)]
for a, b in product(range(4), repeat=2):
    assert np.allclose(G[a]@G[b]+G[b]@G[a], 2*(a == b)*np.eye(4))
amp = .02 / (2.0**np.arange(4))
unit = np.eye(4, dtype=complex)
shift = np.roll(unit, -1, axis=0)
# Spectator phases are exactly 4th roots of unity
u, v, w = (1j**np.array(list(product(range(4), repeat=3))).T)[:, :, None, None]
cases = dict(A1=(), A4=(), xy=((0, 1, 1), (1, 0, 1)),
             diag=((0, 0, 1), (1, 1, -1)),
             oblique=((0, 2, 1), (2, 0, 1), (1, 2, -1), (2, 1, -1)))

def matrix(case, f, t):
    if case == 'oblique':
        # coordinates x1+x2, x2, x3, x4
        T = [np.ones_like(u)*shift, u*shift, v*unit, w*unit]
    else:
        T = [u*unit, v*unit, w*unit, np.ones_like(u)*shift]
    if case.startswith('A'):
        j = int(case[1])-1
        T[j] = np.exp(1j*t*f)[:, None]*T[j]
    d = np.broadcast_to(4.25*np.eye(16, dtype=complex), (64, 16, 16)).copy()
    for j, P in enumerate(T):
        R = P.conj().transpose(0, 2, 1)
        d -= .5*np.kron(P+R, unit)
        d += .5*np.kron(P-R, G[j])
        for a, mu, sign in cases[case]:
            if mu == j:
                d += (t*sign/4)*np.kron((P-R)*(f[:, None]+f[None, :]), G[a])
    return d

if __name__ == "__main__":
    k = 2*np.pi/4*np.array(list(product(range(4), repeat=4)))
    reference = 2*fsum(np.log((.25+(1-np.cos(k)).sum(axis=1))**2
                              +(np.sin(k)**2).sum(axis=1)))
    est = {}
    print("case q/(pi/2) D(.02) D(.01) D(.005) D(.0025) R(.01) R(.005) R(.0025)")
    for case, wave in product(cases, range(3)):
        f = (1j**(wave*np.arange(4))).real
        free = matrix(case, f, 0.)
        phase, logabs = np.linalg.slogdet(free)
        assert abs(fsum(logabs)-reference) < 1.e-10
        assert abs(np.prod(phase)-1) < 1.e-10
        inverse = np.linalg.inv(free)
        def energy(t):
            r = np.eye(16)+inverse@(matrix(case, f, t)-free)
            phase, logabs = np.linalg.slogdet(r)
            assert abs(np.prod(phase)-1) < 1.e-10
            return -fsum(logabs)/(256*np.mean(f*f))
        d = np.array([(energy(a)+energy(-a))/a**2 for a in amp])
        ext = (4*d[1:]-d[:-1])/3
        print(case, wave, *(f'{x:.11f}' for x in np.r_[d, ext]))
        est[case, wave] = ext[-1]
        assert abs(ext[-1]-ext[-2]) < 1.e-7
    assert abs(est['A4', 0]-est['A1', 0]) < 1.e-7
    assert max(abs(est['A4', j]) for j in (1, 2)) < 1.e-7
    assert abs(est['oblique', 0]-2*est['xy', 0]) < 1.e-7
    for case in ('A1', 'xy', 'diag'):
        assert abs(est[case, 1]-est[case, 0]) > 1.e-5
