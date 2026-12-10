"""Agent B · PROBE-0019 · planning figure.  Usage: python3 figure.py settings.json planning.json figure.svg"""
import json, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

matplotlib.rcParams.update({"svg.fonttype": "none", "svg.hashsalt": "PROBE-0019", "font.family": "DejaVu Sans", "font.size": 9})
s, p = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
BLUE, GREY, INK = "#257de0", "#8c8c8c", "#222222"
per_m, f = p["fractional_shift_per_metre"], p["sigma_C_over_u"]
fig, ax = plt.subplots(figsize=(7.2, 4.6))
hs = [0.2, 5000]
SUP = {"3.0e-18": "3.0 × 10⁻¹⁸", "4.3e-18": "4.3 × 10⁻¹⁸", "1.5e-17": "1.5 × 10⁻¹⁷"}
VA = {"3.0e-18": "top", "4.3e-18": "bottom", "1.5e-17": "center"}
for (label, case), lw in zip(s["ratio_uncertainty_per_station"].items(), (2.2, 1.6, 1.0)):
    u = case["value"]
    ax.plot(hs, [u * f / (per_m * h) for h in hs], color=BLUE, lw=lw, solid_capstyle="round")
    ax.text(5500, u * f / (per_m * 5000), SUP[label], color=INK, va=VA[label], fontsize=8)
    for st in p["stations"].values():
        ax.plot([st["height_difference_m"]], [st["cases"][label]["sigma_species_difference"]], "o", color=BLUE, ms=5, mec="white", mew=1)
ax.text(5500, 1.6e-4, "ratio uncertainty\nper visit", color=INK, va="bottom", fontsize=8)
SHORT = {"tower, 452.6 m": "tower, 452.6 m", "underground or hill site, 1000 m": "hill site, 1000 m", "mountain summit, 2650 m": "summit, 2650 m"}
for name, st in p["stations"].items():
    ax.axvline(st["height_difference_m"], color=GREY, lw=0.6, zorder=0)
    ax.text(st["height_difference_m"] * 0.88, 0.3, SHORT[name], color=INK, ha="right", va="top", fontsize=8, rotation=90)
ax.axvline(0.33, color=GREY, lw=0.6, zorder=0)
ax.text(0.36, 2.2e-6, "33 cm lift (B180)", color=INK, ha="left", va="bottom", fontsize=8, rotation=90)
r = s["references_on_main"]
for y, text in ((r["aluminium_response_B180"]["u"], "on main: aluminium ion raised 33 cm (B180); a half response is still allowed"),
                (r["same_species_tower_T596"]["u"], "on main: one species on the tower (T596)"),
                (r["annual_calibration_PROBE_0017"]["u"], "annual test, calibration pair: potential-coupled differences only")):
    ax.axhline(y, color=GREY, lw=0.9, ls=(0, (4, 3)), zorder=0)
    ax.text(0.45, y * 1.25, text, color=INK, fontsize=8, va="bottom")
ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlim(0.2, 5000); ax.set_ylim(3e-7, 3)
ax.set_xlabel("height difference between the two stations (m)")
ax.set_ylabel("standard uncertainty of the species difference k(A) − k(B)")
ax.set_title("PROBE-0019 planning: what a down–up–down visit of two unlike clocks would resolve", loc="left", fontsize=10, color=INK)
for side in ("top", "right"):
    ax.spines[side].set_visible(False)
ax.grid(True, which="major", color="#e6e6e6", lw=0.5)
fig.subplots_adjust(left=0.1, right=0.84, top=0.92, bottom=0.12)
fig.savefig(sys.argv[3], metadata={"Date": None})
