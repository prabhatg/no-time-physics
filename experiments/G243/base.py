import csv,json
from pathlib import Path
import numpy as np
def load(p):return json.loads(Path(p).read_text())
def save(p,o):Path(p).write_text(json.dumps(o,indent=2,sort_keys=True)+'\n')
def write(p,rr):
 with open(p,'w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=rr[0],lineterminator='\n');w.writeheader()
  for r in rr:w.writerow({k:format(float(v),'.14g') if isinstance(v,(float,np.floating)) else v for k,v in r.items()})
def read(p):
 with open(p,newline='') as f:return list(csv.DictReader(f))
def expid():return Path('id.txt').read_text().strip()
def times(d,h,c):
 return [v+(n*2*np.pi/d['witness_omega'] if c=='wide' else 0.) for v,n in zip(h['short'],h['wide_extra'])]
