"""LAW-0065. Coherent sink histories with prescribed local rotations."""
import argparse
from collections import Counter
from fractions import Fraction
from hashlib import sha256
import json
import math
from pathlib import Path
from statistics import mean

import numpy as np


SEED = 650065
REPS = 32
CAL_REPS = 16
SHOTS = 4_000_000
TOL = 0.01
KINDS = ("A", "B")
ROTATION = {"A": (Fraction(4, 5), Fraction(3, 5)), "B": (Fraction(3, 5), Fraction(4, 5))}
PHASE_PER_PULSE = math.pi / 17


def read(path):
    return json.loads(path.read_bytes())


def write(path, data):
    path.write_text(json.dumps(data, indent=2, sort_keys=True, allow_nan=False) + "\n")


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def exact_trajectory(operations):
    """Single excitation, including persistent amplitudes in reused modes."""
    alive, reservoir = Fraction(1), {}
    for tag, kind, sign in operations:
        c, s = ROTATION[kind]
        assert c*c + s*s == 1 and sign in (-1, 1)
        old = reservoir.get(tag, Fraction(0))
        alive, reservoir[tag] = c*alive - sign*s*old, sign*s*alive + c*old
        assert alive*alive + sum(a*a for a in reservoir.values()) == 1
    return alive*alive


def one_shot_readout(rng, n_pulses):
    phase = n_pulses * PHASE_PER_PULSE
    return {"ramsey_shots": SHOTS,
            "x_plus": int(rng.binomial(SHOTS, (1+math.cos(phase))/2)),
            "y_plus": int(rng.binomial(SHOTS, (1+math.sin(phase))/2))}


def decay_readout(rng, operations):
    probability = exact_trajectory(operations)
    return {"decay_shots": SHOTS, "survived": int(rng.binomial(SHOTS, float(probability)))}


def issue(folder):
    rng = np.random.default_rng(SEED)
    def nonce():
        return rng.bytes(10).hex()

    calibration = [{"kind": k, **one_shot_readout(rng, 1),
                    **decay_readout(rng, [[nonce(), k, 1]])}
                   for k in KINDS for _ in range(CAL_REPS)]
    routes, vault, match = {}, {}, []

    def save(family, logged, ramsey, actual=None):
        key = nonce()
        if key in routes:
            raise ValueError("repeated opaque join id")
        executed = logged if actual is None else actual
        routes[key] = {"operations": logged}
        vault[key] = {"family": family, "executed": executed, "ramsey": ramsey,
                      "decay": decay_readout(rng, executed)}
        return key

    for _ in range(REPS):
        individual = [(nonce(), k) for k in ("A", "B", "A")]
        steps = int(rng.integers(2, 9))
        route = []
        for i in rng.integers(0, len(individual), steps):
            tag, kind = individual[int(i)]
            route.append([tag, kind, int(rng.choice((-1, 1)))])
        save("novel", route, one_shot_readout(rng, steps))

        # Fresh and reused routes have identical signed source commands.
        tag, other = nonce(), nonce()
        sign = int(rng.choice((-1, 1)))
        fresh = [[tag, "A", sign], [other, "A", -sign]]
        reused = [[tag, "A", sign], [tag, "A", -sign]]
        assert exact_trajectory(fresh) == Fraction(256, 625) and exact_trajectory(reused) == 1
        paired_ramsey = one_shot_readout(rng, 2)
        a = save("fresh", fresh, paired_ramsey)
        b = save("reused_inverse", reused, paired_ramsey)
        c = save("misbound_identity", fresh, paired_ramsey, actual=reused)

        # These are different causal orders on a *shared target*, not
        # different software schedules of commuting disjoint operations.
        tag_a, tag_b = nonce(), nonce()
        a_sign, b_sign = (int(x) for x in rng.choice((-1, 1), 2))
        ap, am = [tag_a, "A", a_sign], [tag_a, "A", -a_sign]
        bp, bm = [tag_b, "B", b_sign], [tag_b, "B", -b_sign]
        cancel, crossed = [ap, am, bp, bm], [ap, bp, am, bm]
        assert exact_trajectory(cancel) == 1
        assert exact_trajectory(crossed) == Fraction(599**2, 625**2)
        phase = one_shot_readout(rng, 4)
        d = save("adjacent_inverse", cancel, phase)
        e = save("crossed_order", crossed, phase)
        match.append({"reuse": [a, b], "bypass": [a, c], "order": [d, e]})

    write(folder / "public.json", {"calibration": calibration, "routes": routes})
    write(folder / "vault.json", {"routes": vault, "matched": match})


def ramsey_fractions(row):
    return {k: row[k + "_plus"] / row["ramsey_shots"] for k in ("x", "y")}


def estimated_survival(ops, rotations):
    # Independently calibrated floating recurrence. The oracle uses exact
    # rational rotations, unavailable as inputs to this recurrence.
    alive, amplitudes = 1.0, {}
    for tag, kind, sign in ops:
        c, s = rotations[kind]
        x = amplitudes.get(tag, 0.0)
        alive, amplitudes[tag] = c*alive - sign*s*x, sign*s*alive + c*x
    return min(1.0, max(0.0, alive*alive))


def forecast(folder):
    packet = read(folder / "public.json")
    refs = packet["calibration"]
    rotations = {}
    for kind in KINDS:
        survival = mean(row["survived"] / row["decay_shots"] for row in refs if row["kind"] == kind)
        rotations[kind] = math.sqrt(survival), math.sqrt(1-survival)
    theta = math.atan2(mean(2*ramsey_fractions(row)["y"] - 1 for row in refs),
                       mean(2*ramsey_fractions(row)["x"] - 1 for row in refs))
    calls = {}
    for key, route in packet["routes"].items():
        ops = route["operations"]
        types = {}
        for tag, kind, sign in ops:
            if ((tag in types and types[tag] != kind) or kind not in rotations
                    or sign not in (-1, 1)):
                raise ValueError("inconsistent physical mode identity")
            types[tag] = kind
        calls[key] = {"survival": estimated_survival(ops, rotations),
                      "x": (1 + math.cos(len(ops)*theta))/2,
                      "y": (1 + math.sin(len(ops)*theta))/2,
                      "fresh_only": math.prod(rotations[k][0]**2 for _, k, _ in ops),
                      "order_blind": estimated_survival(sorted(ops), rotations)}
    write(folder / "forecasts.json", {"calls": calls, "public_sha256": digest(folder / "public.json")})


def score(folder):
    packet, vault, forecasts = (read(folder / file) for file in
                                ("public.json", "vault.json", "forecasts.json"))
    assert forecasts["public_sha256"] == digest(folder / "public.json")
    public, truth, calls = packet["routes"], vault["routes"], forecasts["calls"]
    assert calls.keys() == public.keys() == truth.keys()

    def survival(key):
        row = truth[key]["decay"]
        return row["survived"] / row["decay_shots"]

    def errors(key):
        outcome = {"survival": survival(key), **ramsey_fractions(truth[key]["ramsey"])}
        return {k: abs(value-calls[key][k]) for k, value in outcome.items()}

    def passes(pair):
        return all(max(errors(key).values()) <= TOL for key in pair)

    def both_survive_forecast(pair, comparator):
        return all(abs(calls[key][comparator]-survival(key)) <= TOL for key in pair)

    def exact_phase(a, b):
        return truth[a]["ramsey"] == truth[b]["ramsey"]

    def separated(a, b):
        return abs(survival(a)-survival(b)) > 2*TOL

    audit = []
    for row in vault["matched"]:
        a, b = row["reuse"]
        p, q = row["order"]
        short, aliased = row["bypass"]
        audit.append({
            "ids": row,
            "reuse_matched_ramsey_and_separated_survival": exact_phase(a, b) and separated(a, b),
            "reuse_prediction": passes(row["reuse"]),
            "fresh_only_prediction": both_survive_forecast(row["reuse"], "fresh_only"),
            "order_matched_multiset_and_ramsey": (
                Counter(map(tuple, public[p]["operations"])) == Counter(map(tuple, public[q]["operations"]))
                and exact_phase(p, q) and separated(p, q)
            ),
            "ordered_prediction": passes(row["order"]),
            "order_blind_prediction": both_survive_forecast(row["order"], "order_blind"),
            "bypass_exact": (public[short] == public[aliased] and calls[short] == calls[aliased]
                             and exact_phase(short, aliased) and separated(short, aliased)),
        })
    tallies = {k: sum(row[k] for row in audit) for k, v in audit[0].items() if isinstance(v, bool)}
    novel = [i for i, row in truth.items() if row["family"] == "novel"]
    nominal = [i for i in truth if truth[i]["family"] != "misbound_identity"]
    checks = {"unseen": sum(passes([i]) for i in novel) >= 30,
              "reuse_match": tallies["reuse_matched_ramsey_and_separated_survival"] == REPS,
              "reuse_prediction": tallies["reuse_prediction"] >= 30,
              "fresh_only_fails": tallies["fresh_only_prediction"] == 0,
              "order_match": tallies["order_matched_multiset_and_ramsey"] == REPS,
              "ordered_prediction": tallies["ordered_prediction"] >= 30,
              "order_blind_fails": tallies["order_blind_prediction"] == 0,
              "bypass": tallies["bypass_exact"] == REPS}
    summary = {
        "verdict": "PASS" if all(checks.values()) else "FAIL",
        "checks": checks, "pair_counts": tallies, "issued_routes": len(truth),
        "unseen_passed": sum(passes([i]) for i in novel), "replicates_per_family": REPS,
        "largest_nominal_absolute_error": {k: max(errors(i)[k] for i in nominal)
                                           for k in ("survival", "x", "y")},
        "order_survival_exact": {"adjacent": str(exact_trajectory(truth[vault["matched"][0]["order"][0]]["executed"])),
                                 "crossed": str(exact_trajectory(truth[vault["matched"][0]["order"][1]]["executed"]))},
        "largest_bypass_survival_gap": max(abs(survival(a)-survival(b))
                                            for a, b in (row["bypass"] for row in vault["matched"])),
        "audited_unitary_contacts": sum(len(row["executed"]) for row in truth.values()) + len(packet["calibration"]),
        "public_sha256": digest(folder / "public.json"), "vault_sha256": digest(folder / "vault.json"),
        "forecasts_sha256": digest(folder / "forecasts.json"),
    }
    write(folder / "score.json", {**summary, "matched_details": audit,
                                  "per_route_errors": {key: errors(key) for key in truth}})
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
