"""PROBE-0029 · synthetic rehearsal.  No measured value is used.  Usage: python3 rehearsal/make_synthetic.py <out dir> [draws]
Also prints the exact control for the domain of B1: a ring with forward and backward rates a > b (Agent A's), and a walk in
discrete steps (Agent B's check of T619)."""
import json, math, pathlib, random, sys
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent)); import score as S
design = json.load(open(HERE.parent / "design.json")); PI2 = 1 / math.pi ** 2
def row(rng, i, cls, over, **k):
    """a row built to sit `over` times above its class floor, with log-normal scatter s on each factor"""
    s = 0.15; n = lambda: math.exp(rng.gauss(0, s)); r = dict(id=i, sector="x", role="primary", entangled=False, q_independent=True, count_mapping_registered=True, q_kind="exact", s_ln_u2=s, s_ln_M=s, s_ln_q=s / 2, s_ln_S=s, M_kind="exact", S_kind="exact")
    if cls == "jump":
        Sx = 1e4; r.update({"class": "jump", "observable": "signed_current", "process": "continuous_jump", "S": Sx * n(), "u2": 2.0 * over / Sx * n()})
    elif cls in ("resonator", "laser"):
        Q, M = 1e6, 1e12; r.update({"class": cls, "observable": "phase", "process": "inertial", "q": Q * math.exp(rng.gauss(0, s / 2)), "M": M * n(), "S": M * n(), "u2": 0.5 * over / (M * Q * Q) * n()})
    else:
        q, m, Ms = 1e10, 1e4, 1e5; r.update({"class": "ramsey", "observable": "phase", "process": "interrogated", "q": q * math.exp(rng.gauss(0, s / 2)), "m": m, "M_shot": Ms, "M": m * Ms * n(), "u2": PI2 * over / (m * Ms * q * q) * n()})
    r.update(k); return r
WORLDS = ["claim true, both separations present", "a resonator below B2", "a jump clock below B1", "the same jump clock read as an unsigned count", "every resource an upper bound",
          "no entangled row", "an entangled row below B3", "q taken from the same record as u2 in every coherent row", "only two classes",
          "wall-plug resource on every resonator and laser row", "no count mapping registered for the coherent rows", "q only an upper bound where the resource is a lower bound"]
def world(name, rng):
    R = [row(rng, "j1", "jump", 30), row(rng, "j2", "jump", 3), row(rng, "r1", "resonator", 5), row(rng, "r2", "resonator", 50), row(rng, "l1", "laser", 20), row(rng, "a1", "ramsey", 1.5), row(rng, "a2", "ramsey", 4)]
    sq = row(rng, "a3", "ramsey", 0.3, entangled=True)
    if name == "a resonator below B2": R[2] = row(rng, "r1", "resonator", 0.05)
    if name == "a jump clock below B1": R[1] = row(rng, "j2", "jump", 0.1)
    if name == "the same jump clock read as an unsigned count": R[1] = row(rng, "j2", "jump", 0.1, observable="count")
    if name == "every resource an upper bound": R = [dict(r, M_kind="upper", S_kind="upper") for r in R]; sq = dict(sq, M_kind="upper")
    if name == "an entangled row below B3": sq = row(rng, "a3", "ramsey", 1e-7, entangled=True)
    if name == "q taken from the same record as u2 in every coherent row": R = [dict(r, q_independent=(r["class"] == "jump")) for r in R]; sq = dict(sq, q_independent=False)
    if name == "only two classes": R = [r for r in R if r["class"] in ("resonator", "laser")]
    if name == "wall-plug resource on every resonator and laser row": R = [dict(r, M_kind="upper") if r["class"] in ("resonator", "laser") else r for r in R]
    if name == "no count mapping registered for the coherent rows": R = [dict(r, count_mapping_registered=(r["class"] == "jump")) for r in R]; sq = dict(sq, count_mapping_registered=False)
    if name == "q only an upper bound where the resource is a lower bound": R = [dict(r, q_kind="upper", M_kind="lower") if r["class"] != "jump" else r for r in R]
    return R + ([] if name in ("no entangled row", "only two classes") else [sq])
out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True); n = int(sys.argv[2]) if len(sys.argv) > 2 else 300; summary = {}
for wi, name in enumerate(WORLDS):
    rng = random.Random(2900 + wi); tally = {}
    for k in range(n):
        rows = world(name, rng); o = S.score(design, rows); key = o["verdict"].split(":")[0]; tally[key] = tally.get(key, 0) + 1
        if k == 0: json.dump(dict(world=name, rows=rows, score=o), open(out / ("first-draw-%d.json" % wi), "w"), indent=1, sort_keys=True)
    summary[name] = dict(verdicts=tally, draws=n)
x = math.log(2.0); ring = dict(rate_ratio=2, signed_current_product=x / math.tanh(x / 2), unsigned_count_product=x * math.tanh(x / 2))
steps = {str(p): 4 * p * (1 - p) * math.log(p / (1 - p)) / (2 * p - 1) for p in (0.55, 0.7, 0.9)}
summary["exact controls for the domain of B1"] = dict(ring=ring, walk_in_discrete_steps_large_size=steps)
json.dump(summary, open(out / "summary.json", "w"), indent=1, sort_keys=True)
for k, v in summary.items(): print("%-58s %s" % (k, v.get("verdicts", v)))
