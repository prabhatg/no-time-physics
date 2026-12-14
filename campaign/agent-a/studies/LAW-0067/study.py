"""LAW-0067: clock-blind route inference with a local density sidecar."""
import argparse
from fractions import Fraction
from hashlib import sha256
import json
import math
from pathlib import Path
from statistics import mean

import numpy as np


SEED = 670067
REPS = 32
CAL_PER_SIGN = 24
T = 486
DENSITY = 96
GAIN = Fraction(2, 25)
SHOTS = 40_000_000
TOL = 0.01
ROUTE_A = [(T, x) for x in (480, -480, 60, -60)]
ROUTE_B = [(T, x) for x in (420, -420, 240, -240)]


def read(path):
    return json.loads(path.read_bytes())


def write(path, data):
    path.write_text(json.dumps(data, indent=2, sort_keys=True, allow_nan=False) + "\n")


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def opportunity(gate):
    # Number of possible paired encounters of two finite null relay chains.
    # The hidden benchmark specifies their lengths, without publishing them.
    t, x = gate
    return (t + x) * (t - x)


def ground_scales(path):
    # Evaluate the embedded geometry using its signed displacement and time.
    return [math.sqrt(1 - (x / t)**2) * t / T for t, x in path]


def end_event(path):
    return [sum(axis) for axis in zip(*path)]


def clocks(rng, path, signs):
    scales = ground_scales(path)
    phi = math.fsum(0.16 * (1 + 0.06*s) * x for s, x in zip(signs, scales))
    hazard = math.fsum(0.23 * (1 - 0.08*s) * x for s, x in zip(signs, scales))
    return {"shots": SHOTS, "x_plus": int(rng.binomial(SHOTS,(1+math.cos(phi))/2)),
            "y_plus": int(rng.binomial(SHOTS,(1+math.sin(phi))/2)),
            "survived": int(rng.binomial(SHOTS,math.exp(-hazard)))}


def nonce(rng):
    return rng.bytes(10).hex()


def cuts(rng, n):
    return ["departure", *[nonce(rng) for _ in range(n-1)], "reunion"]


def receipt_record(rng, boundary, signs, source, reference):
    links = [{"parent": a, "child": b, "sign": s, "source": int(n), "reference": int(m)}
             for a, b, s, n, m in zip(boundary, boundary[1:], signs, source, reference)]
    rng.shuffle(links)
    return {"departure": boundary[0], "reunion": boundary[-1], "links": links}


def references(rng, strengths, gains=None):
    if gains is None:
        gains = [GAIN]*len(strengths)
    return rng.poisson([float(rho*gain*T*T) for rho, gain in zip(strengths, gains)])


def normal_record(rng, path, signs, strengths):
    primary = rng.poisson([float(rho*opportunity(g)) for rho, g in zip(strengths, path)])
    return receipt_record(rng, cuts(rng, len(path)), signs, primary, references(rng, strengths))


def split(path, signs, strengths, pieces):
    out, controls, intensity = [], [], []
    for (t, x), s, density, piece_count in zip(path, signs, strengths, pieces):
        k = int(piece_count)
        assert t % k == 0 and x % k == 0
        out.extend([(t//k, x//k)]*k)
        controls.extend([s]*k)
        intensity.extend([density]*k)
    return out, controls, intensity


def issue(folder):
    rng = np.random.default_rng(SEED)
    cal = []
    for sign in (-1, 1):
        for _ in range(CAL_PER_SIGN):
            path = [(T, 0)]
            strength = Fraction(DENSITY * int(rng.integers(75, 126)), 100)
            cal.append({"record": normal_record(rng, path, [sign], [strength]),
                        "clocks": clocks(rng, path, [sign])})
    routes, truth, pairings = {}, {}, []

    def save(name, path, signs, record, strengths, gains=None):
        key = nonce(rng)
        if key in routes:
            raise ValueError("duplicate join id")
        routes[key] = record
        truth[key] = {
            "family": name, "endpoint": end_event(path), "embedded_segments": path,
            "scales": ground_scales(path), "clocks": clocks(rng, path, signs),
            "source_strength": list(map(str, strengths)),
            "reference_gain": list(map(str, [GAIN]*len(path) if gains is None else gains)),
        }
        return key

    area_a, area_b = [opportunity(g) for g in ROUTE_A], [opportunity(g) for g in ROUTE_B]
    assert end_event(ROUTE_A) == end_event(ROUTE_B) and sum(area_a) == sum(area_b)
    for _ in range(REPS):
        signs = [int(x) for x in rng.choice((-1, 1), 4)]
        density = Fraction(DENSITY * int(rng.integers(75, 126)), 100)
        ref = references(rng, [density]*4)
        total = rng.poisson(float(density*sum(area_a)))
        # Both marginals are the ordinary Poisson process. Conditioning on
        # one shared total preserves an exact total-only collision.
        count_a = rng.multinomial(total, np.array(area_a)/sum(area_a))
        count_b = rng.multinomial(total, np.array(area_b)/sum(area_b))
        boundary = cuts(rng, 4)
        a_record = receipt_record(rng, boundary, signs, count_a, ref)
        b_record = receipt_record(rng, boundary, signs, count_b, ref)
        a = save("equal_total_a", ROUTE_A, signs, a_record, [density]*4)
        b = save("equal_total_b", ROUTE_B, signs, b_record, [density]*4)

        # Coupled exact negative control. The B path has source strength
        # adjusted inversely with area and reference coupling co-varied.
        drift = [density*Fraction(aa, bb) for aa, bb in zip(area_a, area_b)]
        reference_gain = [GAIN*Fraction(bb, aa) for aa, bb in zip(area_a, area_b)]
        assert all(0 < g <= 1 for g in reference_gain)
        assert all(d*bb == density*aa and d*g == density*GAIN
                   for d, g, aa, bb in zip(drift, reference_gain, area_a, area_b))
        bypass = save("co_response_bypass", ROUTE_B, signs, a_record, drift, reference_gain)

        route = [(T, 6*int(x)) for x in rng.integers(-72, 73, 4)]
        signs = [int(x) for x in rng.choice((-1, 1), 4)]
        strength_lo = [Fraction(DENSITY*int(x), 100) for x in rng.integers(35, 63, 4)]
        strength_hi = [Fraction(DENSITY*int(x), 100) for x in rng.integers(165, 246, 4)]
        lo = save("density_low", route, signs, normal_record(rng, route, signs, strength_lo), strength_lo)
        hi = save("density_high", route, signs, normal_record(rng, route, signs, strength_hi), strength_hi)

        # Unseen physical segmentation, with fixed source density along each
        # straight segment. Fine gates inherit the same physical exposure.
        fresh = [(T, 6*int(x)) for x in rng.integers(-74, 75, 4)]
        fresh_signs = [int(x) for x in rng.choice((-1, 1), 4)]
        rho = [Fraction(DENSITY*int(x), 100) for x in rng.integers(42, 246, 4)]
        fine_path, fine_signs, fine_rho = split(fresh, fresh_signs, rho, rng.integers(2, 4, 4))
        coarse = save("coarse", fresh, fresh_signs, normal_record(rng, fresh, fresh_signs, rho), rho)
        fine = save("fine", fine_path, fine_signs, normal_record(rng, fine_path, fine_signs, fine_rho), fine_rho)
        pairings.append({"equal_total": [a, b], "density": [lo, hi],
                         "refinement": [coarse, fine], "bypass": [a, bypass]})

    write(folder / "public.json", {"calibration": cal, "routes": routes})
    write(folder / "vault.json", {"routes": truth, "pairs": pairings})


def ordered(record):
    source = {link["parent"]: link for link in record["links"]}
    if len(source) != len(record["links"]):
        raise ValueError("branch in the marked carrier route")
    seen, gates, cursor = set(), [], record["departure"]
    while cursor != record["reunion"]:
        if cursor in seen or cursor not in source:
            raise ValueError("loop or missing transition on the declared route")
        seen.add(cursor)
        gate = source[cursor]
        if gate["source"] <= 0 or gate["reference"] <= 0 or gate["sign"] not in (-1, 1):
            raise ValueError("missing mark count or invalid control")
        gates.append(gate)
        cursor = gate["child"]
    if len(gates) != len(record["links"]) or not gates:
        raise ValueError("transitions outside the declared route")
    return gates


def native(clocks):
    s = clocks["survived"] / clocks["shots"]
    return {"phase": math.atan2(2*clocks["y_plus"]/clocks["shots"]-1,
                                2*clocks["x_plus"]/clocks["shots"]-1),
            "hazard": -math.log(s), "survival": s}


def forecast(folder):
    packet = read(folder / "public.json")
    train = [(ordered(row["record"])[0], native(row["clocks"]))
             for row in packet["calibration"]]
    norm = mean(g["source"]/g["reference"] for g, _ in train)
    mean_source = mean(g["source"] for g, _ in train)
    rates = {s: {k: mean(truth[k] for g, truth in train if g["sign"] == s)
                 for k in ("phase", "hazard")} for s in (-1, 1)}
    calls = {}
    for key, record in packet["routes"].items():
        path = ordered(record)
        scaled = [math.sqrt(g["source"]/g["reference"]/norm) for g in path]
        raw = [math.sqrt(g["source"]/mean_source) for g in path]
        pooled = math.sqrt(sum(g["source"] for g in path) / mean(g["reference"] for g in path) / norm)
        phase = math.fsum(s*rates[g["sign"]]["phase"] for s,g in zip(scaled,path))
        hazard = math.fsum(s*rates[g["sign"]]["hazard"] for s,g in zip(scaled,path))
        calls[key] = {"gates": scaled, "interval": math.fsum(scaled), "phase": phase,
                      "hazard": hazard, "survival": math.exp(-hazard),
                      "raw_interval": math.fsum(raw), "pooled_interval": pooled}
    write(folder / "forecasts.json", {"calls": calls, "public_sha256": digest(folder / "public.json")})


def rel(x, target):
    return abs(x/target-1)


def score(folder):
    packet, vault, fx = (read(folder / n) for n in ("public.json", "vault.json", "forecasts.json"))
    assert fx["public_sha256"] == digest(folder / "public.json")
    calls, public, truth = fx["calls"], packet["routes"], vault["routes"]
    assert calls.keys() == public.keys() == truth.keys()
    per_route = {}
    for key, row in truth.items():
        c = calls[key]
        physical = row["scales"]
        interval = math.fsum(physical)
        clocks_true = native(row["clocks"])
        per_route[key] = {
            "gates": max(rel(a, b) for a,b in zip(c["gates"], physical)),
            "interval": rel(c["interval"], interval),
            "raw_interval": rel(c["raw_interval"], interval),
            **{r: rel(c[r], raw) for r, raw in clocks_true.items()},
        }

    def good(pair):
        return all(all(v <= TOL for name,v in per_route[key].items() if name != "raw_interval")
                   for key in pair)

    def same_ends(a, b):
        return (truth[a]["endpoint"] == truth[b]["endpoint"]
                and all(public[a][label] == public[b][label] for label in ("departure","reunion")))

    def stable(a, b):
        return all(rel(calls[a][k], calls[b][k]) <= TOL for k in ("interval","phase","hazard"))

    def separated(a, b):
        lo, hi = sorted(math.fsum(truth[x]["scales"]) for x in (a,b))
        return hi*(1-TOL) > lo*(1+TOL)

    details = []
    for pair in vault["pairs"]:
        a,b = pair["equal_total"]
        lo,hi = pair["density"]
        coarse,fine = pair["refinement"]
        x,y = pair["bypass"]
        details.append({
            "ids": pair,
            "equal_constraints": (same_ends(a,b) and separated(a,b)
                                  and sum(g["source"] for g in public[a]["links"]) ==
                                      sum(g["source"] for g in public[b]["links"])
                                  and calls[a]["pooled_interval"] == calls[b]["pooled_interval"]),
            "equal_total_predictions": good(pair["equal_total"]),
            "density_transfer": (same_ends(lo,hi) and good(pair["density"]) and stable(lo,hi)),
            "raw_density_pass": all(per_route[k]["raw_interval"] <= TOL for k in (lo,hi)),
            "refinement_transfer": (same_ends(coarse,fine) and good(pair["refinement"])
                                    and stable(coarse,fine)),
            "bypass_exact": (same_ends(x,y) and public[x] == public[y] and calls[x] == calls[y]
                             and separated(x,y)),
        })
    counts = {k: sum(row[k] for row in details) for k,v in details[0].items() if isinstance(v,bool)}
    checks = {k: counts[k] >= 30 for k in ("equal_total_predictions","density_transfer","refinement_transfer")}
    checks.update({"equal_constraints": counts["equal_constraints"] == REPS, "raw_density_fails":
                   counts["raw_density_pass"] == 0, "bypass_exact": counts["bypass_exact"] == REPS})
    nominal = [k for k in truth if truth[k]["family"] != "co_response_bypass"]
    a, b = vault["pairs"][0]["equal_total"]
    summary = {
        "verdict": "PASS" if all(checks.values()) else "FAIL", "checks": checks, "pair_counts": counts,
        "replicates_per_family": REPS, "issued_routes": len(truth),
        "equal_total_interval_example": [math.fsum(truth[k]["scales"]) for k in (a,b)],
        "largest_nominal_relative_error": {k: max(per_route[i][k] for i in nominal)
                                            for k in ("gates","interval","phase","hazard","survival")},
        "max_refinement_interval_disagreement": max(rel(calls[a]["interval"],calls[b]["interval"])
                                                   for a,b in (p["refinement"] for p in vault["pairs"])),
        "public_sha256": digest(folder / "public.json"), "vault_sha256": digest(folder / "vault.json"),
        "forecasts_sha256": digest(folder / "forecasts.json"),
    }
    write(folder / "score.json", {**summary, "per_route_errors": per_route, "matched_details": details})
    print(json.dumps(summary, indent=2, sort_keys=True))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("issue","forecast","score"))
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    if args.stage == "issue":
        args.directory.mkdir()
    {"issue": issue, "forecast": forecast, "score": score}[args.stage](args.directory)


if __name__ == "__main__":
    main()
