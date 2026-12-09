"""Forecast signed phase from independent position survey and measured field maps."""
import json
from pathlib import Path
import numpy as np
from scipy.stats import chi2

BASE = Path(__file__).resolve().parent
DRAWS = 16000
rng = np.random.default_rng(654311453)
std = json.loads((BASE/'standards.json').read_text())
survey = np.load(BASE/'position-counts.npz')
pos = std['position_instrument']
z = np.array(pos['z_edges']); z = (z[1:]+z[:-1])/2
r = np.array(pos['r_edges']); r = (r[1:]+r[:-1])/2
zz,rr = np.meshgrid(z,r,indexing='ij')
basis = np.stack([zz,zz**2,rr,rr**2],axis=-1).reshape((-1,4))
scale = 1+rng.normal(0,pos['fractional_ruler_sd'],DRAWS)
dz = rng.normal(0,pos['common_z_zero_sd_in_H'],DRAWS)
dr = rng.normal(0,pos['common_r_zero_sd_in_H'],DRAWS)
mom = {}
for shell in ('low','mid','high','Hg'):
    bins = survey[shell].ravel(); n = bins.sum(); p = bins/n
    means = p@basis
    cen = basis-means
    cov = (cen.T*p)@cen/(n-1)
    u = rng.multivariate_normal(means,cov,DRAWS)
    zphys = u[:,0]*scale + dz
    z2phys = u[:,1]*scale**2 + 2*scale*dz*u[:,0]+dz**2
    r2phys = u[:,3]*scale**2 + 2*scale*dr*u[:,2]+dr**2
    mom[shell] = np.stack((zphys,z2phys,r2phys),axis=1)
blend = std['blend']
p_upper = rng.beta(blend['upper_count']+.5,blend['issued']-blend['upper_count']+.5,DRAWS)
n_mix = (1-p_upper[:,None])*mom['low'] + p_upper[:,None]*mom['high']
spatial = n_mix-mom['mid']
cal = std['clock_standards']
field = std['field_map']
# Common draws preserve correlations across both clocks and both coil polarities.
conversion = cal['neutron_gamma_abs_rad_s_T']*cal['hold_s']*1e-12
for err in (cal['neutron_gamma_fractional_sd'],cal['fractional_common_gate_sd'],field['common_fractional_gain_sd']):
    conversion = conversion*(1+rng.normal(0,err,DRAWS))
hg_ratio = rng.normal(cal['mercury_over_neutron'],cal['ratio_sd'],DRAWS)
phi = {}
vis = {}
for case in ('linear+','linear-','curve+','curve-'):
    data = np.array([row[1:] for row in field['rows_case_z_r_pT'] if row[0]==case])
    u,v,B = data.T
    X = np.stack([np.ones_like(u),u,u**2-v**2/2],axis=1)
    beta = np.linalg.lstsq(X,B,rcond=None)[0]
    coeff = rng.multivariate_normal(beta,field['white_sd_pT']**2*np.linalg.inv(X.T@X),DRAWS)
    b,g,k = (coeff*conversion[:,None]).T
    spin={}
    for shell,m in mom.items():
        phase = b+g*m[:,0]+k*(m[:,1]-m[:,2]/2)
        spin[shell] = np.exp(1j*phase*(hg_ratio if shell=='Hg' else 1))
    amps = [spin['mid'],(1-p_upper)*spin['low']+p_upper*spin['high'],spin['Hg']]
    phi[case] = np.stack([np.angle(a) for a in amps],axis=1)
    vis[case] = np.mean(np.stack([abs(a) for a in amps],axis=1),axis=0).tolist()
draws = np.concatenate([(phi[mode+'+']-phi[mode+'-'])/2 for mode in ('linear','curve')],axis=1)
spatial_label=['mix_minus_mid_mean_z_over_H','mix_minus_mid_mean_z_squared_over_H_squared']
result = {'coordinate_order':[m+' '+s for m in ('linear','curve') for s in ('N_mid','N_mix','Hg')],
          'mean':draws.mean(axis=0).tolist(),'calibration_covariance':np.cov(draws.T).tolist(),
          'per_case_intrinsic_visibility_mid_mix_Hg':vis,'shared_draw_count':DRAWS,
          'spatial_controls': dict(zip(spatial_label,[{'mean':float(np.mean(x)),'sd':float(np.std(x,ddof=1))}
                                                        for x in spatial[:,:2].T])),
          'candidate_joint_99_limit':float(chi2.ppf(.99,6)), 'rival_contrast_99_limit':float(chi2.ppf(.99,1)),
          'max_combined_phase_se_rad':.003,
          'nominal_curvature_mix_minus_mid':4/70.,'centroid_rival_curvature_mix_minus_mid':0}
(BASE/'frozen-forecast.json').write_text(json.dumps(result,indent=2)+'\n')
