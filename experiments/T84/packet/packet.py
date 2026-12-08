"""Finite-time propagation on the full relative chain and a separate packet oracle."""
import argparse
import csv
import json
from pathlib import Path

import numpy as np
from scipy.special import jv

ROOT = Path(__file__).resolve().parent
P = json.loads((ROOT / "inputs.json").read_text())
J = P["Jc"] + P["Js"]
DELTA = P["store_gap"] - P["controller_gap"]
A, B = P["clock_gaps"]
GAPS = np.array([0., A, B, A + B])
LABELS = ("00", "10", "01", "11")
NAMES = ("A", "B", "exchange")
READ_GAPS = np.array([A, B, B - A])


def evolve(case, sigma):
    """Chebyshev expansion of the unitary with open boundaries; no scattering amplitudes."""
    length = P["end_site"]
    x = np.arange(-length, length + 1)
    seed = np.exp(-((x - P["initial_center"]) / (2 * sigma))**2 + 1j * case["k"] * x)
    states = np.zeros((4, 2, len(x)), dtype=complex)
    states[:, 0, :] = seed / np.linalg.norm(seed)
    # Gershgorin encloses every registered rotating-frame H within [-2,8].
    center, radius = 3., 5.
    diag = (np.array([2*J, 2*J + DELTA])[None, :, None] - center) / radius
    contact = np.array([P["V00"], P["V11"]])[None, :] + case["eta"] * GAPS[:, None]

    def scaled_hamiltonian(vector):
        result = vector * diag
        result[:, :, :-1] -= (J / radius) * vector[:, :, 1:]
        result[:, :, 1:] -= (J / radius) * vector[:, :, :-1]
        result[:, :, length] += (
            contact * vector[:, :, length] + case["g"] * vector[:, ::-1, length]
        ) / radius
        return result

    times = P["late_times"]
    # Extra orders beyond the turning point make the omitted Bessel tail negligible.
    max_argument = radius * max(times)
    max_order = int(max_argument + 14 * max_argument**(1/3) + 20)
    order = np.arange(max_order + 1)
    coeff = np.column_stack([jv(order, radius*t) for t in times]).astype(complex)
    coeff[1:] *= (2 * (-1j)**(order[1:] % 4))[:, None]
    prev, curr = states, scaled_hamiltonian(states)
    outputs = [coeff[0,i]*prev + coeff[1,i]*curr for i in range(len(times))]
    for m in range(2, max_order + 1):
        prev, curr = curr, 2*scaled_hamiltonian(curr) - prev
        for i in range(len(times)):
            outputs[i] += coeff[m,i] * curr
    # exp(-i center t) is shared by every q and cancels from every Gram entry.
    return x, outputs


def plane(k, q, case):
    """Flux-normalized waves solving the site matching boundary condition at x=0."""
    cosine = np.cos(k)[:, None] + np.array([0., DELTA / (2*J)])[None, :]
    if np.any(abs(cosine) >= 1):
        raise ValueError("Registered quadrature must stay strictly inside both bands")
    speed = 2*J*np.sqrt(1 - cosine**2)
    operator = np.zeros((len(k), 2, 2), dtype=complex)
    operator[:, 0, 0] = 1j * speed[:,0] - P["V00"] - case["eta"]*q
    operator[:, 1, 1] = 1j * speed[:,1] - P["V11"] - case["eta"]*q
    operator[:, 0, 1] = operator[:, 1, 0] = -case["g"]
    incoming = np.zeros_like(speed, dtype=complex)
    incoming[:, 0] = 1j * speed[:,0]
    transmitted = np.linalg.solve(operator, incoming[:, :, None])[:, :, 0]
    reflected = transmitted.copy()
    reflected[:, 0] -= 1
    normalization = np.sqrt(speed / speed[:, :1])
    return reflected*normalization, transmitted*normalization


def summarize(amplitudes):
    # Shape (clock configuration, support channel, position or weighted momentum).
    gram = np.einsum("acx,bcx->ab", amplitudes, amplitudes.conj()) / 4
    trace = float(np.trace(gram).real)
    fringe = np.array([2*(gram[1,0] + gram[3,2])/trace,
                       2*(gram[2,0] + gram[3,1])/trace,
                       2*gram[2,1]/(gram[1,1].real + gram[2,2].real)])
    channels = np.sum(abs(amplitudes)**2, axis=2)
    return gram, trace, fringe, channels


def oracle(case, sigma=None):
    if sigma is None:
        k, weights = np.array([case["k"]]), np.ones(1)
    else:
        nodes, weights = np.polynomial.legendre.leggauss(P["scattering_quadrature_order"])
        scaled = nodes * P["quadrature_halfwidth_sigmas"]
        k = case["k"] + scaled / (2*sigma)
        weights *= np.exp(-scaled**2/2)
        weights /= sum(weights)
    scattering = [plane(k, q, case) for q in GAPS]
    # sqrt(weights) gives the specified incident spectral density upon tracing.
    ports = [summarize(np.stack([m[i].T for m in scattering]) * np.sqrt(weights))
             for i in (0,1)]
    h = P["energy_differentiation_step"]
    derivative = (plane(k,h,case)[0] - plane(k,-h,case)[0])/(2*h)
    r = scattering[0][0]
    tau = -np.sum(weights[:,None] * r.conj()*derivative).imag / np.sum(weights[:,None]*abs(r)**2)
    return ports, tau


def entries(summary):
    gram, total, fringes, channels = summary
    yield "yield", total
    for name, value in zip(NAMES, fringes):
        yield f"fringe_{name}_real", value.real
        yield f"fringe_{name}_imag", value.imag
    for a, la in enumerate(LABELS):
        for channel in (0,1):
            yield f"yield_given_{la}_support{channel}", channels[a,channel]
        for b, lb in enumerate(LABELS):
            yield f"gram_{la}_{lb}_real", gram[a,b].real
            yield f"gram_{la}_{lb}_imag", gram[a,b].imag


def simulate():
    rows, checks = [], []

    def check(case, sigma, t, name, value, bound, family="numerical"):
        checks.append([case, sigma, t, family, name, value, bound, "PASS" if value < bound else "FAIL"])

    for name in ("held", "weak", "no_rate_contrast"):
        pars = P[name]
        mono, tau0 = oracle(pars)
        width_mono = []
        width_oracle_mono = []
        for sigma in P["packet_density_position_sigmas"]:
            avg, tau = oracle(pars, sigma)
            x, waves = evolve(pars, sigma)
            observations_by_time = []
            for t, wave in zip(P["late_times"], waves):
                mass = np.mean(np.sum(abs(wave)**2, axis=1), axis=0)
                guard = abs(x) <= P["guard_halfwidth"]
                unresolved = mass[guard].sum()
                edge = mass[abs(x) >= P["end_site"] - P["outer_edge_strip"] + 1].sum()
                check(name, sigma, t, "normalization", abs(mass.sum()-1), P["bound_norm"])
                check(name, sigma, t, "unresolved_mass", unresolved, P["bound_guard"])
                check(name, sigma, t, "edge_strip_mass", edge, P["bound_edge_probability"])
                rows.append([name,sigma,t,"center","unresolved",unresolved,0.,0.])
                rows.append([name,sigma,t,"reference","zero_gap_tau",tau,tau,tau0])
                discrepancies = []
                mono_discrepancies = []
                diagnostics = []
                for i, (port, mask) in enumerate((("reflected", x < -P["guard_halfwidth"]),
                                                   ("transmitted", x > P["guard_halfwidth"]))):
                    result = summarize(wave[:,:,mask])
                    a, b, c = map(lambda z: dict(entries(z)), (result, avg[i], mono[i]))
                    keys = list(a)
                    for key in keys:
                        rows.append([name,sigma,t,port,key,a[key],b[key],c[key]])
                    diagnostics.extend([result[1], *result[2]])
                    discrepancies += [abs(result[1]-avg[i][1]), np.max(abs(result[0]-avg[i][0])),
                                      np.max(abs(result[2]-avg[i][2]))]
                    mono_discrepancies += [abs(result[1]-mono[i][1]), np.max(abs(result[2]-mono[i][2]))]
                    if i == 0:
                        if name == "no_rate_contrast":
                            check(name,sigma,t,"free_home_fringes",max(abs(result[2]-1)),P["bound_oracle"])
                        for which, exposure in (("packet",tau),("mono",tau0)):
                            errors = abs(result[2] - np.exp(-1j*READ_GAPS*exposure))
                            for label, error in zip(NAMES,errors):
                                check(name,sigma,t,f"{which}_{label}_common_interval",error,
                                      P["bound_reunion"],"physical")
                check(name,sigma,t,"finite_band_oracle",max(discrepancies),P["bound_oracle"])
                observations_by_time.append(np.array(diagnostics))
            if name == "held":
                width_mono.append(max(mono_discrepancies))
                width_oracle_mono.append(max(
                    max(abs(b[1]-c[1]), np.max(abs(b[2]-c[2]))) for b, c in zip(avg, mono)
                ))
            diff = max(abs(observations_by_time[1]-observations_by_time[0]))
            rows.append([name,sigma,t,"both","late_read_change",diff,0.,0.])
        if name == "held":
            check(name,24,max(P["late_times"]),"narrow_minus_broad_mono_discrepancy",
                  width_mono[1]-width_mono[0],0.)
            for width, value, predicted in zip(P["packet_density_position_sigmas"],width_mono,width_oracle_mono):
                rows.append([name,width,max(P["late_times"]),"both","max_mono_discrepancy",value,predicted,0.])
    return rows, checks


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default=ROOT, type=Path)
    args = parser.parse_args()
    rows, checks = simulate()
    tables = (("observations.csv", ("case","sigma","lab_readout","port","observable",
                                    "packet_or_diagnostic","stationary_finite_band","stationary_mono"), rows),
              ("checks.csv", ("case","sigma","lab_readout","family","quantity","value","strict_upper","verdict"),checks))
    for file, header, data in tables:
        with (args.out / file).open("w",newline="") as stream:
            writer = csv.writer(stream,lineterminator="\n")
            writer.writerow(header)
            writer.writerows(data)
