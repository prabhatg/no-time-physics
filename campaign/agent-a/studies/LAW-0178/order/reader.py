"""No file access. Receives one anonymous record per line."""
from math import comb, gamma, log, log1p, inf, pi
import json,sys

def read(mode,r):
    if mode=='route':
        k,N=r
        def ml(z):
            return max(range(9),key=lambda n: (0 if k==N else -inf) if n==0 else
                       -k*n*log(z)+(N-k)*log1p(-z**(-n)))
        return [ml(16),ml(256)]
    if mode=='count':
        return [(24*r/(pi*eff))**.25 for eff in (1,.75)]
    N,chains,hist=r
    p,q,u=[c/comb(N,j) for j,c in enumerate(chains,2)]
    expected=lambda d:gamma(1+d)*gamma(d/2)/(2*gamma(1.5*d))
    d=min(range(2,7),key=lambda d: abs(expected(d)-p))
    if abs(p/expected(d)-1)>.25: d=None
    prior=d==4 and q<.006
    four=prior and .05<=29400*u<=4
    profile=four and len([i for i in hist if int(i)>0])>=9
    return [d,prior,four,profile]
for line in sys.stdin:
    print(json.dumps(read(*json.loads(line))))
