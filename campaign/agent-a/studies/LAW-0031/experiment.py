"""Reproduce the deterministic LAW-0031 event histories in issue 73."""
import json
import math
import numpy as np

X = np.array([[0, 1], [1, 0]])
Z = np.diag([1, -1])
K = np.kron(X, Z)
states = {"+": np.array([1, 1])/np.sqrt(2), "-": np.array([1, -1])/np.sqrt(2),
          "cw": np.array([1, 0])}
clock = np.outer(states["+"], states["+"])


def first_return():
    # Both directions start at the reader. A directed edge triggers the next
    # local hop, and the first crossing back into the reader closes the circuit.
    for direction in (1, -1):
        vertex = direction % 5
        while vertex:
            vertex = (vertex + direction) % 5
    return 1


def simulate(history):
    material = clock.copy()
    returns = 0
    for label, angle in history:
        returns += first_return()
        carrier = np.outer(states[label], states[label])
        joint = np.kron(carrier, material)
        unitary = np.cos(angle)*np.eye(4) - 1j*np.sin(angle)*K
        evolved = unitary @ joint @ unitary.conj().T
        material = np.trace(evolved.reshape(2,2,2,2), axis1=0, axis2=2)
        assert abs(np.trace(material)-1) < 1e-12
    return returns, 2*material[1,0]


def pair(z):
    return [float(z.real), float(z.imag)]


t = math.pi/12
weighted = [("+", t/2), ("+", t), ("+", 1.5*t)]
cases = {
    "short calibration": ([("+", t)], np.exp(2j*t)),
    "three positive": ([("+", t)]*3, 1j),
    "middle negative": ([("+", t), ("-", t), ("+", t)], np.exp(2j*t)),
    "middle travelling": ([("+", t), ("cw", t), ("+", t)], np.cos(2*t)*np.exp(4j*t)),
    "unequal area": (weighted, 1j),
    "reversed area": (weighted[::-1], 1j),
    "zero drive": ([("+", 0.)]*3, 1.),
}
out = {}
for name, (history, expected) in cases.items():
    count, measured = simulate(history)
    assert count == len(history) and abs(measured-expected) < 1e-12
    out[name] = dict(returns=count, predicted_XY=pair(expected), measured_XY=pair(measured),
                     visibility=abs(measured))
print(json.dumps(out, indent=2))
