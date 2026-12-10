"""Apply the registered region once to an issued clock ledger; all angles in radians."""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.stats import norm

BASE = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument('held',type=Path)
parser.add_argument('--out',type=Path,default=Path('score.json'))
args=parser.parse_args()
held=json.loads(args.held.read_text())
fc=json.loads((BASE/'frozen-forecast.json').read_text())
samples=('N_mid','N_mix','Hg')
modes=('linear','curve')
expected_cases={'idle','linear+','linear-','curve+','curve-'}
if set(held)!=expected_cases:
    raise ValueError('Held ledger has unexpected case set')
phase={}
variance={}
total=missing=0
for case, records in held.items():
    if set(records)!=set(samples): raise ValueError(f'incomplete samples in {case}')
    for sample in samples:
        xy=[]; vxy=[]
        if set(records[sample])!={'X','Y'}: raise ValueError('missing analyzer')
        for axis in ('X','Y'):
            counts=np.asarray(records[sample][axis])
            if counts.shape!=(3,) or not np.issubdtype(counts.dtype,np.integer) or np.any(counts<0):
                raise ValueError('invalid integer outcome cells')
            n=int(counts.sum())
            if n!=500000: raise ValueError('wrong issued denominator')
            total+=n; missing+=int(counts[2])
            mean=(counts[0]-counts[1])/n
            # Miss gets numerical zero for this signed readout. The two opposite
            # outcomes and the missing count remain in their raw issued cells.
            xy.append(mean); vxy.append(((counts[0]+counts[1])/n-mean**2)/(n-1))
        x,y=xy; vx,vy=vxy
        phase[case,sample]=float(np.arctan2(y,x))
        variance[case,sample]=(y*y*vx+x*x*vy)/(x*x+y*y)**2
def wrap(x):
    return np.arctan2(np.sin(x),np.cos(x))
meas=np.array([wrap(phase[m+'+',s]-phase[m+'-',s])/2 for m in modes for s in samples])
cv=np.diag([(variance[m+'+',s]+variance[m+'-',s])/4 for m in modes for s in samples])
fcv=np.array(fc['calibration_covariance'])
C=cv+fcv
pred=np.array(fc['mean']); resid=meas-pred
joint=float(resid@np.linalg.solve(C,resid)); maxse=float(np.sqrt(np.max(np.diag(C))))
z99=float(norm.ppf(.995))
def contrast(v,d,matrix):
    return {'value':float(v@d),'se':float(np.sqrt(v@matrix@v))}
dlin=np.array([-1,1,0,0,0,0])
dcur=np.array([0,0,0,-1,1,0])
linear=contrast(dlin,meas,cv); curved=contrast(dcur,meas,cv)
curved_pred=contrast(dcur,pred,fcv)
# Centroid-only rival lets the common curvature phase float freely; that term
# cancels in this measured contrast. Profile survey errors are used in the
# candidate region only, since the matched-centroid null is exactly zero.
rival_q=(curved['value']/curved['se'])**2
idle={}
for s,ref in zip(samples,(.08,.08,-.03)):
    err=float(wrap(phase['idle',s]-ref)); se=float(np.sqrt(variance['idle',s]))
    idle[s]={'phase':phase['idle',s],'se':se,'absolute_error_plus_99_halfwidth':abs(err)+z99*se}
spatial=fc['spatial_controls']
zsurvey=spatial['mix_minus_mid_mean_z_over_H']
sqsurvey=spatial['mix_minus_mid_mean_z_squared_over_H_squared']
ctrl={'spatial_centroid_99_interval_in_margin':bool(abs(zsurvey['mean'])+z99*zsurvey['sd']<.002),
      'spatial_second_moment_99_interval_in_margin':bool(abs(sqsurvey['mean']-1/70)+z99*sqsurvey['sd']<.002),
      'linear_clock_99_interval_in_margin':bool(abs(linear['value'])+z99*linear['se']<.008),
      'idle_clock_99_intervals_in_margin':bool(all(v['absolute_error_plus_99_halfwidth']<.010 for v in idle.values()))}
result={'issued':total,'missing':missing,'coordinate_order':fc['coordinate_order'],
        'odd_measured_rad':meas.tolist(),'odd_forecast_rad':pred.tolist(),
        'combined_covariance':C.tolist(),'counting_covariance':cv.tolist(),
        'candidate_Q6':joint,'candidate_limit':fc['candidate_joint_99_limit'],
        'max_combined_se':maxse,'max_combined_se_limit':fc['max_combined_phase_se_rad'],
        'candidate_pass':bool(joint<fc['candidate_joint_99_limit'] and maxse<fc['max_combined_phase_se_rad']),
        'linear_mix_minus_mid':linear,'curve_mix_minus_mid':curved,'curve_mix_minus_mid_forecast':curved_pred,
        'centroid_only_rival_Q1':rival_q,'rival_limit':fc['rival_contrast_99_limit'],
        'rival_rejected_on_curvature':bool(rival_q>fc['rival_contrast_99_limit']),
        'individual_idle_controls':idle,'equivalence_controls':ctrl,'all_controls_pass':all(ctrl.values())}
args.out.write_text(json.dumps(result,indent=2)+'\n')
