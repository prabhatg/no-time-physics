"""Finite-travel linear detector transfer. No dependence on the null benchmark."""
import argparse
import math
from pathlib import Path
from tables import read, write, response

OMEGA = math.tau / 48


def baseline_rates(inputs):
    standards = read(inputs / "G92_standards.csv")
    elapsed = {}
    for row in standards:
        rate = (int(row["returned"]) - int(row["emitted"])) / int(row["standard_length"])
        elapsed.setdefault(row["material"], set()).add(rate)
    if any(len(values) != 1 for values in elapsed.values()):
        raise ValueError("Repeated one-tile baseline standards disagree")
    return {m: values.pop() for m, values in elapsed.items()}


def mean_wave(start, duration):
    mid = OMEGA * (start + duration / 2)
    x = OMEGA * duration / 2
    sinc = math.sin(x) / x
    return math.cos(mid) * sinc, math.sin(mid) * sinc


def main(inputs, caldir, out):
    cases = read(inputs / "cases.csv")
    standards = baseline_rates(inputs)
    fixture = read(caldir / "calibration.csv")
    length = int(cases[0]["tiles"])
    emission = int(cases[0]["emission_A_ticks"])
    full, half, y = response(fixture, standards["A"] * length)
    unit_gain = mean_wave(emission, standards["A"] * length)[0] / 2
    amp, inst = y / unit_gain, 2 * y / math.cos(OMEGA * emission)
    write(out / "fit.csv", [dict(period=48, A_roundtrip_per_tile=standards["A"],
          B_roundtrip_per_tile=standards["B"], speed=2 / standards["A"],
          full_response=full, half_response=half, linear_response=y,
          amplitude=amp, instantaneous_amplitude=inst)])
    preds, pairs = [], []
    for case in cases:
        dt = int(case["tiles"]) * standards["A"]
        t = int(case["emission_A_ticks"])
        alpha = math.radians(float(case["angle_deg"]))
        wcos, wsin = mean_wave(t, dt)
        for model in ("scalar", "tensor"):
            plus, cross = (1, 0) if model == "scalar" else (math.cos(2*alpha), math.sin(2*alpha)/2)
            linear = amp / 2 * (plus*wcos + cross*wsin)
            instantaneous = inst / 2 * (plus*math.cos(OMEGA*t) + cross*math.sin(OMEGA*t))
            preds.append(dict(case, model=model, T0=dt, linear_fraction=linear,
                              signed_ticks=dt*linear, instantaneous=instantaneous))
    for model in ("scalar", "tensor"):
        for case in dict.fromkeys(r["case"] for r in cases):
            group = [r for r in preds if r["case"] == case and r["model"] == model]
            if len(group) == 2:
                a, b = group
                x, y = [r["linear_fraction"] for r in group]
                pairs.append(dict(case=case, model=model, first=a["arm"], second=b["arm"],
                                  common=(x+y)/2, differential=(x-y)/2))
    write(out / "forecast.csv", preds)
    write(out / "pair_forecast.csv", pairs)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    for arg in ("inputs", "caldir", "out"):
        parser.add_argument("--" + arg, type=Path, default=Path("."))
    args = parser.parse_args()
    main(args.inputs, args.caldir, args.out)
