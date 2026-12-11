"""PROBE-0031 · synthetic rehearsal.  No published value is used.  Usage: python3 rehearsal/make_synthetic.py <out dir> [draws]"""
import json, math, pathlib, random, sys
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent)); import score as S
design = json.load(open(HERE.parent / "design.json"))
STATES = [("a1", "atoms", 1.6e-8, 0.003, 0.002), ("a2", "atoms", 3.0e-8, 0.004, 0.003), ("a3", "atoms", 2.7e-8, 0.006, 0.004), ("a4", "atoms", 4.0e-4, 0.02, 0.03),
          ("n1", "nuclei", 1.4e-7, 0.02, 0.005), ("n2", "nuclei", 1.3e-5, 0.05, 0.01), ("p1", "particles", 8.5e-17, 0.03, 0.03)]
def world(name, rng):
    rd = []
    for sid, sec, T, rw, rt in STATES:
        f = 1.0
        if name == "broadening of 3% left in every width": f = 1.03
        if name == "nuclei wider by 5%" and sec == "nuclei": f = 1.05
        if name == "atoms narrower by 3%" and sec == "atoms": f = 0.97
        if name == "one state with pure dephasing as a primary" and sid == "a2": f = 1.5
        W = f / (2 * math.pi * T)
        if name == "widths computed from the lifetimes":
            Tm = T * (1 + rng.gauss(0, rt)); Wm = 1 / (2 * math.pi * Tm)
        else:
            Tm = T * (1 + rng.gauss(0, rt)); Wm = W * (1 + rng.gauss(0, rw))
        r = dict(id=sid, sector=sec, W_hz=Wm, sigma_W_hz=Wm * rw, T_s=Tm, sigma_T_s=Tm * rt)
        if name == "uncertainties missing on the widths": r["sigma_W_hz"] = None
        if name == "only atoms reached" and sec != "atoms": r["W_hz"] = None
        if name == "every uncertainty near 40%": r["sigma_W_hz"], r["sigma_T_s"] = Wm * 0.4, Tm * 0.1
        rd.append(r)
    rd.append(dict(id="c1", sector="atoms", role="control", W_hz=2.0 / (2 * math.pi * 1e-9) * (1 + rng.gauss(0, 0.02)), sigma_W_hz=0.02 * 2.0 / (2 * math.pi * 1e-9), T_s=1e-9, sigma_T_s=2e-11))
    return rd
WORLDS = ["claim true", "broadening of 3% left in every width", "nuclei wider by 5%", "atoms narrower by 3%", "one state with pure dephasing as a primary",
          "widths computed from the lifetimes", "uncertainties missing on the widths", "only atoms reached", "every uncertainty near 40%"]
out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True); draws = int(sys.argv[2]) if len(sys.argv) > 2 else 300
summary = {}
for wi, name in enumerate(WORLDS):
    tally = {}; flagged = 0; tc = 0
    for k in range(draws):
        rng = random.Random(31000 + 1000 * wi + k); res = S.score(design, world(name, rng))
        v = res["verdict"].split(":")[0]; tally[v] = tally.get(v, 0) + 1; flagged += res["controls"]["c1"]["flagged"]; tc += bool(res.get("too_consistent"))
        if k == 0: json.dump(res, open(out / ("first-draw-%d.json" % wi), "w"), indent=1, sort_keys=True)
    summary[name] = dict(verdicts=tally, control_flagged=flagged, too_consistent=tc, draws=draws)
json.dump(summary, open(out / "summary.json", "w"), indent=1, sort_keys=True)
for k, v in summary.items(): print("%-46s %s control %d/%d too-consistent %d" % (k, v["verdicts"], v["control_flagged"], draws, v["too_consistent"]))
