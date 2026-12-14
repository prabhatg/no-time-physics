"""Read the precommitted predictions and open the procedurally sealed targets."""

import argparse
import json
from pathlib import Path

SIGNALS = ("phase_delta", "hazard_delta", "plus_x", "minus_x", "guide_odd", "source_a_odd")
READOUTS = SIGNALS[:4]
TOL = 1e-12


def observation_rows(case):
    for mark in case["marks"]:
        yield case["observations"][mark]


def before(case, channel):
    ranks = {mark: index for index, mark in enumerate(case["marks"])}
    onset = case["chronology"][channel]
    if any(mark is None for mark in onset.values()):
        return None
    return min(onset, key=lambda station: ranks[onset[station]])


def settled(case):
    last = case["ledger"][-1]
    return {
        "rotors": [last["A"], last["B"]],
        "inventory": last["total"],
        "reads": {station: [sample[k] for k in READOUTS]
                  for station, sample in case["observations"][case["marks"][-1]].items()},
    }


def score(predictions, vault):
    cases, targets = predictions["cases"], vault["targets"]
    if cases.keys() != targets.keys():
        raise ValueError("Mismatched issued cases")
    rows = {}
    for key, target in targets.items():
        predicted = cases[key]
        if predicted["observations"].keys() != target["observations"].keys():
            raise ValueError("Mismatched witness marks")
        errors = dict.fromkeys(SIGNALS, 0.0)
        misses = {"energy_only": 0, "half_current": 0}
        odd_nonzero = 0
        for mark, stations in target["observations"].items():
            for station, expected in stations.items():
                actual = predicted["observations"][mark][station]
                for name in SIGNALS:
                    errors[name] = max(errors[name], abs(actual[name] - expected[name]))
                if abs(expected["plus_x"] - expected["minus_x"]) > TOL:
                    odd_nonzero += 1
                for name in misses:
                    misses[name] += max(abs(v - expected[k]) for v, k in zip(
                        actual[name], ("plus_x", "minus_x"), strict=True)) > TOL
        history = predicted["ledger"]
        ledger_ok = (
            all(row["total"] == target["conserved_inventory"] and min(row["ballast_scaled"]) >= 0
                for row in history)
            and history[-1]["A"] == target["endpoint"]["A"]
            and history[-1]["B"] == target["endpoint"]["B"] and history[-1]["carrier"] is None
            and sum(row["operation"] == "handoff" for row in history) == target["handoff_count"]
        )
        rows[key] = {
            "max_error": errors,
            "readout_count": 2 * len(target["observations"]) * len(READOUTS),
            "odd_nonzero": odd_nonzero,
            "wrong_current_misses": misses,
            "ledger_ok": ledger_ok,
            "ledger_checks": len(history),
            "chronology_ok": predicted["chronology"] == target["chronology"],
            "guide_first": before(predicted, "guide_odd"),
            "source_first": before(predicted, "source_a_odd"),
        }

    pairs = []
    for pair in vault["pairs"]:
        direct, other = cases[pair["near"]], cases[pair["far"]]
        pairs.append({
            "members": pair,
            "settled_exact_match": settled(direct) == settled(other),
            "guide_order_exchanges": before(direct, "guide_odd") == "near" and before(other, "guide_odd") == "far",
            "source_order_stays_near_first": before(direct, "source_a_odd") == before(other, "source_a_odd") == "near",
            "both_clock_traces_distinguish": all(
                any(d[station][name] != o[station][name]
                    for d, o in zip(observation_rows(direct), observation_rows(other), strict=True)
                    for station in ("near", "far"))
                for name in ("phase_delta", "hazard_delta")
            ),
            "both_angle_traces_distinguish": all(
                any(d[station][name] != o[station][name]
                    for d, o in zip(observation_rows(direct), observation_rows(other), strict=True)
                    for station in ("near", "far"))
                for name in ("plus_x", "minus_x")
            ),
        })

    controls = []
    for ctl in vault["controls"]:
        neutral, torque = cases[ctl["zero"]], cases[ctl["with_torque"]]
        controls.append(
            before(neutral, "guide_odd") is None and before(neutral, "source_a_odd") is None
            and all(z[station][k] == r[station][k]
                    for z, r in zip(observation_rows(neutral), observation_rows(torque), strict=True)
                    for station in ("near", "far") for k in ("phase_delta", "hazard_delta"))
            and all(z[station]["plus_x"] == z[station]["minus_x"]
                    for z in observation_rows(neutral) for station in ("near", "far"))
        )
    summary = {
        "cases": len(rows),
        "readout_count": sum(row["readout_count"] for row in rows.values()),
        "max_errors": {name: max(row["max_error"][name] for row in rows.values()) for name in SIGNALS},
        "order_invariance": predictions["order_matches"],
        "chronology_passes": sum(row["chronology_ok"] for row in rows.values()),
        "ledger_passes": sum(row["ledger_ok"] for row in rows.values()),
        "ledger_checks": sum(row["ledger_checks"] for row in rows.values()),
        "endpoint_bypasses": sum(row["settled_exact_match"] for row in pairs),
        "matching_route_pairs": sum(all(value for key, value in pair.items() if key != "members") for pair in pairs),
        "zero_torque_controls": sum(controls),
        "nonzero_odd_observations": sum(row["odd_nonzero"] for row in rows.values()),
        "wrong_current_observations": {name: sum(row["wrong_current_misses"][name] for row in rows.values())
                                       for name in ("energy_only", "half_current")},
    }
    summary["registered_pass"] = (
        summary["cases"] == summary["order_invariance"] == summary["chronology_passes"] == summary["ledger_passes"] == 72
        and summary["endpoint_bypasses"] == summary["matching_route_pairs"] == len(pairs) == 32
        and summary["zero_torque_controls"] == len(controls) == 8 and max(summary["max_errors"].values()) <= TOL
        and summary["nonzero_odd_observations"] > 0
        and all(n == summary["nonzero_odd_observations"] for n in summary["wrong_current_observations"].values())
        and predictions["coupling"] == [-2, 1]
    )
    return {"summary": summary, "cases": rows, "pairs": pairs, "controls": controls}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("predictions", type=Path)
    parser.add_argument("vault", type=Path)
    parser.add_argument("result", type=Path)
    args = parser.parse_args()
    result = score(json.loads(args.predictions.read_text()), json.loads(args.vault.read_text()))
    with args.result.open("x") as output:
        json.dump(result, output, sort_keys=True, indent=2, allow_nan=False)
        output.write("\n")
    print(json.dumps(result["summary"], sort_keys=True, indent=2))
