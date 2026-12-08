"""Score an equal-input identifiability witness from frozen T114 observation rows."""
import argparse
import csv
import gzip
import json
from pathlib import Path

CLOCKS = ("A", "B", "exchange")
OUTCOMES = ("home", "bypass", "blank", "timeout")
ELIGIBLE = 1e-6
LIMIT = .01


def read_rows(path):
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def raw_table(rows, route, detector):
    selected = [r for r in rows if r["route"] == route and r["detector"] == detector]
    result = {float(r["end"]): r for r in selected}
    if len(result) != len(selected) or set(result) != {k / 2 for k in range(1, 81)}:
        raise ValueError(f"Need 80 distinct half-bins for {(route, detector)}")
    return result


def make_row(route, selection, observable, base_mass, redraw_mass, z0, z1):
    separation = abs(z1 - z0)
    return {"route":route, "selection":selection, "observable":observable,
            "base_home_mass":base_mass, "redraw_home_mass":redraw_mass,
            "base_x":z0.real, "base_y":z0.imag, "redraw_x":z1.real, "redraw_y":z1.imag,
            "target_separation":separation, "minimax_lower_bound":separation / 2,
            "strictly_exceeds_limit":int(separation / 2 > LIMIT)}


def phasor(rows, obs, mass):
    return sum(complex(float(r[obs + "_x_mass"]), float(r[obs + "_y_mass"])) for r in rows) / mass


def evaluate(rows):
    bounds = []
    summary = {}
    for route in ("copper", "ochre"):
        base = raw_table(rows, route, "encounter")
        redraw = raw_table(rows, route, "scrambled")
        eligible = 0
        for end in sorted(base) + [None]:
            a = list(base.values()) if end is None else [base[end]]
            b = list(redraw.values()) if end is None else [redraw[end]]
            p = sum(float(r["home"]) for r in a)
            q = sum(float(r["home"]) for r in b)
            if end is None:
                for outcome in OUTCOMES:
                    z0 = sum(float(r[outcome]) for r in a)
                    z1 = sum(float(r[outcome]) for r in b)
                    bounds.append(make_row(route, "all launches", outcome, p, q, z0, z1))
            if min(p, q) < ELIGIBLE:
                continue
            eligible += int(end is not None)
            selection = "pooled home" if end is None else f"{end:.1f}"
            for obs in CLOCKS:
                bounds.append(make_row(route, selection, obs, p, q, phasor(a, obs, p), phasor(b, obs, q)))
        subset = [r for r in bounds if r["route"] == route]
        detail = {}
        for label in CLOCKS:
            selected = [r for r in subset if r["observable"] == label and r["selection"] != "pooled home"]
            worst = max(selected, key=lambda r:r["minimax_lower_bound"])
            pooled = next(r for r in subset if r["observable"] == label and r["selection"] == "pooled home")
            detail[label] = {"worst_bin_end":worst["selection"], "worst_lower_bound":worst["minimax_lower_bound"],
                             "violation_bins":sum(r["strictly_exceeds_limit"] for r in selected),
                             "pooled_lower_bound":pooled["minimax_lower_bound"]}
        outcomes = {r["observable"]:r["minimax_lower_bound"] for r in subset if r["selection"]=="all launches"}
        summary[route] = {"jointly_eligible_bins":eligible, "clocks":detail, "outcome_bounds":outcomes}
    return bounds, summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("records", type=Path)
    parser.add_argument("--output-dir", type=Path, default=Path("."))
    args = parser.parse_args()
    bounds, summary = evaluate(read_rows(args.records))
    args.output_dir.mkdir(parents=True, exist_ok=True)
    with (args.output_dir / "bounds.csv").open("w", newline="") as stream:
        dest = csv.DictWriter(stream, fieldnames=bounds[0].keys(), lineterminator="\n")
        dest.writeheader()
        for row in bounds:
            dest.writerow({k:format(v,".13g") if isinstance(v,float) else v for k,v in row.items()})
    (args.output_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")


if __name__ == "__main__":
    main()
