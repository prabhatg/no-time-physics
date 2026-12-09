"""Agent B · PROBE-0005 · public forecast rules for the turn of held-out launches from their counter readings.

Usage: python3 forecast.py DESIGN.json INPUTS.json FORECASTS.json

Per site, from the two transfers:  x = sign (count - home) / |unit - home|,  tau = cycles / (reference count /
reference interval).  A calibration launch is used only when both of its reads exist.
  candidate_hyperbolic   x = d + (a tau^2 / 8) g(z), z = beta a^2 tau^2 / 4, g(z) = 2 (cosh sqrt z - 1) / z, with a,
                         beta = 1/c^2 and the zero offset d free; errors in both variables by effective variance;
                         d has a prior equal to one stage-read variance (the home read)
  newtonian              the same with beta = 0
  supplied_c             the same with beta = 1 up to the two transfer uncertainties (a Gaussian prior on beta)
  records_class_mean     mean calibration turn of the launch's command class, pooled within-class scatter
The first three read counters and stage counts, never commands.  The last reads commands and no counter.
Derived, from the candidate fit: c = beta^-1/2; a call against the supplied c = 1 when the calibration chi-square
of supplied_c exceeds the candidate's by more than c_call_delta_chi2; impulse per unit mass K/M = (a tau / 2) s(z),
s(z) = sinh sqrt z / sqrt z; a drive-change call from counters alone on the last pulse launches of the sequence
(a t statistic on the pooled calibration scatter, two-sided level drive_call_two_sided_p).  No held-out stage count is read anywhere in this file.
"""
import json
import sys
import numpy as np
from scipy.stats import t as student_t


def g(z):
    z = np.asarray(z, dtype=float)
    small = np.abs(z) < 1e-3
    zs = np.where(small, 1.0, z)
    return np.where(small, 1 + z / 12 + z * z / 360, (2 * (np.cosh(np.sqrt(zs.astype(complex))) - 1) / zs).real)


def s(z):
    z = np.asarray(z, dtype=float)
    small = np.abs(z) < 1e-3
    r = np.sqrt(np.where(small, 1.0, z).astype(complex))
    return np.where(small, 1 + z / 6 + z * z / 120, (np.sinh(r) / r).real)


def turn(tau, a, beta):
    return a * tau * tau / 8 * g(beta * a * a * tau * tau / 4)


def slope(tau, a, beta, h=1e-5):
    return (turn(tau + h, a, beta) - turn(tau - h, a, beta)) / (2 * h)


def impulse(tau, a, beta):
    return a * tau / 2 * s(beta * a * a * tau * tau / 4)


def jac(fun, theta, rel=1e-6):
    base = fun(theta)
    cols = []
    for k in range(len(theta)):
        step = rel * max(abs(theta[k]), 1e-3)
        t = theta.copy(); t[k] += step
        cols.append((fun(t) - base) / step)
    return base, np.stack(cols, axis=1)


def fit(tau, x, sx2, st2, design, beta0=None, beta_sd=None):
    """Returns theta = (a, beta, d), covariance of the free parameters (3 x 3, zeros for a fixed beta), chi2.
    beta0 with beta_sd None fixes beta; beta0 with beta_sd gives beta a Gaussian prior; beta0 None leaves it free."""
    free = [0, 2] if (beta0 is not None and beta_sd is None) else [0, 1, 2]
    theta = np.array([8 * np.median(x[tau > 0.5 * tau.max()] / tau[tau > 0.5 * tau.max()] ** 2), 1.0 if beta0 is None else beta0, 0.0])

    def resid(th):
        w = 1 / np.sqrt(sx2 + slope(tau, th[0], th[1]) ** 2 * st2)
        r = np.append((x - th[2] - turn(tau, th[0], th[1])) * w, th[2] / np.sqrt(sx2))
        return np.append(r, (th[1] - beta0) / beta_sd) if beta_sd is not None else r

    def resid_free(v):
        th = theta.copy(); th[free] = v
        return resid(th)

    lam = design["fit"]["damping"]
    cost = float(np.sum(resid(theta) ** 2))
    for _ in range(design["fit"]["iterations"]):
        r, j = jac(resid_free, theta[free])
        h = j.T @ j
        step = np.linalg.solve(h + lam * np.diag(np.diag(h)), -j.T @ r)
        trial = theta.copy(); trial[free] += step
        c_new = float(np.sum(resid(trial) ** 2)) if trial[0] > 0 else np.inf
        if c_new < cost:
            theta, cost, lam = trial, c_new, lam / 3
        else:
            lam *= 5
    _, j = jac(resid_free, theta[free])
    cov = np.zeros((3, 3))
    cov[np.ix_(free, free)] = np.linalg.inv(j.T @ j)
    return theta, cov, cost


def predict(tau, theta, cov, st2):
    def mean(th):
        return th[2] + turn(tau, th[0], th[1])
    m, grad = jac(mean, theta)
    return m, grad @ cov @ grad.T + np.diag(slope(tau, theta[0], theta[1]) ** 2 * st2)


def site_forecast(block, nu, vc, design):
    span = block["unit_fiducial_count"] - block["home_fiducial_count"]
    p, sgn = 1.0 / abs(span), np.sign(span)
    sx2, st2 = p * p * design["stage"]["per_read_variance_counts2"], vc / nu ** 2
    cal = {k: v for k, v in block["calibration"].items() if v["counter"] is not None and v["stage_count"] is not None}
    labels_cal = sorted(cal)
    tau = np.array([cal[k]["counter"] / nu for k in labels_cal])
    x = np.array([sgn * (cal[k]["stage_count"] - block["home_fiducial_count"]) * p for k in labels_cal])
    held_all = sorted(block["heldout"])
    held = [k for k in held_all if block["heldout"][k]["counter"] is not None]
    tau_h = np.array([block["heldout"][k]["counter"] / nu for k in held])
    out = {"heldout_labels": held_all, "calibration_used": len(labels_cal), "calibration_dropped": len(block["calibration"]) - len(labels_cal),
           "heldout_without_counter": [k for k in held_all if k not in held], "stage_read_variance": sx2, "rules": {}}
    fits = {}
    transfer_rel2 = 2 * design["stage"]["per_read_variance_counts2"] * p * p + vc / (nu * design["counter"]["reference_interval"]) ** 2
    beta_s = design["shuttle"]["supplied_c"] ** -2
    for name, b0, bsd in (("candidate_hyperbolic", None, None), ("newtonian", 0.0, None), ("supplied_c", beta_s, 2 * beta_s * np.sqrt(transfer_rel2))):
        theta, cov, chi2 = fit(tau, x, sx2, st2, design, b0, bsd)
        m, c = predict(tau_h, theta, cov, st2)
        fits[name] = (theta, cov, chi2)
        out["rules"][name] = {"labels": held, "x": m.tolist(), "se": np.sqrt(np.diag(c)).tolist(), "covariance": c.tolist(), "calibration_chi2": chi2}
    # records rule
    cls = lambda rec: "%d%d" % tuple(rec["command"])
    groups = {}
    for k in labels_cal:
        groups.setdefault(cls(cal[k]), []).append(x[labels_cal.index(k)])
    dof = sum(len(v) - 1 for v in groups.values())
    pooled = sum(np.sum((np.array(v) - np.mean(v)) ** 2) for v in groups.values()) / max(dof, 1) * (dof / (dof - 2.0) if dof > 2 else 1.0)   # predictive variance of a t
    lab_r = [k for k in held_all if cls(block["heldout"][k]) in groups]
    mean_r = np.array([np.mean(groups[cls(block["heldout"][k])]) for k in lab_r])
    cov_r = np.array([[pooled * ((i == j) + (cls(block["heldout"][a_]) == cls(block["heldout"][b_])) / len(groups[cls(block["heldout"][a_])]))
                       for j, b_ in enumerate(lab_r)] for i, a_ in enumerate(lab_r)])
    out["rules"]["records_class_mean"] = {"labels": lab_r, "x": mean_r.tolist(), "se": np.sqrt(np.diag(cov_r)).tolist(), "covariance": cov_r.tolist()}
    # derived quantities from the candidate fit
    theta, cov, chi2_free = fits["candidate_hyperbolic"]
    a, beta = float(theta[0]), float(theta[1])
    se_beta = float(np.sqrt(cov[1, 1] + 4 * beta * beta * transfer_rel2))
    delta = float(fits["supplied_c"][2] - chi2_free)                 # likelihood-ratio statistic for the supplied c, one degree of freedom
    called = delta > design["thresholds"]["c_call_delta_chi2"]
    rel_c = se_beta / (2 * beta) if beta > 0 else None
    out["fit"] = {"a": a, "a_se": float(np.sqrt(cov[0, 0])), "beta": beta, "beta_se": se_beta, "c": beta ** -0.5 if beta > 0 else None,
                  "c_relative_se": rel_c, "c_resolved": bool(rel_c is not None and rel_c <= design["thresholds"]["c_resolved_relative_se"]),
                  "delta_chi2_against_supplied_c": delta, "c_call": ("lower" if beta > beta_s else "higher") if called else "none", "zero_offset": float(theta[2]),
                  "parameter_order": ["a", "beta", "zero_offset"], "parameter_covariance": cov.tolist()}

    def km(t):
        def f(th):
            return impulse(t, th[0], th[1])
        m, grad = jac(f, theta)
        return m, np.sqrt(np.einsum("ij,jk,ik->i", grad, cov, grad) + ((impulse(t + 1e-5, a, beta) - impulse(t - 1e-5, a, beta)) / 2e-5) ** 2 * st2)
    k_cal, k_cal_se = km(tau)
    k_held, k_held_se = km(tau_h)
    kgroups = {}
    for i, k in enumerate(labels_cal):
        kgroups.setdefault(cls(cal[k]), []).append(k_cal[i])
    kdof = sum(len(v) - 1 for v in kgroups.values())
    kpool = sum(np.sum((np.array(v) - np.mean(v)) ** 2) for v in kgroups.values()) / max(kdof, 1)
    pulses = [(i, k) for i, k in enumerate(held) if cls(block["heldout"][k]) != "00" and cls(block["heldout"][k]) in kgroups][-design["thresholds"]["drive_call_last_pulse_launches"]:]
    d = np.array([k_held[i] - np.mean(kgroups[cls(block["heldout"][k])]) for i, k in pulses])
    var = np.array([kpool * (1 + 1 / len(kgroups[cls(block["heldout"][k])])) for i, k in pulses])
    zd = float(np.sum(d / var) / np.sqrt(np.sum(1 / var))) if len(d) else 0.0
    base = np.mean(kgroups["00"]) if "00" in kgroups else 0.0
    ratio = float(np.mean([(k_held[i] - base) / (np.mean(kgroups[cls(block["heldout"][k])]) - base) for i, k in pulses])) if len(d) else None
    dz = float(student_t.ppf(1 - design["thresholds"]["drive_call_two_sided_p"] / 2, max(kdof, 1)))        # z is a t statistic with the pooled scatter
    out["impulse_per_unit_mass"] = {"units": "site length units per time unit", "calibration_class_mean": {c_: float(np.mean(v)) for c_, v in sorted(kgroups.items())},
                                    "calibration_within_class_sd": float(np.sqrt(kpool)),
                                    "heldout": {k: {"value": float(k_held[i]), "se": float(k_held_se[i])} for i, k in enumerate(held)}}
    out["drive_call"] = {"z": zd, "threshold": dz, "pulse_gain_ratio_estimate": ratio, "call": "raised" if zd > dz else "lowered" if zd < -dz else "none", "launches_used": [k for _, k in pulses]}
    return out


def main(design_path, inputs_path, out_path):
    design, inputs = json.load(open(design_path)), json.load(open(inputs_path))
    t = inputs["counter_transfer"]
    nu = t["reference_count"] / t["reference_interval"]
    vc = design["counter"]["per_read_variance_cycles2"]
    out = {"lane": "PROBE-0005", "agent": "B", "kind": "frozen forecasts of held-out stage lengths in site units; held-out stage counts not read",
           "counter_rate": nu, "counter_rate_relative_se": float(np.sqrt(vc) / t["reference_count"]), "families": {}}
    for fam, sites in inputs["families"].items():
        out["families"][fam] = {site: site_forecast(block, nu, vc, design) for site, block in sites.items()}
    json.dump(out, open(out_path, "w"), indent=1)
    for fam, sites in out["families"].items():
        print("%s: c %s | calls %s | drive %s" % (fam, " ".join("%.3f±%.3f" % (e["fit"]["c"] or float("nan"), (e["fit"]["c_relative_se"] or float("nan")) * (e["fit"]["c"] or 1)) for e in sites.values()),
                                                  " ".join(e["fit"]["c_call"] for e in sites.values()), " ".join(e["drive_call"]["call"] for e in sites.values())))


if __name__ == "__main__":
    main(*sys.argv[1:4])
