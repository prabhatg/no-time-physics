"""LAW-0063: match a Ramsey reading with holonomy, then forecast decay."""
import argparse
import cmath
from dataclasses import dataclass
from fractions import Fraction
from hashlib import sha256
import json
import math
from pathlib import Path
from statistics import mean

import numpy as np


SEED = 630063
REPS = 32
CAL_REPS = 16
CAL_CONTACTS = 64
EXTRA = 16
CAPACITY = 128
SHOTS = 4_000_000
RAMSEY_SHOTS = 2_000_000
TOL = 0.01
PHASE_TOL = 1e-12
KINDS = ("A", "B")
ROTATIONS = {"A": (2499, 100, 2501), "B": (399, 40, 401)}
THETA = math.pi / 64


def read(path):
    return json.loads(path.read_bytes())


def write(path, obj):
    path.write_text(json.dumps(obj, indent=2, sort_keys=True, allow_nan=False) + "\n")


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


@dataclass
class SinkBank:
    remaining: int = CAPACITY
    alive: Fraction = Fraction(1)

    def contact(self, kind):
        if self.remaining == 0:
            return False
        a, b, den = ROTATIONS[kind]
        assert a*a + b*b == den*den
        # The orthogonal branch stores the excitation in this fresh cell.
        # Previously emitted branches are all in orthogonal sink states.
        self.alive *= Fraction(a, den)
        self.remaining -= 1
        return True


def decay_survival(visible, hidden_b=0):
    state = SinkBank()
    for kind in KINDS:
        for _ in range(visible[kind] + (hidden_b if kind == "B" else 0)):
            if not state.contact(kind):
                raise ValueError("fresh sink bank exhausted")
    return state.alive * state.alive


def unit_overlap(a, b):
    overlap = sum(x.conjugate() * y for x, y in zip(a, b))
    if abs(overlap) < PHASE_TOL:
        raise ValueError("geometric loop has a zero overlap")
    return overlap / abs(overlap)


def geometric_loop(orientation):
    if orientation == 0:
        return 1 + 0j
    if orientation not in (-1, 1):
        raise ValueError("unknown loop orientation")
    # Rays need no positive normalization factor in unit_overlap.
    rays = ((1 + 0j, 0j), (1 + 0j, 1 + 0j), (1 + 0j, orientation * 1j))
    return math.prod(unit_overlap(a, b) for a, b in zip(rays, rays[1:] + rays[:1]))


def ramsey_state(visible, orientation):
    phase = 1 + 0j
    gate = cmath.exp(1j * THETA)
    for kind in KINDS:
        for _ in range(visible[kind]):
            phase *= gate
    return phase * geometric_loop(orientation)


def quadrature_readings(rng, phase):
    def shots(component):
        probability = min(1.0, max(0.0, (1 + component) / 2))
        return int(rng.binomial(RAMSEY_SHOTS, probability))
    return {"issued_per_quadrature": RAMSEY_SHOTS,
            "x_plus": shots(phase.real), "y_plus": shots(phase.imag)}


def decay_reading(rng, visible, hidden_b):
    survival = decay_survival(visible, hidden_b)
    return {"issued": SHOTS, "survived": int(rng.binomial(SHOTS, float(survival)))}


def issue(folder):
    rng = np.random.default_rng(SEED)
    calibration = []
    for kind in KINDS:
        encounters = {k: CAL_CONTACTS if k == kind else 0 for k in KINDS}
        for _ in range(CAL_REPS):
            calibration.append({"tagged": encounters, "decay": decay_reading(rng, encounters, 0)})
    routes, vault, pairs = {}, {}, []

    def save(family, counts, loop, phase, ramsey, hidden_b=0):
        key = rng.bytes(12).hex()
        if key in routes:
            raise ValueError("repeated opaque join ID")
        routes[key] = {"tagged": counts, "loop_orientation": loop, "ramsey": ramsey}
        vault[key] = {"family": family, "phase": [phase.real, phase.imag], "hidden_B": hidden_b,
                      "decay": decay_reading(rng, counts, hidden_b)}
        return key

    def matched(counts_a, loop_a, counts_b, loop_b):
        za, zb = ramsey_state(counts_a, loop_a), ramsey_state(counts_b, loop_b)
        assert (sum(counts_a.values()) + EXTRA * loop_a -
                sum(counts_b.values()) - EXTRA * loop_b) % 128 == 0
        if abs(za - zb) > PHASE_TOL:
            raise ValueError("the geometric pair did not match")
        return za, zb, quadrature_readings(rng, za)

    for index in range(REPS):
        short = {"A": int(rng.integers(25, 56)), "B": int(rng.integers(15, 33))}
        long = {"A": short["A"], "B": short["B"] + EXTRA}
        loop_s, loop_l = (1, 0) if index % 2 == 0 else (0, -1)
        za, zb, shared_ramsey = matched(short, loop_s, long, loop_l)
        src = save("geometric_short", short, loop_s, za, shared_ramsey)
        dst = save("geometric_long", long, loop_l, zb, shared_ramsey)
        hidden = save("matched_bypass", short, loop_s, za, shared_ramsey, hidden_b=EXTRA)
        # Equal count, different independently calibrated local channels.
        mixed = {"A": short["A"] - EXTRA, "B": short["B"] + EXTRA}
        ma, mb, mix_ramsey = matched(short, 0, mixed, 0)
        mlo = save("mix_low", short, 0, ma, mix_ramsey)
        mhi = save("mix_high", mixed, 0, mb, mix_ramsey)
        pairs.append({"geometric": [src, dst], "equal_total": [mlo, mhi], "bypass": [src, hidden]})
    write(folder / "public.json", {"calibration": calibration, "routes": routes})
    write(folder / "vault.json", {"routes": vault, "pairs": pairs})


def hazard(observation):
    return -math.log(observation["survived"] / observation["issued"])


def forecast(folder):
    packet = read(folder / "public.json")
    rates = {}
    for kind in KINDS:
        pure = [row for row in packet["calibration"]
                if row["tagged"][kind] > 0 and row["tagged"][kind] == sum(row["tagged"].values())]
        rates[kind] = mean(hazard(row["decay"]) / row["tagged"][kind] for row in pure)
    pooled = mean(rates.values())
    calls = {}
    for key, row in packet["routes"].items():
        contacts = row["tagged"]
        h = math.fsum(contacts[k] * rates[k] for k in KINDS)
        pool_h = pooled * sum(contacts.values())
        calls[key] = {"typed": {"hazard": h, "survival": math.exp(-h)},
                      "pooled": {"hazard": pool_h, "survival": math.exp(-pool_h)}}
    write(folder / "forecasts.json", {"calibrated_hazard_per_contact": rates,
                                     "calls": calls, "public_sha256": digest(folder / "public.json")})


def score(folder):
    packet, vault, fx = (read(folder / filename) for filename in
                         ("public.json", "vault.json", "forecasts.json"))
    assert fx["public_sha256"] == digest(folder / "public.json")
    public, truth, calls = packet["routes"], vault["routes"], fx["calls"]
    assert public.keys() == truth.keys() == calls.keys()

    def errors(key, model):
        result = truth[key]["decay"]
        observation = {"hazard": hazard(result), "survival": result["survived"] / result["issued"]}
        return {k: abs(calls[key][model][k] / v - 1) for k, v in observation.items()}

    def disjoint(a, b):
        lo, hi = sorted((a, b))
        return hi * (1-TOL) > lo * (1+TOL)

    def separated(first, second):
        a, b = (truth[k]["decay"] for k in (first, second))
        return disjoint(hazard(a), hazard(b)) and disjoint(a["survived"]/a["issued"],
                                                           b["survived"]/b["issued"])

    def ramsey_match(a, b):
        distance = abs(complex(*truth[a]["phase"]) - complex(*truth[b]["phase"]))
        return distance, distance <= PHASE_TOL and public[a]["ramsey"] == public[b]["ramsey"]

    def both_pass(pair, model):
        return all(max(errors(k, model).values()) <= TOL for k in pair)

    details = []
    all_matched_keys = []
    for pair in vault["pairs"]:
        short, long = pair["geometric"]
        mix_a, mix_b = pair["equal_total"]
        base, hidden = pair["bypass"]
        delta, matched = ramsey_match(short, long)
        mix_delta, mix_matched = ramsey_match(mix_a, mix_b)
        all_matched_keys.extend((short, long, mix_a, mix_b))
        details.append({
            "ids": pair, "ramsey_distance": delta, "mix_ramsey_distance": mix_delta,
            "geometric_ramsey_matched": matched,
            "geometric_decay_bands_disjoint": separated(short, long),
            "geometric_typed_pass": both_pass(pair["geometric"], "typed"),
            "equal_total_ramsey_matched": mix_matched,
            "equal_total_decay_bands_disjoint": separated(mix_a, mix_b),
            "equal_total_typed_pass": both_pass(pair["equal_total"], "typed"),
            "equal_total_pooled_pass": both_pass(pair["equal_total"], "pooled"),
            "bypass_exact": public[base] == public[hidden] and calls[base] == calls[hidden]
                            and separated(base, hidden),
        })

    tally = {k: sum(row[k] for row in details)
             for k, v in details[0].items() if isinstance(v, bool)}
    bank = SinkBank(remaining=1)
    assert bank.contact("A")
    before = (bank.remaining, bank.alive)
    finite_refusal = not bank.contact("B") and (bank.remaining, bank.alive) == before
    checks = {key: value == REPS for key, value in tally.items()
              if not key.endswith("_pass")}
    checks.update({"geometric_typed_pass": tally["geometric_typed_pass"] >= 30,
                   "equal_total_typed_pass": tally["equal_total_typed_pass"] >= 30,
                   "equal_total_pooled_fails": tally["equal_total_pooled_pass"] == 0,
                   "finite_sink_refusal": finite_refusal})
    summary = {
        "verdict": "PASS" if all(checks.values()) else "FAIL", "checks": checks,
        "pairs_per_family": REPS, "issued_routes": len(truth), "pair_counts": tally,
        "max_geometric_ramsey_phasor_difference": max(row["ramsey_distance"] for row in details),
        "max_typed_errors": {k: max(errors(key, "typed")[k] for key in all_matched_keys)
                             for k in ("hazard", "survival")},
        "max_bypass_true_survival_gap": max(abs(truth[a]["decay"]["survived"]/SHOTS -
                                               truth[b]["decay"]["survived"]/SHOTS)
                                            for a, b in (row["bypass"] for row in vault["pairs"])),
        "public_sha256": digest(folder / "public.json"),
        "vault_sha256": digest(folder / "vault.json"),
        "forecasts_sha256": digest(folder / "forecasts.json"),
    }
    write(folder / "score.json", {**summary, "pairs": details,
                                 "per_route_errors": {k: {m: errors(k, m) for m in ("typed", "pooled")}
                                                      for k in truth}})
    print(json.dumps(summary, indent=2, sort_keys=True))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("issue", "forecast", "score"))
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    if args.stage == "issue":
        args.directory.mkdir()
    {"issue": issue, "forecast": forecast, "score": score}[args.stage](args.directory)


if __name__ == "__main__":
    main()
