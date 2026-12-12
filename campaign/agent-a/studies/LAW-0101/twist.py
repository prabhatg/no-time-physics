"""Two distinct ways to combine boundary characteristics."""
from quantum import rot
import numpy as np
theta=np.arange(512)/512
for t in (2.,12.):
    for d in (0.,.13,.5,1.):
        K=rot(t,theta,d)[0]
        # Relative winding 1 with the same characteristic versus a co-rotating reference.
        energy=abs(K)**2
        result=[d,energy[0],energy.mean(),abs(K.mean())**2,abs(rot(t,-d,d)[0])**2]
        print('t offset, single, mixture, coherent, co-shift',t,*result)
        if d==0:ref=result
        assert max(abs(np.array(ref[2:])-result[2:]))<1e-12
print('replay SMT two total-two allocations phase equality',1+1,2+0)
print('integer weights per K bin')
for n in [(1,0,7),(0,2,6)]:print(n,[sum(x*j**k for j,x in enumerate(n,1)) for k in range(3)])
