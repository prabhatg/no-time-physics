"""Agent B review of LAW-0025 / T586 (no count): which wall routes do the mechanical records leave open?

Own calculation from the frozen protocol's supplied dynamics; imports nothing from Agent A's package.
Usage: python3 -I routes.py HELD.json COMMISSIONING.json OUT.json
"""
import itertools, json, math, sys
import numpy as np
from scipy.integrate import quad
from scipy.special import j0

H, G0, V0, GYRO, GRAD = 0.060, 9.80665, 2.0, 1.83247e8, 0.76077e-6
P = math.sqrt(8 * H / G0)
VIS, EFF = 0.90, 0.98


def argument(route, n):
    """a = |gamma G sum_flights int z(t) exp(i 2 pi n t / P) dt|, z = g s (D - s)/2, adaptive quadrature."""
    w = 2 * math.pi * n / P
    re = im = 0.0
    t0 = 0.0
    for m in route:
        D = P * m
        re += quad(lambda s: G0 * s * (D - s) / 2 * math.cos(w * (t0 + s)), 0, D, epsabs=1e-15, epsrel=1e-13, limit=200)[0]
        im += quad(lambda s: G0 * s * (D - s) / 2 * math.sin(w * (t0 + s)), 0, D, epsabs=1e-15, epsrel=1e-13, limit=200)[0]
        t0 += D
    return GYRO * GRAD * math.hypot(re, im)


def endpoint(route):
    return sum(math.sqrt(V0 ** 2 - (G0 * P * m / 2) ** 2) * P * m for m in route)


held, com = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
routes = {}
for mid in sorted(set(itertools.permutations([1.12] * 3 + [0.88] * 3))):
    r = (1,) + mid + (1,)
    routes[r] = {"third": round(sum(r[:3]), 2), "fourth": round(sum(r[:4]), 2), "fifth": round(sum(r[:5]), 2), "sixth": round(sum(r[:6]), 2),
                 "seventh": round(sum(r[:7]), 2), "total": round(sum(r), 2), "endpoint_m": endpoint(r),
                 "x1": VIS * EFF * float(j0(argument(r, 1))), "x2": VIS * EFF * float(j0(argument(r, 2)))}
II, III = (1, 1.12, .88, 1.12, .88, 1.12, .88, 1), (1, 1.12, 1.12, .88, .88, .88, 1.12, 1)
out = {"reference_period_s": P, "routes_with_the_same_duration_multiset": len(routes),
       "II": {"a1": argument(II, 1), "a2": argument(II, 2), **routes[II]}, "III": {"a1": argument(III, 1), "a2": argument(III, 2), **routes[III]}}
same4 = {r: v for r, v in routes.items() if v["fourth"] == 4.12}
early = {r: v for r, v in same4.items() if v["third"] == 3.00}
late = {r: v for r, v in same4.items() if v["third"] == 3.24}
out["routes_sharing_fourth_return_endpoint_and_total_time"] = len(same4)
out["of_which_third_return_as_II"] = len(early)
out["of_which_third_return_as_III"] = len(late)
out["endpoint_spread_m_over_all_orderings"] = max(v["endpoint_m"] for v in routes.values()) - min(v["endpoint_m"] for v in routes.values())
c = com["third_return"][0]
w = c["gate_II"] / (c["gate_II"] + c["gate_III"])
sw = math.sqrt(w * (1 - w) / (c["gate_II"] + c["gate_III"]))
out["commissioned_early_fraction"] = {"value": w, "binomial_sd": sw}
x = {r: v["x1"] for r, v in routes.items()}
two_route = w * x[II] + (1 - w) * x[III]
lo = w * min(x[r] for r in early) + (1 - w) * min(x[r] for r in late)
hi = w * max(x[r] for r in early) + (1 - w) * max(x[r] for r in late)
row = [r for r in held["spin"] if r["filter"] == 1 and r["axis"] == "X"][0]
obs = (row["plus"] - row["minus"]) / row["issued"]
out["fundamental_signed_X"] = {
    "two_route_prediction_nominal": two_route, "held": obs, "held_sampling_sd": math.sqrt((1 - row["miss"] / row["issued"] - obs ** 2) / row["issued"]),
    "range_over_route_families_with_identical_third_fourth_endpoint_and_total_records": [lo, hi],
    "early_class_values": sorted(x[r] for r in early), "late_class_values": sorted(x[r] for r in late)}
x2 = {r: v["x2"] for r, v in routes.items()}
out["second_harmonic_signed_X"] = {"two_route_prediction_nominal": w * x2[II] + (1 - w) * x2[III],
                                   "range": [w * min(x2[r] for r in early) + (1 - w) * min(x2[r] for r in late), w * max(x2[r] for r in early) + (1 - w) * max(x2[r] for r in late)]}
# which later returns separate the routes inside each third-return class
def separated_by(keys, group):
    sig = {}
    for r, v in group.items():
        sig.setdefault(tuple(v[k] for k in keys), []).append(r)
    return max(len(g) for g in sig.values())
out["largest_unresolved_class_after_adding"] = {
    "fifth_return": max(separated_by(["fifth"], early), separated_by(["fifth"], late)),
    "fifth_and_sixth_returns": max(separated_by(["fifth", "sixth"], early), separated_by(["fifth", "sixth"], late))}
out["routes"] = [{"multipliers": list(r), **v} for r, v in sorted(same4.items(), key=lambda kv: (kv[1]["third"], kv[1]["fifth"], kv[1]["sixth"]))]
json.dump(out, open(sys.argv[3], "w"), indent=1)
print(json.dumps({k: v for k, v in out.items() if k != "routes"}, indent=1))
for r in out["routes"]:
    print(r["multipliers"], r["third"], r["fifth"], r["sixth"], "x1 %+.6f x2 %+.6f" % (r["x1"], r["x2"]))
