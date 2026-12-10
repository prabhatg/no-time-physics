"""PROBE-0025 readers: read the held units.  Standard library only.

  python3 read_held.py HELD_PUBLIC_CSV CERTIFICATION_JSON R1_TABLE_JSON OUT_CALLS_CSV OUT_SUMMARY_JSON

Per unit and instrument: C called (with the count), I decoder inconclusive, O withdrawn because the reading cell is
undersized or absent in commissioning (out of the commissioned range), U withdrawn because the cell is not certified.
The reader holds no arm label, order, schedule or count.
"""
import collections, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common


def status(call, key, cells):
    if call is None:
        return "I"
    c = cells.get(key)
    if c is None or not c["covered"]:
        return "O"
    return "C" if c["certified"] else "U"


def main():
    cert = json.load(open(sys.argv[2])); r1 = json.load(open(sys.argv[3]))
    cells = {k: cert["instruments"][k]["cells"] for k in ("V", "VF", "V25")}
    cells["R2"] = cert["rival_R2"]["cells"]
    summary = {k: collections.Counter() for k in ("V", "VF", "V25", "R2")}
    by_cell = {k: collections.defaultdict(collections.Counter) for k in ("V", "VF", "V25", "R2")}
    n = 0
    with open(sys.argv[1]) as fh, open(sys.argv[4], "w") as out:
        assert fh.readline().strip() == "i,j,fuel_a,fuel_b,waste_a,waste_b,c,e,f"
        out.write("t,V,VF,V25,R2,R1\n")
        for line in fh:
            i, j, fa, fb, wa, wb, c, e, f = (int(x) for x in line.strip().split(","))
            nb = common.FUEL_B - fb
            t, rr, v, v25, vf = common.decode(j, fb, c, e, f)
            row = []
            for name, call, key in (("V", v, common.cell(t, nb)), ("VF", vf, common.cell(t, nb)), ("V25", v25, common.cell25(t)), ("R2", v, common.cell(t, nb))):
                s = status(call, key, cells[name])
                summary[name][s] += 1
                if call is not None:
                    by_cell[name][key][s] += 1
                row.append(s)
            k1 = "%d,%d,%d,%d" % (i, j, common.FUEL_A - fa, nb)
            if k1 in r1["by_public_record"]:
                g = r1["by_public_record"][k1]
            elif "%d,%d" % (j, nb) in r1["by_label_and_spent_fuel"]:
                g = r1["by_label_and_spent_fuel"]["%d,%d" % (j, nb)]
            else:
                g = j + 6 * ((nb - j) // 6) if nb >= j else j
            out.write("%d,%s,%d\n" % (t, ",".join(row), g))
            n += 1
    comm = {k: v["called"] for k, v in cert["instruments"]["V"]["cells"].items()}; comm["inconclusive"] = cert["instruments"]["V"]["decoder_inconclusive"]
    held = {k: sum(v.values()) for k, v in by_cell["V"].items()}; held["inconclusive"] = summary["V"]["I"]
    gate = common.homogeneity(comm, held)
    gate["meaning"] = "fires when the held readings do not fall over V's reading cells as the commissioning readings did; the certified risks are for the commissioned population only"
    js = {"held_units": n, "population_gate": gate, "status_counts": {k: dict(sorted(v.items())) for k, v in summary.items()},
          "by_reading_cell": {k: {c: dict(sorted(v.items())) for c, v in sorted(d.items())} for k, d in by_cell.items()},
          "status_codes": {"C": "called", "I": "decoder inconclusive", "O": "withdrawn, cell out of the commissioned range", "U": "withdrawn, cell not certified"}}
    json.dump(js, open(sys.argv[5], "w"), indent=1, sort_keys=True); open(sys.argv[5], "a").write("\n")
    print("held units:", n, "| population gate fires:", gate["fires"], "|", " | ".join("%s %s" % (k, dict(sorted(v.items()))) for k, v in summary.items()))


if __name__ == "__main__":
    main()
