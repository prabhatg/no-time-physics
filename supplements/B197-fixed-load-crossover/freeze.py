"""Generate fixed-load crossover registrations from prior commissioning only."""
import json
from pathlib import Path
import numpy as np
from apparatus import forecast, LABEL
from scipy.stats import chi2
cal=json.loads(Path('calibration.json').read_text())
def write(f,v):Path(f).write_text(json.dumps(v,indent=2,sort_keys=True,allow_nan=False)+'\n')
all_cases={};pred={}
for ix,r in enumerate([12.,6.]):
 for iy,ratio in enumerate([1.,2.]):
  base=dict(label='base',r=r,R=ratio,Omega=1.,load=1.,material=1.,swapped=False,interval=5.5,switch=1.,rearm=0.,N=120000,ruler_repeats=1200,seed=783000+ix*900+iy*700)
  for iz,(lab,alter) in enumerate([('port-swap',{'swapped':True}),('gap-swap',{'Omega':1.22})]):
   k=f'r{r:g}-ratio{ratio:g}-{lab}'
   # Each paired comparison has its own reference as well as its own intervention acquisition.
   x=dict(base,label=k+'-reference',seed=base['seed']+iz*3);y=dict(x,label=k+'-intervention',seed=x['seed']+1,**alter)
   all_cases[k]=[x,y];A=forecast('T470',x,cal);B=forecast('T470',y,cal)
   # Within-pair current sessions are independent. The previously commissioned parameter mean is shared.
   J=np.array(A['calibration_jacobian']);K=np.array(B['calibration_jacobian'])
   cross=J@(np.array(cal['cov'])/cal['sessions'])@K.T
   cov=np.array(A['cov'])+np.array(B['cov'])-cross-cross.T
   p=np.array(B['candidate'])-np.array(A['candidate']);v=np.array(B['rival'])-np.array(A['rival'])
   pred[k]={'channels':LABEL,'candidate':p.tolist(),'rival':v.tolist(),'difference_covariance':cov.tolist(),'shared_covariance_A_B':cross.tolist(),'half_95':(np.sqrt(chi2.ppf(.95,8)*np.diag(cov))).tolist(),'A':A,'B':B}
write('cases.json',all_cases);write('forecasts.json',pred)
