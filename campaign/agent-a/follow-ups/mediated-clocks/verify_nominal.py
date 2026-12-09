"""Algebra checks on exact nominal gate matrices, without sampling or holdout data."""
import itertools
import numpy as np

I = np.eye(2)
X = np.array([[0, 1], [1, 0]])
Z = np.diag([1, -1])
Y = 1j * X @ Z
zero, one = (I + Z) / 2, (I - Z) / 2
kron = np.kron
c_a = kron(kron(zero, I), I) + kron(kron(one, I), X)
c_b = kron(kron(I, zero), I) + kron(kron(I, one), Z)
cz = np.diag([1, 1, 1, -1])
gates = [c_b @ c_a @ c_b @ c_a, c_b @ c_b @ c_a @ c_a]
assert np.allclose(gates[0], kron(cz, I)) and np.allclose(gates[1], np.eye(8))
twirl = [kron(a, b) for a, b in [(I, I), (X, Z), (Z, X), (Y, Y)]]
score = np.sqrt(2) * (kron(X, Z) + kron(Z, X))
eta = 0.98
for word, unitary in [('interleaved', cz), ('grouped', np.eye(4))]:
    def channel(rho):
        after = unitary @ rho @ unitary.conj().T
        return sum(op @ after @ op.conj().T for op in twirl) / 4

    # Matrix-unit basis checks both marginal channels completely, including by
    # linear extension every input entangled with any reference.
    for row, col in itertools.product(range(4), repeat=2):
        unit = np.zeros((4, 4))
        unit[row, col] = 1
        out = channel(unit).reshape(2, 2, 2, 2)
        assert np.allclose(out.trace(axis1=1, axis2=3), I * np.trace(unit) / 2)
        assert np.allclose(out.trace(axis1=0, axis2=2), I * np.trace(unit) / 2)
    out = channel(np.ones((4,4)) / 4)
    value = np.trace(score @ out).real
    print(word, 'CHSH', value, 'assigned-loss CHSH', eta**2 * value + 2*(1-eta)**2)
