"""Agent B · PROBE-0013 · synthetic rehearsal readings and coverage.  Standard library only.  No measured value is used.

Usage: python3 make_synthetic.py ../inputs/calibration.json OUTDIR      (run from this directory)

Invented readings for the 38 registered clock pairs with round uncertainty sizes (local 2e-17, fibre 4e-17, satellite
2e-16).  Half of each reading's variance is carried by its two clocks, so ratios sharing a clock are correlated, and
every ratio of one species pair shares one draw of the reference error.  Three worlds are written as files; the
coverage table repeats four worlds 5,000 times each and applies the frozen scorer.
"""
import json, math, random, sys
from decimal import Decimal, getcontext

sys.path.insert(0, "..")
from score import score

getcontext().prec = 60
SIZE = {"local": 2e-17, "fiber": 4e-17, "GNSS": 2e-16}


def draw(cal, g, clock_offset=None, inflate=1.0):
    ref = {(r["numerator"], r["denominator"]): (Decimal(r["value"]), r["fractional_uncertainty"]) for r in cal["reference_ratios"]}
    ref_err = {k: g.gauss(0, v[1]) for k, v in ref.items()}
    clock_err = {c: g.gauss(0, 1) for c in cal["species"]}
    out = []
    for t in cal["table_2_rows"]:
        a, b = cal["species"][t["clock_1"]], cal["species"][t["clock_2"]]
        u = SIZE[t["link"]]
        e = inflate * u * ((clock_err[t["clock_1"]] - clock_err[t["clock_2"]]) / 2 + g.gauss(0, 1) / math.sqrt(2))
        for c, sign in ((t["clock_1"], 1), (t["clock_2"], -1)):
            e += sign * (clock_offset or {}).get(c, 0.0)
        r0 = Decimal(1) if a == b else ref[(a, b)][0] * (1 - Decimal(repr(ref_err[(a, b)])))      # the truth differs from the reference by the reference's error
        out.append({"id": t["id"], "value": str(r0 * (1 + Decimal(repr(e)))), "u_frac": u})
    return {"synthetic": True, "ratios": out}


if __name__ == "__main__":
    cal, outdir = json.load(open(sys.argv[1])), sys.argv[2]
    worlds = {"consistent": {}, "one-clock-off": {"clock_offset": {"SYRTE Sr": 3e-16}}, "understated": {"inflate": 3.0}, "small-clock-offset": {"clock_offset": {"SYRTE Sr": 1e-16}}}
    for name in ("consistent", "one-clock-off", "understated"):
        r = draw(cal, random.Random("PROBE-0013|rehearsal|" + name), **worlds[name])
        r["world"] = name
        json.dump(r, open("%s/synthetic-%s.json" % (outdir, name), "w"), indent=1)
        open("%s/synthetic-%s.json" % (outdir, name), "a").write("\n")
    cov = {"study": "PROBE-0013", "synthetic": True, "sets_per_world": 5000, "worlds": {}}
    for name, kw in worlds.items():
        g = random.Random("PROBE-0013|coverage|" + name)
        tally = {"PASS": 0, "FAIL-TRANSFER": 0}
        for _ in range(5000):
            tally[score(cal, draw(cal, g, **kw))["verdict"].split(":")[0]] += 1
        cov["worlds"][name] = tally
    json.dump(cov, open(outdir + "/coverage-study.json", "w"), indent=1)
    open(outdir + "/coverage-study.json", "a").write("\n")
