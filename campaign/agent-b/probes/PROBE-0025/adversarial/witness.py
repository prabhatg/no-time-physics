"""PROBE-0025: adversarial units.  Zero count: support witnesses, never mixed into any statistic.  Standard library only.

  python3 witness.py OUT_JSON

Each witness is a pair of explicit histories on the public motor with explicit register faults, built so that every
final label a reader holds is identical in the two while B's advances differ.  They show what no reader of final labels
can tell apart; they say nothing about how often it happens.

W1 (Agent A, pre-freeze review on issue 124): independent misses alone.  19 requests to B, contact off for the first 6
   or the first 18.  Lose 2 carries in C, 3 in E and 1 count in F in the first: both instruments read 19, truth 7.
W2: LAW-0039's own pair with both idlers disengaged during the interruption (six common losses).
W3: LAW-0039's continuous history with its six refusals recorded as advances (slip).
Then the table of the smallest miss-only fault sets that alias the reading by a whole number of turns.
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "readers"))
import common, public_motor


def bits(word):
    return sum(1 << k for k, ch in enumerate(word) if ch == "B")


def off(indices):
    return sum(1 << k for k in indices)


def reading(rep, lose_c=0, lose_e=0, lose_f=0, slip=0):
    """Final labels after the stated faults, then what each instrument says."""
    b, r = rep["b"], rep["ref_b"]
    c = (b - lose_c + slip) % 7; e = (b - lose_e + slip) % 5; f = (r - lose_f - slip) % 11
    i, j, fa, fb, wa, wb = rep["public"]
    t, rr, v, v25, vf = common.decode(j, fb, c, e, f)
    return {"true_advances": b, "true_refusals": r, "public_record": {"A_label": i, "B_label": j, "fuel": [fa, fb], "waste": [wa, wb]},
            "labels_c_e_f": [c, e, f], "V": v, "VF": vf, "V_fixed_range_25": v25}


def pair(name, note, one, two):
    same = one["public_record"] == two["public_record"] and one["labels_c_e_f"] == two["labels_c_e_f"]
    same_v = one["public_record"] == two["public_record"] and one["labels_c_e_f"][:2] == two["labels_c_e_f"][:2]
    return {"witness": name, "note": note, "first": one, "second": two, "every_final_label_identical": same, "every_label_V_holds_identical": same_v,
            "true_advances_differ": one["true_advances"] != two["true_advances"],
            "V_wrong_in_first": one["V"] is not None and one["V"] != one["true_advances"],
            "VF_wrong_in_first": one["VF"] is not None and one["VF"] != one["true_advances"]}


def main():
    out = {"study": "PROBE-0025", "agent": "B", "kind": "adversarial units, zero count", "witnesses": []}
    w = "B" * 19
    h1 = public_motor.replay(19, bits(w), off(range(6))); h2 = public_motor.replay(19, bits(w), off(range(18)))
    out["witnesses"].append(pair("W1", "Agent A's witness: independent misses, 2 in C, 3 in E, 1 in F, in the first history", reading(h1, 2, 3, 1), reading(h2)))
    w = "ABBAB" * 2 + "B" * 6 + "BABAB" * 2
    cont = public_motor.replay(len(w), bits(w), 0); intr = public_motor.replay(len(w), bits(w), off(range(10, 16)))
    out["witnesses"].append(pair("W2", "LAW-0039's pair; in the interrupted history both idlers are disengaged while the contact is off (six common losses)",
                                 reading(intr, 6, 6, 0), reading(cont)))
    out["witnesses"].append(pair("W3", "LAW-0039's pair; in the continuous history all six refusals reach the registers as advances (slip)",
                                 reading(cont, slip=6), reading(intr)))
    for rep in (h1, h2, cont, intr):
        assert rep["switches_at_zero_energy"]
    # smallest miss-only fault sets that alias the reading of both instruments by d whole turns of B
    table = {}
    for d in (-3, -2, -1, 1, 2, 3):
        best = None
        for lc in range(0, 26):
            for le in range(0, 26):
                if (lc - d) % 7 or (le + d) % 5:      # idlers must read b + 6 d: losses = -6 d mod 7 = d mod 7, -6 d mod 5 = -d mod 5
                    continue
                for lf in range(0, 26):
                    if (lf - 6 * d) % 11:              # F must read r - 6 d: loss = 6 d mod 11
                        continue
                    need_b = max(lc, le, -6 * d if d < 0 else 0); need_r = max(lf, 6 * d if d > 0 else 0)
                    if need_b + need_r > 25:
                        continue
                    tot = lc + le + lf
                    if best is None or tot < best["faults_in_all"]:
                        best = {"lost_in_C": lc, "lost_in_E": le, "lost_in_F": lf, "faults_in_all": tot, "needs_at_least_advances": need_b, "needs_at_least_refusals": need_r}
        table["%+d turns" % d] = best
    out["smallest_miss_only_alias_of_both_instruments"] = table
    out["rules"] = {"idlers_alias_by_d_turns_when": "losses are congruent to d modulo 7 in C and to -d modulo 5 in E",
                    "refusal_register_agrees_when": "its losses are congruent to 6 d modulo 11",
                    "common_loss": "a common loss of 6, 12, 18 or 24 aliases V by that many advances; VF then needs F to lose 5 modulo 11 per lost turn",
                    "slip": "6, 12, ... refusals recorded as advances alias both instruments with no further fault"}
    json.dump(out, open(sys.argv[1], "w"), indent=1, sort_keys=True); open(sys.argv[1], "a").write("\n")
    for x in out["witnesses"]:
        print(x["witness"], "labels identical:", x["every_final_label_identical"], "| truths", x["first"]["true_advances"], x["second"]["true_advances"],
              "| V reads", x["first"]["V"], "VF reads", x["first"]["VF"], "| waste", x["first"]["public_record"]["waste"], x["second"]["public_record"]["waste"])
    print({k: (v and (v["lost_in_C"], v["lost_in_E"], v["lost_in_F"])) for k, v in table.items()})


if __name__ == "__main__":
    main()
