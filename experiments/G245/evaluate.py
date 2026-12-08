from base import load,write,expid
from apparatus import simulate
def run():
 d=load('design.json');hw=load('hardware.json');e=expid();rows=[];raw=[]
 if e=='G245':
  p=load('published.json');a=load('cal-input.json')
  for k,x,s in [('recoil_1e7',p['neutron_h_over_m']*1e7,p['sigma_neutron_h_over_m']*1e7),('effective_g',p['neutron_effective_g'],p['sigma_neutron_effective_g'])]:
   rows.append(dict(case='Grenoble',boundary='empirical',observable=k,value=x,sigma=s))
  for k,x,s in [('Cs_recoil',a['cs_recoil'],a['cs_recoil_sd']),('Cs_mass_u',a['ArCs'],a['s_ArCs']),('neutron_mass_u',a['Arn'],a['s_Arn']),('neutron_recoil',p['neutron_h_over_m'],p['sigma_neutron_h_over_m']),('local_g',a['local_g'],a['local_g_sd']),('neutron_g_fit',p['neutron_effective_g'],p['sigma_neutron_effective_g'])]:raw.append(dict(quantity=k,value=x,sigma=s))
 else:
  for c in d['cases']:
   for b in d['boundaries']:
    obs,t=simulate(d,hw,c,b,2e-12);low,_=simulate(d,hw,c,b,2e-9)
    for k,v in obs[e].items():
     assert abs(low[e][k]-v)<5e-7
     rows.append(dict(case=c,boundary=b,observable=k,value=v,sigma=0.))
    raw.extend(dict(case=c,boundary=b,**r) for r in t)
 write('observations.csv',rows);write('raw.csv',raw)
if __name__=='__main__':run()
