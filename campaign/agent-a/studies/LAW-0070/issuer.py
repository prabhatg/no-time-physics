"""Issue causal apparatus records and independently gradeable indexed targets."""

import argparse
import json
import random
from pathlib import Path

SEED = 701207
SCALE = 1 / (8192 * 16)
GAIN_A, GAIN_B = 7 / 4, 9 / 8
STATIONS = ("near", "far")
PARTS = ("A", "B", "guide")
LOCAL = [7, 2, 3, 3, 6, 3]
REMOTE = [2, 1, 1, 1, 2, 1]
GUIDE = [8, 1, 2, 4, 7, 2]
LAYOUT = {
    "near": {"A": [1, LOCAL], "B": [4, REMOTE], "guide": [2, GUIDE]},
    "far": {"A": [4, REMOTE], "B": [1, LOCAL], "guide": [2, GUIDE]},
}
FIXTURE = {"progress_shift": -1 / 256, "phase_delta": -7 / 1024,
           "hazard_delta": -9 / 2048, "shape_scale": SCALE}


def dump(filename, content):
    with filename.open("x") as output:
        json.dump(content, output, sort_keys=True, separators=(",", ":"), allow_nan=False)
        output.write("\n")


def instrument_formula(states, station, slot, prepared):
    alterations = {}
    for contributor, (lag, weights) in LAYOUT[station].items():
        rotors, guide = states[max(0, slot - lag)]
        if contributor == "guide":
            energy, spin = guide[1:] if guide[0] == station else (0, 0)
        else:
            energy, spin = (a - b for a, b in zip(rotors[contributor], prepared[contributor], strict=True))
        up_p, up_m, dn_p, dn_m, ck_p, ck_m = weights
        # Direct independent finite-delay formulas, using sums/differences of arm gains.
        clock = -(ck_p + ck_m) * energy * SCALE / 2
        even = (up_p + up_m - dn_p - dn_m) * energy * SCALE
        odd = -2 * (up_p - up_m - dn_p + dn_m) * spin * SCALE
        alterations[contributor] = (clock, even, odd)
    progress, even, odd = [sum(column) for column in zip(*alterations.values(), strict=True)]
    return {
        "phase_delta": GAIN_A * progress,
        "hazard_delta": GAIN_B * progress,
        "plus_x": even + odd,
        "minus_x": even - odd,
        "guide_odd": alterations["guide"][2],
        "source_a_odd": alterations["A"][2],
    }


def case(rng, prepared, pulse, route):
    def uid():
        return f"{rng.getrandbits(48):012x}"

    case_id, tag = uid(), uid()
    last_slot = len(route) + 6
    capture_slot = len(route) + 1
    mechanics, relays, nodes = [], [], []
    marks, observations = [], {}
    initial, terminal = prepared, {
        "A": [value - shift for value, shift in zip(prepared["A"], pulse, strict=True)],
        "B": [value + shift for value, shift in zip(prepared["B"], pulse, strict=True)],
    }
    states = []
    for slot in range(last_slot + 1):
        node = uid()
        parent = nodes[-1] if nodes else None
        if slot == 0:
            action, payload = "prepare", initial
        elif slot == 1:
            action, payload = "emit", [tag, route[0], *pulse]
        elif slot < capture_slot:
            action, payload = "handoff", [tag, route[slot - 2], route[slot - 1]]
        elif slot == capture_slot:
            action, payload = "capture", [tag, route[-1]]
        else:
            action, payload = "hold", None
        mechanics.append([node, parent, action, payload])
        nodes.append(node)
        if slot == 0:
            states.append((initial, ("none", 0, 0)))
        elif slot < capture_slot:
            mid = {"A": terminal["A"], "B": initial["B"]}
            states.append((mid, (route[slot - 1], *pulse)))
        else:
            states.append((terminal, ("none", 0, 0)))

    delays = {0: nodes}
    for lag in range(1, 5):
        stream = [nodes[0]]
        for parent in delays[lag - 1][:-1]:
            node = uid()
            relays.append([node, parent])
            stream.append(node)
        delays[lag] = stream

    for slot in range(last_slot + 1):
        mark = uid()
        parent = marks[-1][0] if marks else None
        pickups = {station: {
            contributor: [delays[lag][slot], weights]
            for contributor, (lag, weights) in LAYOUT[station].items()
        } for station in STATIONS}
        marks.append([mark, parent, pickups])
        observations[mark] = {station: instrument_formula(states, station, slot, prepared)
                              for station in STATIONS}
    chronology = {}
    for channel in ("guide_odd", "source_a_odd"):
        chronology[channel] = {
            station: next((mark for mark, _, _ in marks if observations[mark][station][channel]), None)
            for station in STATIONS
        }
    permutation = [mechanics, relays, marks]
    for table in permutation:
        rng.shuffle(table)
    public = {"id": case_id, "mechanical": mechanics, "relays": relays, "witness": marks}
    target = {
        "observations": observations,
        "chronology": chronology,
        "endpoint": terminal,
        "settled": observations[next(mark for mark, _, _ in marks
                                     if mark not in {parent for _, parent, _ in marks})],
        "handoff_count": len(route) - 1,
        "conserved_inventory": [sum(items) for items in zip(*prepared.values(), strict=True)],
    }
    return public, target


def issue(public, vault):
    rng = random.Random(SEED)
    cases, targets, pairs, controls = [], {}, [], []
    for index in range(32):
        prepared = {"A": [2 * rng.randint(48, 63), 2 * rng.randint(6, 14)],
                    "B": [2 * rng.randint(45, 60), 2 * rng.randint(-12, -4)]}
        j = 2 * rng.randint(2, 7) * rng.choice([-1, 1])
        e = 2 * rng.randint(14, 22)
        empty_before = [f"lead{n}" for n in range(rng.randint(1, 3))]
        empty_between = [f"mid{n}" for n in range(rng.randint(1, 3))]
        empty_after = [f"tail{n}" for n in range(rng.randint(1, 3))]
        cases_for_pair = {}
        for first, second in [STATIONS, STATIONS[::-1]]:
            route = [*empty_before, first, *empty_between, second, *empty_after]
            packet, target = case(rng, prepared, [e, j], route)
            cases.append(packet)
            targets[packet["id"]] = target
            cases_for_pair[first] = packet["id"]
        pairs.append(cases_for_pair)
        if index < 8:
            route = [*empty_before, "near", *empty_between, "far", *empty_after]
            packet, target = case(rng, prepared, [e, 0], route)
            cases.append(packet)
            targets[packet["id"]] = target
            controls.append({"zero": packet["id"], "with_torque": cases_for_pair["near"]})
    rng.shuffle(cases)
    dump(public, {"fixture": FIXTURE, "inertia": 32, "cases": cases})
    dump(vault, {"targets": targets, "pairs": pairs, "controls": controls})
    vault.chmod(0o600)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("public", type=Path)
    parser.add_argument("vault", type=Path)
    args = parser.parse_args()
    issue(args.public, args.vault)
