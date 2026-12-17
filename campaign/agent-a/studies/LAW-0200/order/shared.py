"""LAW-0188. Matrix [i,j] propagates from earlier i to later j. External tips (0,0),(2,0)."""
import numpy as np
from common import sample,covers,relation
D=(2,4)
Ns=(128,256,512)
reps=range(12)
strength=1.3 # qF in fixed embedding units
def volume(d):
    return 2. if d==2 else 2*np.pi/3
def get(d,n,r):
    return sample(d,n,188000+r,'fixed')
def phase(P,k=strength):
    t,x=P[:,:2].T
    return k/2*(np.outer(t,x)-np.outer(x,t))
def base(d,n,R):
    return .5*R if d==2 else np.sqrt(n/volume(d)/6)/(2*np.pi)*covers(R)
