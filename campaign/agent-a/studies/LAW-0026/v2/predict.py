"""Prospective Agent A calculation for LAW-0026 v2. Only two public input files are read.

Usage: python predict.py PATH/TO/LAW-0026-v2 forecast.json
"""
import argparse
import hashlib
import json
import math
from pathlib import Path

import numpy as np
from numpy.polynomial.hermite import hermgauss
from scipy.optimize import least_squares
from scipy.special import j0, ndtr


TRITS = ("early", "late", "missing")
CELLS = [a + "_" + b for a in TRITS for b in TRITS]
READ_CELLS = [0, 1, 3, 4]
LABELS = (["p_" + c for c in CELLS[:8]] +
          ["spin_" + CELLS[i] for i in READ_CELLS] + ["heat_kBT_per_issue"])
CONTROLS = ["coil_off_x", "coil_off_y", "fundamental_y", "second_harmonic_x",
            "second_harmonic_y", "separate_heat", "ruler_mean", "ruler_missing", "spin_missing"]
STANDARDS = {
    "gradient": (1., .003), "apex": (1., .0004), "frequency": (1., .00003),
    "zero_angle": (0., .003), "visibility": (.90, .004), "spin_eff": (.98, .001),
    "fifth_coherence": (.994, .001), "sixth_coherence": (.994, .001),
    "fifth_eff": (.970, .0012), "sixth_eff": (.970, .0012),
    "fifth_noise": (.01055, .0003), "sixth_noise": (.01055, .0003),
    "fifth_zero": (0., .00025), "sixth_zero": (0., .00025),
    "ruler_zero": (0., .0005), "ruler_noise": (.0015, .00005), "ruler_eff": (.996, .0005),
    "heat_scale": (1., .0015),
}
G, PERIOD, GRADIENT_GYRO = 9.80665, math.sqrt(8 * .060 / 9.80665), 1.83247e8 * .76077e-6
READ_SD, N_MAIN, N_CONTROL, N_AUX = .0025, 100_000, 30_000, 40_000
NODES, WEIGHTS = hermgauss(9)
WEIGHTS = WEIGHTS / np.sqrt(np.pi)
ROUTES = np.full((6, 8), .88)
for k in range(6):
    ROUTES[k, [0, 7]] = 1.
    ROUTES[k, [1 if k < 3 else 2, 3, 4 + k % 3]] = 1.12


def unpack(x):
    s = {k: mu + sd*x[i] for i, (k, (mu, sd)) in enumerate(STANDARDS.items())}
    return s, np.array([x[-2], 1.-x[-2]-x[-1], x[-1]])


def flight_data(s):
    per = PERIOD * np.sqrt(s["apex"]) * (1 + 1e-4*np.sqrt(2)*NODES)
    d = ROUTES[:, None, :] * per[None, :, None]
    end = d.cumsum(axis=2)
    trits = []
    for i, k, threshold in [(4, "fifth", 5.12), (5, "sixth", 6.)]:
        pe = ndtr((PERIOD*threshold-end[:, :, i]-s[k+"_zero"])/s[k+"_noise"])
        eff = s[k+"_eff"]
        trits.append(np.stack([eff*pe, eff*(1-pe), np.full_like(pe, 1-eff)], axis=-1))
    return d, end, trits


def pure_whiteners(x):
    _, _, (fifth, sixth) = flight_data(unpack(x)[0])
    rows = np.array([[i==2, i==1, j==2, j==1] for i in range(3) for j in range(3)], dtype=float)
    transforms = []
    for f, t in zip(fifth[:3], sixth[:3]):
        joint = np.einsum("n,ni,nj->ij", WEIGHTS, f, t).ravel()
        centered = rows - joint@rows
        covariance = centered.T@(joint[:, None]*centered)
        transforms.append(np.linalg.inv(np.linalg.cholesky(covariance)))
    return transforms


def calibration_residual(x, data, whiteners):
    """Gaussian count-summary likelihood; split detected and conditional sign/bin."""
    s, w = unpack(x)
    trits = flight_data(s)[-1]
    r = list(x[:-2])  # independent normal metrology standards, flat local source-weight prior

    def binom(p, obs, n):
        frac = obs/n
        r.append((p-frac)/np.sqrt(frac*(1-frac)/n))

    def split(probs, row, sign):
        n = row["issued"]
        kept = n-row["missing"]
        binom(1-probs[-1], kept, n)
        binom(probs[1]/(1-probs[-1]), row[sign], kept)

    # Both timing marginals were measured on the same pure cohort. Preserve
    # their cross-covariance from the common launch jitter in this fit.
    for i, k in enumerate("ABC"):
        ptr = data["pointer_calibration"]
        observed = [ptr[name][k][lab] for name in ("fifth", "sixth") for lab in ("missing","late")]
        est = np.r_[(WEIGHTS@trits[0][i])[[2,1]], (WEIGHTS@trits[1][i])[[2,1]]]
        issued = ptr["fifth"][k]["issued"]
        assert issued == ptr["sixth"][k]["issued"]
        r.extend(whiteners[i]@(np.array(observed)/issued-est)*np.sqrt(issued))
    for i, name in enumerate(("fifth", "sixth")):
        pure = np.einsum("n,rnt->rt", WEIGHTS, trits[i][:3])
        split(w@pure, data["source_"+name+"_only"], "late")
    for ptr in (False, True):
        coherence = s["fifth_coherence"]*s["sixth_coherence"] if ptr else 1.
        pos = (1+s["visibility"]*np.cos(s["zero_angle"])*coherence)/2
        eff = s["spin_eff"]
        split([eff*(1-pos), eff*pos, 1-eff],
              data["analyzer_coil_off_x_"+("with" if ptr else "no")+"_pointers"], "plus")
    ruler = data["ruler_reference_mark"]
    r.append((s["ruler_zero"] + ruler["surveyed_m"] - ruler["mean_m"]) /
             (ruler["sample_sd_m"]/np.sqrt(ruler["reads"])))
    r.append((s["ruler_noise"]-ruler["sample_sd_m"]) /
             (ruler["sample_sd_m"]/np.sqrt(2*(ruler["reads"]-1))))
    for row in data["calorimeter_calibration"]:
        exact = np.log(2)*row["code_length_bits"]/row["issued"]
        r.append((s["heat_scale"]*exact-row["calorimeter_kBT_per_issue"])/row["calorimeter_read_sd"])
    return np.array(r)


def polarization(d, end, n, s):
    """Average over drive phase analytically; integrate each parabolic flight exactly."""
    if n == 0:
        return np.ones(d.shape[:2])
    omega = 2*np.pi*n/PERIOD*s["frequency"]
    half_angle = omega*d/2
    z_ft = (2*G/omega**3)*(np.sin(half_angle)-half_angle*np.cos(half_angle))
    z_ft = np.sum(z_ft*np.exp(1j*omega*(end-d/2)), axis=-1)
    return j0(abs(z_ft)*GRADIENT_GYRO*s["gradient"])


def predict(x, q, rival, prices, bit_bounds, noise=False):
    s, w = unpack(x)
    d, end, (pf, ps) = flight_data(s)
    rw = np.concatenate([(1-q)*w, q*w])[:, None]*WEIGHTS
    rr = rw[:, :, None, None]*pf[:, :, :, None]*ps[:, :, None, :]
    phase_factor = polarization(d, end, 1, s)
    sec_factor = polarization(d, end, 2, s)
    eff = s["spin_eff"]
    amplitude = eff*s["visibility"]*s["fifth_coherence"]*s["sixth_coherence"]
    ax, ay = amplitude*np.cos(s["zero_angle"]), amplitude*np.sin(s["zero_angle"])
    p = rr.sum(axis=(0, 1))
    spin = np.einsum("rnij,rn->ij", rr, ax*phase_factor)
    if rival in ("factorized", "last_record"):
        signed_given_sixth = spin.sum(axis=0)/p.sum(axis=0)
        if rival == "factorized":
            p = np.outer(p.sum(axis=1), p.sum(axis=0))
        spin = p*signed_given_sixth[None, :]
    p, spin = p.ravel(), spin.ravel()
    joint_price, separate_price = prices*s["heat_scale"]
    # Linear event vector, enumerated by (cell, spin); sign 0 retains a missed spin.
    sign = np.array([-1, 0, 1])
    mass = np.stack([(eff*p-spin)/2, (1-eff)*p, (eff*p+spin)/2], axis=-1).ravel()
    y = np.zeros((9, 3, len(LABELS)))
    for i in range(8):
        y[i, :, i] = 1.
    for j, i in enumerate(READ_CELLS):
        y[i, :, 8+j] = sign
    y[:, :, -1] = joint_price[:, None]
    y = y.reshape((-1, len(LABELS)))
    mean = mass@y
    end_horiz = np.sum(d*np.sqrt(4-(G*d/2)**2), axis=-1) + s["ruler_zero"]
    endpoint = np.sum(rw*end_horiz)
    ctr = np.array([ax, ay, ay*np.sum(rw*phase_factor), ax*np.sum(rw*sec_factor),
                    ay*np.sum(rw*sec_factor), p@separate_price, endpoint, 1-s["ruler_eff"], 1-eff])
    if not noise:
        return np.r_[mean, ctr]
    if min(mass) < -1e-12 or abs(sum(mass)-1) > 1e-12:
        raise ValueError("invalid enumerated event distribution")
    centered = y-mean
    sample = centered.T@(mass[:, None]*centered)/N_MAIN
    # The absolute bound on event-order and termination error is treated as
    # an additional independent one-sigma allowance in the forecast.
    sample[-1, -1] += READ_SD**2 + (s["heat_scale"]*bit_bounds[0]*np.log(2)/N_MAIN)**2
    cvar = np.zeros(len(CONTROLS))
    cvar[:5] = (eff-ctr[:5]**2)/N_CONTROL
    cvar[5] = (p@((separate_price-ctr[5])**2)/N_AUX + READ_SD**2 +
               (s["heat_scale"]*bit_bounds[1]*np.log(2)/N_AUX)**2)
    cvar[6] = (np.sum(rw*(end_horiz-endpoint)**2)+s["ruler_noise"]**2)/(N_AUX*s["ruler_eff"])
    cvar[7] = s["ruler_eff"]*(1-s["ruler_eff"])/N_AUX
    cvar[8] = eff*(1-eff)/N_MAIN
    primary_with_miss = (y-mean).T @ (mass*(np.tile(sign==0, 9) - (1-eff)))/N_MAIN
    event = np.diag(np.r_[np.zeros(len(LABELS)), cvar])
    event[:13, :13] = sample
    event[:13, -1] = event[-1, :13] = primary_with_miss
    return np.r_[mean, ctr], event


def load_json(path):
    return json.loads(path.read_bytes())


def generate(source):
    files = [source/"commissioning"/"commissioning.json", source/"codes.json"]
    cal, code = map(load_json, files)
    x = np.r_[np.zeros(18), .33, .34]
    for _ in range(4):
        fits = least_squares(calibration_residual, x, args=(cal, pure_whiteners(x)),
                             xtol=1e-12, ftol=1e-12, gtol=1e-12)
        if not fits.success:
            raise RuntimeError(fits.message)
        x = fits.x
    s, w = unpack(x)
    if np.min(w) <= 0:
        raise ValueError("source fit outside simplex")
    pcov = np.linalg.inv(fits.jac.T@fits.jac)
    kj = np.asarray(code["joint_code"])/code["total"]
    ks = np.outer(code["fifth_code"], code["sixth_code"]).ravel()/code["total"]**2
    prices = -np.log(np.stack([kj, ks]))
    # At symbol entry the 32-bit coder's renormalized interval is wider
    # than 2**30. Each integer update differs from span*symbol_prob by <1.
    # Telescoping log widths leaves <=2 bits for termination, plus the
    # following worst-case finite-precision discrepancy for every symbol.
    def relative_bits(min_frequency):
        return -np.log1p(-code["total"]/(2**30*min_frequency))/np.log(2)
    bit_bounds = [2+N_MAIN*relative_bits(min(code["joint_code"])),
                  2+N_AUX*sum(relative_bits(min(code[k])) for k in ("fifth_code","sixth_code"))]
    output = {
        "public_input_sha256": {str(p.relative_to(source)):hashlib.sha256(p.read_bytes()).hexdigest() for p in files},
        "labels":LABELS, "control_labels":CONTROLS, "models":{},
        "calorimeter_scale":{"mean":s["heat_scale"], "sd":np.sqrt(pcov[17, 17])*.0015},
        "max_abs_code_minus_ideal_bits":{"joint_100000":bit_bounds[0], "separate_40000":bit_bounds[1]},
        "source_weights_ABC":w.tolist(), "joint_fit":{"param_labels": list(STANDARDS)+["w_A","w_C"],
            "standardized_metrology_and_weights":x.tolist(), "cov":pcov.tolist(),
            "residuals_sum_squared":float(fits.fun@fits.fun)},
    }
    for name, q in [("q0",0), ("q10",.1), ("q20",.2), ("q35",.35), ("q50",.5),
                    ("factorized",0), ("last_record",0)]:
        args = q, name, prices, bit_bounds
        vec, event = predict(x, *args, noise=True)
        jac = []
        for i in range(len(x)):
            dx = np.zeros(len(x))
            dx[i] = 1e-4 if i < 18 else 1e-5
            jac.append((predict(x+dx, *args)-predict(x-dx, *args))/(2*dx[i]))
        jac = np.array(jac).T
        shared = jac@pcov@jac.T
        total = event+shared
        try:
            np.linalg.cholesky(total)
        except np.linalg.LinAlgError as err:
            raise ValueError("nonpositive predictive covariance "+name) from err
        output["models"][name] = {"q":q, "mean":vec[:13].tolist(), "cov":total[:13,:13].tolist(),
            "controls":{k:{"mean":v, "sd":sig} for k, v, sig in
                        zip(CONTROLS, vec[13:], np.sqrt(np.diag(total)[13:]))},
            "joint_event_cov":event.tolist(), "joint_shared_calibration_cov":shared.tolist()}
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("public_source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    result = generate(args.public_source)
    args.output.write_text(json.dumps(result, indent=1, allow_nan=False)+"\n")
