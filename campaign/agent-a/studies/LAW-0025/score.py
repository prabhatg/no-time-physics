"""Registered LAW-0025 score; cannot run without held.json."""
import numpy as np
from scipy.stats import chi2, norm

from model import read_json, write_json

forecast = read_json("forecast.json")
held = read_json("held.json")

lookup = {}
for family, rows in held.items():
    for row in rows:
        if family == "spin":
            key = f"spin/{row['route']}/{row['filter']}/{row['axis']}"
            values = [(row["plus"] - row["minus"]) / row["issued"], row["miss"] / row["issued"]]
        elif family == "third_return":
            key = f"third/{row['route']}"
            values = [(row["gate_II"] - row["gate_III"]) / row["issued"], row["miss"] / row["issued"]]
        elif family == "fourth_return":
            key = f"fourth/{row['route']}"
            values = [row["in_gate"] / row["issued"], row["miss"] / row["issued"]]
        elif family == "position":
            key = f"position/{row['route']}"
            values = [row["in_gate"] / row["issued"], (row["above"] - row["below"]) / row["issued"], row["miss"] / row["issued"]]
        lookup.update({f"{key}/{field}": value for field, value in zip(
            {"spin":["signed","miss"],"third_return":["gate_difference","miss"],
             "fourth_return":["in_gate","miss"],"position":["in_gate","above_minus_below","miss"]}[family],
            values)})

def quadratic(model, selected):
    labels = forecast[model]["labels"]
    indices = [labels.index(label) for label in selected]
    observation = np.array([lookup[label] for label in selected])
    mean = np.array(forecast[model]["mean"])[indices]
    covariance = np.array(forecast[model]["covariance"])[np.ix_(indices, indices)]
    residual = observation - mean
    q = float(residual @ np.linalg.solve(covariance, residual))
    return {
        "q": q, "dimensions": len(selected),
        "cutoff_99": float(chi2.ppf(.99, len(selected))),
        "inside": bool(q <= chi2.ppf(.99, len(selected))),
    }

primary = ["spin/M2/1/X/signed"]
controls = [
    "spin/M2/0/X/signed", "spin/M2/0/Y/signed",
    "spin/M2/1/Y/signed", "spin/M2/2/X/signed",
    "spin/M2/2/Y/signed",
]
result = {
    "primary": {name: quadratic(name, primary) for name in ("ordered", "all_II", "all_III")},
    "six_spin_coordinates": {
        name: quadratic(name, primary + controls)
        for name in ("ordered", "all_II", "all_III")
    },
}
all_labels = forecast["ordered"]["labels"]
result["whole_apparatus"] = {
    name: quadratic(name, all_labels) for name in ("ordered", "all_II", "all_III")
}
position = [lookup[f"position/{route}/in_gate"] for route in ("II", "III", "M2")]
result["ruler_control"] = {
    "fractions": position,
    "passing": bool(min(position) > .90 and max(position) - min(position) < .02),
}
fourth = [lookup[f"fourth/{route}/in_gate"] for route in ("II", "III")]
result["fourth_return_null"] = {
    "fractions": fourth,
    "passing": bool(min(fourth) > .90 and abs(fourth[0] - fourth[1]) < .02),
}
write_json("score.json", result)
