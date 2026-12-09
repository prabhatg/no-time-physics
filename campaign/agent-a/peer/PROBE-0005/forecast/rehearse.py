"""Analytic public-law fixture. No PROBE-0005 observations involved."""
import numpy as np
from predict import predict

units = {'t': 'counter interval', 'x': 'fiducial length', 'c': 'fiducial length / counter interval'}
rows, axes, noise, loading = [], [], [], []
for site, factor in [('resolved',1.0),('slow',.03)]:
    cal_t = np.array([.45,.9,1.6,2.2,3.1])*factor
    for i,t in enumerate([*cal_t, 2.7*factor, None]):
        held = i >= len(cal_t)
        length = float(1.2**2*(np.cosh(t/(2*1.2))-1)) if t is not None else None
        key = site+str(i)
        rows.append(dict(id=key,site=site,role='hold' if held else 'cal', t=t, x=None if held else length))
        if t is not None:
            axes.extend([(key,'t'),(key,'x')])
            noise.extend([.00003*factor, .00003*factor**2])
            loading.extend([[.0002*t,0],[0,.0002*length]])
# A shared gain at each reference, with cross-instrument correlation.
u=np.array(loading)
cov=np.diag(np.array(noise)**2)+u@np.array([[1.,.3],[.3,1.]])@u.T
p=dict(schema='agent-a-probe-5-public-v1',rows=rows, coordinates=axes,
       covariance=cov.tolist(),units=units,supplied_c=1.)
result=predict(p, samples=24)
r,s=result['sites']['resolved'],result['sites']['slow']
assert abs(r['a']-1.)<1e-5 and abs(r['c_hat']-1.2)<1e-4
assert r['reject_supplied_c'] and s['c_unbounded_above_at_threshold']
assert r['held_missing_counter']==['resolved6'] and s['held_missing_counter']==['slow6']
assert np.linalg.eigvalsh(result['joint_prediction_error_covariance']).min()>0
print('Analytic fixture passed: identified c=1.2 on the relativistic branch, bounded curvature unresolved on the slow branch, both missing counters retained; joint error PSD.')
