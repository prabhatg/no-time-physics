import numpy as np
from membrane import reference
from paths import D0,grid
from score import score
z=grid(128)
flat=score(z,np.full((len(z),1),D0))[0]
A=1/(1+z)
for v in [1,.5]:
 for b in (D0,D0/100,D0/100000):
  C=D0+b*reference().y[4,-1]
  for feedback in [0,b]:
   sol=reference(v,feedback,C if feedback else D0)
   m,j,k,x,loss,h=sol.sol(A)
   d=C-b*loss
   print('v,b,feedback',v,b,int(feedback>0),'Jtoday,heat,wplus,dScore, noOffsetJ (same hazards)',
    *['%.10g'%q for q in (d[0],b*h[0],4*b*h[0]/(3*d[0]),score(z,d[:,None])[0]-flat,b*(1-loss[0]))])
