"""Check rational Lyapunov defects for the first-click receiver in a real basis."""
from fractions import Fraction as F
from math import lcm

import numpy as np
from scipy.linalg import cholesky, solve_continuous_lyapunov


SCALE = 2**100
GUARD = F(1, 10**8)  # Uniform decay and derivative bounds on a larger cube.
N = 120


def quantize(a, scale):
    return np.array([[round(float(v) * scale) for v in row] for row in a], dtype=object)


class Generator:
    """Sparse real K or a bond derivative, with common integer denominator."""
    def __init__(self, entries):
        self.den = lcm(*(v.denominator for _, _, v in entries))
        self.rows = [[] for _ in range(N)]
        self.numeric = np.zeros((N, N))
        for i, j, v in entries:
            self.rows[i].append((j, int(v * self.den)))
            self.numeric[i, j] += float(v)

    def symmetric_action(self, x):
        y = np.zeros(x.shape, dtype=object)
        for i, row in enumerate(self.rows):
            for j, coefficient in row:
                y[i] += coefficient * x[j]
        return y + y.T


def model(upper, lower, abc):
    assert all(sorted(word) == sorted("AB.") for word in (upper, lower))
    # Both arms have length 4 in edges. Sites 0 and 1 have even spatial color.
    spatial = [0, 0, 1, 0, 1, 1, 0, 1] + [(i + 1) % 2 for i in range(32)]
    color = [spatial[site] ^ (internal != 0) for site in range(40) for internal in range(3)]
    entries = []
    derivs = [[], [], []]

    def bond(x, y, h, derivative=None):
        # psi = diag(i**color) real_state; transformed -iH is skew-symmetric.
        assert color[x] != color[y]
        sign = 1 if color[x] == 0 else -1
        entries.extend(((x,y,sign*h), (y,x,-sign*h)))
        if derivative is not None:
            derivs[derivative].extend(((x, y, F(-sign)), (y, x, F(sign))))

    for route, (word, arm) in enumerate(((upper,[0,2,3,4,1]),(lower,[0,5,6,7,1]))):
        for i, (left, right) in enumerate(zip(arm,arm[1:])):
            variable = route if i == 0 else 2 if route == 0 and i == 3 else None
            h = -abc[variable] if variable is not None else F(-1)
            for j in range(3):
                bond(3*left+j,3*right+j,h,variable)
        for site, label in zip(arm[1:-1],word):
            if label in ("A", "B"):
                j = 1 if label == "A" else 2
                bond(3*site, 3*site+j, F(2,3) if j == 1 else F(1))
    for left,right in zip([1,*range(8,39)],range(8,40)):
        for j in range(3):
            bond(3*left+j,3*right+j,F(-1))
    entries += [(i,i,F(-1,4)) for i in range(24,N)]
    return Generator(entries), Generator([(j,i,v) for i,j,v in entries]), [Generator(es) for es in derivs], color


def max_row(a):
    return int(abs(a).sum(axis=1).max())


def uniform_inverse(k, adj):
    # Strictly positive P = C C^T + I / d^2 by construction.
    trial = solve_continuous_lyapunov(k.numeric.T, -np.eye(N))
    d = 2**43
    c = quantize(cholesky((trial + trial.T)/2, lower=True), d)
    p = c @ c.T
    diag = np.diag_indices(N)
    p[diag] += 1
    pnorm = F(max_row(p), d*d)
    defect = adj.symmetric_action(p)
    defect[diag] += adj.den * d*d
    gamma = 1 - F(max_row(defect), adj.den*d*d) - 2*3*GUARD*pnorm
    if gamma <= 0:
        raise ArithmeticError("Full-generator uniform stability witness failed")
    return pnorm/gamma


def approx_solve(k, forcing):
    # Solve KX+XK^T=-forcing/SCALE. Correct the floating trials using exact defects.
    y = np.zeros((N,N), dtype=object)
    for _ in range(3):
        defect = k.symmetric_action(y) + k.den*forcing
        rhs = -defect.astype(float) / float(SCALE*k.den)
        step = solve_continuous_lyapunov(k.numeric, rhs)
        y += quantize((step+step.T)/2, SCALE)
    defect = k.symmetric_action(y) + k.den*forcing
    error = F(int(abs(defect).sum()),k.den*SCALE)
    return y,error


def raw(x, color, include_b=False):
    far = list(range(3*10, N, 3))   # accepted receiver cells 3 through 32
    pop = [sum(x[i+j,i+j] for i in far) for j in range(3)]
    def q(j):
        return 2*sum((1 if color[i] else -1)*x[i+j,i] for i in far)
    vals = [sum(pop),q(1),pop[1],pop[2]]
    if include_b:
        vals.append(q(2))
    return [F(v, 2*SCALE) for v in vals]  # kappa = 1/2


def route_data(upper, lower, abc):
    k,adj,derivs,color = model(upper,lower,abc)
    c = uniform_inverse(k,adj)
    g = np.zeros((N,N),dtype=object)
    g[0,0] = SCALE
    x,err = approx_solve(k,g)
    xe = c*err
    columns, errors = [], []
    for bond in derivs:
        assert bond.den == 1
        y,r = approx_solve(k, bond.symmetric_action(x))
        columns.append(raw(y,color))
        # Trace-norm error of the derivative forcing <= 2 ||Xhat-X||_1.
        errors.append(F(1,2)*c*(r + 2*xe))
    return c,raw(x,color),F(1,2)*xe,columns,errors,x,color
