"""Agent B · PROBE-0021 · post-reveal construction check, requested by Agent A before the pairs were issued
(peer/agent-a-forecast-record.json, field `requested`).  Run after the single scorer run; it changes no score.

Usage: python3 post-score/construction_check.py reveal/hidden.json reveal/ledger.npz reveal/outcomes.json design.json OUT.json

1. Latent magnitudes.  From the revealed configuration: the two members of every pair have exactly equal
   |ramsey_phase| (the same floating-point number), the registered sign pattern, and the echo drive of the sealed law.
2. Interleaving.  From the revealed event ledger: in each pair's block the issue positions of the two members are
   disjoint, lie in one block, and are mixed as a random shuffle mixes them (runs of member labels along the block;
   rank-sum of positions; fraction on switch 1).
3. Exchangeable response, where the sealed law says the response should be the same: for the two same-sign control
   pairs, the full recorded-outcome tables of the two members (nine outcomes by two switch settings, both ports).
Limits are two-sided family-wise 99% limits over the tests of each kind; chi-square limits at 99%.
"""
import json, sys
import numpy as np
from statistics import NormalDist
from scipy.stats import chi2 as chi2dist

hidden, ledger, outcomes, design = json.load(open(sys.argv[1])), np.load(sys.argv[2]), json.load(open(sys.argv[3])), json.load(open(sys.argv[4]))
S = hidden["settings"]
pairs = {}
for h, s in S.items():
    pairs.setdefault(s["pair"], []).append(h)
law = hidden["truth"]["hold"]["law"]
c = design["counts"]
block_total = 2 * (c["holdout_issued"] + c["quadrature_issued"] + c["monitor_offset0"] + 2 * c["monitor_quadrature"])

latent = {}
for p, (a, b) in sorted(pairs.items()):
    sa, sb = S[a], S[b]
    kind = sa["pair_kind"]
    latent[p] = {"members": [a, b], "kind": kind, "abs_ramsey_phase": [abs(sa["ramsey_phase"]), abs(sb["ramsey_phase"])],
                 "magnitudes_identical": abs(sa["ramsey_phase"]) == abs(sb["ramsey_phase"]),
                 "field_signs": [sa["field_sign"], sb["field_sign"]],
                 "sign_pattern_as_registered": (sa["field_sign"] == -sb["field_sign"]) if kind == "opposite" else (sa["field_sign"] == sb["field_sign"]),
                 "echo_drive_is_signed_phase": sa["echo_drive"] == sa["ramsey_phase"] and sb["echo_drive"] == sb["ramsey_phase"],
                 "echo_drive_magnitudes_identical": abs(sa["echo_drive"]) == abs(sb["echo_drive"])}

def runs_z(pa, pb):
    lab = np.concatenate([np.zeros(len(pa), np.int8), np.ones(len(pb), np.int8)])[np.argsort(np.concatenate([pa, pb]), kind="stable")]
    runs = 1 + int((lab[1:] != lab[:-1]).sum())
    n1, n2 = len(pa), len(pb)
    mean = 1 + 2 * n1 * n2 / (n1 + n2)
    var = 2 * n1 * n2 * (2 * n1 * n2 - n1 - n2) / ((n1 + n2) ** 2 * (n1 + n2 - 1))
    return runs, (runs - mean) / var ** 0.5

def ranksum_z(pa, pb):
    allp = np.concatenate([pa, pb])
    rank = np.empty(len(allp)); rank[np.argsort(allp, kind="stable")] = np.arange(1, len(allp) + 1)
    n1, n2 = len(pa), len(pb)
    u = rank[:n1].sum() - n1 * (n1 + 1) / 2
    return (u - n1 * n2 / 2) / (n1 * n2 * (n1 + n2 + 1) / 12) ** 0.5

def table_chi2(ra, sa, rb, sb):
    chi, dof = 0.0, 0
    for s in (0, 1):
        ta, tb = np.bincount(ra[sa == s], minlength=9).astype(float), np.bincount(rb[sb == s], minlength=9).astype(float)
        keep = (ta + tb) > 0
        ta, tb = ta[keep], tb[keep]
        ea = (ta + tb) * ta.sum() / (ta.sum() + tb.sum()); eb = (ta + tb) * tb.sum() / (ta.sum() + tb.sum())
        chi += float(((ta - ea) ** 2 / ea).sum() + ((tb - eb) ** 2 / eb).sum()); dof += int(keep.sum()) - 1
    return chi, dof

inter, zs = {}, []
for p, (a, b) in sorted(pairs.items()):
    pos = {m + k: ledger[f"{m}_{k}_position"] for m in (a, b) for k in ("holdout", "quadrature")}
    allpos = np.concatenate(list(pos.values()))
    row = {"positions_disjoint": len(np.unique(allpos)) == len(allpos), "largest_position": int(allpos.max()),
           "inside_one_block_of": block_total, "inside": bool(allpos.max() < block_total and allpos.min() >= 0)}
    for k in ("holdout", "quadrature"):
        pa, pb = pos[a + k], pos[b + k]
        runs, zr = runs_z(pa, pb)
        zw = ranksum_z(pa, pb)
        sw = [float(ledger[f"{m}_{k}_switch"].mean()) for m in (a, b)]
        n = len(pa)
        pool = (sw[0] + sw[1]) / 2
        zsw = (sw[0] - sw[1]) / (2 * pool * (1 - pool) / n) ** 0.5
        row[k] = {"issued": [len(pa), len(pb)], "runs": runs, "runs_z": zr, "rank_sum_z": zw, "switch1_fraction": sw, "switch_z": zsw}
        zs += [zr, zw, zsw]
    inter[p] = row
limit = NormalDist().inv_cdf(1 - 0.005 / len(zs))

exch, chis = {}, []
for p, (a, b) in sorted(pairs.items()):
    if latent[p]["kind"] != "same":
        continue
    exch[p] = {}
    for k in ("holdout", "quadrature"):
        chi, dof = table_chi2(ledger[f"{a}_{k}_recorded"], ledger[f"{a}_{k}_switch"], ledger[f"{b}_{k}_recorded"], ledger[f"{b}_{k}_switch"])
        exch[p][k] = {"chi2": chi, "dof": dof, "limit_99": float(chi2dist.ppf(0.99, dof)), "inside": chi <= float(chi2dist.ppf(0.99, dof))}
    chis.append(exch[p])

out = {"lane": "PROBE-0021", "agent": "B", "kind": "post-reveal construction check; not part of the registered score",
       "sealed_law": law, "true_rho": hidden["truth"]["hold"]["rho"],
       "1_latent_magnitudes": latent,
       "1_all_identical": all(v["magnitudes_identical"] and v["sign_pattern_as_registered"] and v["echo_drive_magnitudes_identical"] for v in latent.values()),
       "2_interleaving": inter, "2_tests": len(zs), "2_family_limit_99": limit, "2_largest_abs_z": float(max(abs(z) for z in zs)),
       "2_all_inside": bool(all(abs(z) <= limit for z in zs) and all(r["positions_disjoint"] and r["inside"] for r in inter.values())),
       "3_same_sign_outcome_tables": exch, "3_all_inside": all(v[k]["inside"] for v in exch.values() for k in v),
       "by_inspection_of_the_frozen_code": "apparatus/acquire_pair.py pair_block draws one arm-phase path (offset, drift, jitter) and one reader for the whole block, so both members share every block-level nuisance; the ledger does not record the arm phase"}
out["passes"] = bool(out["1_all_identical"] and out["2_all_inside"] and out["3_all_inside"])
json.dump(out, open(sys.argv[5], "w"), indent=1); open(sys.argv[5], "a").write("\n")
print("construction check:", "PASS" if out["passes"] else "FAIL", "| magnitudes identical:", out["1_all_identical"],
      "| interleaving largest |z| %.2f (limit %.2f, %d tests)" % (out["2_largest_abs_z"], limit, len(zs)), "| same-sign tables inside:", out["3_all_inside"])
