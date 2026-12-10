"""PROBE-0025 readers: commissioning.  Standard library only.

  python3 commission.py DESIGN COMMISSIONING_UNITS_CSV OUT_CERTIFICATION_JSON OUT_R1_TABLE_JSON

Replays every published commissioning history on the public motor to get its true advances and refusals, then, from the
register labels: (1) calls the class of the coupling, (2) certifies or withdraws each instrument reading cell by reading
cell, (3) builds the public-record rival's table and the marginal-calibration rival's certification, (4) records the
fraction each decoder leaves inconclusive.  It never sees the coupling law, a fault, or a held unit.
"""
import collections, hashlib, json, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common, public_motor


def certify(table, design):
    cert = design["certification"]
    out = {}
    for key in sorted(table):
        called, wrong = table[key]
        ucb = common.cp_upper(wrong, called, cert["confidence"])
        covered = called >= cert["minimum_called_units_per_cell"]
        out[key] = {"called": called, "wrong": wrong, "upper_bound": round(ucb, 9), "covered": covered,
                    "certified": bool(covered and ucb <= cert["wrong_call_limit"])}
    return out


def main():
    design = json.load(open(sys.argv[1]))
    units = []
    switches_ok = True
    with open(sys.argv[2]) as fh:
        assert fh.readline().strip() == "n,w,o,c,e,f"
        for line in fh:
            n, w, o, c, e, f = line.strip().split(",")
            rep = public_motor.replay(int(n), int(w, 16), int(o, 16))
            switches_ok = switches_ok and rep["switches_at_zero_energy"]
            units.append((rep, int(c), int(e), int(f)))
    # ---- class call
    n_any = n_idler = single = common_type = gain_type = other = 0
    common_unint = common_int = n_unint = 0
    sum_mc = sum_me = sum_b = 0
    for rep, c, e, f in units:
        b, r = rep["b"], rep["ref_b"]
        mc, me, mf = (b - c) % 7, (b - e) % 5, (r - f) % 11
        sum_mc += mc; sum_me += me; sum_b += b
        n_unint += not rep["interrupted"]
        if mc or me or mf:
            n_any += 1
        if mc or me:
            n_idler += 1
            if mc and me:
                loss = common.CRT35[(mc, me)]
                gain = (35 - loss) % 35
                if 1 <= loss <= b:
                    common_type += 1
                    if rep["interrupted"]:
                        common_int += 1
                    else:
                        common_unint += 1
                elif 1 <= gain <= r:
                    gain_type += 1
                else:
                    other += 1
            else:
                single += 1
    cc = design["class_call"]
    if n_any == 0:
        klass, locked = "IDEAL", None
    elif n_idler == 0:
        klass, locked = "NO-CALL", None
    elif gain_type >= cc["gain_threshold"] * n_idler:
        klass, locked = "SLIP", None
    elif common_type >= cc["single_or_common_threshold"] * (common_type + single):
        klass, locked = "COMMON-MODE", common_unint == 0
    else:
        klass, locked = "INDEPENDENT", None
    # ---- instruments, cell by cell
    tabs = {k: collections.defaultdict(lambda: [0, 0]) for k in ("V", "VF", "V25")}
    inconclusive = {"V": 0, "VF": 0, "V25": 0}
    r1 = collections.defaultdict(collections.Counter); r1b = collections.defaultdict(collections.Counter)
    for rep, c, e, f in units:
        i, j, fa, fb, wa, wb = rep["public"]
        nb = common.FUEL_B - fb
        b = rep["b"]
        t, rr, v, v25, vf = common.decode(j, fb, c, e, f)
        for name, call, key in (("V", v, common.cell(t, nb)), ("VF", vf, common.cell(t, nb)), ("V25", v25, common.cell25(t))):
            if call is None:
                inconclusive[name] += 1
            else:
                tabs[name][key][0] += 1; tabs[name][key][1] += call != b
        r1["%d,%d,%d,%d" % (i, j, common.FUEL_A - fa, nb)][b] += 1
        r1b["%d,%d" % (j, nb)][b] += 1
    # ---- rival R2: each idler calibrated alone, independence assumed, checked by the reader's own Monte Carlo
    qc = min(0.5, sum_mc / max(1, sum_b)); qe = min(0.5, sum_me / max(1, sum_b))
    rnd = random.Random(int.from_bytes(hashlib.sha256(bytes.fromhex(design["reader_monte_carlo_seed_hex"])).digest(), "big")).random
    tab2 = collections.defaultdict(lambda: [0, 0])
    for rep, c, e, f in units:
        i, j, fa, fb, wa, wb = rep["public"]
        b = rep["b"]; nb = common.FUEL_B - fb
        lost_c = sum(1 for _ in range(b) if rnd() < qc); lost_e = sum(1 for _ in range(b) if rnd() < qe)
        t = common.CRT3[(j, (b - lost_c) % 7, (b - lost_e) % 5)]
        if t <= nb:
            key = common.cell(t, nb)
            tab2[key][0] += 1; tab2[key][1] += t != b
    n = len(units)
    out = {"study": design["study"], "agent": "B", "commissioning_units": n,
           "gates": {"every_switch_at_zero_contact_energy": switches_ok, "units_as_designed": n == design["commissioning"]["units"]},
           "class_call": {"class": klass, "locked_to_interruptions": locked,
                          "statistics": {"units_with_any_register_fault": n_any, "units_with_an_idler_fault": n_idler, "single_idler": single,
                                         "common_type": common_type, "gain_type": gain_type, "neither": other,
                                         "common_type_among_uninterrupted": common_unint, "common_type_among_interrupted": common_int,
                                         "uninterrupted_units": n_unint}},
           "instruments": {name: {"decoder_inconclusive": inconclusive[name], "decoder_inconclusive_fraction": round(inconclusive[name] / n, 9),
                                  "cells": certify(tabs[name], design)} for name in ("V", "VF", "V25")},
           "rival_R2": {"per_advance_miss_fraction_C": round(qc, 9), "per_advance_miss_fraction_E": round(qe, 9),
                        "rule": "V's decoder, certified from a Monte Carlo of independent misses at these two fractions on the commissioning histories",
                        "cells": certify(tab2, design)}}
    json.dump(out, open(sys.argv[3], "w"), indent=1, sort_keys=True); open(sys.argv[3], "a").write("\n")
    table = {"by_public_record": {k: max(sorted(v), key=lambda x: v[x]) for k, v in sorted(r1.items())},
             "by_label_and_spent_fuel": {k: max(sorted(v), key=lambda x: v[x]) for k, v in sorted(r1b.items())}}
    json.dump(table, open(sys.argv[4], "w"), sort_keys=True, separators=(",", ":")); open(sys.argv[4], "a").write("\n")
    print("class call:", klass, "locked:", locked, "| V certified cells:", sum(x["certified"] for x in out["instruments"]["V"]["cells"].values()),
          "of", len(out["instruments"]["V"]["cells"]), "| VF certified cells:", sum(x["certified"] for x in out["instruments"]["VF"]["cells"].values()),
          "of", len(out["instruments"]["VF"]["cells"]))


if __name__ == "__main__":
    main()
