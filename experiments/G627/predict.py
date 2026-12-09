"""Reconstruct the optical phase offset from projected orbital velocities."""
import json
import math
from pathlib import Path
def write(path,value):
    Path(path).write_text(json.dumps(value,indent=2,allow_nan=False)+'\n')
def predictions(inputs):
    P=inputs['P_day']*inputs['day_in_seconds']
    K=inputs['K1_km_s']
    c=inputs['c_km_s']
    out=[]
    for model in inputs['calibration_models']:
        q=model['q']
        value=P*K*(1-q)/(math.pi*c)
        # Contributions to the first-order prediction uncertainty (absolute s).
        parts=[value*inputs['sigma_P_day']/inputs['P_day'],
               value*inputs['sigma_K1_km_s']/K,
               P*K*model['sigma_q']/(math.pi*c)]
        obs=inputs['sigma_observed_s']
        # Bounds over any positive-semidefinite correlation matrix, obtained by
        # interpreting standard deviations as lengths of vectors.
        out.append(dict(radius_factor=model['radius_factor'],candidate_s=value,rival_s=0,
                        independent_residual_se_s=math.hypot(obs,*parts),
                        residual_se_min_s=max(0,obs-sum(parts)),residual_se_max_s=obs+sum(parts),
                        P_K_q_error_contributions_s=parts))
    return out
if __name__=='__main__':
    i=json.loads(Path('inputs.json').read_text())
    write('forecasts.json',predictions(i))
