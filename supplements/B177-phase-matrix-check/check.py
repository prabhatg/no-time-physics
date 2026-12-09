"""Recompute T459 first-exchange predictions using a finite matrix resolvent."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import numpy as np

CHANNELS = ("returned", "no_exchange", "missed", "exhausted", "in_phase", "quadrature", "span")
INPUTS = ("calibration.json", "phase/cases.json", "phase/spectroscopy.json",
          "phase/forecasts.csv", "phase/scores.csv")

def solve_response(case, calibration, omega):
    stages = min(case["fuel"], case["gates"])
    if stages == 0:
        return np.array([0., 0., 0., 1., 0., 0., 0.])
    hot_capacity, cold_capacity, recoil_capacity = case["sizes"]
    hot, cold, recoil = case["h"], case["c"], case["m"]
    rate = calibration["single_triple_rate"] * case["all"] * case["barrier"]
    attenuation = calibration["single_edge_transmission_ratio"]
    forward = rate * hot * (cold_capacity - cold) * (recoil_capacity - recoil) * attenuation**cold
    reverse = rate * (hot_capacity - hot) * cold * recoil * attenuation**(cold - 1)
    bare = 1 / (calibration["unit_load_empty"] - calibration["unloaded_empty"])
    one_insert = 1 / (calibration["unit_load_one"] - calibration["unloaded_one"])
    rest_increment = calibration["unloaded_one"] - calibration["unloaded_empty"]

    def loaded_mark(occupation):
        stiffness = bare + occupation * (one_insert - bare)
        return calibration["unloaded_empty"] + rest_increment * occupation + case["load"] / stiffness

    generator = np.zeros((stages, stages))
    # Exit columns are successful exchange, no physical exchange, miss,
    # exhausted recorder/fuel, and successful-exchange rate times marked span.
    exits = np.zeros((stages, 5))
    for stage in range(stages):
        reserve = case["fuel"] - stage
        reference = case["all"] * case["gamma"] * reserve / case["fuel"]
        watchdog = case["all"] * case["watch"]
        writable = case["cap"] >= 1 and (reserve > 1 or not case["write"])
        generator[stage, stage] = -(forward + reverse + reference + watchdog)
        if stage + 1 < stages:
            generator[stage, stage + 1] = reference
        else:
            # Finishing the reference certificate takes priority on this toggle.
            exits[stage, 1 if stage + 1 == case["gates"] else 3] += reference
        exits[stage, 0 if writable else 3] += forward + reverse
        exits[stage, 2] += watchdog
        if writable:
            if forward:
                exits[stage, 4] += forward * loaded_mark(recoil + 1)
            if reverse:
                exits[stage, 4] += reverse * loaded_mark(recoil - 1)

    status_and_span = np.linalg.solve(-generator, exits)[0]
    phase = np.linalg.solve(-generator - 1j * omega * np.eye(stages), exits[:, 0])[0]
    return np.r_[status_and_span[:4], phase.real, phase.imag, status_and_span[4]]

def read_scores(path):
    with path.open(newline="") as stream:
        return {(r["case"], r["channel"]): r for r in csv.DictReader(stream)}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("experiment", type=Path, help="directory containing the original T459 calibration.json and phase/")
    root = parser.parse_args().experiment
    cases = json.loads((root / "phase/cases.json").read_text())
    calibration = json.loads((root / "calibration.json").read_text())
    spectrum = json.loads((root / "phase/spectroscopy.json").read_text())
    reference = spectrum["gap"] / spectrum["action_per_radian"]
    frozen = read_scores(root / "phase/forecasts.csv")
    scored = read_scores(root / "phase/scores.csv")
    expected = {(case["name"], ch) for case in cases for ch in CHANNELS}
    assert set(frozen) == set(scored) == expected
    maxima = dict(candidate_forecast=0., rival_forecast=0., candidate_vs_observed=0.)
    for case in cases:
        for model,scale in (("candidate",case["gap"]),("rival",case["barrier"] * case["all"])):
            outputs = solve_response(case, calibration, reference * scale)
            assert abs(sum(outputs[:4])-1.) < 1e-12
            for channel, value in zip(CHANNELS, outputs, strict=True):
                key = case["name"], channel
                target = float(frozen[key][model])
                error = abs(float(value)-target)
                maxima[model+"_forecast"] = max(maxima[model+"_forecast"], error)
                if model=="candidate":
                    error = abs(float(value)-float(scored[key]["observed"]))
                    maxima["candidate_vs_observed"] = max(maxima["candidate_vs_observed"], error)
    assert maxima["candidate_forecast"] < 1e-12 and maxima["rival_forecast"] < 1e-12
    assert maxima["candidate_vs_observed"] < 2e-7
    print(json.dumps(dict(cases=len(cases), channels_per_case=len(CHANNELS),
        paired_forecast_rows=len(expected), maximum_absolute_difference=maxima,
        input_sha256={p: hashlib.sha256((root/p).read_bytes()).hexdigest() for p in INPUTS}),
        indent=2, sort_keys=True))

if __name__=="__main__":
    main()
