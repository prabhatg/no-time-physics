"""Agent A prospective scorer for the LAW-0032 held apparatus. Standard library only."""
import gzip
import json
import math
import sys
from collections import defaultdict


def two_sided_half(k, n):
    """Exact two-sided binomial p at p=1/2."""
    m = min(k, n - k)
    log_pmf = math.lgamma(n + 1) - math.lgamma(m + 1) - math.lgamma(n - m + 1) - n * math.log(2)
    term = total = 1.0
    for j in range(m, 0, -1):
        term *= j / (n - j + 1)
        total += term
    return min(1.0, 2 * math.exp(log_pmf) * total)


def main(forecast_path, events_path, out_path):
    fc = json.load(open(forecast_path))
    arms = fc["arms"]
    rec = {a: defaultdict(int) for a in arms}
    blocked = defaultdict(int)
    with gzip.open(events_path, "rt") as handle:
        for line in handle:
            f = line.rstrip("\n").split("\t")
            if f[0] == "arm":
                continue
            arm = f[0]
            issued, hits, ta, ra, ua, tb, rb, ub = map(int, f[2:10])
            a, b = 3 * ta + ra, 5 * tb + rb
            if arm == "H0_blocked":
                blocked["preparations"] += 1
                blocked["with_any"] += int(a + b + ua + ub + hits > 0)
                continue
            r = rec[arm]
            r["rA"] += a + ua
            r["rB"] += b + ub
            r["hits"] += hits
            r["issued"] += issued
            tokens = [] if f[10] in ("", "-") else [(int(t[:-1]), t[-1]) for t in f[10].split()]
            labels = defaultdict(set)
            for label, branch in tokens:
                labels[label].add(branch)
            r["double"] += sum(len(v) > 1 for v in labels.values())
            branches = [b for _, b in tokens]
            r["same"] += sum(x == y for x, y in zip(branches, branches[1:]))
            r["transitions"] += max(0, len(branches) - 1)
            if len(branches) >= 4:
                enc = [int(x == "A") for x in branches[:4]]
                w = (enc[0] - enc[1]) * (enc[2] - enc[3])
                r["w_plus"] += w == 1
                r["w_minus"] += w == -1
                r["w_zero"] += w == 0
    results = {}
    eta, eta_sd = fc["closure"]["meter_efficiency"], fc["closure"]["meter_efficiency_sd"]
    for arm in arms:
        r = rec[arm]
        routed = r["rA"] + r["rB"]
        nonzero_w = r["w_plus"] + r["w_minus"]
        closure_sd = math.sqrt(routed * eta * (1 - eta) + routed * routed * eta_sd * eta_sd)
        results[arm] = {
            "routed_A": r["rA"], "routed_B": r["rB"],
            "q": r["rA"] / routed,
            "q_p_exact": two_sided_half(r["rA"], routed),
            "serial_same": r["same"], "serial_transitions": r["transitions"],
            "serial_p_exact": two_sided_half(r["same"], r["transitions"]),
            "W_plus": r["w_plus"], "W_minus": r["w_minus"], "W_zero": r["w_zero"],
            "W_sign_p_exact": two_sided_half(r["w_plus"], nonzero_w) if nonzero_w else 1.0,
            "closure_z": (r["hits"] - eta * routed) / closure_sd,
            "double_tapped_labels": r["double"]
        }
    alpha = fc["per_arm_alpha"]
    failures = []
    for arm, r in results.items():
        if r["q_p_exact"] < alpha:
            failures.append(arm + ":routed_share")
        if r["serial_p_exact"] < alpha:
            failures.append(arm + ":serial_order")
        if r["W_sign_p_exact"] < alpha:
            failures.append(arm + ":quartet_W")
        if abs(r["closure_z"]) > fc["closure"]["z_limit"]:
            failures.append(arm + ":meter_closure")
        if r["double_tapped_labels"]:
            failures.append(arm + ":duplication")
    if blocked["with_any"]:
        failures.append("H0_blocked:stale_reading")
    out = {
        "study": "LAW-0032", "agent": "A", "kind": "prospective simulation score",
        "results": results, "blocked": dict(blocked), "failures": failures,
        "verdict": "PASS" if not failures else "FAIL-CANDIDATE"
    }
    with open(out_path, "w") as handle:
        json.dump(out, handle, indent=1, sort_keys=True)
        handle.write("\n")


if __name__ == "__main__":
    main(*sys.argv[1:4])
