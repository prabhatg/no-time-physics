"""LAW-0066: finite relay escape, composition, and hidden coherent return."""
import argparse
from fractions import Fraction
from hashlib import sha256
import json
import math
from pathlib import Path
from statistics import mean

import numpy as np


SEED = 660066
REPS = 32
CAL_REPS = 24
SHOTS = 40_000_000
TOL = 0.01
PHASE_STEP = math.pi / 19
C, S = Fraction(4, 5), Fraction(3, 5)
GAMMA, ESCAPE = Fraction(3, 5), Fraction(4, 5)
REF_GATES = 2


def read(path):
    return json.loads(path.read_bytes())


def write(path, data):
    path.write_text(json.dumps(data, indent=2, sort_keys=True, allow_nan=False) + "\n")


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def rotate(state, a, b, c, s):
    assert c*c + s*s == 1 and a != b
    x, y = state[a], state[b]
    state[a], state[b] = c*x - s*y, s*x + c*y
    assert state[a]**2 + state[b]**2 == x*x + y*y


def gate(state, depth, effect, sign=1):
    near = len(state)
    state.extend(Fraction(0) for _ in range(depth + 1))
    rotate(state, 0, near, C, S)
    relays = range(near + 1, near + 1 + depth)
    for cell in relays:
        rotate(state, near, cell, GAMMA, ESCAPE)
    if effect == "return":
        for cell in reversed(relays):
            rotate(state, near, cell, GAMMA, -ESCAPE)
    elif effect == "dephase":
        state[near] *= sign
    elif effect != "forward":
        raise ValueError("unknown reservoir operation")
    rotate(state, 0, near, C, -S)


def survival(path):
    if any(effect == "dephase" for _, effect in path):
        # Only one-gate dephasing controls are issued. The two branches
        # carry equal weights, and neither branch discards a population.
        assert len(path) == 1
        return mean(survival_branch(path, bit) for bit in (1, -1))
    return survival_branch(path, 1)


def survival_branch(path, sign):
    state = [Fraction(1)]
    for depth, effect in path:
        gate(state, depth, effect, sign)
    assert sum(x*x for x in state) == 1
    return state[0]**2


def ramsey(rng, progress):
    phase = progress * PHASE_STEP
    return {"shots": SHOTS,
            "x_plus": int(rng.binomial(SHOTS, (1+math.cos(phase))/2)),
            "y_plus": int(rng.binomial(SHOTS, (1+math.sin(phase))/2))}


def decay(rng, probability):
    return {"issued": SHOTS, "survived": int(rng.binomial(SHOTS, float(probability)))}


def issue(folder):
    rng = np.random.default_rng(SEED)
    def tag():
        return rng.bytes(12).hex()

    def public_path(depths, effect="forward"):
        return [{"progress": tag(), "depth": int(d), "recorded_effect": effect} for d in depths]

    probe_target, probe_relay = [Fraction(1), Fraction(0)], [Fraction(1), Fraction(0)]
    rotate(probe_target, 0, 1, C, S)
    rotate(probe_relay, 0, 1, GAMMA, ESCAPE)
    reference = [(17, "forward"), (18, "forward")]
    calibration = {
        "isolated_target": [decay(rng, probe_target[0]**2) for _ in range(CAL_REPS)],
        "isolated_relay": [decay(rng, probe_relay[0]**2) for _ in range(CAL_REPS)],
        "reference": [{"progress": REF_GATES, "ramsey": ramsey(rng, REF_GATES),
                       "decay": decay(rng, survival(reference))} for _ in range(CAL_REPS)],
    }
    routes, hidden, pairs, joins = {}, {}, [], []

    def save(family, public, actual=None, shared=None):
        key = tag()
        if key in routes:
            raise ValueError("duplicate route key")
        if actual is None:
            actual = [(g["depth"], g["recorded_effect"]) for g in public]
        routes[key] = {"gates": public}
        hidden[key] = {"family": family, "executed": actual,
                       "ramsey": ramsey(rng, len(public)) if shared is None else shared,
                       "decay": decay(rng, survival(actual))}
        return key

    for rep in range(REPS):
        # Main held-out transfer and its visibility/return controls.
        depths = [int(x) for x in rng.integers(14, 20, int(rng.integers(2, 7)))]
        route = public_path(depths)
        shared = ramsey(rng, len(route))
        escaped = save("escape_unseen", route, shared=shared)
        hidden_return = save("hidden_return", route,
                             [(depths[0], "return")] + [(x, "forward") for x in depths[1:]],
                             shared)
        visible_route = [{**route[0], "recorded_effect": "return"}] + route[1:]
        visible_return = save("visible_return", visible_route, shared=shared)
        pairs.append({"forward": escaped, "bypass": hidden_return, "visible": visible_return})

        left = public_path(rng.integers(14, 20, int(rng.integers(1, 4))))
        right = public_path(rng.integers(14, 20, int(rng.integers(1, 4))))
        joins.append([save("left", left), save("right", right), save("joined", left + right)])

        save("memory_gradient", public_path([rep % 14]))
        save("pure_dephase", public_path([0], "dephase"))

    write(folder / "public.json", {"calibration": calibration, "routes": routes})
    write(folder / "vault.json", {"routes": hidden, "pairs": pairs, "joins": joins})


def fraction(result):
    return result["survived"] / result["issued"]


def angle(record):
    return math.atan2(2*record["y_plus"]/record["shots"] - 1,
                      2*record["x_plus"]/record["shots"] - 1)


def forecast(folder):
    packet = read(folder / "public.json")
    cal = packet["calibration"]
    c2 = mean(map(fraction, cal["isolated_target"]))
    relay = math.sqrt(mean(map(fraction, cal["isolated_relay"])))
    refs = cal["reference"]
    phase_ref = mean(angle(row["ramsey"]) for row in refs)
    hazard_ref = mean(-math.log(fraction(row["decay"])) for row in refs)
    ref_progress = refs[0]["progress"]
    calls = {}
    for key, row in packet["routes"].items():
        gates = row["gates"]
        if len({gate["progress"] for gate in gates}) != len(gates):
            raise ValueError("reused progress tag")
        probabilities = []
        for info in gates:
            r = relay**info["depth"]
            case = info["recorded_effect"]
            remaining = (1-c2)*r
            if case == "return":
                probabilities.append(1.0)
            elif case == "dephase":
                probabilities.append(c2*c2 + remaining*remaining)
            elif case == "forward":
                probabilities.append((c2 + remaining)**2)
            else:
                raise ValueError("unknown visible relay rule")
        ratio = len(gates) / ref_progress
        phase = phase_ref * ratio
        calls[key] = {"progress_ratio": ratio, "phase": phase,
                      "x": (1+math.cos(phase))/2, "y": (1+math.sin(phase))/2,
                      "scalar_survival": math.exp(-hazard_ref*ratio),
                      "mechanism_survival": math.prod(probabilities)}
    write(folder / "forecasts.json", {"calls": calls, "phase_ref": phase_ref,
                                     "hazard_ref": hazard_ref,
                                     "public_sha256": digest(folder / "public.json")})


def relative(actual, reference):
    return abs(actual/reference - 1)


def score(folder):
    packet, vault, fx = (read(folder / n) for n in ("public.json", "vault.json", "forecasts.json"))
    assert fx["public_sha256"] == digest(folder / "public.json")
    public, truth, calls = packet["routes"], vault["routes"], fx["calls"]
    assert public.keys() == truth.keys() == calls.keys()
    details = {}
    for key, true in truth.items():
        p = fraction(true["decay"])
        r = true["ramsey"]
        call = calls[key]
        phase_ratio = angle(r) / fx["phase_ref"]
        hazard_ratio = -math.log(p) / fx["hazard_ref"]
        details[key] = {
            "phase_ratio_error": relative(phase_ratio, call["progress_ratio"]),
            "hazard_ratio_error": relative(hazard_ratio, call["progress_ratio"]),
            "x_error": abs(call["x"] - r["x_plus"]/r["shots"]),
            "y_error": abs(call["y"] - r["y_plus"]/r["shots"]),
            "scalar_survival_error": relative(call["scalar_survival"], p),
            "mechanism_survival_error": relative(call["mechanism_survival"], p),
        }

    families = {}
    for name in ("escape_unseen", "memory_gradient", "pure_dephase", "visible_return"):
        rows = [details[k] for k, row in truth.items() if row["family"] == name]
        families[name] = {
            "issued": len(rows),
            "scalar_passes": sum(max(row[k] for k in ("phase_ratio_error", "hazard_ratio_error",
                                                      "x_error", "y_error", "scalar_survival_error")) <= TOL
                                 for row in rows),
            "mechanism_passes": sum(row["mechanism_survival_error"] <= TOL for row in rows),
            "worst": {k: max(row[k] for row in rows) for k in rows[0]},
        }

    joins = []
    for a, b, joined in vault["joins"]:
        phase_gap = relative(angle(truth[joined]["ramsey"]),
                             angle(truth[a]["ramsey"]) + angle(truth[b]["ramsey"]))
        join_gap = relative(fraction(truth[joined]["decay"]),
                            fraction(truth[a]["decay"])*fraction(truth[b]["decay"]))
        joins.append({"phase_relative_error": phase_gap, "survival_relative_error": join_gap,
                      "pass": max(phase_gap, join_gap) <= TOL})

    pairs = []
    for pair in vault["pairs"]:
        f, b = pair["forward"], pair["bypass"]
        lo, hi = sorted(fraction(truth[k]["decay"]) for k in (f, b))
        pairs.append({
            "ids": pair, "gap": hi-lo,
            "exact_public_bypass": (public[f] == public[b] and calls[f] == calls[b]
                                    and truth[f]["ramsey"] == truth[b]["ramsey"]
                                    and hi*(1-TOL) > lo*(1+TOL)),
        })
    checks = {
        "unseen_scalar_transfer": families["escape_unseen"]["scalar_passes"] >= 30,
        "fresh_junction_composition": sum(row["pass"] for row in joins) >= 30,
        "memory_gradient": families["memory_gradient"]["mechanism_passes"] >= 30,
        "phase_random_retained": families["pure_dephase"]["mechanism_passes"] >= 30,
        "visible_return_mechanism": families["visible_return"]["mechanism_passes"] >= 30,
        "visible_return_breaks_scalar": families["visible_return"]["scalar_passes"] == 0,
        "hidden_return_exact": sum(row["exact_public_bypass"] for row in pairs) == REPS,
    }
    summary = {
        "verdict": "PASS" if all(checks.values()) else "FAIL", "checks": checks, "families": families,
        "issued_routes": len(truth), "composition_passes": sum(row["pass"] for row in joins),
        "max_join_errors": {k: max(row[k] for row in joins)
                            for k in ("phase_relative_error", "survival_relative_error")},
        "exact_bypasses": sum(row["exact_public_bypass"] for row in pairs),
        "max_bypass_observed_survival_gap": max(row["gap"] for row in pairs),
        "exact_regime_survival": {case: str(survival([(d, effect)]))
                                  for case, (d, effect) in {
                                      "no_escape_coherent": (0, "forward"),
                                      "pure_dephase": (0, "dephase"),
                                      "coherent_reversal": (14, "return"),
                                      "deep_escape": (14, "forward")}.items()},
        "public_sha256": digest(folder / "public.json"), "vault_sha256": digest(folder / "vault.json"),
        "forecasts_sha256": digest(folder / "forecasts.json"),
    }
    write(folder / "score.json", {**summary, "per_route_errors": details,
                                 "join_details": joins, "matched_pairs": pairs})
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
