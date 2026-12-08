"""Threshold scattering and the shallow effective-range pole, with SI constants."""
import csv
import json
import math
from pathlib import Path

H = 6.62607015e-34
C = 299792458
E = 1.602176634e-19
HBARC = H*C/(2*math.pi*E)*1e9  # J m -> MeV fm


def from_threshold(data):
    mn = H / data["n_wavelength_velocity_m2_s"]
    atomic_mass_unit = H / data["Cs_recoil_m2_s"] / data["Cs133_mass_u"]
    mp = data["proton_mass_u"] * atomic_mass_unit
    mh = data["H1_atom_mass_u"] * atomic_mass_unit
    mu = mn*mp/(mn+mp) * C**2/(1e6*E)
    mean = data["bound_coherent_fm"]*mh/(mh+mn)
    second = data["total_barn"]*100/(4*math.pi)
    split = math.sqrt((second-mean**2)/3)
    triplet,singlet = mean+split,mean-3*split
    alt_t,alt_s = mean-split,mean+3*split
    assert abs((3*triplet+singlet)/4-mean)<1e-12
    assert abs((3*triplet**2+singlet**2)/4-second)<1e-12
    return dict(free_coherent_fm=mean,triplet_fm=triplet,singlet_fm=singlet,
        alternate_triplet_fm=alt_t,alternate_singlet_fm=alt_s,
        mu_MeV=mu,threshold_B_MeV=HBARC**2/(2*mu*triplet**2))


def pole(a,r):
    return (2/a)/(1+math.sqrt(1-2*r/a))


def main():
    inputs = json.loads(Path("calibration.json").read_text())
    central = {k:v for k,(v,_) in inputs.items()}
    pred = from_threshold(central)
    unc = {k:0. for k in pred}
    for key,(value,width) in inputs.items():
        up = from_threshold(dict(central,**{key:value+width}))
        down = from_threshold(dict(central,**{key:value-width}))
        for quantity in pred:
            unc[quantity] += ((up[quantity]-down[quantity])/2)**2
    mu = pred["mu_MeV"]
    results = {"threshold":pred,"calibration_u":{k:math.sqrt(v) for k,v in unc.items()},"free_range":[]}
    for row in csv.DictReader(Path("free_range_fits.csv").open()):
        a,r = float(row["a_t_fm"]),float(row["r0_t_fm"])
        da,dr = float(row["u_a_t_fm"]),float(row["u_r0_t_fm"])
        k = pole(a,r)
        energy = HBARC**2*k*k/(2*mu)
        denom = 1-r*k
        dBa = abs(2*energy/k*da/(a*a*denom))
        dBr = abs(energy*k*dr/denom)
        results["free_range"].append(dict(cutoff_MeV=int(row["Tmax_MeV"]),kappa_per_fm=k,B_MeV=energy,
                nominal_u_uncorrelated_MeV=math.hypot(dBa,dBr),nominal_u_max_covariance_MeV=dBa+dBr))
    Path("predictions.json").write_text(json.dumps(results,indent=2)+"\n")

if __name__=="__main__":
    main()
