"""Agent B · PROBE-0027 · figure.svg from the opened reports, the reunion record and the score.

Usage: python3 figure.py [out.svg]     (run from this directory)

Left: measured count stretch on grouped routes against the ledger ratio read from energy records, one point per
number of quanta, with the bridge (stretch = ledger ratio) and the sealed exponent.  Middle: the reunion ratio of
every returned clock-trip without a late change, by route, against the range the energy records alone would have
forecast had that forecast been due.  Right: error of the count forecast on all 80 clock-trips, with the tolerance.
"""
import csv, json, math, sys
import matplotlib

matplotlib.use("Agg")
matplotlib.rcParams.update({"svg.fonttype": "none", "font.family": "DejaVu Sans", "font.size": 9, "svg.hashsalt": "probe-0027"})
import matplotlib.pyplot as plt

INK, INK2, GRID, BLUE, ORANGE, BAND = "#191919", "#666666", "#e7e7e7", "#257de0", "#f47230", "#8f8f8f"
out = sys.argv[1] if len(sys.argv) > 1 else "figure.svg"
energy = json.load(open("forecasts/agent-b/energy.json"))
count = json.load(open("forecasts/agent-b/count.json"))
score = json.load(open("score.json"))
hidden = json.load(open("reveal/hidden.json"))
design = json.load(open("design.json"))
TOL = design["tol_count"]
reunion = {(int(r["trip"]), r["species"]): r for r in csv.DictReader(open("reveal/reunion.csv"))}

fig, axes = plt.subplots(1, 3, figsize=(12.6, 4.8), gridspec_kw={"left": 0.065, "right": 0.985, "top": 0.70, "bottom": 0.13, "wspace": 0.3})
for ax in axes:
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(INK2)
    ax.tick_params(colors=INK2, labelsize=8)
    ax.grid(True, color=GRID, lw=0.8)
    ax.set_axisbelow(True)

# left: count stretch against ledger ratio
ax = axes[0]
xs = [1.05 + 0.01 * i for i in range(82)]
ax.plot(xs, xs, color=INK2, lw=1.2, ls=(0, (4, 3)))
ax.plot(xs, [x ** hidden["lam"] for x in xs], color=ORANGE, lw=1.2)
for n in ("1", "2", "3"):
    lo, hi = energy["ledger_ratio"][n]
    ks = [t[s]["a_out"] for t in count["trips"] if not t["split"] and t["n_out"] == int(n) for s in "XY"]
    k = sum(ks) / len(ks)
    ax.plot([lo, hi], [k, k], color=BLUE, lw=2, solid_capstyle="round")
    ax.plot([(lo + hi) / 2], [k], "o", ms=8, mfc=BLUE, mec="#ffffff", mew=1.5)
    ax.annotate("%s quant%s\n%.4f" % (n, "um" if n == "1" else "a", k), ((lo + hi) / 2, k), xytext=(-9, 5), textcoords="offset points", ha="right", va="bottom", fontsize=8, color=INK)
ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xticks([1.2, 1.4, 1.6, 1.8]); ax.set_yticks([1.2, 1.4, 1.6, 1.8, 2.0, 2.2])
ax.set_xticks([], minor=True); ax.set_yticks([], minor=True)
ax.xaxis.set_major_formatter(matplotlib.ticker.FormatStrFormatter("%.1f")); ax.yaxis.set_major_formatter(matplotlib.ticker.FormatStrFormatter("%.1f"))
ax.set_xlim(1.05, 1.86); ax.set_ylim(1.05, 2.3)
ax.text(1.84, 1.46, "bridge:\nstretch = ledger ratio", fontsize=8, color=INK2, ha="right", va="top")
ax.text(1.50, 1.92, "sealed world:\nexponent %.1f" % hidden["lam"], fontsize=8, color=INK, ha="right", va="bottom")
ax.set_xlabel("ledger ratio from energy records (range)", color=INK2, fontsize=8.5)
ax.set_ylabel("count stretch measured on grouped routes", color=INK2, fontsize=8.5)
ax.set_title("Counts stretch more than the ledger says", fontsize=9.5, color=INK, loc="left", pad=36)

# middle: reunion ratio by route against the ledger range
ax = axes[1]
routes = sorted(energy["ledger_forecast"], key=lambda r: -sum(energy["ledger_forecast"][r]))
meta = {t["trip"]: t for t in count["trips"]}
for i, r in enumerate(routes):
    lo, hi = energy["ledger_forecast"][r]
    ax.plot([i, i], [lo, hi], color=BAND, lw=11, solid_capstyle="butt")
    ys = [float(u["carried"]) / float(u["home"]) for (trip, s), u in sorted(reunion.items())
          if "%d,%d" % (meta[trip]["n_out"], meta[trip]["n_back"]) == r and u["returned"] == "1" and not (float(u["late"]) > 0 and s == "Y")]
    ax.plot([i] * len(ys), ys, "o", ms=6, mfc=BLUE, mec="#ffffff", mew=1.0)
ax.set_xticks(range(len(routes))); ax.set_xticklabels([r.replace(",", "·") for r in routes])
ax.set_xlim(-0.6, len(routes) - 0.4); ax.set_ylim(0.75, 1.0)
ax.set_xlabel("route: quanta out · quanta back", color=INK2, fontsize=8.5)
ax.set_ylabel("carried count / home count at reunion", color=INK2, fontsize=8.5)
ax.plot([], [], color=BAND, lw=7, label="range from energy records alone")
ax.plot([], [], "o", ms=6, mfc=BLUE, mec="#ffffff", label="reunion, trips without a late change")
ax.legend(loc="lower left", bbox_to_anchor=(-0.02, 1.0), frameon=False, fontsize=8, handlelength=1.4, borderaxespad=0.2, labelspacing=0.3)
ax.set_title("The ledger forecast would have missed; it was withheld", fontsize=9.5, color=INK, loc="left", pad=36)

# right: error of the count forecast on all 80 clock-trips
ax = axes[2]
ok_x, ok_y, late_x, late_y = [], [], [], []
for t in count["trips"]:
    for j, s in enumerate("XY"):
        u = reunion[(t["trip"], s)]
        if u["returned"] != "1" or t[s].get("forecast") is None:
            continue
        err = max(abs(t[s]["forecast"] / (float(u["carried"]) / float(u["home"])) - 1), 1e-8)
        late = float(u["late"]) > 0 and s == "Y"
        (late_x if late else ok_x).append(t["trip"] + (0.2 if j else -0.2)); (late_y if late else ok_y).append(err)
ax.axhline(TOL, color=INK, lw=1.0, ls=(0, (4, 3)))
ax.plot(ok_x, ok_y, "o", ms=5.5, mfc=BLUE, mec="#ffffff", mew=0.8, label="no late change: %d, all inside" % len(ok_y))
ax.plot(late_x, late_y, "s", ms=6, mfc=ORANGE, mec="#ffffff", mew=0.8, label="sealed late change, species Y: %d, all outside" % len(late_y))
ax.set_yscale("log"); ax.set_ylim(5e-9, 3e-2); ax.set_xlim(-1.5, 40.5)
ax.text(40.3, TOL * 1.25, "tolerance 5 × 10⁻⁴", fontsize=8, color=INK, ha="right", va="bottom")
ax.set_xlabel("trip (two clocks each)", color=INK2, fontsize=8.5)
ax.set_ylabel("|count forecast / reunion ratio − 1|, floor 10⁻⁸", color=INK2, fontsize=8.5)
ax.legend(loc="lower left", bbox_to_anchor=(-0.02, 1.0), frameon=False, fontsize=8, handletextpad=0.3, borderaxespad=0.2, labelspacing=0.3)
ax.set_title("Count forecast at reunion, all 80 clock-trips", fontsize=9.5, color=INK, loc="left", pad=36)

f = score["forecast_checks"]
fig.text(0.065, 0.965, "PROBE-0027 · verdict %s · 13 of 13 calls right · bridge called FAILS on all four routes and species, and it fails in the sealed world" % score["verdict"],
         fontsize=11, color=INK, weight="bold", va="top")
fig.text(0.065, 0.918, "One sealed world: hyperbolic ladder, rest energy %g, count rapidity %.1f times ledger rapidity, split-route stretch %.2f, late change %.1f%% for species Y on %d trips."
         % (hidden["m0"], hidden["lam"], hidden["g_split"], 100 * hidden["late"], f["late_trips"]), fontsize=8, color=INK2, va="top")
fig.text(0.065, 0.884, "Not shown by this draw: the bridge holding. No trip was eligible for the ledger forecast (%d of %d). No store, reduced inertia, pause or missing record occurred."
         % (f["ledger_due"], f["issued"]), fontsize=8, color=INK2, va="top")
fig.savefig(out, metadata={"Date": None})
