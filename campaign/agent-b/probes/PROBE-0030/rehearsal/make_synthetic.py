"""PROBE-0030 · synthetic rehearsal.  No published age is used.  Usage: python3 rehearsal/make_synthetic.py <out dir> [draws]"""
import json, math, pathlib, random, sys
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent)); import score as S
design = json.load(open(HERE.parent / "design.json")); TM = 4.5
# (id, group, zero class, variants, formal sigma in Gy, true spread of variants in Gy)
STUDIES = [("s1", "g1", "U", 1, 0.08, 0.05), ("s2", "g2", "Z", 4, 0.10, 0.06), ("s3", "g3", "Z", 1, 0.04, 0.05), ("s4", "g2", "P", 6, 0.05, 0.06)]
TRUE_DELTA = {"Z": 0.040, "P": 0.0, "U": 0.020}
WORLDS = ["claim true", "drift of 3% between kinds", "drift of 10% between kinds", "one model family biased by 4%", "ages inherited from the meteorites",
          "formal uncertainties only, no spread between variants reported", "only one group", "variant spread of 8%", "Delta wrong by 40 My in every study",
          "ratio high early and low late, cancelling in the total"]
def world(name, rng):
    out = []
    for sid, g, zc, nv, sf, spread in STUDIES:
        if name == "only one group" and g != "g2": continue
        f = {"drift of 3% between kinds": 0.03, "drift of 10% between kinds": 0.10}.get(name, 0.0); sp = 0.08 * TM if name == "variant spread of 8%" else spread
        base = TM * (1 + f) - TRUE_DELTA[zc] - (0.040 if name == "Delta wrong by 40 My in every study" else 0.0)
        if name == "one model family biased by 4%": base *= 1.04
        if name == "formal uncertainties only, no spread between variants reported": nv = 1
        common = rng.gauss(0, sf)
        if name == "ages inherited from the meteorites": v = [dict(label="v%d" % i, t_gyr=TM - TRUE_DELTA[zc] + rng.gauss(0, 0.003), sigma_gyr=sf) for i in range(nv)]
        else: v = [dict(label="v%d" % i, t_gyr=base + common + rng.gauss(0, sp), sigma_gyr=sf) for i in range(nv)]
        out.append(dict(id=sid, group=g, role="primary", zero_class=zc, variants=v))
    return dict(meteoritic=dict(t_gyr=TM + rng.gauss(0, 0.0045), sigma_measurement_gyr=0.0002, sigma_half_lives_gyr=0.0045), studies=out)
out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True); n = int(sys.argv[2]) if len(sys.argv) > 2 else 300; summary = {}
for wi, name in enumerate(WORLDS):
    rng = random.Random(3000 + wi); tally = {}; flags = 0; formal = 0; withH = 0
    for k in range(n):
        d = world(name, rng); o = S.score(design, d); key = o["verdict"].split(":")[0]; tally[key] = tally.get(key, 0) + 1
        flags += bool(o.get("too_consistent")); S_ = [e["summary"] for e in o["studies"].values() if e.get("summary")]; formal += any(abs(x["z_formal_only"]) > design["limit"] for x in S_); withH += any(abs(x["z_with_H"]) > design["limit"] for x in S_)
        if k == 0: json.dump(dict(world=name, data=d, score=o), open(out / ("first-draw-%d.json" % wi), "w"), indent=1, sort_keys=True)
    summary[name] = dict(verdicts=tally, too_consistent_flag=flags, summary_mean_beyond_limit_formal_only=formal, summary_mean_beyond_limit_with_H=withH, draws=n)
json.dump(summary, open(out / "summary.json", "w"), indent=1, sort_keys=True)
for k, v in summary.items(): print("%-62s %s  too-consistent %d  mean beyond: formal %d, with H %d" % (k, v["verdicts"], v["too_consistent_flag"], v["summary_mean_beyond_limit_formal_only"], v["summary_mean_beyond_limit_with_H"]))
