"""Agent B · PROBE-0012 · pre-freeze coverage study: the whole pipeline on RUNS rehearsal configurations.

Usage: python3 coverage.py RUNS OUT.json      (run from the study directory's rehearsal/ folder)

Configuration i is `instrument.py init --rehearsal coverage-i`; its held seed uses forecast commit %040x of i and
seeds and salts SHA-256 of "seed{a|b}{i}" and "salt{a|b}{i}".  Nothing here is sealed.
"""
import hashlib, json, os, subprocess, sys, tempfile

runs, out_path = int(sys.argv[1]), sys.argv[2]
study = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
h = lambda s: hashlib.sha256(s.encode()).hexdigest()
rows = []
for i in range(runs):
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
    s, c = json.load(open(d + "/score.json")), json.load(open(d + "/config.json"))
    rows.append({"label": "coverage-%d" % i, "verdict": s["verdict"].split(":")[0], "Q": {m: v["Q"] for m, v in s["models"].items()},
                 "candidate_Q_frequencies": s["models"]["candidate"]["Q_frequencies"], "candidate_Q_spin_given_frequencies": s["models"]["candidate"]["Q_spin_given_frequencies"],
                 "control_z": {k: v["z"] for k, v in s["controls"].items()}, "swap": c["swap_probability"], "weights": c["weights"]})
Q = lambda m: [r["Q"][m] for r in rows]
verdicts = {}
for r in rows:
    verdicts[r["verdict"]] = verdicts.get(r["verdict"], 0) + 1
out = {"study": "PROBE-0012 pre-freeze rehearsal study", "runs": runs, "limit_99": 31.999926908815176,
       "candidate": {"mean_Q": sum(Q("candidate")) / runs, "max_Q": max(Q("candidate")), "inside": sum(q <= 31.999926908815176 for q in Q("candidate")),
                     "mean_Q_frequencies": sum(r["candidate_Q_frequencies"] for r in rows) / runs, "mean_Q_spin_given_frequencies": sum(r["candidate_Q_spin_given_frequencies"] for r in rows) / runs,
                     "all_Q": Q("candidate")},
       "own_pair": {"min_Q": min(Q("own_pair")), "outside": sum(q > 31.999926908815176 for q in Q("own_pair"))},
       "ignores_second": {"min_Q": min(Q("ignores_second")), "outside": sum(q > 31.999926908815176 for q in Q("ignores_second"))},
       "controls_rms_z": {k: (sum(r["control_z"][k] ** 2 for r in rows) / runs) ** 0.5 for k in rows[0]["control_z"]},
       "controls_largest_abs_z": max(abs(z) for r in rows for z in r["control_z"].values()),
       "verdicts": verdicts, "runs_not_passing": [r for r in rows if r["verdict"] != "PASS"],
       "weakest_runs": sorted(rows, key=lambda r: min(r["Q"]["own_pair"], r["Q"]["ignores_second"]))[:3]}
json.dump(out, open(out_path, "w"), indent=1)
open(out_path, "a").write("\n")
