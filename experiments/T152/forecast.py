from common import *
from physics import orbit,physical
from ledger import make_events,selected

RULES={'T152':['matched','empty','double','delayed'],'T153':['matched','equal_yield','delayed'],'T154':['matched','mean_interval','delayed'],'G216':['matched','empty','double','twice_rod','delayed'],'G217':['matched','empty','double','delayed','heat_settle']}
def scope(kind,d):
 if kind=='G216':return {k:v for k,v in d.items() if k.split('/')[0] in ('radar','rod')}
 if kind=='T154':return {k:v for k,v in d.items() if k.startswith('frequency/')}
 if kind=='G217':return {k:v for k,v in d.items() if k.split('/')[0] not in ('rod','radar','frequency')}
 return {}
def build(kind,kap,rule):
 out=[]
 for layout,s in CASES.items():
  k=0. if rule=='empty' else (2*kap if rule=='double' else kap)
  pred=scope(kind,physical(s,k,rule)) if kind in ('G216','G217','T154') else {}
  if rule=='twice_rod':
   for r in s['planes']:pred[f'radar/{r}']=2*pred[f'rod/{r}']
  if rule=='heat_settle':
   shift=.5*pred['receiver_bond'];pred['receiver_bond']-=shift;pred['receiver_heat']+=shift
  if kind.startswith('T'):
   branches=make_events(s,lambda u,v: orbit(s,k,u,v,rule));meters,_,_=selected(kind,branches,rule);pred.update(meters)
  for key,z in pred.items():
   z=complex(z);out.append(dict(layout=layout,model=rule,obs=key,real=z.real,imag=z.imag))
 return out
def main():
 kind=Path('experiment.txt').read_text().strip();fit=json.loads(Path('source-meter.json').read_text())['fit']
 counts=[]
 for rule in RULES[kind]:counts+=build(kind,fit['energy_per_quantum'],rule)
 write('predictions.csv',counts)
 sensitivity=[]
 for label,k in zip(('low95','high95'),fit['ci95']):
  for row in build(kind,k,'matched'):
   sensitivity.append(dict(row,model=label))
 write('sensitivity.csv',sensitivity)
if __name__=='__main__':main()
