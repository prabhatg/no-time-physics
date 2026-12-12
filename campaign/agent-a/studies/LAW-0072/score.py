"""Score the frozen candidate and exact matched controls."""

import argparse
import json
from fractions import Fraction as F
from pathlib import Path

PORTS = ("source", "left", "right")


def series(case):
    return [case["observations"][mark] for mark in case["order"]]


def packet(row, port):
    return list(map(F, row["outgoing"][port]))


def arm_difference(row):
    return packet(row, "left")[0] - packet(row, "right")[0]


def reciprocal(row, port):
    readings = packet(row, port)
    return (readings[4]-readings[5])/2


def score(forecasts, vault):
    calls, targets = forecasts["cases"], vault["targets"]
    if calls.keys() != targets.keys():
        raise ValueError("Forecast and vault case identifiers differ")
    rows = {}
    for key, target in targets.items():
        case = calls[key]
        states = series(case)
        rows[key] = {
            "state_count": len(states),
            "exact": case["observations"] == target["observations"],
            "ledger": case["initial_budget"] == target["initial_budget"]
            and all(row["budget"] == case["initial_budget"] for row in states),
        }

    stiffness, memory_initial, memory_misses = [], 0, 0
    for soft, stiff in vault["stiffness"]:
        pair = [calls[case_id] for case_id in (soft, stiff)]
        a,b = [series(case) for case in pair]
        for case, history in zip(pair,(a,b),strict=True):
            memory_initial += F(case["memoryless"][case["order"][0]]) == arm_difference(history[0]) != 0
            memory_misses += F(case["memoryless"][case["order"][1]]) == 0 and arm_difference(history[1]) != 0
        stiffness.append({
            "members": [soft, stiff],
            "identical_source": all(x["outgoing"]["source"] == y["outgoing"]["source"]
                                    for x,y in zip(a,b,strict=True)),
            "identical_arm_sum": all(
                sum(packet(row,port)[0] for port in ("left","right"))
                == sum(packet(other,port)[0] for port in ("left","right"))
                for row,other in zip(a,b,strict=True)),
            "initial_same_arm_clocks": all(packet(a[0],port)[1:4] == packet(b[0],port)[1:4]
                                           for port in ("left","right")),
            "initial_opposite_reciprocal": all(reciprocal(a[0],port) == -reciprocal(b[0],port) != 0
                                              for port in ("left","right")),
        })

    nulls = []
    for key in vault["nulls"]:
        first, second, *_ = series(calls[key])
        nulls.append({
            "member": key,
            "first_no_packets": all(packet(first,p)[0] == 0 for p in PORTS),
            "first_stored_twist": F(first["stores"][2]) != 0,
            "later_odd_echo": packet(second,"source")[0] == 0
            and packet(second,"left")[0] == -packet(second,"right")[0] != 0,
        })

    prestress = []
    for a,b in vault["prestress"]:
        pairs = list(zip(series(calls[a]),series(calls[b]),strict=True))
        prestress.append({
            "members": [a,b],
            "same_initial_budgets": calls[a]["initial_budget"] == calls[b]["initial_budget"],
            "identical_source": all(x["outgoing"]["source"] == y["outgoing"]["source"] for x,y in pairs),
            "identical_arm_clock_histories": all(packet(x,p)[1:4] == packet(y,p)[1:4]
                                                for x,y in pairs for p in ("left","right")),
            "opposite_arm_contrast": all(reciprocal(x,p) == -reciprocal(y,p)
                                         for x,y in pairs for p in ("left","right")),
            "nonzero_contrasts": all(any(reciprocal(x,p) for x,_ in pairs) for p in ("left","right")),
        })

    zero = sum(all(all(x=="0" for x in row["stores"])
                   and all(all(x=="0" for x in row["outgoing"][p]) for p in PORTS)
                   for row in series(calls[key])) for key in vault["zeros"])

    summary = {
        "cases": len(rows),
        "exact_cases": sum(row["exact"] for row in rows.values()),
        "conserved_cases": sum(row["ledger"] for row in rows.values()),
        "conserved_cuts": sum(row["state_count"] for row in rows.values() if row["ledger"]),
        "clock_and_angle_comparisons": sum(row["state_count"]*3*4 for row in rows.values()),
        "presentation_matches": forecasts["presentation_matches"],
        "stiffness_pairs": sum(all(v for k,v in row.items() if k!="members") for row in stiffness),
        "memoryless_first_agreements": memory_initial,
        "memoryless_quiet_mark_misses": memory_misses,
        "critical_nulls": sum(all(v for k,v in row.items() if k!="member") for row in nulls),
        "prestress_bypasses": sum(all(v for k,v in row.items() if k!="members") for row in prestress),
        "zero_controls": zero,
    }
    summary["registered_pass"] = (
        len(rows) == summary["exact_cases"] == summary["conserved_cases"] == summary["presentation_matches"] == 80
        and summary["stiffness_pairs"] == len(stiffness) == 24
        and memory_initial == memory_misses == 48
        and summary["critical_nulls"] == len(nulls) == summary["prestress_bypasses"] == len(prestress)
        == zero == len(vault["zeros"]) == 8
    )
    return {"summary": summary, "cases": rows, "stiffness": stiffness, "critical": nulls, "prestress": prestress}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("predictions", type=Path)
    parser.add_argument("vault", type=Path)
    parser.add_argument("score", type=Path)
    args = parser.parse_args()
    result = score(json.loads(args.predictions.read_text()), json.loads(args.vault.read_text()))
    with args.score.open("x") as out:
        json.dump(result,out,sort_keys=True,indent=2)
        out.write("\n")
    print(json.dumps(result["summary"],sort_keys=True,indent=2))
