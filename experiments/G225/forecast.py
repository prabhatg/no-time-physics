from pathlib import Path
from common import get,table,source,metric
from theory import forecast
def run():
 exp=Path('id.txt').read_text().strip();d=get('design.json');rows=[]
 def add(c,model,k,central,lower,upper):
  rows.append(dict(case=c,model=model,observable=k,unit=metric[k][0],forecast=central,sigma_cal=abs(upper-lower)/2,at_minus_sigma=lower,at_plus_sigma=upper))
 if exp=='G225':
  t=get('torsion.json');G=t['G_scaled'];sg=G*t['relative_sigma_ppm']*1e-6
  for name,bias in [('universal',0.),('positive_bias',.001),('negative_bias',-.001)]:
   add('Rb87',name,'G_atom',G*(1+bias),(G-sg)*(1+bias),(G+sg)*(1+bias))
 else:
  kfit,err=source()
  for c in d['cases']:
   for model,eta in [('universal',0.),('selective',.35)]+([('canonical',0.)] if exp=='G224' else []):
    v,lo,hi=[forecast(exp,x,eta,c,d,model) for x in [kfit,kfit-err,kfit+err]]
    for key in v:add(c['name'],model,key,v[key],lo[key],hi[key])
 table('predictions.csv',rows)
if __name__=='__main__':run()
