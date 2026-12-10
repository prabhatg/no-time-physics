"""PROBE-0025, after the score: Agent A's second witness (issue 1, comment 7595213694).  Zero count.  Standard library only.

  python3 witness_w4.py OUT_JSON

Common losses with an imperfect refusal register: 12 requests to B, contact off for the first 6, then on.  Seven
advances and five refusals.  Lose six common advances and five refusal marks: every final label is that of a clean
history with the contact always on and one advance.  VF reads 1; the truth is 7.
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "readers"))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "adversarial"))
import public_motor, witness

w = "B" * 12
first = witness.reading(public_motor.replay(12, witness.bits(w), witness.off(range(6))), 6, 6, 5)
second = witness.reading(public_motor.replay(12, witness.bits(w), 0))
out = witness.pair("W4", "Agent A's second witness: six common losses and five lost refusal marks in the first history; the second is clean with the contact always on", first, second)
out["kind"] = "adversarial unit, zero count, added after the score"
json.dump(out, open(sys.argv[1], "w"), indent=1, sort_keys=True); open(sys.argv[1], "a").write("\n")
print("W4 labels identical:", out["every_final_label_identical"], "| truths", first["true_advances"], second["true_advances"], "| V reads", first["V"], "VF reads", first["VF"],
      "| labels", first["labels_c_e_f"], "| fuel", first["public_record"]["fuel"], "| waste", first["public_record"]["waste"])
