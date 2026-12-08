from pathlib import Path
from common import table,get,metric
from apparatus import apparatus
def run():
 exp=Path('id.txt').read_text().strip();d=get('design.json');raw=[];obs=[]
 if exp=='G225':
  p=get('literature.json');x=p['hold']
  obs.append(dict(case='Rb87',world='empirical',observable='G_atom',value=x['G_scaled'],sigma_device=x['sigma_scaled']))
  for name,t in [('torsion',p['calibration']),('atom',x)]:
   raw.append(dict(method=t['method'],G_scaled=t['G_scaled'],sigma_scaled=t['sigma_scaled'] if name=='atom' else t['G_scaled']*t['relative_sigma_ppm']*1e-6,doi=t['doi']))
 else:
  device=get('truth.json');# Independent device relation written c^4R0/G to E then G E/c².
  G=6.67430e-11;E=4*device['b51_device_energy_per_quantum']*d['c']**4*d['R0']/G*d['energy_fraction'];mu=G*E/d['c']**2
  for c in d['cases']:
   for world,eta in device['contrast'].items():
    v,r=apparatus(exp,mu,eta,c,d)
    for x in r:raw.append(dict(case=c['name'],world=world,mu_m3_s2=mu,**x))
    ref=v if exp=='G224' else apparatus(exp,mu,eta,c,d,rtol=1e-9)[0]
    for key,x in v.items():
     assert abs(ref[key]-x)<metric[key][1]*.01
     obs.append(dict(case=c['name'],world=world,observable=key,value=x,sigma_device=0.))
 table('observations.csv',obs);table('raw.csv',raw)
if __name__=='__main__':run()
