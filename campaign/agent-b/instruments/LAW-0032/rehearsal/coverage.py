"""Agent B · LAW-0032 apparatus · pre-freeze coverage study: the whole pipeline on RUNS rehearsal configurations.

Usage: python3 coverage.py RUNS OUT.json [PROCESSES]      (run from the rehearsal/ folder)

Configuration i is `instrument.py init --rehearsal coverage-i`; its held seed uses forecast commit %040x of i and seeds
and salts SHA-256 of "seed{a|b}{i}" and "salt{a|b}{i}".  Nothing here is sealed.  For every configuration the truth is
recorded beside Agent B's evaluation, so each rule and flag can be tabulated against what the apparatus really did.
"""
import hashlib, json, os, subprocess, sys, tempfile
from multiprocessing import Pool

study = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
h = lambda s: hashlib.sha256(s.encode()).hexdigest()


def one(i):
    d = tempfile.mkdtemp()
    seeds = {"forecast_commit": "%040x" % i}
    for w in "ab":
        seeds[w + "_seed"], seeds[w + "_salt"] = h("seed%s%d" % (w, i)), h("salt%s%d" % (w, i))
        seeds[w + "_commitment"] = hashlib.sha256(bytes.fromhex(seeds[w + "_salt"]) + bytes.fromhex(seeds[w + "_seed"])).hexdigest()
    json.dump(seeds, open(d + "/seeds.json", "w"))
    for cmd in (["instrument.py", "init", d + "/config.json", d + "/commitment.json", "--rehearsal", "coverage-%d" % i], ["instrument.py", "commission", d + "/config.json", d],
                ["forecast.py", d + "/commissioning.json", d + "/forecasts.json"], ["instrument.py", "held", d + "/config.json", d + "/seeds.json", d, d + "/truth"],
                ["score.py", d + "/forecasts.json", d + "/held.json", d + "/held-events.tsv.gz", d + "/score.json"]):
        subprocess.run([sys.executable, os.path.join(study, cmd[0])] + cmd[1:], check=True, stdout=subprocess.DEVNULL)
    s, c, f = json.load(open(d + "/score.json")), json.load(open(d + "/config.json")), json.load(open(d + "/forecasts.json"))
    mu = c["mark_probability"]
    truth = {"depth_contrast": c["scatter_slope_per_mark"] * 4 * mu, "trim": c["scatter_offset"] + c["scatter_slope_per_mark"] * 2 * mu, "router": c["router"]["kind"], "rho": c["router"]["rho"],
             "duplication": c["duplication"], "reset_residue": max(c["reset_residue"].values()), "dead_after_tick": c["dead_after_tick"]}
    return {"label": "coverage-%d" % i, "truth": truth, "rules": {k: {"survives": v["survives"], "largest_abs_z": v["largest_abs_z"], "z": v["z"]} for k, v in s["rules"].items()},
            "flags": s["flags"], "S_z": {a: v["z"] for a, v in s["diagnostics"]["S_adjacent_same_branch"].items()},
            "W": {a: v["observed"] for a, v in s["diagnostics"]["W_first_quartet"].items()}, "W_z": {a: v["z_against_zero"] for a, v in s["diagnostics"]["W_first_quartet"].items()},
            "closure_z": {a: v["z"] for a, v in s["diagnostics"]["closure_routed_minus_metered"].items()},
            "blocked_with_reading": s["diagnostics"]["blocked_source"]["with_any_reading"], "bench_slope_z": f["scatter_bench_line"]["slope_per_mark"] / f["scatter_bench_line"]["sd_slope"],
            "tick_ratio": {a: v["corrected_tick_ratio_a_over_3_to_b_over_5"] for a, v in s["arms"].items()}}


def rate(rows, pick, test):
    sel = [r for r in rows if pick(r)]
    return {"configurations": len(sel), "count": sum(bool(test(r)) for r in sel)}


if __name__ == "__main__":
    runs, out_path = int(sys.argv[1]), sys.argv[2]
    with Pool(int(sys.argv[3]) if len(sys.argv) > 3 else 1) as pool:
        rows = pool.map(one, range(runs), chunksize=1)
    T = lambda r: r["truth"]
    flat = lambda r: T(r)["depth_contrast"] == 0
    out = {"study": "LAW-0032 apparatus, pre-freeze rehearsal study", "runs": runs,
           "unit_balance": {"rejected_when_the_split_does_not_change_with_depth": rate(rows, flat, lambda r: not r["rules"]["unit_balance"]["survives"]),
                            "rejected_when_it_does": rate(rows, lambda r: not flat(r), lambda r: not r["rules"]["unit_balance"]["survives"])},
           "fitted_balance": {"rejected_when_the_split_does_not_change_with_depth": rate(rows, flat, lambda r: not r["rules"]["fitted_balance"]["survives"]),
                              "rejected_when_it_does": rate(rows, lambda r: not flat(r), lambda r: not r["rules"]["fitted_balance"]["survives"])},
           "path_marked": {"rejected_when_the_split_does_not_change_with_depth": rate(rows, flat, lambda r: not r["rules"]["path_marked"]["survives"]),
                           "rejected_when_it_does": rate(rows, lambda r: not flat(r), lambda r: not r["rules"]["path_marked"]["survives"])},
           "memory_flag_S": {"raised_with_a_memoryless_router": rate(rows, lambda r: T(r)["router"] == "memoryless", lambda r: r["flags"]["memory_in_adjacent_arrivals"]),
                             "raised_with_a_markov_router": rate(rows, lambda r: T(r)["router"] == "markov", lambda r: r["flags"]["memory_in_adjacent_arrivals"]),
                             "raised_with_the_block_router": rate(rows, lambda r: T(r)["router"] == "block", lambda r: r["flags"]["memory_in_adjacent_arrivals"])},
           "order_flag_W": {"raised_with_a_memoryless_router": rate(rows, lambda r: T(r)["router"] == "memoryless", lambda r: r["flags"]["four_arrival_order_differs_from_independent"]),
                            "raised_with_a_markov_router": rate(rows, lambda r: T(r)["router"] == "markov", lambda r: r["flags"]["four_arrival_order_differs_from_independent"]),
                            "raised_with_the_block_router": rate(rows, lambda r: T(r)["router"] == "block", lambda r: r["flags"]["four_arrival_order_differs_from_independent"]),
                            "stateful_forecast_survives_with_the_block_router": rate(rows, lambda r: T(r)["router"] == "block", lambda r: r["flags"]["stateful_router_survives_W"])},
           "closure_flag": {"raised_without_duplication": rate(rows, lambda r: T(r)["duplication"] == 0, lambda r: r["flags"]["routed_exceeds_or_falls_short_of_metered"]),
                            "raised_with_duplication": rate(rows, lambda r: T(r)["duplication"] > 0, lambda r: r["flags"]["routed_exceeds_or_falls_short_of_metered"])},
           "double_tap_flag": {"raised_without_duplication": rate(rows, lambda r: T(r)["duplication"] == 0, lambda r: r["flags"]["a_quantum_reached_both_counters"]),
                               "raised_with_duplication": rate(rows, lambda r: T(r)["duplication"] > 0, lambda r: r["flags"]["a_quantum_reached_both_counters"])},
           "blocked_flag": {"raised_with_an_empty_start": rate(rows, lambda r: T(r)["reset_residue"] == 0, lambda r: r["flags"]["a_counter_advanced_with_the_source_blocked"]),
                            "raised_with_a_stale_start": rate(rows, lambda r: T(r)["reset_residue"] > 0, lambda r: r["flags"]["a_counter_advanced_with_the_source_blocked"])},
           "rows": rows}
    json.dump(out, open(out_path, "w"), indent=1)
    open(out_path, "a").write("\n")
    print({k: v for k, v in out.items() if k not in ("rows", "study", "runs")})
