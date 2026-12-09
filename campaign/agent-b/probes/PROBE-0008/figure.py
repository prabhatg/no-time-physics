"""Agent B · PROBE-0008 · figure.svg from a score file.

Usage: python3 figure.py [out.svg [score.json [inputs.json]]]     (run from this directory)

Each published determination of h as a dot with one standard uncertainty, in parts in 1e9 from the calibration
value (IAC-17, vertical line with its own uncertainty as a band).  Blue = Kibble balance, orange = silicon XRCD.
Filled dots are scored (held out or control); rings are calibration inputs or unused.  Labels carry each role.
"""
import json
import sys
import matplotlib

matplotlib.use("Agg")
matplotlib.rcParams.update({"svg.fonttype": "none", "font.family": "DejaVu Sans", "font.size": 9, "svg.hashsalt": "probe-0008"})
import matplotlib.pyplot as plt

INK, INK2, GRID, MUTED = "#191919", "#666666", "#e7e7e7", "#8c8c8c"
BLUE, ORANGE = "#257de0", "#f47230"
out = sys.argv[1] if len(sys.argv) > 1 else "figure.svg"
score = json.load(open(sys.argv[2] if len(sys.argv) > 2 else "score.json"))
src = json.load(open(sys.argv[3] if len(sys.argv) > 3 else "inputs/source-values.json"))
v = score["values_ppb"]
ref, uref = v["IAC-17"]["h"], v["IAC-17"]["u"]
rows = [("NIST-17", "held out"), ("NRC-17", "held out"), ("LNE-17", "held out"), ("NIST-15", "rival's calibration"), ("NIST-98", "not used"),
        ("IAC-17", "calibration"), ("NMIJ-17", "control"), ("IAC-15", "rival's calibration"), ("IAC-11", "not used")]
fig, ax = plt.subplots(figsize=(8.6, 5.0), gridspec_kw={"left": 0.25, "right": 0.97, "top": 0.76, "bottom": 0.12})
fig.patch.set_facecolor("#ffffff")
ax.axvspan(-uref, uref, color=ORANGE, alpha=0.12, lw=0, zorder=0)
ax.axvline(0, color=MUTED, lw=2, zorder=1)
for i, (name, role) in enumerate(rows):
    y = len(rows) - 1 - i - (0.6 if i >= 5 else 0)
    colour = BLUE if src["inferred_h"][name]["kind"] == "Kibble balance" else ORANGE
    x, u = v[name]["h"] - ref, v[name]["u"]
    ax.plot([x - u, x + u], [y, y], color=colour, lw=2, solid_capstyle="round", zorder=3)
    scored = role in ("held out", "control")
    ax.plot([x], [y], "o", ms=8.5, mfc=colour if scored else "#ffffff", mec=colour, mew=2, zorder=4)
    ax.text(-0.02, y, name, transform=ax.get_yaxis_transform(), ha="right", va="center", color=INK, fontsize=9)
    ax.text(-0.14, y, role, transform=ax.get_yaxis_transform(), ha="right", va="center", color=INK2, fontsize=8)
ax.text(-0.33, len(rows) - 0.35, "Kibble balances", transform=ax.get_yaxis_transform(), ha="left", va="bottom", color=INK, fontsize=9, weight="bold")
ax.text(-0.33, 3.05, "Silicon atom counting", transform=ax.get_yaxis_transform(), ha="left", va="bottom", color=INK, fontsize=9, weight="bold")
ax.set_ylim(-1.2, len(rows) - 0.2)
ax.set_yticks([])
ax.set_xlabel("h minus the IAC-17 value, parts in 10⁹", color=INK2)
ax.grid(axis="x", color=GRID, lw=1)
ax.set_axisbelow(True)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color(GRID)
ax.tick_params(axis="x", colors=INK2, length=0)
handles = [plt.Line2D([], [], marker="o", ls="-", lw=2, color=BLUE, ms=7, label="Kibble balance, ±1 standard uncertainty"),
           plt.Line2D([], [], marker="o", ls="-", lw=2, color=ORANGE, ms=7, label="silicon XRCD, ±1 standard uncertainty"),
           plt.Line2D([], [], marker="o", ls="", mfc="#ffffff", mec=MUTED, mew=2, ms=7, label="ring: not scored"),
           plt.Line2D([], [], color=MUTED, lw=2, label="calibration value and its uncertainty")]
fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.02, 0.925), ncol=2, frameon=False, fontsize=8, labelcolor=INK2, handlelength=1.6, columnspacing=1.2)
fig.text(0.02, 0.955, "PROBE-0008 · the Planck constant from Kibble balances and from counting silicon atoms", fontsize=11, weight="bold", color=INK)
fig.savefig(out, metadata={"Date": None, "Creator": "figure.py"} if out.endswith(".svg") else None)
