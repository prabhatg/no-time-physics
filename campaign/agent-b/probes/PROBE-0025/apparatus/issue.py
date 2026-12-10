"""PROBE-0025 apparatus: issue commissioning units or held units.  Standard library only.

  python3 issue.py commissioning DESIGN HIDDEN SEED_B_HEX OUT_UNITS_CSV
  python3 issue.py held          DESIGN HIDDEN JOINT_SEED_HEX OUT_PUBLIC_CSV OUT_SEALED_LEDGER_CSV

Commissioning: the request order and contact schedule of every unit are published with its three register labels, so
its true advances follow from the public motor.  Histories and faults are drawn from Agent B's sealed seed; faults
follow the sealed law.  Held: histories, faults and the arm of each unit come from the joint seed; the public file holds
LAW-0039's public record and the three labels, nothing else; the ledger stays sealed until the reveal.
"""
import hashlib, json, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import motor


def stream(seed_hex, label):
    return random.Random(int.from_bytes(hashlib.sha256(bytes.fromhex(seed_hex) + label.encode()).digest(), "big")).random


def law_and_parameters(hidden):
    law = hidden["law"]
    par = dict(hidden.get("parameters", {}))
    if law == "burst":
        v = 1.0 / par["mean_burst_length_advances"]
        qs = par["stationary_miss_fraction"]
        par = dict(par, v=v, u=qs * v / (1.0 - qs))
    return law, par


def main():
    mode, design_path, hidden_path, seed_hex = sys.argv[1:5]
    design = json.load(open(design_path)); hidden = json.load(open(hidden_path))
    law, par = law_and_parameters(hidden)
    gen = design["generator"]
    if mode == "commissioning":
        hist = stream(seed_hex, "commissioning-history")
        fault = stream(seed_hex, "commissioning-fault")
        with open(sys.argv[5], "w") as fh:
            fh.write("n,w,o,c,e,f\n")
            for _ in range(design["commissioning"]["units"]):
                pub, lab, led = motor.simulate(hist, fault, gen, law, par)
                fh.write("%d,%x,%x,%d,%d,%d\n" % (led["n"], led["wbits"], led["obits"], lab[0], lab[1], lab[2]))
    elif mode == "held":
        hist = stream(seed_hex, "held-history"); fault = stream(seed_hex, "held-fault"); arm = stream(seed_hex, "held-arm")
        shifted = dict(gen, pb_lo=hidden["shifted_arm"]["pb_lo"], pb_hi=design["shifted_arm"]["pb_hi"])
        p_shift = design["shifted_arm"]["probability_per_held_unit"]
        with open(sys.argv[5], "w") as pub_fh, open(sys.argv[6], "w") as led_fh:
            pub_fh.write("i,j,fuel_a,fuel_b,waste_a,waste_b,c,e,f\n")
            led_fh.write("arm,a,b,ref_a,ref_b,n,w,o,off_adv_b,interruptions,dropped,miss_c,miss_e,miss_f,slips\n")
            for _ in range(design["held"]["units"]):
                is_shifted = arm() < p_shift
                pub, lab, led = motor.simulate(hist, fault, shifted if is_shifted else gen, law, par)
                pub_fh.write("%d,%d,%d,%d,%d,%d,%d,%d,%d\n" % (pub + lab))
                led_fh.write("%s,%d,%d,%d,%d,%d,%x,%x,%d,%d,%d,%d,%d,%d,%d\n" % (
                    "shifted" if is_shifted else "primary", led["a"], led["b"], led["ra"], led["rb"], led["n"], led["wbits"], led["obits"],
                    led["off_db"], led["n_int"], led["n_drop"], led["miss_c"], led["miss_e"], led["miss_f"], led["slips"]))
    else:
        raise SystemExit("mode must be commissioning or held")


if __name__ == "__main__":
    main()
