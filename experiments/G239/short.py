"""Exact same two wrapped arms, feeder and latch; change only charged input preparation."""
import numpy as np,csv,json
from pathlib import Path
from oldwrap import main as inherited
def probabilities(q,phi):
 # Observer probabilities by local outcome, including sectors that refund field energy.
 out={}
 for an,z in [('cos',1),('sin',1j)]:
  for ch in (0,1):
   out[an,2,2,ch,q-2]=abs(1+(-1)**ch*z*np.exp(-1j*phi))**2/8
   out[an,-2,1,ch,q+4]=.125;out[an,1,-2,ch,q+1]=.125
 return out
def physical(cfg,q,zeta):
 # Coherent quantum loop generation using separate histories and explicit source capacity.
 out={}
 for an,z in [('cos',1),('sin',1j)]:
  amp={}
  for L,R in ((-2,2),(2,-2)):
   for j,w in enumerate((1,2)):
    a=(L,R)[j];b=(a-1+2)%5-2;f=[L,R];f[j]=b
    nxt=q-w*(b*b-a*a);assert 2<=nxt<=18
    phase=w*(cfg['kappa']*(a*a+b*b)/2+cfg['chi']*(max(abs(a),abs(b))==2)+(cfg['delta']+cfg['gamma']*(q>=6)+cfg['slope']*max(0,q-6)+zeta*(q==8))*(a==-2 and b==2))
    for ch in (0,1):
     key=an,*f,ch,nxt-2;v=(z*(-1)**ch if j else 1)*np.exp(-1j*phase)/np.sqrt(8)
     amp[key]=amp.get(key,0.)+v
  for key,v in amp.items():out[key]=abs(v)**2
 return out
def sample(probs,rng,N):
 rows=[]
 for an in ('cos','sin'):
  labels=sorted(k for k in probs if k[0]==an);ps=[probs[k] for k in labels]
  rows+=list(zip(labels,rng.multinomial(N,ps)))
 return rows
def main():
 inherited();cfg=json.loads(Path('scan-source.json').read_text());rng=np.random.default_rng(cfg['seed']);N=cfg['launches']
 with open('bank-scan.csv','w') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow('prewrap_Q initial_Q analyzer left_E right_E port final_Q feeder_Q_cost latch_Q_cost count'.split())
  for q in (5,6,9):
   for (an,L,R,ch,final),n in sample(physical(cfg,q,0),rng,N):w.writerow([q,q+2,an,L,R,ch,final,2,2,n])
if __name__=='__main__':main()
