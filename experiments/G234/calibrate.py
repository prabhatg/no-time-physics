"""Physically distinct short reference phase and spring meter. No held records."""
import numpy as np
from common import load,save,write
def main():
 d=load('design.json');a=load('truth.json')['reference_phase_per_unit_action'];rng=np.random.default_rng(d['reference_seed'])
 rows=[];xs=[];ys=[]
 for j in range(d['n_blocks']):
  # An unknown phase-zero drift is common to a signed pair only.
  dur=(.75,1.1,1.35,1.6)[j%4];offset=rng.normal(0,.09);vals=[]
  for sign in (1,-1):
   lo,hi=(.48,1.03) if sign==1 else (1.03,.48)
   f0=d['spring_reference']*lo;f1=d['spring_reference']*hi
   w=(f0+f1)*(hi-lo)/2
   y=offset+a*w*dur+rng.normal(0,d['phase_noise']);vals.append((w*dur,y))
   rows.append(dict(block=j,sign=sign,start_mark=lo,end_mark=hi,start_force=f0,end_force=f1,dwell=dur,interferometric_phase_rad=y))
  xs.append(vals[0][0]-vals[1][0]);ys.append(vals[0][1]-vals[1][1])
 x=np.array(xs);y=np.array(ys);hat=x@y/(x@x);se_noise=np.sqrt(2)*d['phase_noise']/np.linalg.norm(x)
 sigma=np.hypot(se_noise,hat*d['ruler_fractional_sigma'])
 write('reference.csv',rows);save('calibration.json',dict(chi=hat,sigma=sigma,phase_standard=se_noise,ruler_standard=hat*d['ruler_fractional_sigma'],ci95=[hat-1.96*sigma,hat+1.96*sigma],blocks=len(x),reference_action_Js=d['action_unit_Js']))
if __name__=='__main__':main()
