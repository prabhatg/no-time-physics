import csv,json
from pathlib import Path
def load(p):return json.loads(Path(p).read_text())
def save(p,x):Path(p).write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
def write(p,rows):
 with open(p,'w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n');w.writeheader()
  for r in rows:w.writerow({k:format(float(v),'.13g') if isinstance(v,float) or type(v).__module__.startswith('numpy') else v for k,v in r.items()})
def read(p):
 with open(p,newline='') as f:return list(csv.DictReader(f))
def expid():return Path('id.txt').read_text().strip()
def length(c):return sum(h for h,f in c['pulses'])
def weights(c):
 import numpy as np
 w=np.diag([c['m']**-.5,c['M']**-.5]);k=c['k']
 eig,V=np.linalg.eigh(w@np.array([[k,-k],[-k,k+c['K']]])@w)
 return np.sqrt(eig),V,w
