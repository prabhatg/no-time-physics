"""Independent exact three-qubit evaluator and assigned-trial samplers.

Run with a positional directory to generate raw.json and controls.json there.
No predictor, fitted forecast, or score is loaded. Basis order is A,B,M.
"""
import argparse
import itertools
import json
from pathlib import Path

import numpy as np

I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.diag([1, -1]).astype(complex)
P = dict(X=X, Y=Y, Z=Z)
P0, P1 = (I + Z) / 2, (I - Z) / 2
PLUS = (I + X) / 2
MIXED = I / 2
PREPS = {"z+": P0, "z-": P1, "x+": PLUS, "y+": (I + Y) / 2}
WORDS = {"interleaved": "ABAB", "grouped": "AABB", "commuting": "ACAC",
         "bypass": "BB", "midrecord": "ADBAB"}
TWIRLS = ((I, I), (X, Z), (Z, X), (Y, Y))
TOGGLE = {"A": (0, X), "B": (1, Z), "C": (1, X)}
CHSH_AXES = ((X, Z), ((Z + X) / np.sqrt(2), (Z - X) / np.sqrt(2)))
HELD_SEED, CONTROL_SEED = 220030, 220031
ISSUED, CONTROL_N = 100_000, 120_000
ETA = 0.98


def product(*terms):
    out = terms[0]
    for term in terms[1:]:
        out = np.kron(out, term)
    return out


def controlled(index, op):
    """Construct C[clock -> mediator] explicitly by computational-basis columns."""
    gate = np.zeros((8, 8), complex)
    for col, bits in enumerate(itertools.product((0, 1), repeat=3)):
        active = bits[index] == 1
        for out_bus in (0, 1):
            row = 4 * bits[0] + 2 * bits[1] + out_bus
            gate[row, col] = (op if active else I)[out_bus, bits[2]]
    return gate


GATES = {letter: controlled(index, op) for letter, (index, op) in TOGGLE.items()}
METER = tuple(product(I, I, proj) for proj in (P0, P1))
TERMINAL = tuple(product(a, b, I) for a, b in TWIRLS)


def act(state, op):
    return op @ state @ op.conj().T


def evolution(state, word):
    for letter in word:
        if letter == "D":
            state = sum(act(state, projector) for projector in METER)
        else:
            state = act(state, GATES[letter])
    return sum(act(state, pulse) for pulse in TERMINAL) / len(TERMINAL)


def partial(state, keep):
    # Separate ket and bra tensor indices. Repeated discarded labels are traced.
    ket = list("abc")
    bra = list("def")
    for index in set(range(3)) - set(keep):
        bra[index] = ket[index]
    out = "".join(ket[index] for index in keep) + "".join(bra[index] for index in keep)
    dim = 2 ** len(keep)
    return np.einsum("".join(ket + bra) + "->" + out, state.reshape([2] * 6)).reshape(dim, dim)


def counts(state, ops, gen, shots):
    means = np.array([np.trace(state @ op).real for op in ops])
    if np.any(means < -1e-12) or abs(means.sum() - 1) > 1e-12:
        raise ValueError("Invalid outcome distribution")
    means = np.maximum(0, means)
    return gen.multinomial(shots, means / means.sum()).tolist()


def analyzer(axis, efficiency):
    return [(I + axis) * (efficiency / 2), (I - axis) * (efficiency / 2),
            (1 - efficiency) * I]


def held_counts():
    gen = np.random.Generator(np.random.PCG64(HELD_SEED))
    raw = {}
    for route, word in WORDS.items():
        state = partial(evolution(product(PLUS, PLUS, MIXED), word), (0, 1))
        settings = {}
        for a, b in itertools.product(range(2), repeat=2):
            povm = [product(u, v) for u, v in itertools.product(
                analyzer(CHSH_AXES[0][a], ETA), analyzer(CHSH_AXES[1][b], ETA))]
            issued_counts = counts(state, povm, gen, ISSUED)
            settings[f"A{a}B{b}"] = np.reshape(issued_counts, (3, 3)).tolist()
        raw[route] = settings
    return {"counts": raw, "seed": HELD_SEED, "issued_per_setting": ISSUED,
            "row_column_outcomes": ["+", "-", "missing"], "basis": "A,B,M"}


def process_certificates():
    """Check all 64 ABM input matrix units. Linear extension includes spectators."""
    maxima = dict(endpoint_replacement=0., bus_preservation=0.,
                  endpoint_bus_factor=0., endpoint_between_routes=0.)
    two_words = (WORDS["interleaved"], WORDS["grouped"])
    for i, j in itertools.product(range(8), repeat=2):
        basis = np.zeros((8, 8), complex)
        basis[i, j] = 1
        old_bus = partial(basis, (2,))
        outs = [evolution(basis, word) for word in two_words]
        for state in outs:
            maxima["bus_preservation"] = max(maxima["bus_preservation"],
                float(np.max(np.abs(partial(state, (2,)) - old_bus))))
            for clock in (0, 1):
                maxima["endpoint_replacement"] = max(maxima["endpoint_replacement"],
                    float(np.max(np.abs(partial(state, (clock,)) - MIXED * np.trace(basis)))))
                maxima["endpoint_bus_factor"] = max(maxima["endpoint_bus_factor"],
                    float(np.max(np.abs(partial(state, (clock, 2)) - product(MIXED, old_bus)))))
        for clock in (0, 1):
            maxima["endpoint_between_routes"] = max(maxima["endpoint_between_routes"],
                float(np.max(np.abs(partial(outs[0] - outs[1], (clock, 2))))))
    return maxima


def bus_choi(clock_state, word):
    # Applying the channel to one half of a normalized Bell pair is equivalent
    # to summing all four bus matrix-unit outputs tensored with their references.
    choi = np.zeros((4, 4), complex)
    for i, j in itertools.product(range(2), repeat=2):
        unit = np.zeros((2, 2), complex)
        unit[i, j] = 1
        bus = partial(evolution(product(clock_state, unit), word), (2,))
        choi += product(bus, unit) / 2
    return choi


def controls():
    gen = np.random.Generator(np.random.PCG64(CONTROL_SEED))
    endpoints = {}
    returned = {}
    for word_name in ("grouped", "interleaved"):
        word = WORDS[word_name]
        for left, right in itertools.product(PREPS, repeat=2):
            tag = f"{word_name}/{left},{right}"
            clock_state = product(PREPS[left], PREPS[right])
            observed = evolution(product(clock_state, MIXED), word)
            for i, label in enumerate("AB"):
                state = partial(observed, (i,))
                for name, op in P.items():
                    endpoints[f"{tag}/{label}{name}"] = counts(
                        state, [(I + op) / 2, (I - op) / 2], gen, CONTROL_N)
            state = bus_choi(clock_state, word)
            for a, b in itertools.product(P, repeat=2):
                povm = [product((I + s * P[a]) / 2, (I + t * P[b]) / 2)
                        for s, t in itertools.product((1, -1), repeat=2)]
                returned[f"{tag}/{a}{b}"] = counts(state, povm, gen, CONTROL_N)
    # Two incoming states with definitely +X (for C-X) or +Z (for C-Z)
    # leave bus unaffected. A conditional i therefore appears as clock +Y.
    branch = {}
    for letter, clk, mediator_input in (("A", 0, PLUS), ("B", 1, P0)):
        initial = product(PLUS, PLUS, mediator_input)
        for defect in (False, True):
            out = act(initial, GATES[letter])
            if defect:
                axes = [I, I, I]
                axes[clk] = np.diag([1, 1j])
                out = act(out, product(*axes))
            state = partial(out, (clk,))
            for name in ("X", "Y"):
                pauli = P[name]
                branch[f"{letter}/{'pi_2' if defect else 'zero'}/{name}"] = counts(
                    state, [(I + pauli) / 2, (I - pauli) / 2], gen, CONTROL_N)
    return {"matrix_units": process_certificates(), "seed": CONTROL_SEED,
            "issued_per_control": CONTROL_N, "endpoint_counts": endpoints,
            "bus_choi_counts": returned, "branch_phase_counts": branch,
            "meter": "separate ideal Pauli metrology; +/- only; Choi cells ++,+-,-+,--"}


def write(path, data):
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    root = parser.parse_args().directory
    root.mkdir(parents=True, exist_ok=True)
    write(root / "raw.json", held_counts())
    write(root / "controls.json", controls())
