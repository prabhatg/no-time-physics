#!/usr/bin/env python3
"""PROBE-0032 · scorer (freeze candidate).  Usage: python3 score.py design.json readings.json score.json
readings: {"s_ln_U": x, "lab": {nuclide: [{"label", "ln_rho", "s"}]},
           "rows": [{"id", "nuclide", "interaction", "object", "epoch", "environment", "role",
                     "closure": {"cls": "C0"|"C1", "lo": a, "hi": b}, "measurements": [{"label", "lnR", "s"}]}]}
A measurement or laboratory value whose uncertainty is null is dropped and listed.  Standard library only."""
import itertools, json, math, statistics, sys


def state(zs, L):
    if not zs: return "unscoreable"
    if all(abs(z) <= L for z in zs): return "inside"
    if all(z > L for z in zs) or all(z < -L for z in zs): return "outside"
    return "model-unresolved"


def variants(row):
    c = row.get("closure") or {"cls": "C0"}
    ends = [0.0] if c.get("cls") == "C0" else sorted({float(c["lo"]), float(c["hi"])})
    return [(m["lnR"] + e, m["s"], m["label"]) for m in row["measurements"] if m.get("s") is not None and m.get("lnR") is not None for e in ends]


def score(design, data):
    mn = design["minimum"]; sU = data.get("s_ln_U") or 0.0
    lab = {k: [v for v in vs if v.get("s") is not None] for k, vs in data["lab"].items()}
    prim = [r for r in data["rows"] if r["role"] == "primary"]
    K = sum(1 for r in prim if variants(r) and lab.get(r["nuclide"])) + sum(1 for a, b in itertools.combinations(prim, 2) if a["nuclide"] == b["nuclide"] and a["object"] != b["object"] and variants(a) and variants(b))
    L = statistics.NormalDist().inv_cdf(1 - design["family_wise_alpha"] / (2 * max(K, 1)))
    out = {"limit": L, "comparisons": K, "rows": {}, "pairs": [], "dropped": []}
    for k, vs in data["lab"].items():
        out["dropped"] += ["lab %s %s" % (k, v["label"]) for v in vs if v.get("s") is None]
    for r in data["rows"]:
        out["dropped"] += ["row %s %s" % (r["id"], m["label"]) for m in r["measurements"] if m.get("s") is None or m.get("lnR") is None]
        V = variants(r); zs = [(y - l["ln_rho"]) / math.sqrt(s * s + l["s"] ** 2 + sU * sU) for y, s, _ in V for l in lab.get(r["nuclide"], [])]
        ys = [y - l["ln_rho"] for y, s, _ in V for l in lab.get(r["nuclide"], [])]
        out["rows"][r["id"]] = dict(nuclide=r["nuclide"], interaction=r["interaction"], object=r["object"], epoch=r["epoch"], environment=r["environment"], role=r["role"],
                                    identity=state(zs, L), n_variants=len(zs), z_range=[min(zs), max(zs)] if zs else None, f_range=[min(ys), max(ys)] if ys else None, transfer_scoreable=bool(V))
    for a, b in itertools.combinations(prim, 2):
        if a["nuclide"] != b["nuclide"] or a["object"] == b["object"]: continue
        zs = [(ya - yb) / math.sqrt(sa * sa + sb * sb) for ya, sa, _ in variants(a) for yb, sb, _ in variants(b)]
        out["pairs"].append(dict(nuclide=a["nuclide"], a=a["id"], b=b["id"], state=state(zs, L), z_range=[min(zs), max(zs)] if zs else None,
                                 spans_epochs=a["epoch"] != b["epoch"], spans_environments=a["environment"] != b["environment"]))
    R = out["rows"]; scored = [k for k, v in R.items() if v["role"] == "primary" and v["identity"] != "unscoreable"]
    out["identity_rows_scoreable"] = sorted(scored); out["interaction_classes"] = sorted({R[k]["interaction"] for k in scored}); out["epoch_classes"] = sorted({R[k]["epoch"] for k in scored})
    P = [p for p in out["pairs"] if p["state"] != "unscoreable"]; out["cross_epoch_pairs_scoreable"] = sum(p["spans_epochs"] for p in P); out["cross_environment_pairs_scoreable"] = sum(p["spans_environments"] for p in P)
    out["transfer_outside"] = [p for p in P if p["state"] == "outside"]; out["transfer_unresolved"] = [(p["a"], p["b"]) for p in P if p["state"] == "model-unresolved"]
    out["identity_outside"] = sorted(k for k in scored if R[k]["identity"] == "outside"); out["identity_unresolved"] = sorted(k for k in scored if R[k]["identity"] == "model-unresolved")
    if len(scored) < mn["identity_rows"] or len(out["interaction_classes"]) < mn["interaction_classes"] or len(out["epoch_classes"]) < mn["epoch_classes"] or out["cross_epoch_pairs_scoreable"] < mn["cross_epoch_pairs"]:
        v = "UNRESOLVED-INCOMPLETE: %d identity rows in %d interaction and %d epoch classes; %d cross-epoch pairs" % (len(scored), len(out["interaction_classes"]), len(out["epoch_classes"]), out["cross_epoch_pairs_scoreable"])
    elif out["transfer_outside"]:
        t = out["transfer_outside"]; v = "FAIL-TRANSFER: %d pairs of objects robustly apart (%d span epochs, %d span environments)" % (len(t), sum(p["spans_epochs"] for p in t), sum(p["spans_environments"] for p in t))
    elif out["identity_outside"]:
        v = "FAIL-IDENTITY: %d rows robustly outside against every laboratory variant, transfer intact" % len(out["identity_outside"])
    elif out["transfer_unresolved"] or out["identity_unresolved"]:
        v = "UNRESOLVED-MODEL: %d transfer pairs and %d identity rows with variants on both sides" % (len(out["transfer_unresolved"]), len(out["identity_unresolved"]))
    else:
        nn = sorted({R[k]["nuclide"] for k in scored}); v = "PASS: identity scored for %d of %d nuclides; %d cross-epoch and %d cross-environment pairs" % (len(nn), len({r["nuclide"] for r in prim}), out["cross_epoch_pairs_scoreable"], out["cross_environment_pairs_scoreable"])
    out["verdict"] = v; return out


if __name__ == "__main__":
    o = score(json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))); json.dump(o, open(sys.argv[3], "w"), indent=1, sort_keys=True); print(o["verdict"])
