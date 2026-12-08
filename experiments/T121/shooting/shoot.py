"""Independent Prüfer shooting check of T121. Requires NumPy and SciPy."""
import argparse
import cmath
import csv
import json
from math import cos, exp, log, pi, sin, sqrt
from pathlib import Path
from scipy.integrate import solve_ivp
from scipy.optimize import brentq


def segments(sheets, k):
    slope = 4 * k * sum(a * (1 - x) for x, a in sheets)
    start, level = 0., 0.
    for end, strength in sorted(sheets) + [(1., 0.)]:
        yield start, end, level, slope
        level += slope * (end - start)
        slope -= 4 * k * strength
        start = end
    if abs(level) > 1e-12:
        raise ValueError("Dirichlet reconstruction failed")


def eigenratio(sheets, k, world, mass):
    intervals = tuple(segments(sheets, k))
    def angle(omega):
        theta = 0.
        for left, right, init, gradient in intervals:
            def rhs(x, state):
                h = init + gradient * (x - left)
                n = exp(-h)
                b = exp(h) if world == "metric" else 1.
                th = state[0]
                return [b/n * pi * cos(th)**2 +
                        (omega**2*b/n - mass**2*n*b) * sin(th)**2 / pi]
            sol = solve_ivp(rhs, (left,right), [theta], method="DOP853", rtol=3e-12, atol=3e-13)
            if not sol.success:
                raise ArithmeticError(sol.message)
            theta = sol.y[0,-1]
        return theta
    hi = mass + 2*pi
    while angle(hi) < 2*pi:
        hi *= 1.5
    frequencies = [brentq(lambda omega:angle(omega)-order*pi, 0., hi, xtol=2e-13)
                   for order in (1,2)]
    flat_gap = sqrt(mass**2 + 4*pi*pi) - sqrt(mass**2 + pi*pi)
    return frequencies, (frequencies[1]-frequencies[0])/flat_gap


def read_csv(path):
    with path.open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--experiment", type=Path, default=Path("."))
    parser.add_argument("--output", type=Path, default=Path("check.csv"))
    args = parser.parse_args()
    root = args.experiment
    conf = json.loads((root / "inputs.json").read_text())
    assert (root / "experiment.txt").read_text().strip() == "T121"
    rec = read_csv(root / "calibration.csv")[0]
    counts = int(rec["interior_cycles"])
    reference = int(rec["reference_cycles"])
    field = float(rec["field_at_sample"])
    def fitted(count):
        return -log(count/reference)/field
    obs = read_csv(root / "instrument.csv")
    pred = read_csv(root / "predictions.csv")
    forecasts = {(r["case"],r["rule"]):float(r["ratio"]) for r in pred}
    def phase(r):
        return cmath.exp(2j*pi*conf["phase_cycles"]*(r-1))
    maxima = {"grid":0., "prediction":0.}
    output = []
    for world in ("metric","photon_medium"):
        for name,sheets in conf["cases"].items():
            freqs, ratio = eigenratio(sheets, fitted(counts), world, conf["scalar_mass"])
            count_width = max(abs(phase(eigenratio(sheets, fitted(counts+delta), world, conf["scalar_mass"])[1])
                                  -phase(ratio)) for delta in (-.5,.5))
            delta_forecast = abs(phase(ratio)-phase(forecasts[name,world]))
            maxima["prediction"] = max(maxima["prediction"],delta_forecast)
            for rec in obs:
                if (rec["world"],rec["case"]) != (world,name):
                    continue
                cells = int(rec["cells"])
                delta_fv = abs(phase(ratio)-phase(float(rec["ratio"])))
                if cells == max(conf["source_grids"]):
                    maxima["grid"] = max(maxima["grid"], delta_fv)
                output.append(dict(world=world,case=name,cells=cells,omega1=freqs[0],omega2=freqs[1],
                                   shooting_ratio=ratio,finite_volume_ratio=float(rec["ratio"]),
                                   ritz_ratio=forecasts[name,world],finite_volume_fringe_error=delta_fv,
                                   ritz_fringe_error=delta_forecast,half_count_fringe_shift=count_width))
    assert len(output) == 2*len(conf["cases"])*len(conf["source_grids"])
    with args.output.open("w",newline="") as stream:
        writer = csv.DictWriter(stream,fieldnames=output[0],lineterminator="\n")
        writer.writeheader()
        for row in output:
            writer.writerow({key:format(value,".11g") if isinstance(value,float) else value for key,value in row.items()})
    print(f"Max finest-grid fringe error {maxima['grid']:.6g}; max matched Ritz fringe error {maxima['prediction']:.6g}")
    if max(maxima.values()) > conf["refinement_limit"]:
        raise SystemExit("Discrepancy exceeds the prospective refinement tolerance")


if __name__ == "__main__":
    main()
