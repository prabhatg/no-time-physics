"""Compare frozen forecasts to transcribed published summary estimates."""
import csv
import json
import math
from pathlib import Path
from statistics import NormalDist
import numpy as np

with open('publication.csv') as stream:
    source={(r['observable'],r['charge']):(float(r['value']),float(r['one_standard_error']))
            for r in csv.DictReader(stream)}
cfg=json.loads(Path('standards.json').read_text())
forecast=json.loads(Path('forecasts.json').read_text())
crit=NormalDist().inv_cdf((1+cfg['confidence'])/2)
ratio,err=source['ec_ratio','h_over_he']
h,hs=source['electron_capture','hydrogen']
he,hes=source['electron_capture','helium']
# Matrix check independent of the dimension-counting predictor. Construct
# the total F^2 operator and project onto the allowed F=1/2 eigenstates.
raise_i=np.array([[0,math.sqrt(2),0],[0,0,math.sqrt(2)],[0,0,0]],complex)
raise_e=np.array([[0,1],[0,0]],complex)
def generators(plus,z):
    return ((plus+plus.T.conj())/2,(plus-plus.T.conj())/(2j),np.diag(z))
total=[np.kron(ii,np.eye(2))+np.kron(np.eye(3),ee)
       for ii,ee in zip(generators(raise_i,[1,0,-1]),generators(raise_e,[.5,-.5]),strict=True)]
eig,vec=np.linalg.eigh(sum(a@a for a in total))
q=vec[:,np.isclose(eig,.75)]
projector=q@q.conj().T
rh=projector/np.trace(projector)
rhe=np.eye(6)/6
spin_check=(np.trace(projector@rh)/(2*np.trace(projector@rhe))).real
assert math.isclose(float(spin_check),forecast['ec']['spin_sector']['ratio'],abs_tol=1e-12)
out={'critical_z':crit,'matrix_ratio_check':float(spin_check),'authors_ratio':ratio,
     'table_rate_ratio':h/he,'ec':{},'beta':{}}
rows=[]
for law,info in forecast['ec'].items():
    r=info['ratio']
    z=(ratio-r)/err
    low,high=info['ratio_envelope']
    nearest=min(max(ratio,low),high)
    out['ec'][law]=dict(prediction=r,z=z,inside99=abs(z)<=crit,
                        z_nearest_across_density_envelope=(ratio-nearest)/err,
                        any_inside99=abs(ratio-nearest)<=crit*err,
                        rate_residual_per_second=h-r*he)
    rows.append(['EC H/He',law,ratio,r,z,abs(z)<=crit,'published one-sigma ratio'])
hb,hse=source['beta_plus','hydrogen']
heb,hese=source['beta_plus','helium']
bare,bse=source['beta_plus','bare']

def diagnostic(target,starget,cal,scal,r):
    residual=target-r*cal
    # Cauchy bound over every unknown cross-fit correlation coefficient rho.
    smax=starget+abs(r)*scal
    sind=math.hypot(starget,r*scal)
    return {'residual':residual,'unknown_covariance_max_se':smax,'independent_fit_se':sind,
            'minimum_abs_z':abs(residual)/smax,'signed_z_if_independent':residual/sind,
            'reject_for_all_rho':abs(residual)>crit*smax}

for law,info in forecast['beta_H_from_He'].items():
    r=info['ratio']
    d=diagnostic(hb,hse,heb,hese,r)
    rr=[r*lo for lo in cfg['sensitivity_beta_charge_ratio']]
    # The ratio nearest to the observed ratio minimizes |z| also under this
    # positive, affine worst-case variance envelope.
    nearest=min(max(hb/heb,rr[0]),rr[1])
    d['nearest_with_screening']=diagnostic(hb,hse,heb,hese,nearest)
    d['screened_ratio_envelope']=rr
    d['nearest_screened_ratio']=nearest
    out['beta'][law]=d
    rows.append(['beta H from He',law,hb,r*heb,d['minimum_abs_z'],not d['reject_for_all_rho'],
                 'minimum absolute z over unknown correlation'])
out['beta']['bare_to_H_control']=diagnostic(hb,hse,bare,bse,1.)
out['beta']['bare_to_He_control']=diagnostic(heb,hese,bare,bse,1.)
Path('score.json').write_text(json.dumps(out,indent=2)+'\n')
with open('scores.csv','w',newline='') as stream:
    w=csv.writer(stream)
    w.writerow(['channel','model','published','forecast','z','inside_or_not_robustly_excluded','uncertainty'])
    w.writerows(rows)
