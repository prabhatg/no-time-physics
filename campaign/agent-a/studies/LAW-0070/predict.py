"""Local inventory and field-link predictor. It does not open the target file."""

import argparse
import json
from dataclasses import dataclass, replace
from fractions import Fraction
from functools import cache
from pathlib import Path

BOOST = ((25, -40, 16), (-20, 41, -20), (16, -40, 25))
BOOST_DENOMINATOR = 9
NULL_WEIGHT = 9


def covariant_coefficients():
    """Normalize the energy coefficient and solve the null-eigenrow condition."""
    e, p, s = BOOST
    weight = BOOST_DENOMINATOR * NULL_WEIGHT
    a, b, c, d = p[0], s[0], p[2], s[2] - weight
    rhs_e, rhs_s = weight - e[0], -e[2]
    determinant = a * d - b * c
    alpha = Fraction(rhs_e * d - b * rhs_s, determinant)
    beta = Fraction(a * rhs_s - rhs_e * c, determinant)
    if e[1] + alpha * p[1] + beta * s[1] != weight * alpha:
        raise ValueError("Optical coupling fails the boosted momentum coefficient")
    return alpha, beta


@dataclass(frozen=True)
class State:
    a: tuple
    b: tuple
    carrier: tuple | None = None

    def inventory(self):
        pulse = self.carrier[2:] if self.carrier else (0, 0)
        return tuple(sum(column) for column in zip(self.a, self.b, pulse, strict=True))

    def valid(self, inertia):
        for energy, momentum in (self.a, self.b):
            if energy % 2 or momentum % 2 or energy < abs(momentum) or 2 * inertia * energy < momentum**2:
                return False
        if self.carrier:
            _, _, energy, momentum = self.carrier
            return energy % 2 == momentum % 2 == 0 and energy >= abs(momentum)
        return True


def chain(records):
    by_parent = {record[1]: record for record in records}
    if len(by_parent) != len(records) or len({record[0] for record in records}) != len(records):
        raise ValueError("Duplicated or branched chain")
    pointer = None
    for _ in records:
        node = by_parent[pointer]
        yield node
        pointer = node[0]
    if pointer in by_parent:
        raise ValueError("Invalid terminal event")


def execute(case, inertia):
    states, replies = {}, []
    state, start = None, None
    for node, _, operation, payload in chain(case["mechanical"]):
        if operation == "prepare" and state is None:
            state = State(tuple(payload["A"]), tuple(payload["B"]))
            start = state
        elif operation == "emit" and state is not None and state.carrier is None:
            tag, site, energy, momentum = payload
            state = replace(state, a=(state.a[0] - energy, state.a[1] - momentum),
                            carrier=(tag, site, energy, momentum))
        elif operation == "handoff" and state is not None and state.carrier:
            tag, site, destination = payload
            if (tag, site) != state.carrier[:2]:
                raise ValueError("Guide handoff lacks the carrier at its sending site")
            state = replace(state, carrier=(tag, destination, *state.carrier[2:]))
        elif operation == "capture" and state is not None and state.carrier:
            if tuple(payload) != state.carrier[:2]:
                raise ValueError("Capture lacks the tagged carrier")
            _, _, energy, momentum = state.carrier
            state = replace(state, b=(state.b[0] + energy, state.b[1] + momentum), carrier=None)
        elif operation != "hold" or state is None or state.carrier:
            raise ValueError("Invalid mechanical operation")
        if not state.valid(inertia) or state.inventory() != start.inventory():
            raise ValueError("Mechanical inventory changed or exceeded reservoir capacity")
        states[node] = state
        replies.append({"node": node, "operation": operation, "A": state.a, "B": state.b,
                        "carrier": state.carrier, "total": state.inventory(),
                        "ballast_scaled": [2 * inertia * energy - j * j for energy, j in (state.a, state.b)]})
    if replies[-1]["carrier"] or sum(row["operation"] == "capture" for row in replies) != 1:
        raise ValueError("Expected one completed tagged exchange")
    return states, replies, start


def arm_moments(state, initial, contributor, station):
    if contributor == "guide":
        energy, spin = state.carrier[2:] if state.carrier and state.carrier[1] == station else (0, 0)
    else:
        now, before = (state.a, initial.a) if contributor == "A" else (state.b, initial.b)
        energy, spin = (a - b for a, b in zip(now, before, strict=True))
    return (energy // 2, spin // 2, 0), (energy // 2, -spin // 2, 0)


def projected_strip(arms, weights, alpha, beta, scale):
    upper = weights[:2]
    lower = weights[2:4]
    clock = -scale * sum(w * (e + stress)
                         for w, (e, _, stress) in zip(weights[4:], arms, strict=True))
    angles = []
    for direction in (1, -1):
        bonds = tuple(e + direction * alpha * p + beta * stress for e, p, stress in arms)
        contrast = sum((top - bottom) * field
                       for top, bottom, field in zip(upper, lower, bonds, strict=True))
        angles.append(2 * scale * contrast)
    return clock, angles[0], angles[1]


def read_case(case, inertia, fixture, alpha, beta):
    states, ledger, initial = execute(case, inertia)
    relays = dict(case["relays"])
    if len(relays) != len(case["relays"]) or relays.keys() & states.keys():
        raise ValueError("Duplicated relay identifier")

    @cache
    def deliver(node):
        if node in states:
            return states[node]
        return deliver(relays[node])

    ga = fixture["phase_delta"] / fixture["progress_shift"]
    gb = fixture["hazard_delta"] / fixture["progress_shift"]
    scale = fixture["shape_scale"]
    observations, marks = {}, []
    chronology = {signal: {} for signal in ("guide_odd", "source_a_odd")}
    for mark, _, pickups in chain(case["witness"]):
        marks.append(mark)
        stations = {}
        for station, contributors in pickups.items():
            fields = {source: projected_strip(
                arm_moments(deliver(node), initial, source, station), weights, alpha, beta, scale
            ) for source, (node, weights) in contributors.items()}
            progress, plus, minus = [sum(column) for column in zip(*fields.values(), strict=True)]
            guide_odd = (fields["guide"][1] - fields["guide"][2]) / 2
            a_odd = (fields["A"][1] - fields["A"][2]) / 2
            for signal, value in [("guide_odd", guide_odd), ("source_a_odd", a_odd)]:
                if value:
                    chronology[signal].setdefault(station, mark)
            even, odd = (plus + minus) / 2, (plus - minus) / 2
            stations[station] = {
                "phase_delta": ga * progress, "hazard_delta": gb * progress,
                "plus_x": float(plus), "minus_x": float(minus),
                "guide_odd": float(guide_odd), "source_a_odd": float(a_odd),
                "energy_only": [float(even), float(even)],
                "half_current": [float(even + odd / 2), float(even - odd / 2)],
            }
        observations[mark] = stations
    for onset in chronology.values():
        for station in ("near", "far"):
            onset.setdefault(station, None)
    return {"observations": observations, "marks": marks, "chronology": chronology, "ledger": ledger}


def predict(public):
    alpha, beta = covariant_coefficients()
    results, order_matches = {}, 0
    for case in public["cases"]:
        result = read_case(case, public["inertia"], public["fixture"], alpha, beta)
        shuffled = {**case, **{name: case[name][::-1] for name in ("mechanical", "relays", "witness")}}
        order_matches += result == read_case(shuffled, public["inertia"], public["fixture"], alpha, beta)
        results[case["id"]] = result
    return {"coupling": [int(alpha), int(beta)], "order_matches": order_matches, "cases": results}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("public", type=Path)
    parser.add_argument("forecasts", type=Path)
    args = parser.parse_args()
    forecasts = predict(json.loads(args.public.read_text()))
    with args.forecasts.open("x") as output:
        json.dump(forecasts, output, sort_keys=True, separators=(",", ":"), allow_nan=False)
        output.write("\n")
