"""Agent B · PROBE-0003 · derived prediction inputs: PROBE-0001 quantities plus the Ramsey clock and the rate ratio.

Usage: python3 derive_hold.py RAW.json DESIGN.json OUT.json OUT_DRAWS.npz

Ramsey reading of a hold: z = (C + iS)/(C0 + iS0), C = 2 bright/(bright+dark) - 1 on the cosine quadrature,
S the same on the sine quadrature, normalised by the zero hold R0.  ramsey_phase = arg z in (-pi, pi],
ramsey_contrast = |z|.  No duration enters.

rho: through-origin least squares of arg(kappa) from the coherent-reference scans of R1..R5 on their
Ramsey phases; it is the calibrated ratio of the echo-phase rate to the Ramsey rate.
"""
import json
import sys
import numpy as np

import derive_inputs as base

REFS = ["R1", "R2", "R3", "R4", "R5"]


def ramsey_complex(r):
    c, s = r["cos"], r["sin"]
    return complex(2 * c[0] / (c[0] + c[1]) - 1, 2 * s[0] / (s[0] + s[1]) - 1)


def resample(raw, rng):
    new = base.resample(raw, rng)
    for group in ("settings", "controls"):
        for entry in new[group].values():
            for key in ("cos", "sin"):
                counts = np.asarray(entry["ramsey"][key])
                entry["ramsey"][key] = rng.multinomial(int(counts.sum()), counts / counts.sum()).tolist()
    return new


def derive(raw):
    out, response = base.derive(raw)
    z0 = ramsey_complex(raw["controls"]["R0"]["ramsey"])
    out["ramsey_zero_contrast"], out["ramsey_zero_phase"] = abs(z0), float(np.angle(z0))
    for group in ("controls", "settings"):
        for label, entry in raw[group].items():
            z = ramsey_complex(entry["ramsey"]) / z0
            out[label + ":ramsey_phase"], out[label + ":ramsey_contrast"] = float(np.angle(z)), abs(z)
    x = np.array([out[l + ":ramsey_phase"] for l in REFS])
    arg = np.array([np.angle(complex(out[l + ":kappa_re"], out[l + ":kappa_im"])) for l in REFS])
    out["rho"] = float((x * arg).sum() / (x * x).sum())
    return out, response


def main(raw_path, design_path, out_path, draws_path):
    raw, design = json.load(open(raw_path)), json.load(open(design_path))
    point, response = derive(raw)
    names = sorted(point)
    rng = np.random.Generator(np.random.PCG64(design["bootstrap"]["derive_seed"]))
    draws = np.zeros((design["bootstrap"]["replicates"], len(names)))
    responses = np.zeros((draws.shape[0], 9, 4))
    for b in range(draws.shape[0]):
        values, responses[b] = derive(resample(raw, rng))
        draws[b] = [values[n] for n in names]
    cov = np.cov(draws, rowvar=False)
    json.dump({"lane": "PROBE-0003", "agent": "B", "kind": "derived prediction inputs; simulated apparatus, no laboratory data",
               "names": names, "point": {n: point[n] for n in names},
               "standard_error": {n: float(np.sqrt(cov[i, i])) for i, n in enumerate(names)}, "covariance": cov.tolist(),
               "response_matrix_recorded_by_latent": response.tolist(), "bootstrap": design["bootstrap"]}, open(out_path, "w"), indent=1)
    np.savez_compressed(draws_path, names=np.array(names), draws=draws, response=responses)
    print("derived", len(names), "quantities; rho = %.4f +/- %.4f" % (point["rho"], np.sqrt(cov[names.index("rho"), names.index("rho")])))


if __name__ == "__main__":
    main(*sys.argv[1:5])
