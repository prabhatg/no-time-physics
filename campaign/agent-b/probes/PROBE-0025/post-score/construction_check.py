"""PROBE-0025 construction check, after the reveal.  Written before any held unit is issued.  Standard library only.

  python3 construction_check.py DESIGN HIDDEN HELD_PUBLIC_CSV SEALED_LEDGER_CSV OUT_JSON

Does the revealed ledger describe the apparatus the protocol promises?
 1. Every held history, replayed on the reader-side public motor, gives the ledger's advances and refusals and the
    public record that was issued; every contact switch is at zero contact energy.
 2. Every issued label equals the ledger's count minus its recorded faults, modulo the register's teeth.
 3. Only the faults of the sealed law occur.
 4. Fault and arm frequencies agree with the sealed parameters (z against the binomial; limit 3.89).
"""
import json, math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "readers"))
import public_motor


def z_of(k, n, p):
    return None if n == 0 or p <= 0 or p >= 1 else (k - n * p) / math.sqrt(n * p * (1 - p))


def main():
    design, hidden = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
    law, par = hidden["law"], hidden["parameters"]
    n = replay_bad = label_bad = switch_bad = 0
    tot = dict(b=0, ref=0, mc=0, me=0, mf=0, slips=0, inter=0, drop=0, shifted=0, unequal=0, miss_in_undropped=0, f_chances=0)
    with open(sys.argv[3]) as pub, open(sys.argv[4]) as led:
        pub.readline(); led.readline()
        for p, l in zip(pub, led):
            p = tuple(int(x) for x in p.strip().split(",")); l = l.strip().split(",")
            arm = l[0]; a, b, ra, rb, nn = (int(x) for x in l[1:6]); w, o = int(l[6], 16), int(l[7], 16)
            off_adv, inter, drop, mc, me, mf, slips = (int(x) for x in l[8:15])
            rep = public_motor.replay(nn, w, o)
            if (rep["a"], rep["b"], rep["ref_a"], rep["ref_b"], rep["off_adv_b"]) != (a, b, ra, rb, off_adv) or rep["public"] != p[:6]:
                replay_bad += 1
            switch_bad += not rep["switches_at_zero_energy"]
            if ((b - mc + slips) % 7, (b - me + slips) % 5, (rb - mf - slips) % 11) != p[6:9]:
                label_bad += 1
            n += 1
            tot["b"] += b; tot["ref"] += rb; tot["mc"] += mc; tot["me"] += me; tot["mf"] += mf; tot["slips"] += slips
            tot["inter"] += inter; tot["drop"] += drop; tot["shifted"] += arm == "shifted"; tot["unequal"] += mc != me
            tot["miss_in_undropped"] += (drop == 0 and (mc or me)); tot["f_chances"] += rb - slips
    only = {"ideal": tot["mc"] == tot["me"] == tot["mf"] == tot["slips"] == 0,
            "independent": tot["slips"] == 0 and tot["drop"] == 0,
            "common": tot["slips"] == 0 and tot["unequal"] == 0 and tot["drop"] == 0,
            "burst": tot["slips"] == 0 and tot["unequal"] == 0 and tot["drop"] == 0,
            "locked": tot["slips"] == 0 and tot["unequal"] == 0 and tot["miss_in_undropped"] == 0,
            "slip": tot["mc"] == 0 and tot["me"] == 0}[law]
    zs = {"shifted_arm_share": z_of(tot["shifted"], n, design["shifted_arm"]["probability_per_held_unit"])}
    if law == "independent":
        zs["miss_C_per_advance"] = z_of(tot["mc"], tot["b"], par["q"]); zs["miss_E_per_advance"] = z_of(tot["me"], tot["b"], par["q"])
    if law == "common":
        zs["common_miss_per_advance"] = z_of(tot["mc"], tot["b"], par["q"])
    if law == "locked":
        zs["dropped_per_interruption"] = z_of(tot["drop"], tot["inter"], par["rho"])
    if law != "ideal":
        zs["F_miss_per_unslipped_refusal"] = z_of(tot["mf"], tot["f_chances"], par["qf"])
    largest = max((abs(z) for z in zs.values() if z is not None), default=0.0)
    notes = {}
    if law == "burst":
        notes["burst_miss_fraction"] = {"observed": round(tot["mc"] / max(1, tot["b"]), 6), "stationary_value": par["stationary_miss_fraction"],
                                        "note": "every unit starts engaged, so the observed fraction lies below the stationary one; not a z test"}
    if law == "slip":
        notes["slips_per_refusal"] = {"observed": round(tot["slips"] / max(1, tot["ref"]), 6), "s": par["s"], "kappa": par["kappa"],
                                      "note": "between s and kappa by construction; not a z test"}
    out = {"study": design["study"], "agent": "B", "law": law, "held_units": n,
           "histories_replay_to_the_ledger_and_public_record": replay_bad == 0, "replay_mismatches": replay_bad,
           "every_switch_at_zero_contact_energy": switch_bad == 0,
           "labels_equal_counts_minus_recorded_faults": label_bad == 0, "label_mismatches": label_bad,
           "only_the_sealed_law's_faults_occur": bool(only), "totals": tot,
           "frequency_z": {k: (None if v is None else round(v, 4)) for k, v in zs.items()}, "largest_abs_z": round(largest, 4), "z_limit": 3.89, "notes": notes}
    out["result"] = "PASS" if (replay_bad == 0 and switch_bad == 0 and label_bad == 0 and only and largest <= 3.89) else "FAIL"
    json.dump(out, open(sys.argv[5], "w"), indent=1, sort_keys=True); open(sys.argv[5], "a").write("\n")
    print("construction check:", out["result"], "| replay mismatches", replay_bad, "| label mismatches", label_bad, "| only sealed faults", bool(only), "| largest |z| %.2f" % largest)


if __name__ == "__main__":
    main()
