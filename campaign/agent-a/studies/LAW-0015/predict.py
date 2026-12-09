"""Inverse predictor. No source schedules, mirror location or target readouts."""
import json
import math
from pathlib import Path

import numpy as np

HERE=Path(__file__).resolve().parent
P=json.loads((HERE/"pilot.json").read_text())
C=json.loads((HERE/"calibration.json").read_text())
keys=list(P)
N=C["optical_phase_count_denominator_per_axis"]
phase_inputs=[]
variances=[]
for label in keys:
    for e in P[label]:
        X,Y=(e["X_plus_minus_missing"],e["Y_plus_minus_missing"])
        assert sum(X)==sum(Y)==N
        sx,sy=(X[0]-X[1])/N,(Y[0]-Y[1])/N
        phi=math.atan2(sy,sx)
        if phi<0: phi+=2*math.pi
        assert C["phase_branch"][0]<=phi<=C["phase_branch"][1]
        phase_inputs.append(phi)
        vx=((X[0]+X[1])/N-sx*sx)/N
        vy=((Y[0]+Y[1])/N-sy*sy)/N
        variances.append((sy*sy*vx+sx*sx*vy)/(sx*sx+sy*sy)**2)

def forecast(phase, z):
    omega=C["clock_omega_per_tick"]*(1+z[0])
    gain=C["clock_kick_rad_per_rest_energy"]*(1+z[1])
    hazard=C["survival_hazard_per_tick"]*(1+z[2])
    eta=C["decay_efficiency"]*(1+z[3])
    se=C["stage_efficiency"]*(1+z[4])
    pitch=C["stage_pitch"]
    m0=C["rest_energy_M0_c2"]
    out={};idx=0
    for label in keys:
        tau=0.; distance=0.; four_velocity=0.; speeds=[0.]
        for point in P[label]:
            phi=phase[idx];idx+=1
            U=C["bank_initial"]-point["bank_remaining"]
            energy=m0+U
            mass=math.sqrt(energy*energy-U*U)
            rest_heat=mass-m0
            elapsed=(phi-gain*rest_heat)/omega
            distance+=four_velocity*(elapsed-tau)
            tau=elapsed
            four_velocity=U/mass
            if point["kind"]=="capture":speeds.append(four_velocity)
        uniform=tau*sum(speeds)/len(speeds)
        out[label]={"tau":tau,"invariant_heat":rest_heat,"source_photon_energy":U,
          "issued_survival":eta*math.exp(-hazard*tau),
          "phase_only_survival":eta*math.exp(-hazard*phi/omega),
          "all_lab_energy_as_heat_survival":eta*math.exp(-hazard*(phi-gain*U)/omega),
          "issued_position":se*distance, "terminal_equal_spacing_position":se*uniform,
          "predicted_position_before_quantization":distance}
    return out

z0=np.zeros(5);z=np.asarray(phase_inputs);pred=forecast(z,z0)
def observables(zv):
    result=forecast(zv[:-5],zv[-5:])
    return np.array([result[k][name] for k in keys for name in ("issued_survival","issued_position")])
base=np.r_[z,z0]
cols=[(observables(base+1e-6*v)-observables(base-1e-6*v))/2e-6 for v in np.eye(len(base))]
J=np.array(cols).T
cov=np.diag(variances+[C["uniform_shared_halfwidth_fractional_rate_gain"]**2/3]*5)
out={"case_order":keys,"nominal":pred,"pred_covariance_channels":["issued_survival","issued_position"],
     "nominal_pilot_phases_rad":phase_inputs,"combined_first_order_pilot_and_common_covariance":(J@cov@J.T).tolist()}
(HERE/"forecasts.json").write_text(json.dumps(out,indent=2)+"\n")
