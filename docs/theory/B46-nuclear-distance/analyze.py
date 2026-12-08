"""Retrospective deuteron pole and tail comparison. Python standard library only."""
import csv
import json
import math
from pathlib import Path

PLANCK = 6.62607015e-34
LIGHT = 299792458
CHARGE = 1.602176634e-19
HBARC = PLANCK * LIGHT / (2 * math.pi * CHARGE) * 1e9


def load(name):
    return json.loads(Path(name).read_text())


def save(name, values):
    Path(name).write_text(json.dumps(values, indent=2, sort_keys=True) + "\n")


def table(name, rows):
    with Path(name).open("w", newline="") as f:
        writer = csv.DictWriter(f, rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows([{k: (format(v, ".12g") if isinstance(v, float) else v)
                           for k, v in row.items()} for row in rows])


def scattering(data):
    mn = PLANCK / data["n_wavelength_velocity_m2_s"]
    atomic_mass = PLANCK / data["Cs_recoil_m2_s"] / data["Cs133_mass_u"]
    proton, hydrogen = (atomic_mass * data[k] for k in ("proton_mass_u", "H1_atom_mass_u"))
    mean = data["bound_coherent_fm"] * hydrogen / (hydrogen + mn)
    second_moment = data["total_barn"] * 100 / (4 * math.pi)
    triplet = mean + math.sqrt((second_moment - mean**2) / 3)
    mu = proton * mn / (proton + mn) * LIGHT**2 / (1e6 * CHARGE)
    return triplet, mu


def shallow_pole(a, r, shape):
    # The branch connected continuously to the shallow quadratic root.
    def residual(k):
        return k - 1/a - r*k*k/2 + shape*k**4

    low, high = 0.1, 0.3
    assert residual(low) < 0 < residual(high)
    assert 1 - abs(r)*high - 4*abs(shape)*high**3 > 0
    for _ in range(70):
        mid = (low + high) / 2
        if residual(mid) > 0:
            high = mid
        else:
            low = mid
    return (low + high) / 2


def s_normalization(k, slope, eta=0.0):
    return math.sqrt(2*k / ((1 - 2*k*slope)*(1 + eta**2)))


def main():
    raw = load("calibration.json")
    central = {key: value for key, (value, _) in raw.items()}
    triplet, mu = scattering(central)
    spreads = []
    for key, (value, width) in raw.items():
        plus = scattering({**central, key: value + width})
        minus = scattering({**central, key: value - width})
        spreads.append([(p - m)/2 for p, m in zip(plus, minus)])
    ua, umu = (math.hypot(*diffs) for diffs in zip(*spreads))
    inputs = [("threshold_zero_range", triplet, ua, 0., 0.)]
    with Path("free_range_fits.csv").open() as f:
        for row in csv.DictReader(f):
            inputs.append((f"range_{row['Tmax_MeV']}MeV", float(row["a_t_fm"]),
                           float(row["u_a_t_fm"]), float(row["r0_t_fm"]), float(row["u_r0_t_fm"])))
    measured = load("measurements.json")
    observed = measured["anc"]["value"]
    uobserved = measured["anc"]["standard_uncertainty"]
    eta = measured["eta"]["value"]
    ueta = measured["eta"]["standard_uncertainty"]
    results, sensitivities = [], []
    for model, a, ua, r, ur in inputs:
        k = (2/a) / (1 + math.sqrt(1-2*r/a))
        assert abs(k - shallow_pole(a, r, 0)) < 1e-14
        denominator = 1 - k*r
        amplitude = s_normalization(k, r/2)
        dk_da, dk_dr = -1/(a*a*denominator), k*k/(2*denominator)
        # Chain rule on log(A) = (log(2k) - log(1-kr))/2.
        dA_dk = amplitude / (2*k*denominator)
        part_a = dA_dk * dk_da * ua
        part_r = (dA_dk * dk_dr + amplitude*k/(2*denominator)) * ur
        u_uncorrelated = math.hypot(part_a, part_r)
        corrected = s_normalization(k, r/2, eta)
        results.append(dict(model=model, a_fm=a, r_fm=r, k_per_fm=k, tail_length_fm=1/k,
                          AS_fm_mhalf=amplitude, u_AS_uncorrelated=u_uncorrelated,
                          u_AS_min_correlation=abs(abs(part_a)-abs(part_r)),
                          u_AS_max_correlation=abs(part_a)+abs(part_r),
                          AS_minus_target=amplitude-observed, percent_difference=(amplitude/observed-1)*100,
                          target_u=uobserved, eta_adjusted_AS=corrected,
                          u_from_eta=abs(corrected*eta*ueta/(1+eta**2))))
        if r:
            for shape in (-0.1, 0.1):
                shifted = shallow_pole(a, r, shape)
                varied = s_normalization(shifted, r/2 - 2*shape*shifted**2)
                sensitivities.append(dict(model=model, deformation="quartic_shape_fm3", coefficient=shape,
                                          k_per_fm=shifted, AS=varied, change_AS=varied-amplitude))
            for coefficient in (-1., 1.):
                # Delta F(x)=c*x^2*(x+k^2) holds the existing pole and both threshold parameters fixed.
                varied = s_normalization(k, r/2 + coefficient * k**4)
                sensitivities.append(dict(model=model, deformation="fixed_pole_c_fm5", coefficient=coefficient,
                                          k_per_fm=k, AS=varied, change_AS=varied-amplitude))
    table("results.csv", results)
    table("shape-sensitivity.csv", sensitivities)
    capture = load("capture.json")
    k_capture = math.sqrt(2*mu*capture["B_MeV"])/HBARC
    radius = 1/k_capture
    u_radius = radius*math.hypot(umu/mu, capture["u_MeV"]/capture["B_MeV"])/2
    norm = observed**2*(1+eta**2)
    rho_pole = radius - 2/norm
    u_rho = math.hypot(u_radius, 4*uobserved/(norm*observed),
                       4*eta*ueta/(norm*(1+eta**2)))
    save("joint-inference.json", dict(capture_tail_length_fm=radius, calibration_u_fm=u_radius,
                                    mu_MeV=mu, mu_u_MeV=umu, inferred_pole_range_fm=rho_pole,
                                    inferred_pole_range_nominal_u_fm=u_rho,
                                    assumptions="Nonrelativistic pole kinematics, conventional bound-state normalization; first-order independent supplied inputs."))
    assert all(x["u_AS_min_correlation"] <= x["u_AS_uncorrelated"] <= x["u_AS_max_correlation"]
               for x in results)


if __name__ == "__main__":
    main()
