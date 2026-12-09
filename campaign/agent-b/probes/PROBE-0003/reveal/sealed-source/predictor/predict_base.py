"""Agent B · PROBE-0001 · sealed forecast from public prediction inputs only.

Usage: python3 predict.py DERIVED.json DRAWS.npz RAW.json OUT.json

Reads the derived inputs, their joint bootstrap draws and (for switch counts only) the raw
public record.  It never opens the apparatus, the hidden settings or any holdout outcome.

Independent algebra: the J = 1 (x) 1/2 product space is split by hand into total-M blocks
with closed-form Clebsch-Gordan projectors.  The pointer enters only through the Gram
matrix [[1, kappa], [conj(kappa), 1]], so a classical mixture of kicks is covered by its
mean overlap.  Upper-sector phases, the marker's common kick on the active arm, jitter
and drift are not modelled: they are read from the interleaved monitor.

Models written to OUT.json
  candidate        complex kappa from the coherent-reference record (this is the forecast)
  R1_tomogram      same propagation with kappa := |kappa| from separate pointer tomography
  R2_fixed_record  same propagation with kappa := 0 (irreversible first-recoil record)
  R3_real_part     same propagation with kappa := Re(kappa) (quadrature of the record dropped)
Control forecasts (public, unblinded outcomes) are written for the candidate only.
"""
import json
import sys
import numpy as np

SQ2 = np.sqrt(2.0)
# blocks: basis states listed as (label, name); label 0 means source at m = +1
BLOCKS = {
    "M+3/2": (np.array([[1.0]]), [0]),
    "M+1/2": (np.array([[1 / 3, SQ2 / 3], [SQ2 / 3, 2 / 3]]), [0, 1]),   # (down,+1), (up,0)
    "M-1/2": (np.array([[2 / 3, SQ2 / 3], [SQ2 / 3, 1 / 3]]), [1, 1]),   # (down,0), (up,-1)
}
# initial product states in the order (up,+1), (down,+1), (up,0), (down,0)
INITIAL = [("M+3/2", 0), ("M+1/2", 0), ("M+1/2", 1), ("M-1/2", 0)]


def sector_gate(p_plus, eps, active=True):
    """P_+ - exp(i eps) P_-: upper phase removed, lower sector at pi + eps."""
    if not active:
        return np.eye(len(p_plus), dtype=complex)
    return p_plus - np.exp(1j * eps) * (np.eye(len(p_plus)) - p_plus)


def coefficients(kappa, eps1, eps2, use=(True, True)):
    """base[k, rho], w[k, rho] with P(dark, rho) = base - Re(E w), P(bright, rho) = base + Re(E w)."""
    gram = np.array([[1.0, kappa], [np.conj(kappa), 1.0]])
    base = np.zeros((4, 2))
    w = np.zeros((4, 2), dtype=complex)
    for k, (block, start) in enumerate(INITIAL):
        p_plus, lab = BLOCKS[block]
        c1 = sector_gate(p_plus, eps1, use[0])
        c2 = sector_gate(p_plus, eps2, use[1])
        size = len(lab)
        # pointer coefficient of final state f over (u, v)
        coef = np.zeros((size, 2), dtype=complex)
        for mid in range(size):
            for final in range(size):
                coef[final, lab[mid]] += c2[final, mid] * c1[mid, start]
        bypass = np.zeros(2, dtype=complex)
        bypass[lab[start]] = 1.0
        for final in range(size):
            rho = lab[final]
            base[k, rho] += np.real(np.conj(coef[final]) @ gram @ coef[final]) / 4
            if final == start:
                w[k, rho] += (np.conj(bypass) @ gram @ coef[final]) / 2
        base[k, lab[start]] += 0.25
    return base, w


def weights(q, depol):
    return np.array([(1 - q) * (1 - depol), q * (1 - depol), (1 - q) * depol, q * depol])


def latent(values, label, kappa, switch_fraction, use=(True, True), prep="bisector", offset=0.0):
    """Latent probabilities (+0, -0, +1, -1) for the holdout preparation of one setting.
    offset is the added phase on the active arm (0 for the registered echo, +pi/2 for the quadrature echo)."""
    out = np.zeros(4)
    for s in (0, 1):
        base, w = coefficients(kappa, values["eps:c1s%d" % s], values["eps:c2s%d" % s], use)
        w_mon = weights(values["q_aligned:s%d" % s], values["depol"])
        omega2 = 2 * (w_mon @ w.sum(axis=1))          # monitor interference term per unit E
        phase = np.exp(1j * offset) * complex(values["%s:C:s%d" % (label, s)], values["%s:S:s%d" % (label, s)]) / omega2
        w_hold = weights(values["q_%s:s%d" % (prep, s)], values["depol"])
        b = w_hold @ base
        swing = np.real(phase * (w_hold @ w))
        out += switch_fraction[s] * np.array([b[0] + swing[0], b[0] - swing[0], b[1] + swing[1], b[1] - swing[1]])
    return out


def observables(pi):
    return np.array([pi[1] + pi[3], pi[2] + pi[3], pi[3]])


def four(values, raw, lab, kappa):
    """dark, one_recoil, dark_and_one of the registered echo and dark of the quadrature echo."""
    entry = raw["settings"][lab]
    f0 = np.array(entry["holdout_switch_counts"], dtype=float)
    fq = np.array(entry["quadrature_switch_counts"], dtype=float)
    echo = observables(latent(values, lab, kappa, f0 / f0.sum()))
    quad = observables(latent(values, lab, kappa, fq / fq.sum(), offset=np.pi / 2))
    return np.append(echo, quad[0])


def kappa_for(model, values, label):
    if model == "candidate":
        return complex(values[label + ":kappa_re"], values[label + ":kappa_im"])
    if model == "R1_tomogram":
        return complex(values[label + ":abs_kappa_tomo"], 0.0)
    if model == "R3_real_part":
        return complex(values[label + ":kappa_re"], 0.0)
    return 0j


def forecast(model, labels, point, draws, names, raw, response_point):
    index = {n: i for i, n in enumerate(names)}
    centre = np.concatenate([four(point, raw, lab, kappa_for(model, point, lab)) for lab in labels])
    table = {}
    for lab in labels:
        f0 = np.array(raw["settings"][lab]["holdout_switch_counts"], dtype=float)
        table[lab] = (response_point @ latent(point, lab, kappa_for(model, point, lab), f0 / f0.sum())).tolist()
    sims = np.zeros((draws.shape[0], centre.size))
    for b in range(draws.shape[0]):
        values = {n: draws[b, i] for n, i in index.items()}
        sims[b] = np.concatenate([four(values, raw, lab, kappa_for(model, values, lab)) for lab in labels])
    cov4 = np.cov(sims, rowvar=False)
    echo = [4 * i + j for i in range(len(labels)) for j in (0, 1)]
    quad = [4 * i + 3 for i in range(len(labels))]
    out = {"model": model, "settings": {}, "issued_table": table,
           "covariance": {"order": [lab + ":" + o for lab in labels for o in ("dark", "one_recoil")],
                          "matrix": cov4[np.ix_(echo, echo)].tolist()},
           "covariance_quadrature": {"order": [lab + ":dark_quadrature" for lab in labels],
                                     "matrix": cov4[np.ix_(quad, quad)].tolist()}}
    for i, lab in enumerate(labels):
        m = centre[4 * i:4 * i + 4]
        se = np.sqrt(np.diag(cov4)[4 * i:4 * i + 4])
        out["settings"][lab] = {"dark": float(m[0]), "one_recoil": float(m[1]), "dark_and_one": float(m[2]),
                                "dark_quadrature": float(m[3]), "se": se.tolist()}
    return out


def main(derived_path, draws_path, raw_path, out_path):
    derived = json.load(open(derived_path))
    raw = json.load(open(raw_path))
    npz = np.load(draws_path)
    names = [str(n) for n in npz["names"]]
    labels = sorted(raw["settings"])
    response_point = np.array(derived["response_matrix_recorded_by_latent"])
    result = {"lane": "PROBE-0001", "agent": "B", "kind": "sealed forecast; inputs are public prediction inputs only",
              "conventions": "response-corrected probabilities on the issued denominator; se order dark, one_recoil, dark_and_one, dark_quadrature",
              "models": {}}
    for model in ("candidate", "R1_tomogram", "R2_fixed_record", "R3_real_part"):
        result["models"][model] = forecast(model, labels, derived["point"], npz["draws"], names, raw, response_point)
    point = derived["point"]
    result["controls_candidate"] = {}
    for lab, entry in sorted(raw["controls"].items()):
        counts = np.array(entry["holdout_switch_counts"], dtype=float)
        kappa = complex(point[lab + ":kappa_re"], point[lab + ":kappa_im"]) if lab + ":kappa_re" in point else 1.0 + 0j
        m = observables(latent(point, lab, kappa, counts / counts.sum(), tuple(entry["contacts"]), entry["preparation"]))
        fq = np.array(entry["quadrature_switch_counts"], dtype=float)
        mq = observables(latent(point, lab, kappa, fq / fq.sum(), tuple(entry["contacts"]), entry["preparation"], offset=np.pi / 2))
        result["controls_candidate"][lab] = {"dark": float(m[0]), "one_recoil": float(m[1]), "dark_and_one": float(m[2]), "dark_quadrature": float(mq[0])}
    json.dump(result, open(out_path, "w"), indent=1)
    print("forecast written for", len(labels), "settings and", len(result["models"]), "models")


if __name__ == "__main__":
    main(*sys.argv[1:5])
