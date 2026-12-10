"""Read independently produced count tables. This program never constructs a circuit."""
import json
import math
import sys
from itertools import product
from pathlib import Path

import numpy as np

READ = np.array([1, -1, 1], dtype=int)
ASSIGNED_PRODUCT = np.outer(READ, READ)
CHSH = np.array([1, 1, 1, -1], dtype=int)
N_TOMO = 120_000
K_TOMO = 672
TOLERANCE = 0.035


def load(path):
    return json.loads(Path(path).read_text())


def exact_counts(raw, shape, n):
    array = np.asarray(raw)
    if array.shape != shape or not np.issubdtype(array.dtype, np.integer):
        raise ValueError(f"expected integer array of shape {shape}")
    if np.any(array < 0) or array.sum() != n:
        raise ValueError(f"expected {n} issued trials")
    return array


def compare_tomography(controls):
    # Full expected key sets keep dropped or repeated coordinates visible.
    words = ("grouped", "interleaved")
    preps = [f"{a},{b}" for a, b in product(("z+", "z-", "x+", "y+"), repeat=2)]
    local_axes = [ep + axis for ep, axis in product(("A", "B"), "XYZ")]
    bus_axes = [a + b for a, b in product("XYZ", repeat=2)]
    values = {word: [] for word in words}
    targets = []
    for category, axes in (("endpoint_counts", local_axes), ("bus_choi_counts", bus_axes)):
        raw = controls[category]
        expected = {f"{word}/{prep}/{axis}" for word, prep, axis in product(words, preps, axes)}
        if set(raw) != expected:
            raise ValueError(f"invalid or missing {category} coordinates")
        for prep, axis in product(preps, axes):
            if category == "endpoint_counts":
                target = [0.5]
            else:
                corr = {"XX": 1, "ZZ": 1, "YY": -1}.get(axis, 0)
                target = [(1 + sa * sb * corr) / 4 for sa, sb in product((1, -1), repeat=2)]
            targets.extend(target)
            for word in words:
                outcomes = 2 if category == "endpoint_counts" else 4
                counts = exact_counts(raw[f"{word}/{prep}/{axis}"], (outcomes,), N_TOMO)
                values[word].extend((counts[:len(target)] / N_TOMO).tolist())
    if len(targets) != K_TOMO:
        raise ValueError("inconsistent target map")
    arrays = np.array([values[word] for word in words])
    delta = float(np.max(np.abs(arrays[0] - arrays[1])))
    err = float(np.max(np.abs(arrays - np.array(targets))))
    # Generic independent two-sample bounds apply also to zero-probability outcomes.
    delta_limit = delta + math.sqrt(math.log(2 * K_TOMO / 0.01) / N_TOMO)
    target_limit = err + math.sqrt(math.log(4 * K_TOMO / 0.01) / (2 * N_TOMO))
    phase_targets = {f"{contact}/{phase}/{ax}": val
                     for contact in ("A", "B")
                     for (phase, ax), val in {( "zero", "X"): 1., ("zero", "Y"): .5,
                                              ("pi_2", "X"): .5, ("pi_2", "Y"): 1.}.items()}
    if set(controls["branch_phase_counts"]) != set(phase_targets):
        raise ValueError("missing branch phase control")
    phase_max_error = max(abs(exact_counts(controls["branch_phase_counts"][key], (2,), N_TOMO)[0]
                              / N_TOMO - target) for key, target in phase_targets.items())
    phase_bound = math.sqrt(math.log(2 * len(phase_targets) / .01) / (2 * N_TOMO))
    return {
        "K": K_TOMO, "delta_observed": delta, "delta_99pct_upper": delta_limit,
        "target_error_observed": err, "target_error_99pct_upper": target_limit,
        "equivalence_pass": delta_limit < TOLERANCE and target_limit < TOLERANCE,
        "phase_control_error": float(phase_max_error), "phase_99pct_radius": phase_bound,
        "phase_positive_control_pass": bool(phase_max_error <= phase_bound),
    }


def evaluate_primary(raw, prediction):
    records = raw["counts"]
    routes = prediction["routes_in_order"]
    settings = prediction["settings_in_order"]
    if set(records) != set(routes):
        raise ValueError("route mismatch")
    n = prediction["issued_per_setting"]
    summary = {}
    for route in routes:
        correlations, cell_failures, doubles = [], [], []
        if set(records[route]) != set(settings):
            raise ValueError(f"setting mismatch for {route}")
        for setting in settings:
            counts = exact_counts(records[route][setting], (3, 3), n)
            case = prediction["cases"][route][setting]
            issued_p = counts / n
            inside = (issued_p >= case["joint_99pct_lower"]) & (issued_p <= case["joint_99pct_upper"])
            for r, c in zip(*np.nonzero(~inside), strict=True):
                cell_failures.append([setting, int(r), int(c)])
            correlations.append(float(np.sum(counts * ASSIGNED_PRODUCT)) / n)
            doubles.append(int(counts[2, 2]))
        s = float(CHSH @ correlations)
        low, high = prediction["CHSH"][route]["joint_99pct_limits"]
        # Witness uses issued E without efficiency correction, no optimization over signs.
        summary[route] = {"issued_E": correlations, "issued_S": s, "double_missing_counts": doubles,
                          "cell_failures": cell_failures, "S_in_99pct_region": low <= s <= high,
                          "simultaneous_S_lower": s - prediction["S_count_margin"]}
    return summary


def main():
    if len(sys.argv) != 4:
        raise SystemExit("usage: python score.py raw.json controls.json score.json")
    raw, controls = load(sys.argv[1]), load(sys.argv[2])
    prediction = load("forecasts.json")
    summary = evaluate_primary(raw, prediction)
    ctrl = compare_tomography(controls)
    cert = controls["matrix_units"]
    # The evaluator has both per-route maps and a cross-route comparison.
    def numeric_values(value):
        if isinstance(value, dict):
            return [q for v in value.values() for q in numeric_values(v)]
        if isinstance(value, (float, int)):
            return [float(value)]
        return []
    required = {"endpoint_replacement", "bus_preservation", "endpoint_bus_factor", "endpoint_between_routes"}
    if not required.issubset(set(cert)):
        raise ValueError("incomplete matrix-unit certificate")
    values = [x for key in required for x in numeric_values(cert[key])]
    max_residual = max(values)
    finite = all(math.isfinite(x) and x >= 0 for x in values)
    ctrl["matrix_unit_max_abs_error"] = max_residual
    ctrl["matrix_unit_pass"] = finite and max_residual <= 1e-12
    primary_pass = all(not row["cell_failures"] and row["S_in_99pct_region"] for row in summary.values())
    result = {"primary": summary, "control_readouts": ctrl, "candidate_joint_prediction_pass": primary_pass,
              "trusted_digital_controls_pass": ctrl["matrix_unit_pass"] and ctrl["equivalence_pass"]
                                               and ctrl["phase_positive_control_pass"],
              "interleaved_exceeds_classical_CHSH": summary["interleaved"]["simultaneous_S_lower"] > 2,
              "unrestricted_direct_route_CZ_rival": "observationally equivalent for these observables"}
    Path(sys.argv[3]).write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
