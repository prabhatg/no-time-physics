"""Open the issued target file after the forecast commit."""

import argparse
import json
from fractions import Fraction as F
from pathlib import Path

TAPS = ("near_forward", "near_return", "far_forward", "far_return")


def series(call):
    return [call["observations"][mark] for mark in call["marks"]]


def first_nonzero(rows, channel):
    if channel == "load":
        return next((n for n, row in enumerate(rows) if F(row[channel])), None)
    return next((n for n, row in enumerate(rows) if F(row[channel][0])), None)


def score(forecasts, vault):
    calls, targets = forecasts["cases"], vault["targets"]
    if calls.keys() != targets.keys():
        raise ValueError("Forecast case IDs differ from issued IDs")
    cases = {}
    for key, target in targets.items():
        call = calls[key]
        rows = series(call)
        exact = call["observations"] == target["observations"]
        inventory = all(row["energy"] == target["energy"] and row["angular"] == target["angular"] for row in rows)
        recoil = F(rows[target["return_rank"]]["source"]) - F(target["open_source"])
        launch = not F(target["angular"]) or (
            F(rows[target["load_rank"]]["load"]) == F(target["first_load"])
            and F(rows[target["near_rank"]]["near_return"][0]) == F(target["reflected"])
            and F(rows[target["far_rank"]]["far_return"][0]) == F(target["reflected"])
        )
        onsets = {tap: first_nonzero(rows, tap) for tap in (*TAPS, "load")}
        expected_onsets = {
            "near_forward": target["near_launch_rank"], "far_forward": target["far_launch_rank"],
            "near_return": target["near_rank"], "far_return": target["far_rank"],
            "load": target["load_rank"],
        } if F(target["angular"]) else dict.fromkeys((*TAPS, "load"))
        cases[key] = {
            "exact": exact, "ledger": inventory, "cuts": len(rows),
            "clock_and_angle_comparisons": len(rows) * len(TAPS) * 4,
            "rank": onsets == expected_onsets, "onsets": onsets,
            "launch_budget": launch, "signed_recoil": recoil == F(target["source_extra"]),
            "open_no_return_rejected": recoil != 0,
            "identity_rejected": first_nonzero(rows, "near_forward") is not None,
            "open_early_matches": [row["source"] for row in rows[:target["return_rank"]]] == target["open_early"],
        }
    pairs = []
    for a, b in vault["pairs"]:
        ta = targets[a]
        rows_a, rows_b = series(calls[a]), series(calls[b])
        near_a = list(map(F, rows_a[ta["near_rank"]]["near_return"]))
        near_b = list(map(F, rows_b[ta["near_rank"]]["near_return"]))
        bas = F(ta["open_source"])
        rank = ta["return_rank"]
        delta_a, delta_b = (F(rows[rank]["source"]) - bas for rows in (rows_a, rows_b))
        pairs.append({
            "members": [a, b],
            "source_exact_until_return": all(
                rows_a[n]["source"] == rows_b[n]["source"] for n in range(rank)
            ),
            "equal_echo_energy_and_clocks": near_a[1:4] == near_b[1:4],
            "equal_even_angle": near_a[4] + near_a[5] == near_b[4] + near_b[5],
            "opposite_return_momentum": near_a[0] == -near_b[0] != 0,
            "opposite_angle_contrast": near_a[4] - near_a[5] == near_b[5] - near_b[4] != 0,
            "opposite_extra_source_recoil": delta_a == -delta_b != 0,
            "first_return_rank": rank,
        })

    mirrors = []
    for a, b in vault["mirrors"]:
        def mirrored(left, right, tap):
            obs_a, obs_b = (list(map(F, row[tap])) for row in (left, right))
            return obs_a[0] == -obs_b[0] and obs_a[1:4] == obs_b[1:4] and obs_a[4:] == obs_b[4:][::-1]
        mirrors.append(all(
            F(left["source"]) == -F(right["source"]) and F(left["load"]) == -F(right["load"])
            and left["energy"] == right["energy"] and F(left["angular"]) == -F(right["angular"])
            and all(mirrored(left, right, tap) for tap in TAPS)
            for left, right in zip(series(calls[a]), series(calls[b]), strict=True)
        ))
    zeros = [all(all(x == "0" for x in row[tap]) and row["source"] == row["load"] == "0"
                 for row in series(calls[key]) for tap in TAPS) for key in vault["zeros"]]
    summary = {
        "case_count": len(cases), "exact_cases": sum(row["exact"] for row in cases.values()),
        "conserved_cases": sum(row["ledger"] for row in cases.values()),
        "conserved_cuts": sum(row["cuts"] for row in cases.values() if row["ledger"]),
        "witness_cuts": sum(row["cuts"] for row in cases.values()),
        "clock_and_angle_comparisons": sum(row["clock_and_angle_comparisons"] for row in cases.values()),
        "presentation_order_matches": forecasts["order_matches"],
        "onset_rank_matches": sum(row["rank"] for row in cases.values()),
        "first_launch_matches": sum(row["launch_budget"] for row in cases.values()),
        "first_recoil_matches": sum(row["signed_recoil"] for row in cases.values()),
        "early_open_matches": sum(row["open_early_matches"] for row in cases.values()),
        "no_return_rival_rejections": sum(row["open_no_return_rejected"] for row in cases.values()),
        "identity_rival_rejections": sum(row["identity_rejected"] for row in cases.values()),
        "reciprocal_load_pairs": sum(all(v for k, v in pair.items()
                                         if k not in ("members", "first_return_rank")) for pair in pairs),
        "sign_mirrors": sum(mirrors), "zero_controls": sum(zeros),
    }
    summary["registered_pass"] = (
        len(cases) == 64 and all(summary[key] == 64 for key in (
            "exact_cases", "conserved_cases", "presentation_order_matches",
            "onset_rank_matches", "first_launch_matches", "first_recoil_matches", "early_open_matches"))
        and summary["no_return_rival_rejections"] == summary["identity_rival_rejections"] == 56
        and summary["reciprocal_load_pairs"] == len(pairs) == 24
        and summary["sign_mirrors"] == len(mirrors) == summary["zero_controls"] == len(zeros) == 8
    )
    return {"summary": summary, "cases": cases, "pairs": pairs}


if __name__ == "__main__":
    arg = argparse.ArgumentParser()
    arg.add_argument("predictions", type=Path)
    arg.add_argument("vault", type=Path)
    arg.add_argument("score", type=Path)
    args = arg.parse_args()
    result = score(json.loads(args.predictions.read_text()), json.loads(args.vault.read_text()))
    with args.score.open("x") as out:
        json.dump(result, out, indent=2, sort_keys=True)
        out.write("\n")
    print(json.dumps(result["summary"], indent=2, sort_keys=True))
