"""The synthetic apparatus. Launch commands and mirror are private to this model."""
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp

HERE=Path(__file__).resolve().parent
C=json.loads((HERE/"apparatus_settings.json").read_text())


def propagate(commands):
    # In lab coordinates a packet emitted at u satisfies t-x=u. The reflected
    # pilot returning from the stationary mirror satisfies t+x=2L (c=1).
    position, lab, mass, momentum = 0.,0.,C["M0"],0.
    elapsed, phase, survival = 0.,0.,1.
    reservoir=C["initial_reservoir_energy"]
    records=[]
    for idx, emission in enumerate([*commands,None]):
        energy=np.hypot(mass,momentum)
        velocity=momentum/energy
        def flow(t,y):
            return [velocity,mass/energy,C["omega"]*mass/energy,
                    -C["decay_hazard"]*mass/energy*y[3]]
        def contact(t,y):
            if emission is None: return t+y[0]-2*C["mirror_position"]
            return t-y[0]-emission
        contact.terminal=True
        contact.direction=1
        sol=solve_ivp(flow,(lab,12),[position,elapsed,phase,survival],events=contact,
                      max_step=.025,rtol=3e-12,atol=1e-13)
        if not sol.success or len(sol.t_events[0])!=1: raise ArithmeticError("no registered contact")
        lab=float(sol.t_events[0][0])
        position,elapsed,phase,survival=map(float,sol.y_events[0][0])
        if emission is not None:
            packet=C["packets"][idx]
            reservoir-=packet
            new_energy=energy+packet
            momentum+=packet
            new_mass=np.sqrt(new_energy**2-momentum**2)
            phase+=C["kappa"]*(new_mass-mass)
            mass=new_mass
        records.append({"lab":lab,"position":position,"proper":elapsed,"phase":phase,
                        "survival":survival,"E_bank":reservoir,"mass":mass,"p":momentum,
                        "kind":"capture" if emission is not None else "return"})
    return records


def calibration_only():
    # Independent sacrificial copies are read at each capture and at return.
    # Output contract excludes every position, trajectory and decay reading.
    rng=np.random.default_rng(517901)
    N=C["issue_number_each_cohort"]
    out={}
    for label,cmd in C["cases"].items():
        measures=[]
        for event in propagate(cmd):
            axes=[]
            for expectation in [np.cos(event["phase"]), np.sin(event["phase"])]:
                eta=C["gate_efficiency"]
                arr=rng.multinomial(N,[eta*(1+expectation)/2,eta*(1-expectation)/2,1-eta])
                axes.append(arr.tolist())
            measures.append({"X_plus_minus_missing":axes[0],"Y_plus_minus_missing":axes[1],
                             "bank_remaining":event["E_bank"],"kind":event["kind"]})
        out[label]=measures
    (HERE/"pilot.json").write_text(json.dumps(out,indent=2)+"\n")


def score_instrument():
    rng=np.random.default_rng(C["seed"])
    N=C["issue_number_each_cohort"]
    out={}
    for label,cmd in C["cases"].items():
        traj=propagate(cmd); end=traj[-1]
        eta=C["gate_efficiency"]
        counts=rng.multinomial(N,[eta*end["survival"],eta*(1-end["survival"]),1-eta])
        # Gate/data acquisition and mechanical mark have independent dropouts.
        nmark=int(rng.binomial(N,C["position_efficiency"]))
        out[label]={"decay_alive_dead_missing":counts.tolist(),"position_seen":nmark,
                    "position_missed":N-nmark,"endpoint_mark":round(end["position"]/C["ruler_pitch"]),
                    "audit_trajectory":traj,"N_per_terminal_reader":N}
    (HERE/"observations.json").write_text(json.dumps(out,indent=2)+"\n")

if __name__=="__main__":
    import sys
    if sys.argv[1:]==["pilot"]: calibration_only()
    elif sys.argv[1:]==["acquire"]: score_instrument()
    else: raise SystemExit("use pilot or acquire")
