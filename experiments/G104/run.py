"""Score frozen forecasts against both synthesized metrics at both integration orders."""
import argparse
import math
from pathlib import Path
from nullsolve import shot
from tables import read, write, local_duration, response

ETAS = (-1, -0.5, 0, 0.5, 1)


def main(inputs, forecasts, out):
    predictions = read(forecasts / "forecast.csv")
    cases = read(inputs / "cases.csv")
    checks, raw, observed, pairs = [], [], [], []

    def check(name, value, direction, bound):
        passed = value < bound if direction == "<" else value > bound
        checks.append(dict(check=name, value=value, relation=direction, bound=bound, **{"pass": str(passed).lower()}))

    for case in cases:
        for model in ("scalar", "tensor"):
            pred = next(row for row in predictions
                        if (row["case"], row["arm"], row["model"]) ==
                           (case["case"], case["arm"], model))
            baseline = float(pred["T0"])
            orders = {}
            for order in (24, 48):
                readings = [shot(case, model, eta, order) for eta in ETAS]
                raw.extend(readings)
                orders[order] = response(readings, baseline)
            full, half, linear = orders[48]
            times = {float(row["eta"]): local_duration(row) for row in readings}
            error = abs(linear - float(pred["linear_fraction"]))
            observed.append(dict(case, model=model, T0=baseline, linear_fraction=linear,
                                 signed_ticks=linear*baseline, forecast_error=error,
                                 refinement=abs(orders[24][2]-linear),
                                 full_fraction=full, half_fraction=half,
                                 full_minus_half=full-half, positive_shift=times[1]-baseline,
                                 negative_shift=times[-1]-baseline, flat_shift=times[0]-baseline,
                                 instantaneous_error=abs(linear-float(pred["instantaneous"]))))
    lookup = {(r["case"], r["arm"], r["model"]): r for r in observed}
    pair_forecasts = read(forecasts / "pair_forecast.csv")
    for pred in pair_forecasts:
        x, y = [lookup[pred["case"], pred[k], pred["model"]]["linear_fraction"]
                for k in ("first", "second")]
        cm, df = (x + y) / 2, (x - y) / 2
        pairs.append(dict(case=pred["case"], model=pred["model"], first=pred["first"],
                          second=pred["second"], common=cm, differential=df,
                          common_error=abs(cm-float(pred["common"])),
                          differential_error=abs(df-float(pred["differential"]))))
    for row in observed:
        key = "/".join((row["case"], row["arm"], row["model"]))
        check(key + "/linear_error", row["forecast_error"], "<", 2e-10)
        check(key + "/quadrature_change", row["refinement"], "<", 2e-10)
        check(key + "/zero_source_ticks", abs(row["flat_shift"]), "<", 1e-10)
        if row["case"].startswith("whole_period"):
            check(key + "/whole_period_linear", abs(row["linear_fraction"]), "<", 1e-10)
    for row in pairs:
        key = row["case"] + "/" + row["model"]
        for name in ("common_error", "differential_error"):
            check(key + "/" + name, row[name], "<", 2e-10)

    def value(case, arm, model):
        return lookup[case, arm, model]["linear_fraction"]

    check("orthogonal/y/scalar_vs_tensor", abs(value("orthogonal", "y", "scalar") -
              value("orthogonal", "y", "tensor")), ">", .001)
    check("diagonal/p/scalar_vs_tensor", abs(value("diagonal", "p", "scalar") -
              value("diagonal", "p", "tensor")), ">", .0004)
    for row in pairs:
        if row["case"] in ("orthogonal", "diagonal", "rotated", "late"):
            field = "differential" if row["model"] == "scalar" else "common"
            check(row["case"] + "/" + row["model"] + "/null_" + field,
                  abs(row[field]), "<", 1e-10)
        if (row["case"], row["model"]) == ("rotated", "tensor"):
            check("rotated/tensor/finite_differential", abs(row["differential"]), ">", .0001)
    check("whole_period/tensor/x/instantaneous_rival",
          lookup["whole_period", "x", "tensor"]["instantaneous_error"], ">", .001)
    raw_duration_error = max(abs(local_duration(row) - (row["return_t"] -
                             float(row["emission_A_ticks"]))) for row in raw)
    check("source_phase_clock/duration_reconstruction", raw_duration_error, "<", 1e-11)
    check("all_shots/positive_travel_time",
          min(min(row["outward"], row["inward"]) for row in raw), ">", 0)
    check("all_shots/positive_metric_lower_bound", min(row["metric_eigen_lower"] for row in raw), ">", 0)
    check("all_shots/max_null_residual", max(row["abs_null_residual"] for row in raw), "<", 1e-11)
    check("orthogonal/tensor/x/source_reversal",
          -lookup["orthogonal", "x", "tensor"]["positive_shift"] *
           lookup["orthogonal", "x", "tensor"]["negative_shift"], ">", 0)
    amplitude = float(read(forecasts / "fit.csv")[0]["amplitude"])
    for case, arm, ratio in (("orthogonal", "x", 1), ("orthogonal", "y", -1),
                             ("diagonal", "p", .5), ("diagonal", "m", -.5)):
        for model in ("scalar", "tensor"):
            expected = amplitude * (ratio if model == "tensor" else 1) / math.pi
            check(f"{case}/{arm}/{model}/closed_value",
                  abs(value(case, arm, model) - expected), "<", 2e-10)
    for name, rows in (("raw_timestamps", raw), ("observations", observed), ("pair_observations", pairs),
                       ("checks", checks)):
        write(out / (name + ".csv"), rows)
    failed = [row["check"] for row in checks if row["pass"] != "true"]
    if failed:
        raise SystemExit("Failed: " + ", ".join(failed))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    for arg in ("inputs", "forecasts", "out"):
        parser.add_argument("--" + arg, type=Path, default=Path("."))
    args = parser.parse_args()
    main(args.inputs, args.forecasts, args.out)
