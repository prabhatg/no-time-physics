"""Agent B pre-reveal audit of LAW-0026 (no count).  Uses only Agent A's published frozen numbers and the supplied flight law;
does not run Agent A's held apparatus and derives no held record.
Usage: python3 -I audit.py ROUTES.json OUT.json"""
import json, math, sys
R = json.load(open(sys.argv[1]))
x = {tuple(r["multipliers"]): r["x1"] for r in R["routes"]}
L, S = 1.12, 0.88
route = {"A": (1, L, S, L, L, S, S, 1), "B": (1, L, S, L, S, L, S, 1), "C": (1, L, S, L, S, S, L, 1)}
twin = {"A": (1, S, L, L, L, S, S, 1), "B": (1, S, L, L, S, L, S, 1), "C": (1, S, L, L, S, S, L, 1)}
W = {"A": 0.3031011311, "B": 0.4341792228, "C": 0.2627196461}          # Agent A's inferred weights, issue 48
EFF, WRONG, COH, N = 0.970, 0.006, 0.994 ** 2, 100_000
IDEAL = {"A": ("late", "late"), "B": ("early", "late"), "C": ("early", "early")}
T = ("early", "late", "missing")


def pointer(ideal):
    other = "early" if ideal == "late" else "late"
    return {ideal: EFF * (1 - WRONG), other: EFF * WRONG, "missing": 1 - EFF}


def cell(r):
    a, b = pointer(IDEAL[r][0]), pointer(IDEAL[r][1])
    return {(i, j): a[i] * b[j] for i in T for j in T}


joint = {c: sum(W[r] * cell(r)[c] for r in W) for c in [(i, j) for i in T for j in T]}
spin_cells = [("early", "early"), ("early", "late"), ("late", "early"), ("late", "late")]
out = {"coherence_factor_inferred_from_published_route_readings": COH,
       "route_readings_own_quadrature_times_coherence": {r: COH * x[route[r]] for r in W},
       "published_route_readings": {"A": -0.087681, "B": -0.162307, "C": -0.126936},
       "joint_both_read_cells": {"%s_%s" % c: joint[c] for c in spin_cells}}


def sums(q):
    xr = {r: COH * ((1 - q) * x[route[r]] + q * x[twin[r]]) for r in W}
    return {"%s_%s" % c: sum(W[r] * cell(r)[c] * xr[r] for r in W) for c in spin_cells}


cand, half = sums(0.0), sums(0.5)
slope = {k: sums(1.0)[k] - cand[k] for k in cand}
sd = {"%s_%s" % c: math.sqrt(joint[c] * 0.98 / N) for c in spin_cells}        # sampling only, as in the frozen scorer
out["second_return_twin_rival"] = {
    "definition": "a hidden fraction q of particles has flights 2 and 3 exchanged; every pointer record, joint frequency, heat and ruler reading is unchanged",
    "signed_spin_sums_per_issue_candidate_q0": cand, "signed_spin_sums_per_issue_q_half": half, "change_per_unit_q": slope,
    "sampling_sd_per_issue": sd,
    "shift_in_sampling_sd_at_q_half": {k: 0.5 * slope[k] / sd[k] for k in cand},
    "noncentrality_per_q_squared_sampling_only": sum((slope[k] / sd[k]) ** 2 for k in cand)}
lam = out["second_return_twin_rival"]["noncentrality_per_q_squared_sampling_only"]
out["second_return_twin_rival"]["q_at_which_expected_Q_reaches_cutoff_27.68825"] = math.sqrt((27.68825 - 13) / lam)
# plug-in entropy: the frozen apparatus sets heat = H(observed counts) + N(0, 0.0025)
H = -sum(p * math.log(p) for p in joint.values() if p > 0)
var_surprisal = sum(p * math.log(p) ** 2 for p in joint.values() if p > 0) - H ** 2
out["heat"] = {"candidate_entropy_nats": H, "sampling_sd_of_plug_in_entropy_at_100000": math.sqrt(var_surprisal / N),
               "calorimeter_noise_sd": 0.0025,
               "note": "the sampling term is an exact linear function of the eight frequency residuals and is absent from sampling_cov() in the frozen scorer"}
p5 = {i: sum(joint[(i, j)] for j in T) for i in T}; p6 = {j: sum(joint[(i, j)] for i in T) for j in T}
fact = {(i, j): p5[i] * p6[j] for i in T for j in T}
f, c = fact[("late", "early")], joint[("late", "early")]
out["factorized_rival"] = {"late_early_cell_candidate": c, "late_early_cell_factorized": f, "events_at_100000": [round(c * N), round(f * N)],
                           "z_of_candidate_truth_under_factorized_from_this_cell_alone": (c - f) / math.sqrt(f * (1 - f) / N)}
json.dump(out, open(sys.argv[2], "w"), indent=1)
print(json.dumps(out, indent=1))
