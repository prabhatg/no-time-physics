"""LAW-0003 reduced ensemble forecast. No apparatus routines or scores."""
import itertools
import json
import math
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
DESIGN = json.loads((HERE / "design.json").read_text())
MODELS = ("finite_paired", "factorized", "fresh")
CHANNELS = ("work_slot1", "error_slot1", "work_slot2", "error_slot2")


def predictions(case, model, scenario):
    gap_index, angle_index, loss_index = scenario
    steps = DESIGN["calibration_step"]
    angle = DESIGN["angle_rad"] + angle_index * steps["angle_rad"]
    tag_loss = DESIGN["inaccessible_tag_probability"] + loss_index * steps["control_loss"]
    gap = np.array(DESIGN["bank_gap_kBT"]) * (1 + steps["common_gap_scale"] * gap_index)
    port = (1 - math.cos(angle)) * 2 / 9
    recoil = 2 * port / 9
    coincidence = port * recoil if case == "shuffled" or model == "factorized" else recoil / 2
    eta = {"audit_blind": 1.0, "tag_inaccessible": 0.0}.get(case, 1 - tag_loss)
    weight = np.array([eta * port, eta * (1 - port), 1 - eta])
    incoming = np.array([coincidence / port, (recoil - coincidence) / (1 - port), recoil])
    thermal = 1 / (1 + np.exp(gap))
    rows = []
    for step in range(2):
        reuse = step * weight if model != "fresh" else np.zeros_like(weight)
        outgoing = (1 - reuse) * thermal + reuse * incoming
        # At a fixed address, the current issue is independent of the stored bit.
        w = weight @ (gap * (incoming - outgoing))
        w2 = weight @ (gap**2 * (incoming + outgoing - 2 * incoming * outgoing))
        err = weight @ outgoing
        rows.extend([(float(w), float(max(0, w2 - w**2)), float(2 * max(gap))),
                     (float(err), float(err * (1 - err)), 1.0)])
    return rows


def forecast():
    # Conditional finite-sample Bernstein union bound over all case/slot/channel means.
    n = DESIGN["issue_blocks_per_case"]
    m = len(DESIGN["cases"]) * len(CHANNELS)
    u = math.log(2 * m / DESIGN["alpha"])
    out = {"channels": CHANNELS, "models": {}, "calibration_axis_order": ["gap", "angle", "loss"]}
    for model in MODELS:
        tables = []
        for scenario in itertools.product(DESIGN["calibration_levels"], repeat=3):
            rows = {}
            for case in DESIGN["cases"]:
                mean_var_width = predictions(case, model, scenario)
                rows[case] = [
                    {"mean": mean, "halfwidth": math.sqrt(2 * var * u / n) + 2 * width * u / (3 * n)}
                    for mean, var, width in mean_var_width
                ]
            tables.append({"state": scenario, "rows": rows})
        out["models"][model] = tables
    # Equal calibration weights used only for the quoted covariance, not the rejection rule.
    candidates = out["models"]["finite_paired"]
    mu = np.array([[row["mean"] for case in DESIGN["cases"] for row in table["rows"][case]]
                   for table in candidates])
    out["shared_mean_covariance"] = np.cov(mu.T, bias=True).tolist()
    return out


if __name__ == "__main__":
    (HERE / "forecasts.json").write_text(json.dumps(forecast(), separators=(",", ":")) + "\n")
