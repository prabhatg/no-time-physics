"""Agent A peer evaluation for PROBE-0010 using independently extracted per-lab inputs."""
import argparse
import json
import math
from pathlib import Path
from statistics import NormalDist

KIBBLE = "Kibble balance"
XRCD = "XRCD"
JOULE = "joule balance"
METHODS = {KIBBLE, XRCD, JOULE}
THRESHOLD = 2.576


def weighted_summary(rows, rho=0.0):
    """Retain inverse marginal variance weights and propagate an equicorrelation."""
    if not rows:
        raise ValueError("missing instrument class")
    vals, sds = zip(*rows)
    raw_weights = [1.0 / s**2 for s in sds]
    weight_sum = math.fsum(raw_weights)
    weights = [w / weight_sum for w in raw_weights]
    mean = math.fsum(w * value for w, value in zip(weights, vals))
    errors = [w * s for w, s in zip(weights, sds)]
    var = (1.0 - rho) * math.fsum(e**2 for e in errors) + rho * math.fsum(errors)**2
    return mean, math.sqrt(var)


def parse_table(table):
    """All participant deviations refer to one common reference and cancel in D."""
    groups = {k: [] for k in METHODS}
    for lab, entry in table["participants"].items():
        kind = entry["method"]
        if kind not in groups:
            raise ValueError(f"unsupported instrument class for {lab}: {kind}")
        val = entry["deviation_mg"]
        if "u_result_mg" in entry:
            sigma = entry["u_result_mg"]
        else:
            # Applies for a self-inclusive inverse-variance KCRV.
            sigma = math.hypot(entry["u_deviation_mg"], table["u_kcrv_mg"])
        if not math.isfinite(val) or not math.isfinite(sigma) or sigma <= 0:
            raise ValueError(f"bad measurement/error for {lab}")
        groups[kind].append((val, sigma))
    return groups


def statistics(table, gap, gap_sd, rho):
    groups = parse_table(table)
    km, ks = weighted_summary(groups[KIBBLE])
    xm, xs = weighted_summary(groups[XRCD], rho)
    diff = km - xm
    err = math.hypot(ks, xs)
    zg = (diff - gap) / math.hypot(err, gap_sd)
    z0 = diff / err
    return dict(n={k: len(groups[k]) for k in sorted(groups)}, kibble_mg=km, xrcd_mg=xm,
                joule_mean_mg=weighted_summary(groups[JOULE])[0] if groups[JOULE] else None,
                D_mg=diff, u_D_mg=err, z_gap=zg, z_zero=z0,
                gap_inside=abs(zg) <= THRESHOLD, zero_inside=abs(z0) <= THRESHOLD,
                z2_difference=z0**2-zg**2)


def outcome(rows):
    if all(r["gap_inside"] and not r["zero_inside"] for r in rows):
        return "PASS"
    if all(r["zero_inside"] and not r["gap_inside"] for r in rows):
        return "FAIL-TRANSFER"
    return "UNRESOLVED"


def evaluate(cal, held):
    c = cal["calibration"]
    gap, sd = c["forecast_mass_kibble_minus_xrcd_mg_at_1kg"], c["forecast_sd_mg"]
    if set(held) != {"2021", "2024"}:
        raise ValueError("both held comparisons required")
    year_stats = {}
    methods_2021 = cal["held_out_structure_read_without_values"]["CCM.M-K8.2021"]["methods"]
    methods_2024 = dict(methods_2021)
    methods_2024["CMS/ITRI"] = XRCD
    expected = {"2021": methods_2021, "2024": methods_2024}
    for yr, table in sorted(held.items()):
        seen = {lab: row["method"] for lab, row in table["participants"].items()}
        if seen != expected[yr]:
            raise ValueError(f"missing participant or incorrect method in {yr}: {seen}")
        year_stats[yr] = {key: statistics(table, gap, sd, rho) for key, rho in (("primary", 0),("xrcd_rho_05",.5))}
    return dict(calibration_mg=gap, calibration_sd_mg=sd, threshold=THRESHOLD,
                context_2019=statistics(cal["seen_not_scored"], gap, sd, 0),
                held=year_stats, outcome=outcome([r["primary"] for r in year_stats.values()]),
                correlation_sensitivity_outcome=outcome([r["xrcd_rho_05"] for r in year_stats.values()]))


def calibration_only(cal):
    c=cal["calibration"]
    gap, sd=c["forecast_mass_kibble_minus_xrcd_mg_at_1kg"], c["forecast_sd_mg"]
    st=cal["held_out_structure_read_without_values"]["CCM.M-K8.2021"]
    rows={k: [(0.,st["u_result_mg"][lab]) for lab,m in st["methods"].items() if m == k] for k in (KIBBLE,XRCD)}
    err=math.hypot(weighted_summary(rows[KIBBLE])[1], weighted_summary(rows[XRCD])[1])
    bands={"gap_mg":[gap-THRESHOLD*math.hypot(err,sd),gap+THRESHOLD*math.hypot(err,sd)],
           "zero_mg":[-THRESHOLD*err,THRESHOLD*err]}
    # Conditional simulation-free power for 2021 if the true offset equals its central prediction.
    g,z=bands.values()
    p1=NormalDist(gap,err).cdf(g[1])-NormalDist(gap,err).cdf(z[1])
    p0=NormalDist(0,err).cdf(g[0])-NormalDist(0,err).cdf(z[0])
    return dict(seen_context_2019=statistics(cal["seen_not_scored"],gap,sd,0),
                structure_2021_sd_mg=err, acceptance_2021=bands,
                single_year_power_2021={"candidate_only_given_gap":p1,"zero_only_given_zero":p0})


if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--calibration",type=Path,required=True)
    p.add_argument("--held",type=Path)
    a=p.parse_args()
    c=json.loads(a.calibration.read_bytes())
    result=evaluate(c,json.loads(a.held.read_bytes())) if a.held else calibration_only(c)
    print(json.dumps(result,indent=2,sort_keys=True,allow_nan=False))
