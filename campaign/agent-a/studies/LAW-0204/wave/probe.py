import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'order'))
from sprinkle import draw
import numpy as np
from math import comb
lengths=[.5,.625,.75,.875,1.,1.25,1.5,2.]
ns=(128,256,512,1024)
def evaluate(n,r,mode,raw):
 P,R,_=draw(4,n,r,mode)
 m=R.sum(axis=1)
 # number strictly between each event and external top
 field=(P[:,0]**2-np.sum(P[:,1:]**2,axis=1))/4
 assert np.all(field>=0)
 vals=[]
 for L in lengths:
  e=(2*np.pi/3)/(n*L**4)
  assert 0<e<1
  weights=sum(c*(e**j)*np.array([comb(int(k),j) for k in m])*(1-e)**(m-j) for j,c in enumerate([1,-9,16,-8]))
  out=[]
  for p in (3,4):
   v=4/np.sqrt(6)/L**2*(-1+e*(weights@field**p))
   out.append(-v/(p*(p+1))-1)
  vals.append(out)
  print(n,r,mode,len(P),L,*['%.10f'%v for v in out],sep=',',file=raw)
 return np.array(vals)
def run(raw):
 print('n,r,mode,count,L,error3,error4',file=raw)
 def rms(x):return np.sqrt(np.mean(x**2,axis=0))
 train=np.array([evaluate(n,0,'poisson',raw) for n in ns])
 i=np.argmin(rms(train)[:,0])
 print('training p=3 per n best L',*[lengths[j] for j in np.argmin(abs(train[:,:,0]),axis=1)])
 print('pooled L',lengths[i], 'training RMSE',*[round(float(v),7) for v in rms(train)[:,0]])
 for mode in ('fixed','poisson'):
  z=np.array([[evaluate(n,r,mode,raw) for r in range(12000,12032)] for n in ns])
  for n,a in list(zip(ns,z))+[('all',z.reshape(-1,len(lengths),2))]:
   print(mode,n,'RMSE p=3,p=4 at frozen L',*['%.8f'%v for v in rms(a)[i]],'diagnostic optima',*[lengths[j] for j in np.argmin(rms(a),axis=0)])
 return lengths[i]
if __name__=='__main__':
 with open(sys.argv[1],'w') as raw:run(raw)
