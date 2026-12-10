"""PROBE-0025: draw the sealed configuration with the operating system's randomness.  Standard library only.

  python3 make_hidden.py DESIGN OUT_HIDDEN_JSON [--law NAME] [--public-seed HEX]

Without options the law is one of the six with equal probability and every parameter is drawn inside its registered
range with `secrets`.  --law fixes the law (rehearsal and coverage only).  --public-seed replaces `secrets` by a public
generator (rehearsal and coverage only); a file made that way says so.
"""
import json, math, random, secrets, sys


def main():
    design = json.load(open(sys.argv[1])); out = sys.argv[2]
    args = sys.argv[3:]
    law = args[args.index("--law") + 1] if "--law" in args else None
    public_seed = args[args.index("--public-seed") + 1] if "--public-seed" in args else None
    rng = random.Random(int(public_seed, 16)) if public_seed else secrets.SystemRandom()
    uni = lambda lo, hi: lo + (hi - lo) * rng.random()
    logu = lambda lo, hi: math.exp(uni(math.log(lo), math.log(hi)))
    r = design["law_parameter_ranges"]
    draw_law = design["laws"][int(rng.random() * len(design["laws"]))]
    law = law or draw_law
    par = {}
    if law in ("independent", "common"):
        par["q"] = logu(*r[law]["q"][1:])
    elif law == "burst":
        par["stationary_miss_fraction"] = logu(*r["burst"]["stationary_miss_fraction"][1:])
        lo, hi = r["burst"]["mean_burst_length_advances"][1:]
        par["mean_burst_length_advances"] = lo + int(rng.random() * (hi - lo + 1))
    elif law == "locked":
        par["rho"] = uni(*r["locked"]["rho"][1:])
    elif law == "slip":
        par["s"] = logu(*r["slip"]["s"][1:]); par["kappa"] = uni(*r["slip"]["kappa"][1:])
    if law != "ideal":
        par["qf"] = logu(*r["every law but ideal"]["qf"][1:])
    hidden = {"study": "PROBE-0025", "law": law, "parameters": par,
              "shifted_arm": {"pb_lo": uni(*design["shifted_arm"]["pb_lo_sealed_range"])},
              "drawn_with": "public seed %s (rehearsal or coverage, not sealed)" % public_seed if public_seed else "secrets.SystemRandom"}
    json.dump(hidden, open(out, "w"), indent=1, sort_keys=True); open(out, "a").write("\n")


if __name__ == "__main__":
    main()
