"""Agent B · LAW-0032 apparatus · Agent B's registered evaluation of the held issue.  Standard library only.

Usage: python3 score.py FORECASTS.json HELD.json HELD-EVENTS.tsv.gz OUT.json

Routing rules (unit_balance, fitted_balance, path_marked): z = (r_A - q N) / sqrt(N q (1 - q) + N^2 var q) on each of
the four tapped held arms, N = r_A + r_B; a rule survives if every |z| is within the family-wise 99% limit for four
arms.  Diagnostics, each against what an independent, lossless-in-count, empty-start apparatus gives:
  S   share of adjacent tap entries on the same branch; expected q^2 + (1 - q)^2
  W   Agent A's four-arrival statistic on the first four tap entries of each preparation; expected 0;
      Agent A's stateful router gives +1/4 times the chance that none of the four was missed by the tap
  closure   routed count against the metered count divided by the bench meter efficiency; expected equal
  double taps   labels registered on both branches; expected none
  blocked   preparations of the blocked arm with any reading; expected none
A diagnostic is flagged when |z| exceeds the same family-wise limit, or when a count expected to be zero is not.
Agent A's own scorer and intervals decide LAW-0032; this file is Agent B's evaluation of the apparatus record.
"""
import gzip, json, sys
from statistics import NormalDist

LIMIT = NormalDist().inv_cdf(1 - 0.005 / 4)             # 3.0233: two-sided 99% over four arms
fc, held = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
arms = fc["arms"]
rec = {a: {"rA": 0, "rB": 0, "a": 0, "b": 0, "hits": 0, "issued": 0, "pairs": 0, "same": 0, "w_sum": 0, "w_sq": 0, "quartets": 0, "tokens": 0, "double": 0, "short": 0} for a in arms}
blocked = {"preparations": 0, "with_any_reading": 0, "a": 0, "b": 0}
for line in gzip.open(sys.argv[3], "rt"):
    f = line.rstrip("\n").split("\t")
    if f[0] == "arm":
        continue
    arm, issued, hits, ta, ra_, ua, tb, rb_, ub = f[0], *map(int, f[2:10])
    a, b = 3 * ta + ra_, 5 * tb + rb_
    if arm == "H0_blocked":
        blocked["preparations"] += 1
        blocked["with_any_reading"] += (a + b + ua + ub + hits) > 0
        blocked["a"] += a
        blocked["b"] += b
        continue
    r = rec[arm]
    r["rA"] += a + ua
    r["rB"] += b + ub
    r["a"] += a
    r["b"] += b
    r["hits"] += hits
    r["issued"] += issued
    tok = [(int(t[:-1]), t[-1]) for t in f[10].split()] if f[10] not in ("-", "") else []
    labels = [l for l, _ in tok]
    dup = {l for l in labels if labels.count(l) > 1} if len(set(labels)) < len(labels) else set()
    r["double"] += len(dup)
    r["tokens"] += len(tok)
    seq = [(l, c) for l, c in tok if l not in dup]
    for (l1, c1), (l2, c2) in zip(seq, seq[1:]):
        r["pairs"] += 1
        r["same"] += c1 == c2
    if len(seq) >= 4:
        q = [c for _, c in seq[:4]]
        mixed1, mixed2 = q[0] != q[1], q[2] != q[3]
        w = (1 if q[0] == q[2] else -1) if (mixed1 and mixed2) else 0
        r["quartets"] += 1
        r["w_sum"] += w
        r["w_sq"] += w * w
    else:
        r["short"] += 1
eta, sd_eta = fc["meter_efficiency"]["value"], fc["meter_efficiency"]["sd"]
out = {"study": "LAW-0032", "agent": "B", "kind": "Agent B's evaluation of the held apparatus record", "family_limit_99_four_arms": LIMIT, "arms": {}, "rules": {}, "diagnostics": {}}
for arm in arms:
    r = rec[arm]
    n = r["rA"] + r["rB"]
    out["arms"][arm] = {"issued": r["issued"], "routed": n, "r_A": r["rA"], "r_B": r["rB"], "a": r["a"], "b": r["b"], "routed_share": r["rA"] / n, "meter_hits": r["hits"],
                        "corrected_tick_ratio_a_over_3_to_b_over_5": (r["a"] / 3) / (r["b"] / 5)}
for rule, by_arm in fc["rules"].items():
    z = {}
    for arm in arms:
        r, q, v = rec[arm], by_arm[arm]["q"], by_arm[arm]["var"]
        n = r["rA"] + r["rB"]
        z[arm] = (r["rA"] - q * n) / (n * q * (1 - q) + n * n * v) ** 0.5
    out["rules"][rule] = {"z": z, "survives": all(abs(x) <= LIMIT for x in z.values()), "largest_abs_z": max(abs(x) for x in z.values())}
d = {"S_adjacent_same_branch": {}, "W_first_quartet": {}, "closure_routed_minus_metered": {}, "double_taps": {}}
for arm in arms:
    r = rec[arm]
    n = r["rA"] + r["rB"]
    q = r["rA"] / n
    s0 = q * q + (1 - q) * (1 - q)
    d["S_adjacent_same_branch"][arm] = {"pairs": r["pairs"], "observed": r["same"] / r["pairs"], "expected": s0, "z": (r["same"] - s0 * r["pairs"]) / (r["pairs"] * s0 * (1 - s0)) ** 0.5}
    wbar = r["w_sum"] / r["quartets"]
    se = (max(r["w_sq"], 1) / r["quartets"]) ** 0.5 / r["quartets"] ** 0.5
    intact = min(1.0, r["tokens"] / n) ** 4
    d["W_first_quartet"][arm] = {"quartets": r["quartets"], "preparations_with_fewer_than_four_entries": r["short"], "observed": wbar, "z_against_zero": wbar / se,
                                 "stateful_router_forecast": 0.25 * intact, "z_against_stateful_router": (wbar - 0.25 * intact) / se}
    metered = r["hits"] / eta
    var = r["hits"] * (1 - eta) / eta ** 2 + (r["hits"] / eta ** 2) ** 2 * sd_eta ** 2
    d["closure_routed_minus_metered"][arm] = {"routed": n, "metered_estimate": metered, "relative_excess": (n - metered) / metered, "z": (n - metered) / var ** 0.5}
    d["double_taps"][arm] = {"labels_on_both_branches": r["double"], "tap_entries": r["tokens"]}
d["blocked_source"] = blocked
out["diagnostics"] = d
flag = lambda key, field="z": any(abs(v[field]) > LIMIT for v in d[key].values())
out["flags"] = {"memory_in_adjacent_arrivals": flag("S_adjacent_same_branch"), "four_arrival_order_differs_from_independent": flag("W_first_quartet", "z_against_zero"),
                "stateful_router_survives_W": all(abs(v["z_against_stateful_router"]) <= LIMIT for v in d["W_first_quartet"].values()),
                "routed_exceeds_or_falls_short_of_metered": flag("closure_routed_minus_metered"),
                "a_quantum_reached_both_counters": any(v["labels_on_both_branches"] > 0 for v in d["double_taps"].values()),
                "a_counter_advanced_with_the_source_blocked": blocked["with_any_reading"] > 0}
ok = out["rules"]["unit_balance"]["survives"] and not any(v for k, v in out["flags"].items() if k != "stateful_router_survives_W")
out["summary"] = ("unit balance, independent routing, single delivery and an empty start all survive" if ok else
                  "at least one registered part of the two-counter rule is contradicted; see rules and flags")
json.dump(out, open(sys.argv[4], "w"), indent=1)
open(sys.argv[4], "a").write("\n")
print(out["summary"])
print({k: round(v["largest_abs_z"], 2) for k, v in out["rules"].items()}, {k: v for k, v in out["flags"].items()})
