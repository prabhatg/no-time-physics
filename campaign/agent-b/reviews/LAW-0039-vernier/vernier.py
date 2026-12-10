"""Agent B · design note on LAW-0039, no count.  Standard library only.

Usage: python3 vernier.py OUT.json

An independent re-implementation of the LAW-0039 motor from its README (A four teeth, B six teeth, contact energy
V = min_k (x - 12 k)^2 with x = 3 i - 2 j, tokens QA = 14 and QB = 11, fuel 17 and 25), then one addition: an idler
wheel C with seven teeth that advances one tooth in the same event as every successful advance of B, and an idler D
with five teeth on A.  The idlers carry no fuel, release no waste and enter no energy.

1. Replays LAW-0039's two histories (ABBAB twice, six B requests, BABAB twice; contact removed during the six middle
   requests in the second) and compares with the table in its README.
2. Reads B's advances back from the two final labels (j, k) by the Chinese remainder rule, and A's from (i, l).
3. Release test: after one common turn the contact is removed; every pairing of 1 to 4 whole turns is reached, and
   the labels are checked to separate all sixteen.
4. Lemma check: no function of the cyclic labels (j, k) alone can tell how far C lags B, because for coprime tooth
   numbers every label pair is reached with zero lag.  Enumerated for 6 and 7.
"""
import itertools, json, sys

TA, TB, TC, TD, P, QA, QB, FA, FB = 4, 6, 7, 5, 12, 14, 11, 17, 25


def V(i, j, contact):
    if not contact:
        return 0
    x = 3 * (i % TA) - 2 * (j % TB)
    return min((x - P * k) ** 2 for k in range(-3, 4))


def run(word, off=()):
    s = dict(a=0, b=0, c=0, d=0, fuelA=FA, fuelB=FB, wasteA=0, wasteB=0, refA=0, refB=0)
    for n, ch in enumerate(word):
        contact = n not in off
        if ch == "A":
            dv, q = V(s["a"] + 1, s["b"], contact) - V(s["a"], s["b"], contact), QA
            s["fuelA"] -= 1
            if dv <= q:
                s["a"] += 1; s["d"] += 1; s["wasteA"] += q - dv
            else:
                s["refA"] += 1; s["wasteA"] += q
        else:
            dv, q = V(s["a"], s["b"] + 1, contact) - V(s["a"], s["b"], contact), QB
            s["fuelB"] -= 1
            if dv <= q:
                s["b"] += 1; s["c"] += 1; s["wasteB"] += q - dv
            else:
                s["refB"] += 1; s["wasteB"] += q
    return s


def public(s):
    return {"A_teeth": s["a"] % TA, "B_teeth": s["b"] % TB, "fuel": [s["fuelA"], s["fuelB"]], "waste": [s["wasteA"], s["wasteB"]]}


def crt(r1, m1, r2, m2):
    return next(t for t in range(m1 * m2) if t % m1 == r1 and t % m2 == r2)


word = "ABBAB" * 2 + "B" * 6 + "BABAB" * 2
cont, intr = run(word), run(word, off=range(10, 16))
rows = {}
for name, s in (("continuous", cont), ("interrupted", intr)):
    rows[name] = {"A_turns": s["a"] / TA, "B_turns": s["b"] / TB, "public_record": public(s), "B_refusals": s["refB"], "A_refusals": s["refA"],
                  "idler_labels": {"C_on_B_mod_7": s["c"] % TC, "D_on_A_mod_5": s["d"] % TD},
                  "B_advances_read_back_from_labels": crt(s["b"] % TB, TB, s["c"] % TC, TC), "A_advances_read_back_from_labels": crt(s["a"] % TA, TA, s["d"] % TD, TD),
                  "read_back_correct": crt(s["b"] % TB, TB, s["c"] % TC, TC) == s["b"] and crt(s["a"] % TA, TA, s["d"] % TD, TD) == s["a"]}
readme = {"continuous": (2, 2, [9, 7], [88, 222], 6), "interrupted": (2, 3, [9, 7], [88, 222], 0)}
matches = all((r["A_turns"], r["B_turns"], r["public_record"]["fuel"], r["public_record"]["waste"], r["B_refusals"]) == readme[n] and
              (r["public_record"]["A_teeth"], r["public_record"]["B_teeth"]) == (0, 0) for n, r in rows.items())
# release: one common turn with contact, then free continuation to every pairing of 1..4 whole turns
seen = {}
for ta, tb in itertools.product(range(1, 5), repeat=2):
    a, b = TA * ta, TB * tb
    assert a <= FA and b <= FB
    key = (a % TA, b % TB, b % TC, a % TD)
    seen.setdefault(key, []).append((ta, tb))
release = {"pairings": 16, "distinct_label_quadruples": len(seen), "all_separated": all(len(v) == 1 for v in seen.values()),
           "without_idlers_distinct": len({(TA * ta % TA, TB * tb % TB) for ta, tb in itertools.product(range(1, 5), repeat=2)})}
# lemma: every (j, k) is reached with zero lag, so the label pair cannot encode a lag
zero_lag = {(t % TB, t % TC) for t in range(TB * TC)}
lagged = {g: {(t % TB, (t - g) % TC) for t in range(TB * TC)} for g in range(1, TC)}
lemma = {"label_pairs": TB * TC, "reached_with_zero_lag": len(zero_lag), "reached_with_each_lag_1_to_6": sorted({len(v) for v in lagged.values()}),
         "a_label_energy_cannot_tell_lag": len(zero_lag) == TB * TC and all(v == zero_lag for v in lagged.values())}
out = {"agent": "B", "kind": "design note on LAW-0039; replay and one added component; no count", "histories": rows,
       "replay_matches_the_LAW-0039_table": matches, "public_records_identical_in_both_histories": public(cont) == public(intr),
       "idler_labels_differ": rows["continuous"]["idler_labels"] != rows["interrupted"]["idler_labels"],
       "range": {"B": "advances below %d (seven turns); fuel allows at most %d" % (TB * TC, FB), "A": "advances below %d (five turns); fuel allows at most %d" % (TA * TD, FA)},
       "release_test": release, "lemma": lemma}
json.dump(out, open(sys.argv[1], "w"), indent=1)
open(sys.argv[1], "a").write("\n")
print("replay matches LAW-0039:", matches, "| public records identical:", out["public_records_identical_in_both_histories"], "| idler labels:",
      rows["continuous"]["idler_labels"], rows["interrupted"]["idler_labels"], "| read back B:", rows["continuous"]["B_advances_read_back_from_labels"],
      rows["interrupted"]["B_advances_read_back_from_labels"], "| release separated:", release["all_separated"], "| lemma:", lemma["a_label_energy_cannot_tell_lag"])
