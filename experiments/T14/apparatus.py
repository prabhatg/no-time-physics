"""T13 graph with three tunable bonds and a finite chain; two independent Hamiltonian assemblers."""
import numpy as np
from scipy.sparse import coo_matrix

EXCHANGE = {"A": (1, 2/3), "B": (2, 1.)}


def dense_model(upper, lower, weights, length, connected=True):
    """Assemble a graph adjacency and local internal operators by tensor products."""
    labels = [".", ".", *upper, *lower]
    receiver_start = len(labels)
    n = receiver_start + length
    adjacency = np.zeros((n, n))
    first = 2
    for arm in (upper, lower):
        ordered = [0, *range(first, first + len(arm)), 1]
        for p, q in zip(ordered, ordered[1:]):
            adjacency[p, q] = adjacency[q, p] = -1.
        first += len(arm)
    a, b, c = weights
    upper_exit = 1 + len(upper)
    lower_entrance = 2 + len(upper)
    adjacency[0, 2] = adjacency[2, 0] = -a
    adjacency[0, lower_entrance] = adjacency[lower_entrance, 0] = -b
    adjacency[upper_exit, 1] = adjacency[1, upper_exit] = -c
    if connected:
        adjacency[1, receiver_start] = adjacency[receiver_start, 1] = -1.
    for site in range(receiver_start, n-1):
        adjacency[site, site+1] = adjacency[site+1, site] = -1.
    hamiltonian = np.kron(adjacency, np.eye(3))
    for site, label in enumerate(labels):
        if label in EXCHANGE:
            probe, g = EXCHANGE[label]
            hamiltonian[3*site, 3*site+probe] = hamiltonian[3*site+probe, 3*site] = g
    return hamiltonian, receiver_start


def sparse_model(upper, lower, weights, length):
    """Independently enumerate each spatial × internal basis transition."""
    rows, columns, values = [], [], []

    def couple(a, b, weight):
        rows.extend((a, b))
        columns.extend((b, a))
        values.extend((weight, weight))

    def hop(a, b, weight):
        for s in (0, 1, 2):
            couple(3*a+s, 3*b+s, weight)

    pos = 2
    for arm_idx, arm in enumerate([upper, lower]):
        previous = 0
        for k, label in enumerate(arm):
            hop(previous, pos, -weights[arm_idx] if k == 0 else -1.)
            if label == "A":
                couple(3*pos, 3*pos + 1, 2/3)
            elif label == "B":
                couple(3*pos, 3*pos + 2, 1.)
            previous, pos = pos, pos+1
        hop(previous, 1, -weights[2] if arm_idx == 0 else -1.)
    previous = 1
    for _ in range(length):
        hop(previous, pos, -1.)
        previous, pos = pos, pos+1
    return coo_matrix((values, (rows, columns)), shape=(3*pos, 3*pos)).tocsr()
