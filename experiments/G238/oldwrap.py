"""Funded and unfunded miniature cyclic-flux loop with local terminal energy meters."""
import numpy as np,csv,json
from pathlib import Path
from highloop import main as inherited
def main():
 inherited();cfg=json.loads(Path('wrap-source.json').read_text());k,c,d=[cfg[n] for n in ('kappa','chi','delta')]
 rng=np.random.default_rng(cfg['seed']);rows=[]
 for analyzer,plate in [('cos',1),('sin',1j)]:
  for q0 in (4,1):
   amps={}
   def put(key,value):amps[key]=amps.get(key,0)+value
   for L,R in ((-2,2),(2,-2)):
    if q0<2:
     put(('feeder_refused',L,R,0,q0,0,0),1/np.sqrt(2));continue
    for j,w in enumerate((1,2)):
     old=(L,R)[j];new=(old-1+2)%5-2;f=[L,R];f[j]=new
     q=q0-2-w*(new*new-old*old);assert 2<=q<=8
     angle=w*(k*(old*old+new*new)/2+c*(max(abs(old),abs(new))==2)+d*(old==-2 and new==2))
     for port in (0,1):
      # 1/sqrt(2) from source superposition, balanced launch, balanced readout.
      a=(plate*(-1 if port else 1) if j else 1)*np.exp(-1j*angle)/np.sqrt(8)
      put(('recorded',*f,port,q-2,2,2),a)
   keys=sorted(amps);p=[abs(amps[key])**2 for key in keys]
   count=rng.multinomial(cfg['launches'],p)
   for key,n in zip(keys,count):
    tag,L,R,port,q,feeder,latch=key
    rows.append((analyzer,q0,tag,L,R,port,q,feeder,latch,int(L==R==2),n))
 with open('wrap-counts.csv','w') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(['analyzer','initial_Q','event','left_E','right_E','port','final_Q','feeder_Q_cost','latch_Q_cost','selected','count']);w.writerows(rows)
if __name__=='__main__':main()
