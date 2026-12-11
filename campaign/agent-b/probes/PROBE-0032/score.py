#!/usr/bin/env python3
"""PROBE-0032 · scorer (freeze candidate 2).  Usage: python3 score.py design.json readings.json score.json
readings: {"s_ln_U": x, "lab": {nuclide: [{"label", "ln_rho", "s"}]},
           "rows": [{"id", "nuclide", "interaction", "object", "epoch", "environment", "role", "laboratory" (label, reporting only),
                     "no_common_uranium_term": true for rows whose reference is one of their own two systems,
                     "closure": {"cls": "C0"} | {"cls": "C1", "lo": a, "hi": b}   (lnR units),
                     "measurements": [{"label", "lnR", "s"}]}],
           "pairs_apart": [[row id, row id], ...], "pair_correlation": {"idA|idB": {"lo": r, "hi": r}}}   (r is clipped to +-0.99)
A measurement or laboratory value whose uncertainty is null is dropped and listed.  Standard library only."""
import itertools, json, math, statistics, sys


def state(zs, L0, LF):
    if not zs: return "unscoreable"
    if all(abs(z) <= L0 for z in zs): return "inside"
    for sign in (1, -1):
        if all(sign * z > LF for z in zs): return "outside"
        if all(sign * z > L0 for z in zs): return "suggestive"
    return "model-unresolved"


def variants(row):
    c = row.get("closure") or {"cls": "C0"}
    ends = [0.0] if c.get("cls") == "C0" else sorted({float(c["lo"]), float(c["hi"])})
    return [(m["lnR"] + e, m["s"]) for m in row["measurements"] if m.get("s") is not None and m.get("lnR") is not None for e in ends]


def score(design, data):
    mn = design["minimum"]; L0 = design["local_limit"]; sU = data.get("s_ln_U") or 0.0
    lab_all = data["lab"]; lab = {k: [v for v in vs if v.get("s") is not None] for k, vs in lab_all.items()}
    prim = [r for r in data["rows"] if r["role"] == "primary"]
    apart = {frozenset(p) for p in data.get("pairs_apart", [])}; corr = data.get("pair_correlation", {})
    pairs = [(a, b) for a, b in itertools.combinations(prim, 2) if a["nuclide"] == b["nuclide"] and a["object"] != b["object"] and frozenset((a["id"], b["id"])) not in apart]
    K = sum(1 for r in prim if lab_all.get(r["nuclide"])) + len(pairs)          # structural: no value enters
    LF = statistics.NormalDist().inv_cdf(1 - design["family_wise_alpha"] / (2 * max(K, 1)))
    out = {"local_limit": L0, "family_limit": LF, "K": K, "rows": {}, "pairs": [], "dropped": [], "composites": [r["id"] for r in data["rows"] if r["role"] == "composite"]}
    for k, vs in lab_all.items(): out["dropped"] += ["lab %s %s" % (k, v["label"]) for v in vs if v.get("s") is None]
    for r in data["rows"]:
        out["dropped"] += ["row %s %s" % (r["id"], m["label"]) for m in r["measurements"] if m.get("s") is None or m.get("lnR") is None]
        V = variants(r); L = lab.get(r["nuclide"], [])
        su = 0.0 if r.get("no_common_uranium_term") else sU
        zs = [(y - l["ln_rho"]) / math.sqrt(s * s + l["s"] ** 2 + su * su) for y, s in V for l in L]; ys = [y - l["ln_rho"] for y, s in V for l in L]
        out["rows"][r["id"]] = dict(nuclide=r["nuclide"], interaction=r["interaction"], object=r["object"], epoch=r["epoch"], environment=r["environment"], role=r["role"],
                                    identity=state(zs, L0, LF), n_variants=len(zs), z_range=[min(zs), max(zs)] if zs else None, f_range=[min(ys), max(ys)] if ys else None)
    for a, b in pairs:
        c = corr.get("%s|%s" % (a["id"], b["id"])) or corr.get("%s|%s" % (b["id"], a["id"])) or {"lo": 0.0, "hi": 0.0}
        zs = [(ya - yb) / math.sqrt(max(sa * sa + sb * sb - 2 * r * sa * sb, 1e-300)) for ya, sa in variants(a) for yb, sb in variants(b) for r in sorted({max(-0.99, min(0.99, c["lo"])), max(-0.99, min(0.99, c["hi"]))})]
        out["pairs"].append(dict(nuclide=a["nuclide"], a=a["id"], b=b["id"], state=state(zs, L0, LF), z_range=[min(zs), max(zs)] if zs else None,
                                 spans_epochs=a["epoch"] != b["epoch"], spans_environments=a["environment"] != b["environment"], laboratories=[a.get("laboratory"), b.get("laboratory")]))
    R = out["rows"]; scored = sorted(k for k, v in R.items() if v["role"] == "primary" and v["identity"] != "unscoreable"); P = [p for p in out["pairs"] if p["state"] != "unscoreable"]
    out["identity_rows_scoreable"] = scored; out["interaction_classes"] = sorted({R[k]["interaction"] for k in scored}); out["epoch_classes"] = sorted({R[k]["epoch"] for k in scored})
    out["cross_epoch_pairs_scoreable"] = sum(p["spans_epochs"] for p in P); out["cross_environment_pairs_scoreable"] = sum(p["spans_environments"] for p in P)
    for st in ("outside", "suggestive", "model-unresolved"):
        out["transfer_" + st] = [[p["a"], p["b"], p["spans_epochs"], p["spans_environments"]] for p in P if p["state"] == st]; out["identity_" + st] = [k for k in scored if R[k]["identity"] == st]
    t = out["transfer_outside"]
    if len(scored) < mn["identity_rows"] or len(out["interaction_classes"]) < mn["interaction_classes"] or len(out["epoch_classes"]) < mn["epoch_classes"] or out["cross_epoch_pairs_scoreable"] < mn["cross_epoch_pairs"]:
        v = "UNRESOLVED-INCOMPLETE: %d identity rows in %d interaction and %d epoch classes; %d cross-epoch pairs" % (len(scored), len(out["interaction_classes"]), len(out["epoch_classes"]), out["cross_epoch_pairs_scoreable"])
    elif t:
        labs = [set(x for x in p["laboratories"] if x) for p in out["pairs"] if p["state"] == "outside"]; common = sorted(set.intersection(*labs)) if labs and all(labs) else []
        out["laboratory_in_every_outside_contrast"] = common
        v = "FAIL-TRANSFER: %d contrasts outside (%d span epochs, %d span environments)%s" % (len(t), sum(p[2] for p in t), sum(p[3] for p in t), "; every one touches an object measured by %s, so a calibration error of that laboratory is not excluded" % " or ".join(common) if common else "")
    elif out["identity_outside"]: v = "FAIL-IDENTITY: %d rows outside against every laboratory variant; no transfer contrast outside" % len(out["identity_outside"])
    elif out["transfer_suggestive"] or out["identity_suggestive"]: v = "UNRESOLVED-SUGGESTIVE: %d transfer contrasts and %d identity rows beyond the local limit, short of the family limit" % (len(out["transfer_suggestive"]), len(out["identity_suggestive"]))
    elif out["transfer_model-unresolved"] or out["identity_model-unresolved"]: v = "UNRESOLVED-MODEL: %d transfer contrasts and %d identity rows with variants on both sides of the local limit" % (len(out["transfer_model-unresolved"]), len(out["identity_model-unresolved"]))
    else:
        nn = {R[k]["nuclide"] for k in scored}; v = "PASS: identity scored for %d of %d nuclides; %d cross-epoch and %d cross-environment contrasts" % (len(nn), len({r["nuclide"] for r in prim}), out["cross_epoch_pairs_scoreable"], out["cross_environment_pairs_scoreable"])
    out["verdict"] = v; return out


if __name__ == "__main__":
    o = score(json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))); json.dump(o, open(sys.argv[3], "w"), indent=1, sort_keys=True); print(o["verdict"])
