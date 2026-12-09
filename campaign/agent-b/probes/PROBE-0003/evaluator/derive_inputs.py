"""Agent B · PROBE-0001 · derive calibrated prediction inputs from raw issued counts.

Usage: python3 derive_inputs.py RAW.json DESIGN.json OUT.json OUT_DRAWS.npz

Point estimates come from the raw counts.  Joint uncertainty comes from a parametric
bootstrap that redraws EVERY count table (commissioning included, so the shared reader
calibration correlates all derived quantities) and repeats the derivation.  No holdout
outcome of a blinded setting is read: the raw file does not contain any.
"""
import copy
import json
import sys
import numpy as np

import instrument as ins


def resample(raw, rng):
    new = copy.deepcopy(raw)
    for phase in new["commissioning"].values():
        phase["counts"] = ins.resample_counts(phase["counts"], rng).tolist()
    prep = new["preparation"]
    for name in ("bisector", "antiparallel", "aligned"):
        issued = prep[name]["issued_by_switch"]
        prep[name]["down_by_switch"] = [int(rng.binomial(n, d / n)) for d, n in zip(prep[name]["down_by_switch"], issued)]
    prep["bare_source_counts_by_switch"] = ins.resample_counts(prep["bare_source_counts_by_switch"], rng).tolist()
    for contact in new["contact_calibration"].values():
        for kind in contact:
            contact[kind] = ins.resample_counts(contact[kind], rng).tolist()
    for group in ("settings", "controls"):
        for entry in new[group].values():
            for kind in entry["monitor"]:
                entry["monitor"][kind] = ins.resample_counts(entry["monitor"][kind], rng).tolist()
            if "tomography" in entry:
                for lab in entry["tomography"].values():
                    for axis in lab:
                        k, n = lab[axis]
                        lab[axis] = [int(rng.binomial(n, k / n)), n]
            if "kappa_meter" in entry:
                for key in ("on", "off"):
                    entry["kappa_meter"][key] = ins.resample_counts(entry["kappa_meter"][key], rng).tolist()
    return new


def derive(raw):
    out = {}
    counts = np.asarray(raw["commissioning"]["before"]["counts"]) + np.asarray(raw["commissioning"]["after"]["counts"])
    response = ins.response_matrix(counts)
    prep = raw["preparation"]
    for name in ("bisector", "antiparallel", "aligned"):
        for s in (0, 1):
            out["q_%s:s%d" % (name, s)] = prep[name]["down_by_switch"][s] / prep[name]["issued_by_switch"][s]
    bare = np.asarray(prep["bare_source_counts_by_switch"]).sum(axis=0)
    out["depol"] = ins.recoil_fraction(bare, response)
    for cname, contact in raw["contact_calibration"].items():
        k = cname[-1]
        for s in (0, 1):
            anti = ins.quadrature(contact["antiparallel0"][s], contact["antiparallel+"][s], contact["antiparallel-"][s], response)
            mon = ins.quadrature(contact["monitor0"][s], contact["monitor+"][s], contact["monitor-"][s], response)
            eps, modulus = ins.sector_phase(anti, mon, out["q_antiparallel:s%d" % s])
            pooled = sum(np.asarray(contact["antiparallel" + o][s]) for o in "0+-")
            out["eps:c%ss%d" % (k, s)] = eps
            out["modulus:c%ss%d" % (k, s)] = modulus
            out["transfer:c%ss%d" % (k, s)] = ins.recoil_fraction(pooled, response)
    for group in ("settings", "controls"):
        for label, entry in raw[group].items():
            for s in (0, 1):
                z = ins.quadrature(entry["monitor"]["monitor0"][s], entry["monitor"]["monitor+"][s], entry["monitor"]["monitor-"][s], response)
                out["%s:C:s%d" % (label, s)] = z.real
                out["%s:S:s%d" % (label, s)] = z.imag
            if "tomography" in entry:
                out["%s:abs_kappa_tomo" % label] = ins.tomographic_overlap(entry["tomography"])[0]
                for lab in ("label0", "label1"):
                    for axis, value in zip("XYZ", ins.bloch(entry["tomography"][lab])):
                        out["%s:bloch_%s_%s" % (label, lab, axis)] = float(value)
            if "kappa_meter" in entry:
                km = entry["kappa_meter"]
                kappa, scale, amplitude = ins.kappa_from_scans(km["chi_nominal_rad"], km["on"], km["off"], response)
                out["%s:kappa_re" % label] = kappa.real
                out["%s:kappa_im" % label] = kappa.imag
                out["%s:shifter_scale" % label] = scale
                out["%s:fringe_amplitude_off" % label] = amplitude
    return out, response


def main(raw_path, design_path, out_path, draws_path):
    raw = json.load(open(raw_path))
    design = json.load(open(design_path))
    point, response = derive(raw)
    names = sorted(point)
    rng = np.random.Generator(np.random.PCG64(design["bootstrap"]["derive_seed"]))
    draws = np.zeros((design["bootstrap"]["replicates"], len(names)))
    responses = np.zeros((design["bootstrap"]["replicates"], 9, 4))
    for b in range(draws.shape[0]):
        values, responses[b] = derive(resample(raw, rng))
        draws[b] = [values[n] for n in names]
    cov = np.cov(draws, rowvar=False)
    result = {
        "lane": "PROBE-0001", "agent": "B",
        "kind": "derived prediction inputs; simulated apparatus, no laboratory data",
        "names": names,
        "point": {n: point[n] for n in names},
        "standard_error": {n: float(np.sqrt(cov[i, i])) for i, n in enumerate(names)},
        "covariance": cov.tolist(),
        "response_matrix_recorded_by_latent": response.tolist(),
        "bootstrap": design["bootstrap"],
    }
    json.dump(result, open(out_path, "w"), indent=1)
    np.savez_compressed(draws_path, names=np.array(names), draws=draws, response=responses)
    print("derived", len(names), "quantities,", draws.shape[0], "joint bootstrap replicates")


if __name__ == "__main__":
    main(*sys.argv[1:5])
