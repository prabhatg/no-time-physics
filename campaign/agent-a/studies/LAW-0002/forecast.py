"""Analytical forecast. Reads only calibration standards and planned routing."""
import json
import math
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
CFG = json.loads((HERE / "settings.json").read_text())
PROGRAMS = ("unmarked", "intact", "shuffled")
CHANNELS = ("ramsey_bright", "survival", "issued_span", "long_excursion", "missed_gate", "missed_stage")
MODELS = ("retained_pair", "marginals_only")


def predict(program, law, delta):
    offset, dp, df, dw, dg, de, dx = delta
    q = (1 - math.cos(CFG["source_angle"] + offset)) / 2
    mark = int(program != "unmarked")
    negative = q * 4 / 9 * mark
    recoil = q * 8 / 81 * mark
    joint = recoil / 2 if law == "retained_pair" and program != "shuffled" else negative * recoil
    weights = (1 - negative - recoil + joint, negative - joint, recoil - joint, joint)
    ge = CFG["gate_efficiency"] + de
    se = CFG["stage_efficiency"] + dx
    rows = []
    for ticks in (0, 1, 1, 2):
        p = (CFG["momentum_base"] + CFG["momentum_pulse"] * ticks) * (1 + dp)
        f = CFG["force"] * (1 + df)
        mass, c = CFG["mass"], CFG["c"]
        reduced = p / (mass*c)
        duration = 2 * mass*c * math.asinh(reduced) / f
        excursion = mass*c*c * (math.hypot(1, reduced) - 1) / f
        mark_value = CFG["stage_pitch"] * round(excursion / CFG["stage_pitch"])
        bright = (1 + math.cos(duration * CFG["ramsey_omega"] * (1 + dw))) / 2
        survivor = math.exp(-duration * CFG["decay_hazard"] * (1 + dg))
        rows.append([ge * bright, ge * survivor, se * mark_value,
                     se * float(mark_value > CFG["stage_cut"]), 1 - ge, 1 - se])
    return np.asarray(weights) @ np.asarray(rows)


def write_forecast(target):
    nominal = np.zeros(len(CFG["common_calibrators"]))
    data = {"schema": list(CHANNELS), "models": {}}
    # One shared offset per calibrator across the complete acquisition. Finite
    # differences include the rounded encoder. The protocol also gives a bound
    # on the quantizer should a calibration interval cross a bin boundary.
    radius = CFG["uniform_common_halfwidth"]
    eps = radius / 20
    for law in MODELS:
        def vector(z):
            return np.concatenate([predict(label, law, z) for label in PROGRAMS])
        columns = []
        for axis in np.eye(len(nominal)):
            columns.append((vector(axis * eps) - vector(-axis * eps)) / (2 * eps))
        jacobian = np.asarray(columns).T
        ccov = jacobian @ jacobian.T * radius**2 / 3
        data["models"][law] = {
            "nominal": {x: dict(zip(CHANNELS, predict(x, law, nominal))) for x in PROGRAMS},
            "first_order_shared_calibration_covariance": ccov.tolist(),
        }
    target.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")


if __name__ == "__main__":
    write_forecast(HERE / "forecasts.json")
