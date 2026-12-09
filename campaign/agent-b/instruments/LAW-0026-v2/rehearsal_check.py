"""Agent B · LAW-0026 v2 instrument · rehearsal check against an independent calculation.

Usage: python3 rehearsal_check.py CONFIG.json CODES.json HELD.json OUT.json
For a rehearsal configuration with every truth public.  Expectations are computed here by adaptive quadrature and the
Bessel average over the drive phase; nothing is taken from instrument.py except its public table of standards and sizes.
Never run this on the sealed configuration before the reveal.
"""
import json, math, sys
from scipy.integrate import quad
from scipy.special import j0, ndtr
import instrument as I

cfg, code, held = (json.load(open(p)) for p in sys.argv[1:4])
if not cfg["rehearsal"]:
    sys.exit("refusing: not a rehearsal configuration")
T = {k: m + s * cfg["standards_z"][k] for k, (m, s) in I.STANDARDS.items()}
P_true = math.sqrt(8 * I.APEX * T["apex_scale"] / I.GRAVITY)
L, S = 1.12, 0.88
ROUTE = {"A": (1, L, S, L, L, S, S, 1), "B": (1, L, S, L, S, L, S, 1), "C": (1, L, S, L, S, S, L, 1)}
TWIN = {k: (v[0], v[2], v[1]) + v[3:] for k, v in ROUTE.items()}


def argument(route, n):
    w = math.tau * n / I.PERIOD * T["drive_frequency_scale"]
    re = im = t0 = 0.0
    for m in route:
        D = P_true * m
        re += quad(lambda s: I.GRAVITY * s * (D - s) / 2 * math.cos(w * (t0 + s)), 0, D, epsabs=1e-15, epsrel=1e-13, limit=200)[0]
        im += quad(lambda s: I.GRAVITY * s * (D - s) / 2 * math.sin(w * (t0 + s)), 0, D, epsabs=1e-15, epsrel=1e-13, limit=200)[0]
        t0 += D
    return I.GYRO * I.GRADIENT * T["gradient_scale"] * math.hypot(re, im)


q, w = cfg["twin_fraction"], cfg["weights"]
scale = T["spin_efficiency"] * T["visibility"] * T["fifth_coherence"] * T["sixth_coherence"]


def x_route(r, n, axis="X"):
    if n == 0:
        return scale * (math.cos(T["analyzer_zero_rad"]) if axis == "X" else math.sin(T["analyzer_zero_rad"]))
    mix = (1 - q) * j0(argument(ROUTE[r], n)) + q * j0(argument(TWIN[r], n))
    return scale * mix * (math.cos(T["analyzer_zero_rad"]) if axis == "X" else math.sin(T["analyzer_zero_rad"]))


def pointer(which, ret_periods, threshold):
    margin = (threshold - ret_periods * P_true - T[which + "_zero_s"]) / T[which + "_timing_sd_s"]
    early = ndtr(margin)
    e = T[which + "_efficiency"]
    return [e * early, e * (1 - early), 1 - e]


ret5 = {"A": 5.24, "B": 5.00, "C": 5.00}
ret6 = {"A": 6.12, "B": 6.12, "C": 5.88}
names = ["%s_%s" % (a, b) for a in I.TRITS for b in I.TRITS]
cellp = {r: [a * b for a in pointer("fifth", ret5[r], I.FIFTH_THRESHOLD) for b in pointer("sixth", ret6[r], I.SIXTH_THRESHOLD)] for r in "ABC"}
joint = [sum(w[r] * cellp[r][i] for r in "ABC") for i in range(9)]
N = held["primary"]["issued"]
out = {"rehearsal": cfg["rehearsal"], "twin_fraction": q, "weights": w, "z": {}, "values": {}}
for i, nm in enumerate(names):
    obs = held["primary"]["joint_counts"][nm] / N
    out["z"]["frequency/" + nm] = (obs - joint[i]) / math.sqrt(joint[i] * (1 - joint[i]) / N)
for i, nm in enumerate(names):
    if "missing" in nm:
        continue
    exp = sum(w[r] * cellp[r][i] * x_route(r, 1) for r in "ABC")
    obs = (held["primary"]["spin_plus"][nm] - held["primary"]["spin_minus"][nm]) / N
    out["values"]["spin/" + nm] = [obs, exp]
    out["z"]["spin/" + nm] = (obs - exp) / math.sqrt((joint[i] * T["spin_efficiency"] - exp ** 2) / N)
for key, n, axis in (("coil_off_x", 0, "X"), ("coil_off_y", 0, "Y"), ("fundamental_y", 1, "Y"), ("second_harmonic_x", 2, "X"), ("second_harmonic_y", 2, "Y")):
    c = held["spin_controls"][key]
    exp = sum(w[r] * x_route(r, n, axis) for r in "ABC")
    if n > 0 and axis == "Y":
        exp = scale * math.sin(T["analyzer_zero_rad"]) * sum(w[r] * ((1 - q) * j0(argument(ROUTE[r], n)) + q * j0(argument(TWIN[r], n))) for r in "ABC")
    obs = (c["plus"] - c["minus"]) / c["issued"]
    out["values"]["control/" + key] = [obs, exp]
    out["z"]["control/" + key] = (obs - exp) / math.sqrt((T["spin_efficiency"] - exp ** 2) / c["issued"])
r = held["primary"]["reset_joint_code"]
cross = -sum(p * math.log2(f / code["total"]) for p, f in zip(joint, code["joint_code"]))
out["values"]["code_length_bits_per_issue"] = [r["code_length_bits"] / N, cross]
var = sum(p * math.log2(f / code["total"]) ** 2 for p, f in zip(joint, code["joint_code"])) - cross ** 2
out["z"]["code_length"] = (r["code_length_bits"] / N - cross) / math.sqrt(var / N)
out["z"]["calorimeter_given_code_length"] = (r["calorimeter_kBT_per_issue"] - math.log(2) * r["code_length_bits"] / N * T["calorimeter_scale"]) / r["calorimeter_read_sd"]
k = held["reset_separate_codes"]
m5 = [sum(joint[3 * i + j] for j in range(3)) for i in range(3)]
m6 = [sum(joint[3 * i + j] for i in range(3)) for j in range(3)]
cross2 = -sum(p * math.log2(f / code["total"]) for p, f in zip(m5, code["fifth_code"])) - sum(p * math.log2(f / code["total"]) for p, f in zip(m6, code["sixth_code"]))
out["values"]["separate_code_length_bits_per_issue"] = [k["code_length_bits"] / k["issued"], cross2]
out["values"]["entropy_bits"] = {"joint": -sum(p * math.log2(p) for p in joint), "sum_of_marginals": -sum(p * math.log2(p) for p in m5) - sum(p * math.log2(p) for p in m6)}
vx = lambda m: math.sqrt(I.FLOOR_SPEED ** 2 - (I.GRAVITY * P_true * m / 2) ** 2) * P_true * m
end = sum(vx(m) for m in ROUTE["A"]) + T["ruler_zero_m"]
ru = held["primary"]["ruler"]
out["values"]["ruler_mean_m"] = [ru["mean_m"], end]
out["z"]["ruler_mean"] = (ru["mean_m"] - end) / (T["ruler_read_sd_m"] / math.sqrt(ru["issued"] - ru["missing"]))
out["z"]["ruler_missing"] = (ru["missing"] / ru["issued"] - (1 - T["ruler_efficiency"])) / math.sqrt(T["ruler_efficiency"] * (1 - T["ruler_efficiency"]) / ru["issued"])
out["largest_abs_z"] = max(abs(v) for v in out["z"].values())
out["chi2"] = sum(v * v for v in out["z"].values())
out["n_checks"] = len(out["z"])
json.dump(out, open(sys.argv[4], "w"), indent=1)
print(json.dumps(out, indent=1))
