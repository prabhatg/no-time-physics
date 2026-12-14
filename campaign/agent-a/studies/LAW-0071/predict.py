"""Solve from local rotor and wave predecessor records only."""

import argparse
import json
from fractions import Fraction as F
from functools import cache
from pathlib import Path


def scatter(rotor, packet, inertia, cell):
    impulse = 2 * (cell * rotor - inertia * packet) / (inertia + cell)
    return rotor - impulse, packet + impulse


def observe(momentum, mass, scale, gain_a, gain_b):
    energy = momentum * momentum / (2 * mass)
    progress = -scale * energy
    even = 2 * scale * energy
    odd = -4 * scale * momentum
    return list(map(str, (momentum, energy, gain_a * progress, gain_b * progress, even + odd, even - odd)))


def witness_chain(records):
    next_by_parent = {row[1]: row for row in records}
    if len(next_by_parent) != len(records):
        raise ValueError("Ambiguous witness chain")
    parent = None
    for _ in records:
        row = next_by_parent[parent]
        yield row
        parent = row[0]
    if parent in next_by_parent:
        raise ValueError("Invalid witness terminus")


def predict_case(case, graph, fixture):
    inertia = {"source": F(case["source_I"]), "load": F(case["load_I"])}
    z = F(case["cell_I"])
    initial = {"source": F(case["initial"]), "load": F(0), "vacuum": F(0)}
    gains = [F(fixture[key]) for key in ("k", "phase_gain", "hazard_gain")]
    nodes = {node[0]: node[1:] for node in graph["nodes"]}
    if len(nodes) != len(graph["nodes"]):
        raise ValueError("Duplicated node ID")

    @cache
    def resolve(node):
        operation, *arguments = nodes[node]
        if operation == "initial":
            label, = arguments
            return initial[label], F(0)
        if operation == "relay":
            parent, = arguments
            return F(0), resolve(parent)[1]
        if operation != "scatter":
            raise ValueError("Invalid local update")
        endpoint, prior_rotor, incoming = arguments
        return scatter(resolve(prior_rotor)[0], resolve(incoming)[1], inertia[endpoint], z)

    marks, readings = [], {}
    for mark, _, a_id, b_id, right_ids, left_ids in witness_chain(graph["witness"]):
        a, b = resolve(a_id)[0], resolve(b_id)[0]
        right, left = [[resolve(node)[1] for node in row] for row in (right_ids, left_ids)]
        e_rot = a*a/(2*inertia["source"]) + b*b/(2*inertia["load"])
        e_guide = sum(packet*packet/(2*z) for packet in right + left)
        marks.append(mark)
        row = {"source": str(a), "load": str(b), "energy": str(e_rot + e_guide),
               "angular": str(a + b + sum(right) + sum(left))}
        for tap in ("near", "far"):
            for label, wave in (("forward", right), ("return", left)):
                row[f"{tap}_{label}"] = observe(wave[case[tap]], z, *gains)
        readings[mark] = row
    return {"marks": marks, "observations": readings}


def predict(packet):
    out, reorder = {}, 0
    for case in packet["cases"]:
        graph = packet["templates"][case["template"]]
        forecast = predict_case(case, graph, packet["fixture"])
        reordered = {name: rows[::-1] for name, rows in graph.items()}
        reorder += forecast == predict_case(case, reordered, packet["fixture"])
        out[case["id"]] = forecast
    return {"cases": out, "order_matches": reorder}


if __name__ == "__main__":
    arg = argparse.ArgumentParser()
    arg.add_argument("public", type=Path)
    arg.add_argument("predictions", type=Path)
    args = arg.parse_args()
    data = predict(json.loads(args.public.read_text()))
    with args.predictions.open("x") as stream:
        json.dump(data, stream, separators=(",", ":"), sort_keys=True, allow_nan=False)
        stream.write("\n")
