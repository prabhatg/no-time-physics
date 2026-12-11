"""PROBE-0031 · the scorer.  Standard library only.  To be frozen before any reading is transcribed.
Usage: python3 score.py <design.json> <readings.json> <score.json>

One reading is one unstable state with two separately measured numbers:
    W  total full width at half maximum of the single state, in cycles per second (frequency scale only)
    T  population mean lifetime, in seconds
The product p = 2 pi W T is a pure number.  Claim: p = 1 for an isolated, lifetime-limited transition.
A reading may also be of kind "energy": a width G in electronvolts whose energy scale was calibrated independently of
any frequency, with p = G T / hbar.  Energy rows are scored and reported apart; they are the only rows in which the
quantum of action appears.  Control rows are states for which standard physics expects p different from 1."""
import json, math, sys
HBAR_EV_S = 6.582119569e-16


def product(r):
    if r.get("W_hz") is None and r.get("G_ev") is None or r.get("T_s") is None: return None, None
    if r.get("kind") == "energy":
        p = r["G_ev"] * r["T_s"] / HBAR_EV_S; rw = (r.get("sigma_G_ev") or 0.0) / r["G_ev"] if r.get("sigma_G_ev") is not None else None
    else:
        p = 2.0 * math.pi * r["W_hz"] * r["T_s"]; rw = r["sigma_W_hz"] / r["W_hz"] if r.get("sigma_W_hz") is not None else None
    rt = r["sigma_T_s"] / r["T_s"] if r.get("sigma_T_s") is not None else None
    if rw is None or rt is None: return p, None
    return p, p * math.sqrt(rw * rw + rt * rt + r.get("shared_fraction", 0.0) ** 2)


def wmean(rows):
    w = [1.0 / (r["sigma"] ** 2) for r in rows]; m = sum(wi * r["p"] for wi, r in zip(w, rows)) / sum(w)
    chi2 = sum(((r["p"] - m) / r["sigma"]) ** 2 for r in rows)
    return dict(p=m, sigma=1.0 / math.sqrt(sum(w)), chi2=chi2, dof=len(rows) - 1)


def score(design, readings):
    L = design["limit"]; out = dict(limit=L, readings={}, registered=len(readings))
    rows = []
    for r in readings:
        p, s = product(r); role = r.get("role", "primary")
        e = dict(sector=r["sector"], role=role, kind=r.get("kind", "frequency"), p=p, sigma=s, scoreable=p is not None and s is not None and s > 0)
        if e["scoreable"]:
            e["z"] = (p - 1.0) / s; e["beyond_below"] = e["z"] < -L; e["beyond_above"] = e["z"] > L
            e["could_flag_p_equal_2"] = (2.0 - 1.0) / (2.0 * s / p) > L
        out["readings"][r["id"]] = e; rows.append(dict(e, id=r["id"]))
    prim = [r for r in rows if r["role"] == "primary" and r["kind"] == "frequency"]
    ok = [r for r in prim if r["scoreable"]]; sectors = sorted({r["sector"] for r in ok})
    below = [r["id"] for r in ok if r["beyond_below"]]; above = [r["id"] for r in ok if r["beyond_above"]]
    sens = sorted({r["sector"] for r in ok if r["could_flag_p_equal_2"]})
    if len(ok) < design["minimum_scoreable_primary_states"] or len(sectors) < design["minimum_sectors"]:
        verdict = "UNRESOLVED-INCOMPLETE: %d scoreable primary states in %d sectors" % (len(ok), len(sectors))
    elif below: verdict = "FAIL-BELOW: %d of %d primary states narrower than their lifetime allows" % (len(below), len(ok))
    elif above: verdict = "FAIL-ABOVE: %d of %d admitted primary states wider than their lifetime allows" % (len(above), len(ok))
    elif len(sens) < 2: verdict = "UNRESOLVED-INSENSITIVE: states able to flag a product of 2 come from %d sectors" % len(sens)
    else: verdict = "PASS: none of %d scoreable primary states beyond the limit" % len(ok)
    out.update(verdict=verdict, primary_registered=len(prim), primary_scoreable=len(ok), unscoreable=[r["id"] for r in prim if not r["scoreable"]], sectors=sectors,
               sectors_able_to_flag_2=sens, beyond_below=below, beyond_above=above)
    if len(ok) >= 2:
        out["common"] = wmean(ok); out["by_sector"] = {s: wmean([r for r in ok if r["sector"] == s]) for s in sectors if sum(r["sector"] == s for r in ok) >= 1}
        c = out["common"]; out["too_consistent"] = c["dof"] >= 3 and c["chi2"] < design["too_consistent_chi2_per_dof"] * c["dof"]
    out["controls"] = {r["id"]: dict(p=r["p"], z=r.get("z"), flagged=bool(r.get("beyond_above") or r.get("beyond_below"))) for r in rows if r["role"] == "control"}
    out["energy_rows"] = {r["id"]: dict(p=r["p"], sigma=r["sigma"], z=r.get("z")) for r in rows if r["kind"] == "energy"}
    S = {}
    for sec in sectors:
        rest = [x for x in readings if x["sector"] != sec]
        if rest: S[sec] = score(dict(design, _nested=True), rest)["verdict"] if not design.get("_nested") else None
    out["leave_one_sector_out"] = S
    return out


if __name__ == "__main__":
    d = json.load(open(sys.argv[1])); r = json.load(open(sys.argv[2]))["readings"]
    o = score(d, r); json.dump(o, open(sys.argv[3], "w"), indent=1, sort_keys=True); print(o["verdict"]); print("common:", o.get("common"))
