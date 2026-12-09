"""Agent B · independent pre-issue forecast for LAW-0026 v2, from public records only.

Usage: python3 -I b_forecast.py COMMISSIONING.json CODES.json OUT.json
Uses: the public commissioning counts, the frozen code tables, the supplied dynamics at their nominal standards.
Does not read the sealed configuration, Agent A's forecast values, or any held record.  Pointer response is taken as
the measured fractions, weights by the three-route inversion, the spin scale from the two coil-off cohorts.
"""
import json, math, sys
from scipy.integrate import quad
from scipy.special import j0

com, code = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
G0, H, GYRO, GRAD, V0 = 9.80665, 0.060, 1.83247e8, 0.76077e-6, 2.000
P = math.sqrt(8 * H / G0)
L, S = 1.12, 0.88
ROUTE = {"A": (1, L, S, L, L, S, S, 1), "B": (1, L, S, L, S, L, S, 1), "C": (1, L, S, L, S, S, L, 1)}
TWIN = {k: (v[0], v[2], v[1]) + v[3:] for k, v in ROUTE.items()}
IDEAL = {"A": ("late", "late"), "B": ("early", "late"), "C": ("early", "early")}
T = ("early", "late", "missing")


def bessel(route, n):
    w = math.tau * n / P
    re = im = t0 = 0.0
    for m in route:
        D = P * m
        re += quad(lambda s: G0 * s * (D - s) / 2 * math.cos(w * (t0 + s)), 0, D, epsabs=1e-15, epsrel=1e-13, limit=200)[0]
        im += quad(lambda s: G0 * s * (D - s) / 2 * math.sin(w * (t0 + s)), 0, D, epsabs=1e-15, epsrel=1e-13, limit=200)[0]
        t0 += D
    return float(j0(GYRO * GRAD * math.hypot(re, im)))


def response(pointer, ideal):
    tot = [0, 0, 0]
    for row in com["pointer_calibration"][pointer].values():
        if row["ideal"] == ideal:
            for i, t in enumerate(T):
                tot[i] += row[t]
    return [x / sum(tot) for x in tot]


r5 = {b: response("fifth", b) for b in ("early", "late")}
r6 = {b: response("sixth", b) for b in ("early", "late")}
s5, s6 = com["source_fifth_only"], com["source_sixth_only"]
wa = (s5["late"] / s5["issued"] - r5["early"][1]) / (r5["late"][1] - r5["early"][1])
wab = (s6["late"] / s6["issued"] - r6["early"][1]) / (r6["late"][1] - r6["early"][1])
w = {"A": wa, "B": wab - wa, "C": 1 - wab}
cell = {r: [a * b for a in r5[IDEAL[r][0]] for b in r6[IDEAL[r][1]]] for r in "ABC"}
joint = [sum(w[r] * cell[r][i] for r in "ABC") for i in range(9)]
names = ["%s_%s" % (a, b) for a in T for b in T]
c = com["analyzer_coil_off_x_with_pointers"]
scale = (c["plus"] - c["minus"]) / c["issued"]                      # spin efficiency x visibility x both coherences
N = 100_000
out = {"study": "LAW-0026 v2", "who": "Agent B, instrument builder; independent forecast from public records, sealed configuration unread",
       "weights": w, "joint_cell_probabilities": dict(zip(names, joint)), "spin_scale_with_pointers": scale, "by_twin_fraction": {}}
for q in (0.0, 0.10, 0.20, 0.35, 0.50):
    x1 = {r: scale * ((1 - q) * bessel(ROUTE[r], 1) + q * bessel(TWIN[r], 1)) for r in "ABC"}
    x2 = {r: scale * ((1 - q) * bessel(ROUTE[r], 2) + q * bessel(TWIN[r], 2)) for r in "ABC"}
    out["by_twin_fraction"]["%.2f" % q] = {
        "signed_spin_per_issue": {nm: sum(w[r] * cell[r][i] * x1[r] for r in "ABC") for i, nm in enumerate(names) if "missing" not in nm},
        "second_harmonic_x_control": sum(w[r] * x2[r] for r in "ABC")}
out["sampling_sd_signed_spin_per_issue"] = {nm: math.sqrt(joint[i] * 0.98 / N) for i, nm in enumerate(names) if "missing" not in nm}
bits = -sum(p * math.log2(f / code["total"]) for p, f in zip(joint, code["joint_code"]))
m5 = [sum(joint[3 * i + j] for j in range(3)) for i in range(3)]
m6 = [sum(joint[3 * i + j] for i in range(3)) for j in range(3)]
bits_sep = -sum(p * math.log2(f / code["total"]) for p, f in zip(m5, code["fifth_code"])) - sum(p * math.log2(f / code["total"]) for p, f in zip(m6, code["sixth_code"]))
cal = com["calorimeter_calibration"]
alpha = sum(r["calorimeter_kBT_per_issue"] for r in cal) / sum(math.log(2) * r["code_length_bits"] / r["issued"] for r in cal)
out["reset"] = {"calorimeter_scale": alpha, "joint_code_bits_per_issue": bits, "joint_code_heat_kBT_per_issue": alpha * math.log(2) * bits,
                "separate_code_bits_per_issue": bits_sep, "separate_code_heat_kBT_per_issue": alpha * math.log(2) * bits_sep}
end = sum(math.sqrt(V0 ** 2 - (G0 * P * m / 2) ** 2) * P * m for m in ROUTE["A"])
rm = com["ruler_reference_mark"]
out["ruler"] = {"endpoint_m": end, "ruler_zero_m": rm["mean_m"] - rm["surveyed_m"], "mean_m": end + rm["mean_m"] - rm["surveyed_m"],
                "sd_m_from_apex_standard_0.0004": 0.33e-3, "missing_fraction": 0.004}
out["coil_off_x_control"] = scale
out["statement"] = ("The q = 0 vector will survive Agent A's 13-coordinate test if the sealed fraction is 0 or 0.10 and will be rejected if it is 0.35 or 0.50; "
                    "0.20 is marginal. Neighbouring fractions will not be separated: the late/late spin sum moves by 0.0022 per 0.10 of q against a sampling "
                    "error of 0.0017. By the public draw rule each fraction has probability one fifth. The factorized and last-record rivals will be rejected. "
                    "The joint-code heat will equal scale x ln 2 x bits/N within calorimeter noise for every model.")
json.dump(out, open(sys.argv[3], "w"), indent=1, sort_keys=True)
open(sys.argv[3], "a").write("\n")
print(json.dumps({k: out[k] for k in ("weights", "spin_scale_with_pointers", "reset", "ruler")}, indent=1))
for q, v in out["by_twin_fraction"].items():
    print(q, {k: round(x, 6) for k, x in v["signed_spin_per_issue"].items()}, round(v["second_harmonic_x_control"], 5))
