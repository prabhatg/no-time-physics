import numpy as np
from base import load,write,expid
from forecast_kernel import calc
def run():
 d=load('design.json');e=expid();z=load('calibration.json');out=[]
 def row(c,b,m,k,f,s=0.):out.append(dict(case=c,boundary=b,model=m,observable=k,prediction=f,sigma_cal=s))
 if e=='G245':
  a=load('cal-input.json');R=a['cs_recoil']*a['ArCs']/a['Arn'];dg=a['local_g_sd'];g=a['local_g']
  # Worst-sign covariance bound among the three calibration factors.
  sig=R*sum([a['cs_recoil_sd']/a['cs_recoil'],a['s_ArCs']/a['ArCs'],a['s_Arn']/a['Arn']])
  for m,b,h in [('shared',1.,1.),('old_degeneracy',1.02,1.02**2),('gravity_only',1.02,1.)]:
   row('Grenoble','empirical',m,'recoil_1e7',h*R*1e7,h*sig*1e7)
   row('Grenoble','empirical',m,'effective_g',b*g/np.sqrt(h),b*dg/np.sqrt(h))
 else:
  models={'T180':['metered','old_product','osc_only'],'T181':['metered','old_product','osc_only'],'G243':['metered','osc_only','sealed'],'G244':['metered','sealed','no_recovery','old_product']}[e]
  for c in d['cases']:
   for b in d['boundaries']:
    for m in models:
     chi=z['chi'];g=z['third_gap_fraction']
     if m=='old_product':g*=chi/z['old_phase_gain'];chi=z['old_phase_gain']
     v=calc(d,c,b,g,chi,m)[e]
     for k,f in v.items():row(c,b,m,k,f)
 write('predictions.csv',out)
if __name__=='__main__':run()
