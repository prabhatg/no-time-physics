"""Read frozen nominal forecasts and the finite issued instrument histogram."""
import csv
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent


def main():
    s = json.loads((HERE/"settings.json").read_text())
    f = json.loads((HERE/"forecasts.json").read_text())
    raw = json.loads((HERE/"records.json").read_text())
    paired, shuffled = raw["intact_source_joint"], raw["shuffled_controller_joint"]
    assert paired[1]+paired[3] == shuffled[1]+shuffled[3]
    assert paired[2]+paired[3] == shuffled[2]+shuffled[3]
    N = s["N_per_program"]
    rows = []
    for program in ("unmarked", "intact", "shuffled"):
        batch = [r for r in raw["records"] if r["program"] == program]
        assert sum(r["issues"] for r in batch) == N
        def issued(fn):
            return sum(fn(r)*r["issues"] for r in batch)/N
        observed = {
            "ramsey_bright": issued(lambda r: r["bright"] == 1),
            "survival": issued(lambda r: r["alive"] == 1),
            "issued_span": issued(lambda r: (r["stage_bin"] or 0)*s["stage_pitch"]),
            "long_excursion": issued(lambda r: (r["stage_bin"] or 0)*s["stage_pitch"] > s["stage_cut"]),
            "missed_gate": issued(lambda r: r["bright"] is None),
            "missed_stage": issued(lambda r: r["stage_bin"] is None)}
        for name, reading in observed.items():
            bound = s["span_tolerance"] if name == "issued_span" else s["count_tolerance"]
            item = {"program":program, "channel":name, "measured":reading, "bound":bound}
            for law, pred in f["models"].items():
                fore = pred["nominal"][program][name]
                item[law] = fore
                item[law+"_pass"] = abs(fore-reading) <= bound
            rows.append(item)
    with (HERE/"scores.csv").open("w") as out:
        writer = csv.DictWriter(out, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print("settings", len(rows)//6, "readings", len(rows),
          "candidate passed", sum(x["retained_pair_pass"] for x in rows),
          "rival passed", sum(x["marginals_only_pass"] for x in rows))


if __name__ == "__main__":
    main()
