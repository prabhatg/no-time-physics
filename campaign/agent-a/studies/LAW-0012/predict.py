"""Relational forecast from local race odds, finite Fourier modes and routing records."""
from pathlib import Path
from fractions import Fraction
import json
import argparse
import numpy as np
BASE=Path(__file__).resolve().parent
D=json.loads((BASE/"design.json").read_text())
R=json.loads((BASE/"routes.json").read_text())
C=json.loads((BASE/"calibration.json").read_text())


def ratios(p):
    reverse_to_forward=(1-p[0])/p[0]
    parity=2*p[1]-1
    forward=(1/parity-1)/(2*(1+reverse_to_forward))
    backward=forward*reverse_to_forward
    decay=forward*p[2]/(1-p[2])
    return forward,backward,decay


def forecast(case, rates):
    Ks=np.array(R["stage_counts"])
    if case["route"]=="fixed3":
        Ks=np.array([3])
        w=np.ones(1)
    else:
        w=np.array([float(Fraction(k)) for k in R[case["route"]+"_fraction"]])
    common=case["common_factor"]
    f,b,decay=rates
    f*=case["rotor_factor"]*common
    b*=case["rotor_factor"]*common
    decay*=case["decay_factor"]*common
    nu=common
    roots=np.exp(2j*np.pi*np.arange(4)/4)
    def terminal(z):
        transfer=nu/(nu+z+f*(1-roots)+b*(1-roots.conj()))
        modes=np.array([w@(h**Ks) for h in transfer])
        return np.fft.fft(modes).real/4
    phase=terminal(0)
    alive=terminal(decay)
    cells=np.stack([phase-alive,alive],axis=1)
    mean=float(w@Ks)
    return {"phase_probs":phase.tolist(),"survival":float(sum(alive)),
            "phase_by_dead_alive":cells.tolist(),"mean_stages":mean,
            "mean_signed_rotor_fwd_minus_rev":float(mean*(f-b)/nu),
            "mean_irreversible_decay_quanta":float(1-sum(alive))}


def summary():
    p=np.array(list(C["count"].values()))/C["cohort_n"]
    rates=ratios(p)
    cases={}
    order=[]
    for name,c in D["cases"].items():
        measured=forecast(c,rates)
        nominal=forecast(c,(1.,.25,1/9))
        # Rival collapses B to A based on equality of registered first-instrument features;
        # controls use their actual external settings and same route replacement.
        copy=dict(c)
        if c["route"]=="B": copy["route"]="A"
        cases[name]={"ordered_races":measured,"nominal_apparatus_expectation":nominal,
                     "single_rotor_equivalence":forecast(copy,rates)}
        order.extend(f"{name}:phase{j}:{label}" for j in range(4) for label in ["dead","alive"])
    def joint(pp):
        return np.concatenate([np.ravel(forecast(c,ratios(pp))["phase_by_dead_alive"])
                               for c in D["cases"].values()])
    step=1e-6
    jac=np.column_stack([(joint(p+e*step)-joint(p-e*step))/(2*step) for e in np.eye(3)])
    ccov=(jac*(p*(1-p)/C["cohort_n"]))@jac.T
    covariance=ccov.copy()
    for i,c in enumerate(D["cases"].values()):
        prob=np.ravel(forecast(c,rates)["phase_by_dead_alive"])
        covariance[i*8:i*8+8,i*8:i*8+8]+=(np.diag(prob)-np.outer(prob,prob))/D["issues_per_case"]
    return {"calibrated_ratios_to_advance":dict(zip(["forward","reverse","decay"],map(float,rates),strict=True)),
            "cases":cases,"joint_order":order,"predictive_covariance":covariance.tolist(),
            "common_calibration_covariance":ccov.tolist(),"max_joint_cell_total_se":float(np.sqrt(np.diag(covariance)).max())}


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.parse_args().out.write_text(json.dumps(summary(),indent=2,allow_nan=False)+"\n")
