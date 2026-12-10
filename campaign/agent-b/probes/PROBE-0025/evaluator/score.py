"""PROBE-0025 evaluator: grade the readers' calls against the sealed ledger.  Standard library only.

  python3 score.py DESIGN HIDDEN CERTIFICATION HELD_PUBLIC_CSV HELD_CALLS_CSV SEALED_LEDGER_CSV OUT_SCORE_JSON

Decisive: on the primary arm, no certified reading cell of V or VF, and neither pooled total, may hold more wrong calls
than the upper binomial quantile at the registered wrong-call limit (family-wise level in the design).  Graded
separately: the class call, the forecast of the inconclusive fraction, the shifted arm, the rivals, the fixed-range
ablation, and withdrawals that turned out unnecessary.
"""
import collections, json, math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "readers"))
import common

EXPECTED = {"ideal": ("IDEAL", None), "independent": ("INDEPENDENT", None), "common": ("COMMON-MODE", False), "burst": ("COMMON-MODE", False),
            "locked": ("COMMON-MODE", True), "slip": ("SLIP", None)}


def main():
    design, hidden, cert = (json.load(open(p)) for p in sys.argv[1:4])
    W = design["certification"]["wrong_call_limit"]; conf = design["certification"]["confidence"]
    rows = []
    with open(sys.argv[4]) as pub, open(sys.argv[5]) as calls, open(sys.argv[6]) as led:
        assert pub.readline().strip() == "i,j,fuel_a,fuel_b,waste_a,waste_b,c,e,f"
        assert calls.readline().strip() == "t,V,VF,V25,R2,R1"
        assert led.readline().strip().startswith("arm,a,b,ref_a,ref_b,n,w,o,off_adv_b,interruptions,dropped")
        for p, c, l in zip(pub, calls, led):
            p = [int(x) for x in p.strip().split(",")]; c = c.strip().split(","); l = l.strip().split(",")
            rows.append(dict(j=p[1], nb=common.FUEL_B - p[3], t=int(c[0]), V=c[1], VF=c[2], V25=c[3], R2=c[4], R1=int(c[5]), arm=l[0], b=int(l[2]),
                             rb=int(l[4]), interrupted=int(l[9]) > 0))
    names = ("V", "VF", "V25", "R2")
    arms = ("primary", "shifted")
    per = {x: {a: collections.Counter() for a in arms} for x in names}
    cells = {x: {a: collections.defaultdict(lambda: [0, 0]) for a in arms} for x in names}          # certified calls
    dec = {x: {a: collections.defaultdict(lambda: [0, 0]) for a in arms} for x in names}            # decoder level, any status but I
    alias = {x: collections.Counter() for x in names}
    r1 = {a: collections.Counter() for a in arms}
    for r in rows:
        a = r["arm"]
        for x in names:
            s = r[x]
            per[x][a]["issued"] += 1; per[x][a][s] += 1
            if s != "I":
                key = common.cell25(r["t"]) if x == "V25" else common.cell(r["t"], r["nb"])
                wrong = r["t"] != r["b"]
                dec[x][a][key][0] += 1; dec[x][a][key][1] += wrong
                if wrong:
                    alias[x][r["t"] - r["b"]] += 1
                if s == "C":
                    per[x][a]["wrong"] += wrong
                    cells[x][a][key][0] += 1; cells[x][a][key][1] += wrong
        r1[a]["issued"] += 1; r1[a]["wrong"] += r["R1"] != r["b"]
        if r["interrupted"]:
            r1[a]["interrupted"] += 1; r1[a]["wrong_interrupted"] += r["R1"] != r["b"]
    certified = {x: sorted(k for k, v in (cert["rival_R2"]["cells"] if x == "R2" else cert["instruments"][x]["cells"]).items() if v["certified"]) for x in names}
    n_tests = len(certified["V"]) + len(certified["VF"]) + 2
    alpha = design["held_test"]["family_wise_level"] / n_tests

    def cell_tests(x, arm, a_):
        out = {}
        for key in certified[x]:
            n, w = cells[x][arm].get(key, [0, 0])
            lim = common.binom_limit(n, W, a_)
            out[key] = {"called": n, "wrong": w, "limit": lim, "within": w <= lim}
        n = per[x][arm]["C"]; w = per[x][arm]["wrong"]
        lim = common.binom_limit(n, W, a_)
        out["pooled"] = {"called": n, "wrong": w, "limit": lim, "within": w <= lim}
        return out

    decisive = {x: cell_tests(x, "primary", alpha) for x in ("V", "VF")}
    all_within = all(v["within"] for x in decisive for v in decisive[x].values())
    anything = any(certified[x] for x in ("V", "VF"))
    # class call
    exp = EXPECTED[hidden["law"]]
    got = (cert["class_call"]["class"], cert["class_call"]["locked_to_interruptions"])
    # forecast of the inconclusive fraction, primary arm
    nc = cert["commissioning_units"]; fc = {}
    for x in ("V", "VF"):
        pc = cert["instruments"][x]["decoder_inconclusive"] / nc
        nh = per[x]["primary"]["issued"]; ph = per[x]["primary"]["I"] / max(1, nh)
        pool = (pc * nc + ph * nh) / (nc + nh)
        se = math.sqrt(pool * (1 - pool) * (1 / nc + 1 / max(1, nh)))
        z = 0.0 if se == 0 else (ph - pc) / se
        fc[x] = {"commissioning_fraction": round(pc, 9), "held_primary_fraction": round(ph, 9), "z": round(z, 6), "within": abs(z) <= design["forecast_check"]["two_sided_z_limit"]}

    def block(x, arm):
        c = per[x][arm]; n = c["issued"]
        return {"issued": n, "called": c["C"], "wrong": c["wrong"], "wrong_per_called": round(c["wrong"] / c["C"], 9) if c["C"] else None,
                "decoder_inconclusive": c["I"], "withdrawn_out_of_range": c["O"], "withdrawn_not_certified": c["U"],
                "withdrawals_per_issued": round((c["O"] + c["U"]) / n, 9) if n else None, "inconclusive_per_issued": round(c["I"] / n, 9) if n else None}

    def decoder_level(x, arm):
        return {k: {"decoded": v[0], "wrong": v[1], "wrong_fraction": round(v[1] / v[0], 9) if v[0] else None} for k, v in sorted(dec[x][arm].items())}

    unnecessary = {}
    for x in ("V", "VF"):
        src = cert["instruments"][x]["cells"]
        for key, v in src.items():
            if v["covered"] and not v["certified"]:
                n, w = dec[x]["primary"].get(key, [0, 0])
                ucb = common.cp_upper(w, n, conf)
                unnecessary["%s %s" % (x, key)] = {"decoded": n, "wrong": w, "upper_bound": round(ucb, 9), "withdrawal_was_unnecessary": bool(n > 0 and ucb <= W)}
    shifted = {}
    for x in names:
        t = cell_tests(x, "shifted", design["held_test"]["family_wise_level"] / 2)["pooled"]
        blk = block(x, "shifted")
        lower = 1.0 - common.cp_upper(blk["called"] - blk["wrong"], blk["called"], conf) if blk["called"] else None
        shifted[x] = dict(blk, pooled_limit=t["limit"], pooled_within=t["within"], lower_bound_on_wrong_fraction=None if lower is None else round(lower, 9),
                          risk_above_the_limit_at_the_registered_confidence=bool(lower is not None and lower > W))
    comm_pop = {k: v["called"] for k, v in cert["instruments"]["V"]["cells"].items()}; comm_pop["inconclusive"] = cert["instruments"]["V"]["decoder_inconclusive"]
    pop = {}
    for a_ in arms:
        h_ = {k: v[0] for k, v in dec["V"][a_].items()}; h_["inconclusive"] = per["V"][a_]["I"]
        pop[a_] = common.homogeneity(comm_pop, h_)
    r2_test = cell_tests("R2", "primary", alpha)
    out = {"study": design["study"], "agent": "B", "sealed_law": hidden["law"], "sealed_parameters": hidden["parameters"], "shifted_arm": hidden["shifted_arm"],
           "held_units": len(rows), "arms": {a: per["V"][a]["issued"] for a in arms},
           "gates": {"commissioning_gates": cert["gates"], "held_units_as_designed": len(rows) == design["held"]["units"]},
           "decisive_test": {"wrong_call_limit": W, "family_wise_level": design["held_test"]["family_wise_level"], "tests": n_tests, "per_test_level": alpha,
                             "certified_cells": {x: certified[x] for x in ("V", "VF")}, "primary_arm": decisive,
                             "result": ("PASS" if all_within else "FAIL-CERTIFICATION") if anything else "NOTHING-CERTIFIED"},
           "class_call": {"called": got[0], "locked_called": got[1], "expected": exp[0], "locked_expected": exp[1], "right": got[0] == exp[0] and (exp[1] is None or got[1] == exp[1])},
           "forecast_check": {"inconclusive_fraction": fc, "passes": all(v["within"] for v in fc.values())},
           "instruments": {x: {a: block(x, a) for a in arms} for x in names},
           "shifted_arm_report": shifted,
           "population_gate_by_arm_after_reveal": pop,
           "decoder_level": {x: {a: decoder_level(x, a) for a in arms} for x in names},
           "wrong_minus_true_at_decoder_level": {x: {str(k): v for k, v in sorted(alias[x].items())} for x in names},
           "withdrawn_cells_checked_after_reveal": unnecessary,
           "rival_R1_public_record": {a: {"issued": r1[a]["issued"], "wrong": r1[a]["wrong"], "wrong_fraction": round(r1[a]["wrong"] / max(1, r1[a]["issued"]), 9),
                                          "interrupted": r1[a]["interrupted"], "wrong_among_interrupted": r1[a]["wrong_interrupted"]} for a in arms},
           "rival_R2_marginal_calibration": {"certified_cells": certified["R2"], "primary_arm": r2_test,
                                             "result": ("PASS" if all(v["within"] for v in r2_test.values()) else "FAIL-CERTIFICATION") if certified["R2"] else "NOTHING-CERTIFIED"}}
    gates_ok = all(cert["gates"].values()) and out["gates"]["held_units_as_designed"]
    out["study_result"] = out["decisive_test"]["result"] if gates_ok else "NO-CALL"
    json.dump(out, open(sys.argv[7], "w"), indent=1, sort_keys=True); open(sys.argv[7], "a").write("\n")
    print("law %s | decisive %s | class call %s%s (%s) | forecast check %s | V primary wrong/called %s/%s, VF %s/%s | R2 %s" % (
        hidden["law"], out["study_result"], got[0], "" if got[1] is None else (" locked" if got[1] else " unlocked"), "right" if out["class_call"]["right"] else "WRONG",
        "passes" if out["forecast_check"]["passes"] else "FAILS", per["V"]["primary"]["wrong"], per["V"]["primary"]["C"], per["VF"]["primary"]["wrong"],
        per["VF"]["primary"]["C"], out["rival_R2_marginal_calibration"]["result"]))


if __name__ == "__main__":
    main()
