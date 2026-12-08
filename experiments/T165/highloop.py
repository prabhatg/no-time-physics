"""Generate local short-loop terminal records from two coherent Gauss-allowed sectors."""
import numpy as np,csv,json
from pathlib import Path
from lowloop import main as inherited
def main():
 inherited()
 cfg=json.loads(Path('high-source.json').read_text());k,chi=cfg['kappa'],cfg['chi']
 rng=np.random.default_rng(cfg['seed']);rows=[]
 for label,weights,before,phase in [('low_cos',(1,3),(0,1),1),('high_cos',(1,2),(-1,2),1),('high_sin',(1,2),(-1,2),1j)]:
  amps=[]
  for w,e in zip(weights,before):
   after=e-1;amps.append(np.exp(-1j*w*(k*(e*e+after*after)/2+chi*(max(abs(e),abs(after))==2))))
  a,b=amps;b*=phase
  counts=rng.multinomial(cfg['launches'],[abs(a+b)**2/8,abs(a-b)**2/8,.5])
  rows.append((label,*counts))
 with open('quadratures.csv','w') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(['setting','plus','minus','other']);w.writerows(rows)
if __name__=='__main__': main()
