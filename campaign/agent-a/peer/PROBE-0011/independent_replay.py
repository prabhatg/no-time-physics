"""Rebuild the T593 decision from the six source papers, in parts per million.

Run with no arguments for the standalone independent score. Supply Agent B's
PROBE-0011 directory as an argument to check its input IDs, signs, uncertainties,
group assignments, pooled result, candidate/rival z scores, and verdict.
"""
import argparse
import csv
import json
from math import fsum, hypot, isclose, sqrt
from pathlib import Path
from statistics import NormalDist

C = 299792458
INPUT = Path(__file__).with_name("source_readings.csv")


def source_readings():
    with INPUT.open() as handle:
        rows = list(csv.DictReader(handle))
    measured = {}
    for row in rows:
        mode = row["quantity"]
        if mode not in {"ns_early", "ns_late", "ppm"}:
            raise ValueError(mode)
        factor = 1.0 if mode == "ppm" else C * 1e-3 / float(row["baseline_m"])
        direction = -1 if mode == "ns_late" else 1
        key = row["id"]
        if key in measured:
            raise ValueError(f"Duplicate reading {key}")
        measured[key] = (direction * factor * float(row["value"]),
                         factor * float(row["stat_or_combined"]),
                         factor * float(row["systematic"]), row["group"])
    if len(measured) != 6 or [k for k, v in measured.items() if not v[3]] != ["MINOS-2015"]:
        raise ValueError("Expected five Gran Sasso readings and one MINOS-2015 reading")
    return measured


def score(readings):
    inverse = {k: 1 / (s*s + u*u) for k, (_, s, u, _) in readings.items()}
    weights = {k: w / fsum(inverse.values()) for k, w in inverse.items()}
    mean = fsum(weights[k] * val[0] for k, val in readings.items())
    # Explicit covariance matrix verifies the fully shared systematic prescription.
    contributions = []
    for i, (_, stat, syst, group) in readings.items():
        for j, (_, _, other_syst, other_group) in readings.items():
            cov = stat**2 + syst**2 if i == j else 0.0
            if i != j and group and group == other_group:
                cov = syst * other_syst
            contributions.append(weights[i] * cov * weights[j])
    sigma = sqrt(fsum(contributions))
    independent_sigma = 1 / sqrt(fsum(inverse.values()))
    individual_z = {k: x / hypot(s, u) for k, (x, s, u, _) in readings.items()}
    # The frozen historical rival averages the two 2011-era central estimates
    # with OPERA's plus/minus systematics averaged before quadrature.
    opera_sd = hypot(3.2, (3.4 + 2.4) / 2)
    rival_var = 1 / (1 / 29**2 + 1 / opera_sd**2)
    rival = rival_var * (51 / 29**2 + 23.7 / opera_sd**2)
    rival_z = (mean - rival) / hypot(sigma, sqrt(rival_var))
    seen_z = 24.8 / hypot(2.8, 3.0)
    limit = NormalDist().inv_cdf(0.995)
    family_limit = NormalDist().inv_cdf(1 - 0.005 / len(readings))
    checks = [abs(seen_z) > limit, abs(mean/sigma) <= limit and
              all(abs(z) <= family_limit for z in individual_z.values()), abs(rival_z) > limit]
    if all(checks):
        decision = "PASS"
    elif abs(mean / sigma) > limit:
        decision = "FAIL-TRANSFER"
    else:
        decision = "UNRESOLVED"
    return dict(pooled_ppm=mean, sd_shared_ppm=sigma, sd_independent_ppm=independent_sigma,
                ci99_ppm=[mean-limit*sigma, mean+limit*sigma], candidate_z=mean/sigma,
                historical_rival_ppm=rival, historical_rival_sd_ppm=sqrt(rival_var),
                historical_rival_z=rival_z, positive_control_z=seen_z, individual_z=individual_z,
                K0_K1_K2=checks, verdict=decision)


def same(a, b):
    if not isclose(a, b, rel_tol=1e-11, abs_tol=1e-13):
        raise ValueError(f"Mismatch {a} vs {b}")


def verify_peer(directory, measurements, outcome):
    inputs = json.loads((directory / "inputs/readings.json").read_text())["held_out"]
    if sorted(row["id"] for row in inputs) != sorted(measurements):
        raise ValueError("Frozen identities or multiplicities differ")
    for row in inputs:
        x, stat, syst, group = measurements[row["id"]]
        if group != row["shared_group"]:
            raise ValueError(f"Site group mismatch for {row['id']}")
        if "eps" in row:
            same(x, row["eps"] * 1e6)
            same(stat, (row["eps_stat"] if "eps_stat" in row else row["eps_total"]) * 1e6)
            same(syst, row.get("eps_sys", 0) * 1e6)
        else:
            factor = C * 1e-3 / row["baseline_m"]
            same(x, row["dt_ns"] * factor)
            same(stat, row["stat_ns"] * factor)
            same(syst, row["sys_ns"] * factor)
    peer = json.loads((directory / "score.json").read_text())
    pooled = peer["pooled_held_out"]
    same(outcome["pooled_ppm"], pooled["eps"] * 1e6)
    same(outcome["sd_shared_ppm"], pooled["sd_shared_used_for_decisions"] * 1e6)
    same(outcome["sd_independent_ppm"], pooled["sd_independent_reported"] * 1e6)
    same(outcome["positive_control_z"], peer["K0_statistic_not_silent"]["z_against_candidate"])
    same(outcome["historical_rival_z"], peer["rival_carrier_offset"]["shared"]["z"])
    same(outcome["candidate_z"], peer["candidate_one_speed"]["shared"]["z"])
    for key, z in outcome["individual_z"].items():
        same(z, peer["candidate_one_speed"]["each"]["z"][key])
    if peer["verdict"].split(":")[0] != outcome["verdict"]:
        raise ValueError("Frozen and independent verdicts differ")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("peer", type=Path, nargs="?")
    args = parser.parse_args()
    readings = source_readings()
    result = score(readings)
    if args.peer:
        verify_peer(args.peer, readings, result)
    print(json.dumps(result, indent=2, sort_keys=True, allow_nan=False))


if __name__ == "__main__":
    main()
