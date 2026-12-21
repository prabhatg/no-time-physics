"""Lee Table 11.4, Section 11.4. No digitization or independent-run assumption."""
import numpy as np
from scipy.special import ndtr
from scipy.optimize import brentq
x,m,s,pos,neg,ab,chi=np.loadtxt('force.tsv',skiprows=1).T
def coverage(q):return ndtr((q-m)/s)-ndtr((-q-m)/s)
alt=np.array([brentq(lambda t:coverage(t)[i]-.95,0,1) for i in range(4)])
print('absolute enclosed',*map('%.7f'.__mod__,coverage(ab)))
for name,y in [('positive',pos),('absolute',ab),('Gaussian95',alt)]:
 def linear(t):return np.interp(t,x,y)
 def loglog(t):return np.exp(np.interp(np.log(t),np.log(x),np.log(y)))
 print(name,'at 52.3 log,linear, crossings',*['%.8f'%v for v in [loglog(52.3),linear(52.3),brentq(lambda t:loglog(t)-1/3,50,63),brentq(lambda t:linear(t)-1/3,50,63)]])
 assert min(loglog(52.3),linear(52.3))-.0006>1/3
 if name!='Gaussian95':
  lo=y[1]-.0005
  low=lo*(lo/(y[0]+.0005))**(np.log(52.3/50)/np.log(50/45))
  print('conditional convex lower',round(low,7))
  assert low>1/3
assert min(pos[1:3])-.0005>1/3
print('not excluded by signed envelope assuming monotonicity')
print('force excess at one range %.7f'%(2/3/np.e))
