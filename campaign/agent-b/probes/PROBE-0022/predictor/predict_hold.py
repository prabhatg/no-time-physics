"""Agent B · PROBE-0003 · sealed forecast from public prediction inputs only.

Usage: python3 predict_hold.py DERIVED.json DRAWS.npz RAW.json OUT.json

The propagation is PROBE-0001's (predict_base.py, unchanged copy).  The marker is shuttered, so the
overlap of a hold is a pure phase read from the Ramsey clock:
  candidate                 kappa = exp(i rho phi_R)
  R1_contact_only           kappa = 1            (no evolution between contacts)
  R2_real_part_dephasing    kappa real and non-increasing in |phi_R|: it interpolates Re kappa of the reference
                            holds exactly, continues their last slope beyond them and never goes below zero
  R3_sign_blind             kappa = exp(i rho |phi_R|)
Reference-hold forecasts (public outcomes) are written for every model so that "fits the calibration"
can be checked.  linear_map gives, per blinded hold, the affine dependence of (dark, dark_quadrature)
on (Re kappa, Im kappa) under the candidate propagation, for reading the echo phase back from the ports.
"""
import json
import sys
import numpy as np

import predict_base as pb

MODELS = ("candidate", "R1_contact_only", "R2_real_part_dephasing", "R3_sign_blind")
REFS = ("R1", "R2", "R3", "R4", "R5")


def kappa(model, values, label):
    phi = values[label + ":ramsey_phase"]
    if model == "candidate":
        return np.exp(1j * values["rho"] * phi)
    if model == "R1_contact_only":
        return 1.0 + 0j
    if model == "R2_real_part_dephasing":
        x = np.array([0.0] + [values[r + ":ramsey_phase"] for r in REFS])
        y = np.array([1.0] + [values[r + ":kappa_re"] for r in REFS])
        order = np.argsort(x)
        x, y = x[order], np.clip(np.minimum.accumulate(y[order]), 0.0, 1.0)
        a = abs(phi)
        if a <= x[-1]:
            return complex(np.interp(a, x, y))
        return complex(max(0.0, y[-1] + (y[-1] - y[-2]) / (x[-1] - x[-2]) * (a - x[-1])))
    return np.exp(1j * values["rho"] * abs(phi))


def four(values, entry, label, k):
    f0 = np.array(entry["holdout_switch_counts"], dtype=float)
    fq = np.array(entry["quadrature_switch_counts"], dtype=float)
    echo = pb.observables(pb.latent(values, label, k, f0 / f0.sum()))
    quad = pb.observables(pb.latent(values, label, k, fq / fq.sum(), offset=np.pi / 2))
    return np.append(echo, quad[0])


def block(model, group, labels, point, draws, names, raw):
    index = {n: i for i, n in enumerate(names)}
    centre = np.concatenate([four(point, raw[group][lab], lab, kappa(model, point, lab)) for lab in labels])
    sims = np.zeros((draws.shape[0], centre.size))
    for b in range(draws.shape[0]):
        values = {n: draws[b, i] for n, i in index.items()}
        sims[b] = np.concatenate([four(values, raw[group][lab], lab, kappa(model, values, lab)) for lab in labels])
    cov = np.cov(sims, rowvar=False)
    echo = [4 * i + j for i in range(len(labels)) for j in (0, 1)]
    quad = [4 * i + 3 for i in range(len(labels))]
    out = {"settings": {}, "covariance": {"order": [l + ":" + o for l in labels for o in ("dark", "one_recoil")], "matrix": cov[np.ix_(echo, echo)].tolist()},
           "covariance_quadrature": {"order": [l + ":dark_quadrature" for l in labels], "matrix": cov[np.ix_(quad, quad)].tolist()}}
    for i, lab in enumerate(labels):
        m, se = centre[4 * i:4 * i + 4], np.sqrt(np.diag(cov)[4 * i:4 * i + 4])
        out["settings"][lab] = {"dark": float(m[0]), "one_recoil": float(m[1]), "dark_and_one": float(m[2]), "dark_quadrature": float(m[3]), "se": se.tolist()}
    return out


def main(derived_path, draws_path, raw_path, out_path):
    derived, raw, npz = json.load(open(derived_path)), json.load(open(raw_path)), np.load(draws_path)
    names = [str(n) for n in npz["names"]]
    point = derived["point"]
    holds, refs = sorted(raw["settings"]), ["R1", "R2", "R3", "R4", "R5"]
    result = {"lane": "PROBE-0003", "agent": "B", "kind": "sealed forecast; inputs are public prediction inputs only", "models": {}, "reference": {}, "linear_map": {},
              "echo_phase_forecast": {lab: float(point["rho"] * point[lab + ":ramsey_phase"]) for lab in holds}}
    for model in MODELS:
        result["models"][model] = dict(model=model, **block(model, "settings", holds, point, npz["draws"], names, raw))
        result["reference"][model] = dict(model=model, **block(model, "controls", refs, point, npz["draws"], names, raw))
    for lab in holds:
        base = four(point, raw["settings"][lab], lab, 0j)
        re = four(point, raw["settings"][lab], lab, 1 + 0j) - base
        im = four(point, raw["settings"][lab], lab, 1j) - base
        result["linear_map"][lab] = {"dark": [float(base[0]), float(re[0]), float(im[0])], "dark_quadrature": [float(base[3]), float(re[3]), float(im[3])]}
    json.dump(result, open(out_path, "w"), indent=1)
    print("forecast written for", len(holds), "blinded holds and", len(MODELS), "models")


if __name__ == "__main__":
    main(*sys.argv[1:5])
