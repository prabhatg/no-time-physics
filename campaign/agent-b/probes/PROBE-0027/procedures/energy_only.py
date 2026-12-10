"""PROBE-0027 · the energy-only procedure.  Reads the recoil ladder and nothing else: no count, no stamp, no trip.
Usage: python3 energy_only.py <ladder.csv.gz> <out.json>
Output: cell statistics, law call with the range of the rest energy, work closure, inertia call, the ledger ratio
D(n) with its range, and an interval forecast of carried count over home count for every pair of leg momenta."""
import csv, gzip, json, math, sys
from common import DESIGN, kin, profile, ledger_ratio

ZL, ZF = DESIGN["z_limit"], DESIGN["z_family"]


def cell_stats(path):
    """Mean and standard error of the work reading per cell, from unit rows whose momentum counts close."""
    acc, flagged = {}, {"missing": 0, "not_closed": 0, "units": 0}
    for r in csv.DictReader(gzip.open(path, "rt")):
        flagged["units"] += 1; n = int(r["n"])
        if r["status"] != "ok": flagged["missing"] += 1; continue
        if int(r["carrier"]) + int(r["partner"]) + int(r["mount"]) != 0 or int(r["carrier"]) != n: flagged["not_closed"] += 1; continue
        w = DESIGN["ratchet_step"] * int(r["steps"]) + float(r["remainder"])
        a = acc.setdefault((r["state"], n, r["route"]), [0, 0.0, 0.0]); a[0] += 1; a[1] += w; a[2] += w * w
    out = {}
    for k, (cnt, s1, s2) in acc.items():
        mean = s1 / cnt; var = max(s2 / cnt - mean * mean, 0.0) * cnt / (cnt - 1)
        out[k] = dict(mean=mean, se=math.sqrt(var / cnt), n=cnt)
    return out, flagged


def analyse(cells):
    """cells: (state, n, route) -> dict(mean, se, n).  Returns the energy-only report."""
    rel = DESIGN["release"]["ladder"]; rep = {}
    K = {n: rel - cells[("g", n, "grouped")]["mean"] for n in DESIGN["rungs"]}
    seg = {n: cells[("g", n, "grouped")]["se"] for n in DESIGN["rungs"]}
    rep["reflection"] = "EVEN" if max(abs(K[n] - K[-n]) / math.hypot(seg[n], seg[-n]) for n in (1, 2, 3)) <= ZF else "NOT-EVEN"
    Kp = {n: (K[n] + K[-n]) / 2 for n in (1, 2, 3)}; seK = {n: math.hypot(seg[n], seg[-n]) / 2 for n in (1, 2, 3)}
    cmin, ci, mlo, mhi, mb = profile(Kp, seK)
    rep["law"] = "NONE" if cmin > DESIGN["chi_fit"] else "HYPERBOLIC" if (mlo and mhi) else "QUADRATIC-LIMIT" if mlo else "LINEAR-LIMIT" if mhi else "ANY"
    rep["rest_energy"] = dict(best=mb, low=mlo, high=mhi, chi2_min=cmin)
    cg, cr = cells[("g", 2, "control-grouped")], cells[("g", 2, "control-reuse")]
    zc = (cg["mean"] - cr["mean"]) / math.hypot(cg["se"], cr["se"])
    rep["work_closure"] = "CLOSED" if abs(zc) <= ZL else "NOT-CLOSED"; rep["work_closure_missing"] = cg["mean"] - cr["mean"]
    quad, mest, parts, gaps = rep["law"] == "QUADRATIC-LIMIT", {}, [], {}
    for s in "XY":
        d, worst, num, den = DESIGN["gap"][s], 0.0, 0.0, 0.0; gaps[s] = {}
        for n in (1, 2, 3):
            wg = (cells[("g", n, "grouped")]["mean"] + cells[("g", -n, "grouped")]["mean"]) / 2
            ws = (cells[(s, n, "grouped")]["mean"] + cells[(s, -n, "grouped")]["mean"]) / 2
            sem = math.sqrt(seg[n] ** 2 + seg[-n] ** 2 + cells[(s, n, "grouped")]["se"] ** 2 + cells[(s, -n, "grouped")]["se"] ** 2) / 2 / d
            meas = (d + wg - ws) / d; gaps[s][str(n)] = dict(measured=meas, se=sem)
            if quad:
                wt = (Kp[1] * n * n / sem) ** 2; num += wt * (1 - meas) / (Kp[1] * n * n); den += wt
            else:
                preds = [(2 * m + d) / (math.sqrt((m + d) ** 2 + kin(m, k1, 1)[1] ** 2 * n * n) + m + kin(m, k1, n)[0]) for _, m, k1 in ci]
                gaps[s][str(n)]["full_inertia"] = [min(preds), max(preds)]
                worst = max(worst, max(min(preds) - meas, meas - max(preds), 0.0) / sem)
        if quad: mest[s] = (num / den, 1 / math.sqrt(den), d)
        else: parts.append("FULL" if worst <= ZF else "NOT-FULL")
    if quad:
        (ix, sx, dx), (iy, sy, dy) = mest["X"], mest["Y"]
        if ix <= 3 * sx or iy <= 3 * sy: rep["inertia"] = "NO-INERTIA-SEEN"
        else:
            rep["rest_energy_from_gaps"] = dict(X=1 / ix - dx, Y=1 / iy - dy)
            rep["inertia"] = "EQUAL" if abs((1 / ix - dx) - (1 / iy - dy)) / math.hypot(sx / ix ** 2, sy / iy ** 2) <= ZL else "UNEQUAL"
    else: rep["inertia"] = "/".join(parts)
    rep["fixed_momentum_gap"] = gaps
    rep["ledger_ratio"] = {str(n): [min(ledger_ratio(m, k1, n) for _, m, k1 in ci), max(ledger_ratio(m, k1, n) for _, m, k1 in ci)] for n in (1, 2, 3)}
    fc = {}
    for no in (1, 2, 3):
        for nb in (1, 2, 3):
            fs = [(ledger_ratio(m, k1, no) + ledger_ratio(m, k1, nb)) / (1 + ledger_ratio(m, k1, no) * ledger_ratio(m, k1, nb)) for _, m, k1 in ci]
            fc["%d,%d" % (no, nb)] = [min(fs), max(fs)]
    rep["ledger_forecast"] = fc
    return rep


if __name__ == "__main__":
    cells, flagged = cell_stats(sys.argv[1]); rep = analyse(cells); rep["momentum_closure"] = flagged
    json.dump(rep, open(sys.argv[2], "w"), indent=1, sort_keys=True); print(rep["law"], rep["work_closure"], rep["inertia"])
