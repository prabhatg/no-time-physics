"""Calibrate, compare all registered cases, and preserve per-case traces."""
import cmath
import json
import math
import sys
from fractions import Fraction
from pathlib import Path

from apparatus import issue


def calibration(design):
    low, high = (n / design["denominator"] for n in design["calibration_strengths"])
    gains = []
    for channel, expected in enumerate((0.25, 0.375)):
        slopes = []
        for q in (low, high):
            strengths = [0.0, 0.0, 0.0]
            strengths[channel] = q
            traces, readouts = issue(strengths, 1, "retrace")
            slopes.append(cmath.phase(readouts[channel]) / sum(traces[channel][1:4]))
        assert all(abs(slope - expected) < 1e-12 for slope in slopes)
        gains.append(sum(slopes) / len(slopes))
    a_plus = issue((low, 0, 0), 1)[1][0]
    a_minus = issue((low, 0, 0), -1)[1][0]
    area_gain = (cmath.phase(a_plus) - cmath.phase(a_minus)) / (2 * low)
    assert abs(area_gain - 2) < 1e-12
    for sign in (1, -1):
        b = cmath.phase(issue((0, low, 0), sign)[1][1])
        assert abs(b - 1.5 * low) < 1e-12
    return gains, area_gain


def score_case(allocation, sign, mode, kind, design, gains, area_gain, aggregate):
    strengths = tuple(n / design["denominator"] for n in allocation)
    traces, ramsey = issue(strengths, sign, mode)
    phase = tuple(cmath.phase(readout) for readout in ramsey)
    available = max(trace[-1] for trace in traces) <= design["closure_tolerance_occupation"]
    mode_record = [sum(trace[1:4]) for trace in traces[:2]]
    even = tuple(gain * observed for gain, observed in zip(gains, mode_record))
    area = sign * traces[0][1] if mode == "square" else 0
    calls = {"aggregate": aggregate, "channel": even, "ordered": (even[0] + area_gain * area, even[1])}
    if not available:
        calls = {name: None for name in calls}
    errors = {
        name: None if prediction is None else max(abs(p - a) for p, a in zip(prediction, phase))
        for name, prediction in calls.items()
    }
    # Separate exact closed-loop check from the floating-point coherent state apparatus.
    if available:
        q_a, q_b, _ = (Fraction(n, design["denominator"]) for n in allocation)
        exact = (q_a * (1 + 2 * sign) if mode == "square" else q_a, 3 * q_b / 2)
        assert max(abs(a - r) for a, r in zip(phase, exact)) < 1e-12
    totals = [sum(column) for column in zip(*traces)]
    return {
        "kind": kind, "allocation": allocation, "orientation": sign, "pulse": mode,
        "traces": traces, "total_trace": totals,
        "positive_aggregate_oscillator_work": sum(max(0, b - a) for a, b in zip(totals, totals[1:])),
        "closed": available, "phase": phase, "ramsey_xy": [(z.real, z.imag) for z in ramsey],
        "calls": calls, "max_phase_error_rad": errors,
    }


def main():
    design = json.loads(Path(__file__).with_name("design.json").read_text())
    gains, area_gain = calibration(design)
    equal = design["aggregate_calibration"]
    equal_strengths = tuple(n / design["denominator"] for n in equal)
    aggregate = tuple(cmath.phase(z) for z in issue(equal_strengths, 1, "retrace")[1])
    held = [
        score_case(case, sign, "square", "held", design, gains, area_gain, aggregate)
        for case in design["held_allocations"] for sign in design["orientations"]
    ]
    settings = [([0, 0, 0], 1, "square"), (equal, 1, "retrace"), (equal, 1, "open"), (equal, -1, "open")]
    controls = [
        score_case(case, sign, mode, "control", design, gains, area_gain,
                   aggregate if any(case) else (0.0, 0.0))
        for case, sign, mode in settings
    ]
    tol = design["phase_tolerance_rad"]
    expected_trace = [0, 0.75, 1.5, 0.75, 0]
    assert all(
        row["closed"] and max(abs(q - r) for q, r in zip(row["total_trace"], expected_trace)) < 1e-12
        for row in held
    )
    assert [row["closed"] for row in controls] == [True, True, False, False]
    assert all(value is None for row in controls[2:] for value in row["calls"].values())
    assert max(abs(p) for p in controls[0]["phase"]) < 1e-12
    assert max(controls[1]["max_phase_error_rad"].values()) < 1e-12
    pairs = []
    for plus, minus in zip(held[::2], held[1::2]):
        assert all(abs(a - b) < 1e-12 for left, right in zip(plus["traces"], minus["traces"])
                   for a, b in zip(left, right))
        contrast = [(a-b)/2 for a,b in zip(plus["phase"], minus["phase"])]
        predicted = {
            name: [(a-b)/2 for a,b in zip(plus["calls"][name], minus["calls"][name])]
            for name in plus["calls"]
        }
        pairs.append({"allocation": plus["allocation"], "odd_phase_rad": contrast, "calls": predicted})
    pass_counts = {
        model: sum(row["max_phase_error_rad"][model] <= tol for row in held)
        for model in aggregate_models()
    }
    assert pass_counts == design["forecast_joint_pass_counts"]
    odd_counts = {
        model: sum(max(abs(a-b) for a,b in zip(row["odd_phase_rad"], row["calls"][model])) <= tol
                   for row in pairs)
        for model in aggregate_models()
    }
    assert odd_counts == {"aggregate": 1, "channel": 1, "ordered": 8}
    summary = {
        "issued_primary": len(held), "delivered_primary": sum(row["closed"] for row in held),
        "issued_controls": len(controls), "refused_controls": sum(not row["closed"] for row in controls),
        "joint_pass": pass_counts, "odd_pass": odd_counts,
        "worst_phase_residual_rad": {
            m: max(row["max_phase_error_rad"][m] for row in held) for m in aggregate_models()
        },
        "gains_rad": [*gains, area_gain],
        "external_benchmark_fractional_redshift_plus_one_meter": 9.80665 / 299792458**2,
    }
    output = {"summary": summary, "pairs": pairs, "cases": held + controls}
    Path(sys.argv[1] if len(sys.argv) > 1 else "results.json").write_text(
        json.dumps(output, indent=2, allow_nan=False) + "\n"
    )
    print(json.dumps(summary, sort_keys=True))


def aggregate_models():
    return ("aggregate", "channel", "ordered")


if __name__ == "__main__":
    main()
