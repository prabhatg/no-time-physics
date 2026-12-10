"""Render LAW-0025's two spin filters from frozen predictions and held counts."""
import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

forecast = json.load(open("forecast.json"))
held = json.load(open("held.json"))
observed = {
    row["filter"]: (row["plus"] - row["minus"]) / row["issued"]
    for row in held["spin"] if row["axis"] == "X"
}
filters = [1, 2]
models = ["ordered", "all_II", "all_III"]
colors = {"ordered": "#1565c0", "all_II": "#c62828", "all_III": "#ef6c00"}
labels = {"ordered": "Third-return transfer", "all_II": "Fourth-only: all II",
          "all_III": "Fourth-only: all III"}

matplotlib.rcParams["svg.hashsalt"] = "LAW-0025"
fig, axes = plt.subplots(1, 2, figsize=(8.2, 3.4), sharey=True)
for axis, harmonic in zip(axes, filters):
    x = np.arange(len(models))
    predictions = []
    errors = []
    for model in models:
        key = f"spin/M2/{harmonic}/X/signed"
        index = forecast[model]["labels"].index(key)
        predictions.append(forecast[model]["mean"][index])
        errors.append(np.sqrt(forecast[model]["covariance"][index][index]))
    for position, model, prediction, error in zip(x, models, predictions, errors):
        axis.errorbar(position, prediction, yerr=2.57583 * error, fmt="o",
                      color=colors[model], capsize=4, label=labels[model])
    axis.axhline(observed[harmonic], color="#222222", lw=1.6,
                 label="Held all-issued X")
    axis.set_xticks([])
    axis.set_title("Fundamental" if harmonic == 1 else "Second harmonic")
    axis.grid(axis="y", alpha=.25)
axes[0].set_ylabel("Signed X per issued spin")
handles, legend_labels = axes[0].get_legend_handles_labels()
fig.legend(handles, legend_labels, loc="lower center", ncol=2, frameon=False)
fig.tight_layout(rect=(0, .18, 1, 1))
fig.savefig("figure.svg", metadata={"Date": None})
