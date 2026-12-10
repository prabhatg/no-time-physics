"""Agent B · PROBE-0011 · synthetic rehearsal readings.  Standard library only.  No published value is used here.

Usage: python3 make_synthetic.py OUTDIR

Six invented readings with round uncertainty sizes: five at 730 km in one shared group (one coarse, four fine) and one
elsewhere quoted directly as eps.  Half of each grouped reading's systematic variance is common, so neither scoring
treatment is exactly right.  Three worlds: one speed, the 2011 offset, and an offset of 3e-6.
"""
import json, random, sys

C, L = 299792458.0, 730000.0
SIZES = [("synthetic-coarse", 5.0, 9.0), ("synthetic-fine-1", 1.0, 3.0), ("synthetic-fine-2", 1.0, 3.0), ("synthetic-fine-3", 1.0, 3.0), ("synthetic-fine-4", 1.0, 3.0)]
if __name__ == "__main__":
    for name, truth in (("one-speed", 0.0), ("offset-2011", 2.4e-5), ("offset-3e-6", 3.0e-6)):
        g = random.Random("PROBE-0011|rehearsal|" + name)
        common = g.gauss(0, 1)
        held = []
        for rid, stat, sysv in SIZES:
            dt = truth * L / C * 1e9 + stat * g.gauss(0, 1) + sysv * (common + g.gauss(0, 1)) / 2 ** 0.5
            held.append({"id": rid, "shared_group": "LNGS", "dt_ns": round(dt, 2), "stat_ns": stat, "sys_ns": sysv, "baseline_m": L})
        held.append({"id": "synthetic-elsewhere", "shared_group": "", "eps": round(truth + 1.1e-6 * g.gauss(0, 1), 8), "eps_total": 1.1e-6})
        json.dump({"synthetic": True, "world": name, "true_eps": truth, "held_out": held, "reported_not_scored": []},
                  open("%s/synthetic-%s.json" % (sys.argv[1], name), "w"), indent=1)
        open("%s/synthetic-%s.json" % (sys.argv[1], name), "a").write("\n")
