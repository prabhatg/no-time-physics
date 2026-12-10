"""Agent B · PROBE-0014 · pre-freeze coverage study: the whole event-level pipeline on RUNS rehearsal configurations.

Usage: python3 coverage.py RUNS OUT.json [PROCESSES]      (run from the study directory's rehearsal/ folder)

Configuration i is `instrument.py init --rehearsal coverage-i`; its held seed uses forecast commit %040x of i and
seeds and salts SHA-256 of "seed{a|b}{i}" and "salt{a|b}{i}".  Nothing here is sealed.
"""
import hashlib, json, os, subprocess, sys, tempfile
from multiprocessing import Pool

LIMIT, LIMIT_8 = 31.999926908815176, 20.090235029663233
study = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
h = lambda s: hashlib.sha256(s.encode()).hexdigest()
RIVALS = ("three_pairs", "third_alone", "three_route")


def one(i):
    d = tempfile.mkdtemp()
    seeds = {"forecast_commit": "%040x" % i}
    for w in "ab":
        seeds[w + "_seed"], seeds[w + "_salt"] = h("seed%s%d" % (w, i)), h("salt%s%d" % (w, i))
        seeds[w + "_commitment"] = hashlib.sha256(bytes.fromhex(seeds[w + "_salt"]) + bytes.fromhex(seeds[w + "_seed"])).hexdigest()
    json.dump(seeds, open(d + "/seeds.json", "w"))
    for cmd in (["instrument.py", "init", d + "/config.json", d + "/commitment.json", "--rehearsal", "coverage-%d" % i], ["instrument.py", "commission", d + "/config.json", d],
                ["forecast.py", d + "/commissioning.json", d + "/forecasts.json"], ["instrument.py", "held", d + "/config.json", d + "/seeds.json", d],
                ["score.py", d + "/forecasts.json", d + "/held.json", d + "/score.json"]):
        subprocess.run([sys.executable, os.path.join(study, cmd[0])] + cmd[1:], check=True, stdout=subprocess.DEVNULL)
    s, c, f = json.load(open(d + "/score.json")), json.load(open(d + "/config.json")), json.load(open(d + "/forecasts.json"))
    lc = f["least_constrained_contrast_of_candidate_weights"]
    return {"label": "coverage-%d" % i, "verdict": s["verdict"].split(":")[0], "checks": s["checks"], "Q": {m: v["Q"] for m, v in s["models"].items()},
            "Q_frequencies": {m: v["Q_frequencies"] for m, v in s["models"].items()},
            "control_z": {k: v["z"] for k, v in s["controls"].items()}, "least_constrained_sd": lc["sd"], "sd_of_x34_weight_on_B_minus_C": lc["sd_of_x34_weight_on_B_minus_C"],
            "weights": c["weights"], "x23_probability": c["x23_probability"], "x34_probability": c["x34_probability"], "gradient_standard_z": c["standards_z"]["gradient_scale"]}


if __name__ == "__main__":
    runs, out_path = int(sys.argv[1]), sys.argv[2]
    with Pool(int(sys.argv[3]) if len(sys.argv) > 3 else 1) as pool:
        rows = pool.map(one, range(runs), chunksize=1)
    Q = lambda m: [r["Q"][m] for r in rows]
    verdicts = {}
    for r in rows:
        verdicts[r["verdict"]] = verdicts.get(r["verdict"], 0) + 1
    out = {"study": "PROBE-0014 pre-freeze rehearsal study", "runs": runs, "limit_99": LIMIT, "limit_99_frequencies": LIMIT_8,
           "candidate": {"mean_Q": sum(Q("four_pairs")) / runs, "max_Q": max(Q("four_pairs")), "inside": sum(q <= LIMIT for q in Q("four_pairs")),
                         "mean_Q_frequencies": sum(r["Q_frequencies"]["four_pairs"] for r in rows) / runs, "all_Q": Q("four_pairs")},
           "rivals": {m: {"min_Q": min(Q(m)), "outside": sum(q > LIMIT for q in Q(m)), "mean_Q_frequencies": sum(r["Q_frequencies"][m] for r in rows) / runs,
                          "frequencies_inside": sum(r["Q_frequencies"][m] <= LIMIT_8 for r in rows)} for m in RIVALS},
           "controls_rms_z": {k: (sum(r["control_z"][k] ** 2 for r in rows) / runs) ** 0.5 for k in rows[0]["control_z"]},
           "controls_largest_abs_z": max(abs(z) for r in rows for z in r["control_z"].values()),
           "least_constrained_sd": {"largest": max(r["least_constrained_sd"] for r in rows), "median": sorted(r["least_constrained_sd"] for r in rows)[runs // 2]},
           "sd_of_x34_weight_on_B_minus_C": {"largest": max(r["sd_of_x34_weight_on_B_minus_C"] for r in rows), "median": sorted(r["sd_of_x34_weight_on_B_minus_C"] for r in rows)[runs // 2]},
           "verdicts": verdicts, "runs_not_passing": [r for r in rows if r["verdict"] != "PASS"],
           "weakest_runs": sorted(rows, key=lambda r: min(r["Q"][m] for m in RIVALS))[:3], "rows": rows}
    json.dump(out, open(out_path, "w"), indent=1)
    open(out_path, "a").write("\n")
    print(verdicts, {m: round(out["rivals"][m]["min_Q"], 1) for m in RIVALS}, round(out["candidate"]["mean_Q"], 2))
