"""Compare full and reciprocal optics, and retain exact nulls."""

import argparse
import json
from pathlib import Path

from score import READOUTS, TOL, observation_rows, settled


def compare_pair(first, second):
    matches = dict.fromkeys(("plus_x", "minus_x", "reciprocal"), True)
    for left, right in zip(observation_rows(first), observation_rows(second), strict=True):
        for station in ("near", "far"):
            a, b = left[station], right[station]
            for key in ("plus_x", "minus_x"):
                matches[key] &= a[key] == b[key]
            matches["reciprocal"] &= a["plus_x"] - a["minus_x"] == b["plus_x"] - b["minus_x"]
    return matches


def replication(forecasts, vault):
    cases, targets = forecasts["cases"], vault["targets"]
    if cases.keys() != targets.keys():
        raise ValueError("Mismatched issued cases")
    errors = []
    for key, target in targets.items():
        submitted = cases[key]["observations"]
        if submitted.keys() != target["observations"].keys():
            raise ValueError("Mismatched witness marks")
        errors.extend(abs(observed[station][name] - submitted[mark][station][name])
                      for mark, observed in target["observations"].items()
                      for station in ("near", "far") for name in READOUTS)
    summary = dict.fromkeys(("exact_nulls", "near_nulls", "null_direction_passes",
                             "near_null_direction_passes", "endpoint_matches", "reciprocal_distinctions"), 0)
    records = []
    for pair in vault["pairs"]:
        a, b = [cases[pair["routes"][station]] for station in ("near", "far")]
        matches = compare_pair(a, b)
        endpoint = settled(a) == settled(b)
        summary["endpoint_matches"] += int(endpoint)
        summary["reciprocal_distinctions"] += int(not matches["reciprocal"])
        null = pair["vanishing_arm"]
        if null:
            other = "minus_x" if null == "plus_x" else "plus_x"
            summary["exact_nulls"] += 1
            summary["null_direction_passes"] += int(matches[null] and not matches[other])
        else:
            summary["near_nulls"] += 1
            summary["near_null_direction_passes"] += int(not matches["plus_x"] and not matches["minus_x"])
        records.append({**pair, "matches": matches, "endpoint": endpoint})
    summary.update({"comparisons": len(errors), "max_error": max(errors)})
    summary["pass"] = (
        summary["exact_nulls"] == summary["null_direction_passes"] == 12
        and summary["near_nulls"] == summary["near_null_direction_passes"] == 12
        and summary["endpoint_matches"] == summary["reciprocal_distinctions"] == 24
        and max(errors) <= TOL
    )
    return {"summary": summary, "pairs": records}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("predictions", type=Path)
    parser.add_argument("vault", type=Path)
    parser.add_argument("score", type=Path)
    args = parser.parse_args()
    result = replication(json.loads(args.predictions.read_text()), json.loads(args.vault.read_text()))
    with args.score.open("x") as output:
        json.dump(result, output, sort_keys=True, indent=2)
        output.write("\n")
    print(json.dumps(result["summary"], sort_keys=True, indent=2))
