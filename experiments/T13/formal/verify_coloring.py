"""Check the support of each locked T13 Hamiltonian using only its arm labels."""
import argparse
import csv
import importlib.util
from collections import deque
from pathlib import Path

CHAIN = 32
INTERNAL = ("S", "A", "B")


def route_coloring(upper, lower, weights, apparatus):
    if len(upper) != 3 or len(lower) != 3:
        raise ValueError("T13 uses three internal spatial sites in each arm.")
    words = (upper, lower)
    if any(sorted(word) != [".", "A", "B"] for word in words):
        raise ValueError("Expected exactly one blank, A and B on each T13 arm.")

    # Labels match the T13 protocol. Position 1 is the reunion junction.
    sites = 2 + len(upper) + len(lower) + CHAIN
    spatial = [(1, 8)] + [(i, i + 1) for i in range(8, sites - 1)]
    spatial += list(zip((0, 2, 3, 4), (2, 3, 4, 1)))
    spatial += list(zip((0, 5, 6, 7), (5, 6, 7, 1)))
    neighbors = [[] for _ in range(sites)]
    for u, v in spatial:
        neighbors[u].append(v)
        neighbors[v].append(u)
    bit = {0: 0}
    todo = deque([0])
    while todo:
        u = todo.popleft()
        for v in neighbors[u]:
            if v not in bit:
                bit[v] = bit[u] ^ 1
                todo.append(v)
            elif bit[v] == bit[u]:
                raise ValueError("Spatial edge fails the coloring.")
    if len(bit) != sites:
        raise ValueError("Unreached site in the advertised graph.")

    color = {(u, j): bit[u] ^ (j != "S") for u in bit for j in INTERNAL}
    joint = [((u, j), (v, j)) for u, v in spatial for j in INTERNAL]
    for site, label in enumerate(upper + lower, 2):
        if label != ".":
            joint.append(((site, "S"), (site, label)))
    if not all(color[u] != color[v] for u, v in joint):
        raise ValueError("Combined spatial/internal support fails the coloring.")
    if not all(color[u, "S"] != color[u, j] for u in range(8, sites) for j in ("A", "B")):
        raise ValueError("A receiver pair failed the opposite-color test.")
    # Compare the independently enumerated support to both actual assemblers.
    # This constructs matrices only. No evolving state or probe reading is computed.
    def index(state):
        site, j = state
        return 3 * site + INTERNAL.index(j)

    expected = {(index(p), index(q)) for u, v in joint for p, q in ((u, v), (v, u))}
    dense, receiver = apparatus.dense_model(upper, lower, weights, CHAIN)
    sparse = apparatus.sparse_model(upper, lower, weights, CHAIN)
    for operator in (dense, sparse):
        rows, cols = operator.nonzero()
        if set(zip(rows, cols)) != expected:
            raise ValueError("Assembler support differs from the certified graph.")
        if operator.dtype.kind != "f":
            raise ValueError("Expected a real-valued Hamiltonian.")
    if receiver != 8:
        raise ValueError("Receiver does not begin at site 8.")
    return sites, len(spatial), len(color), len(joint)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("lock", type=Path)
    lock_path = p.parse_args().lock.resolve()
    spec = importlib.util.spec_from_file_location("t13_apparatus", lock_path.with_name("apparatus.py"))
    apparatus = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(apparatus)
    with lock_path.open(newline="") as lock:
        rows = list(csv.DictReader(lock))
    if len(rows) != 2:
        raise SystemExit("This check requires a completed two-route lock.")
    print("route,upper,lower,spatial_sites,spatial_edges,basis_states,joint_edges")
    for row in rows:
        upper, lower = row["upper"], row["lower"]
        weights = [float(row[key]) for key in ("a", "b", "c")]
        print(row["route"], upper, lower, *route_coloring(upper, lower, weights, apparatus), sep=",")


if __name__ == "__main__":
    main()
