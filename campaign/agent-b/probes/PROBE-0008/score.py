"""Agent B · PROBE-0008 · registered scorer.  Python 3 standard library only.

Usage: python3 score.py inputs/source-values.json OUT.json

Calibration: IAC-17 (silicon).  Held out: NIST-17, NRC-17, LNE-17 (Kibble balances).  Control: NMIJ-17 (silicon).
Rival calibration: NIST-15 minus IAC-15.  All thresholds are fixed here and in protocol.md.
The verdict rests on the control and the candidate.  The rival is scored in its own region and reported: a rehearsal
on synthetic values showed that it cannot be excluded when its calibrated offset is compatible with zero.
"""
import json, math, sys
from decimal import Decimal

Z99, CHI2_99 = 2.575829, {1: 6.634897, 2: 9.210340, 3: 11.344867}
HELD, EXPANSION = ("NIST-17", "NRC-17", "LNE-17"), 1.7
src = json.load(open(sys.argv[1]))
H0 = Decimal("6.62607")
val = {k: (float((Decimal(v["h"]) - H0) / H0 * Decimal(10) ** 9), float(Decimal(v["u"]) / H0 * Decimal(10) ** 9))
       for k, v in src["inferred_h"].items() if isinstance(v, dict)}       # parts in 1e9 relative to 6.62607e-34 J s
r = src["correlation_coefficients"]


def solve3(c, d):
    """c x = d for a symmetric 3 x 3 matrix, by Cramer's rule."""
    det = lambda m: (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
                     + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))
    D = det(c)
    return [det([[d[i] if j == k else c[i][j] for j in range(3)] for i in range(3)]) / D for k in range(3)]


def joint(pred, common_var, scale=1.0):
    d = [val[k][0] - pred for k in HELD]
    c = [[(val[HELD[i]][1] ** 2 if i == j else 0.0) * scale ** 2 + common_var * scale ** 2 for j in range(3)] for i in range(3)]
    q = sum(a * b for a, b in zip(d, solve3(c, d)))
    return {"Q": q, "limit_99": CHI2_99[3], "inside": q <= CHI2_99[3], "residual_ppb": dict(zip(HELD, d)),
            "prediction_ppb_from_6.62607e-34": pred, "common_sd_ppb": math.sqrt(common_var) * scale}


si, usi = val["IAC-17"]
out = {"lane": "PROBE-0008", "agent": "B", "kind": "retrospective measurement comparison score",
       "unit": "parts in 1e9 of 6.62607e-34 J s", "values_ppb": {k: {"h": v[0], "u": v[1]} for k, v in val.items()}}
# control of the calibration kind
un = val["NMIJ-17"][1]
zc = (val["NMIJ-17"][0] - si) / math.sqrt(un ** 2 + usi ** 2 - 2 * r["IAC-17,NMIJ-17"] * un * usi)
out["control_silicon"] = {"NMIJ-17_minus_IAC-17_ppb": val["NMIJ-17"][0] - si, "z": zc, "limit": Z99, "inside": abs(zc) <= Z99}
# candidate: common h
out["candidate_common_h"] = joint(si, usi ** 2)
out["candidate_common_h"]["each"] = {k: {"residual_ppb": val[k][0] - si, "z_independent": (val[k][0] - si) / math.hypot(val[k][1], usi),
                                         "smallest_abs_z_over_any_correlation": abs(val[k][0] - si) / (val[k][1] + usi)} for k in HELD}
# rival: class offset carried from the 2015 pair
off = val["NIST-15"][0] - val["IAC-15"][0]
u15k, u15s = val["NIST-15"][1], val["IAC-15"][1]
var_pred = usi ** 2 + u15k ** 2 + u15s ** 2 - 2 * r["IAC-15,IAC-17"] * u15s * usi
out["rival_class_offset"] = joint(si + off, var_pred)
out["rival_class_offset"]["calibration"] = {"NIST-15_minus_IAC-15_ppb": off, "sd_ppb": math.hypot(u15k, u15s), "z_against_zero": off / math.hypot(u15k, u15s)}
# held kind against itself
w = {k: 1 / val[k][1] ** 2 for k in HELD}
mean = sum(w[k] * val[k][0] for k in HELD) / sum(w.values())
qk = sum(w[k] * (val[k][0] - mean) ** 2 for k in HELD)
out["kibble_self_consistency"] = {"weighted_mean_ppb": mean, "sd_ppb": 1 / math.sqrt(sum(w.values())), "Q": qk, "limit_99": CHI2_99[2], "inside": qk <= CHI2_99[2]}
# reported without thresholds
rho = r["IAC-17,NMIJ-17"]
c11, c22, c12 = usi ** 2, un ** 2, rho * usi * un
wi = [(c22 - c12) / (c11 + c22 - 2 * c12), (c11 - c12) / (c11 + c22 - 2 * c12)]
smean = wi[0] * si + wi[1] * val["NMIJ-17"][0]
ssd = math.sqrt((c11 * c22 - c12 ** 2) / (c11 + c22 - 2 * c12))
gap = mean - smean
out["reported"] = {
    "silicon_2017_weighted_mean_ppb": smean, "silicon_2017_sd_ppb": ssd,
    "kibble_minus_silicon_ppb": gap, "kibble_minus_silicon_z": gap / math.hypot(ssd, out["kibble_self_consistency"]["sd_ppb"]),
    "candidate_with_expansion_1.7": {k: v for k, v in joint(si, usi ** 2, EXPANSION).items() if k in ("Q", "limit_99", "inside")},
    "NIST-17_minus_NRC-17": {"ppb": val["NIST-17"][0] - val["NRC-17"][0], "z": (val["NIST-17"][0] - val["NRC-17"][0]) / math.hypot(val["NIST-17"][1], val["NRC-17"][1])}}
k1, k2, rival_in = out["control_silicon"]["inside"], out["candidate_common_h"]["inside"], out["rival_class_offset"]["inside"]
out["checks"] = {"K1_silicon_control_inside": k1, "K2_candidate_common_h_inside": k2}
out["reported"]["rival_class_offset_inside"] = rival_in
out["reported"]["candidate_and_rival_separated"] = k2 != rival_in
out["reported"]["kibble_balances_agree_with_each_other"] = out["kibble_self_consistency"]["inside"]
tail = ("; a class offset carried from the 2015 pair is inside its own region" if rival_in else "; a class offset carried from the 2015 pair is excluded")
out["verdict"] = ("INCONCLUSIVE: the silicon control is outside its limit" if not k1 else
                  "PASS: one Planck constant carries from silicon atom counting to three Kibble balances" + tail if k2 else
                  "FAIL-TRANSFER: at the authors' uncertainties the silicon value does not predict the three Kibble balances" + tail)
json.dump(out, open(sys.argv[2], "w"), indent=1)
open(sys.argv[2], "a").write("\n")
print(out["verdict"])
