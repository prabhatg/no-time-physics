"""Direct free-carrier readout. No apparatus, overlap forecast or count inputs."""
from collections import defaultdict
from itertools import product
from math import sin,cos
from cmath import exp

def double(i,mode,k,l,bounded=True):
    eta = (410+83*i)/1000
    beta = (290+52*i)/1000 * (1 if i%2==0 else -1)
    psi = .13*i
    # Second marker is unchanged on both arms of this readout.
    arms = [(cos(psi),sin(psi)),(-sin(psi+eta),cos(psi+eta))]
    phase = exp(1j*beta) * (-1 if mode in {'load','sector','static'} else 1)
    amp = defaultdict(complex)
    for x,y in product(range(2),repeat=2):
        sign = (-1)**(x*(1-k)+y*(1-l))
        amp[6-x-y,3+x+y-k-l,(x+y)%2] += sign/4
    prob = sum(abs(v)**2 for v in amp.values())
    ports = []
    for z in (1,1j,-1,-1j):
        totals = []
        for click in (0,1):
            out = defaultdict(complex)
            for (a,b,m),v in amp.items():
                for sent in (0,1):
                    singleton = bounded and b+2*sent<2
                    if singleton and click:
                        continue
                    for record in (0,1):
                        key = a-2*sent,b+2*sent-2*click,m,record
                        assert not bounded or min(key[:2])>=0 and max(key[:2])<=9
                        out[key] += v*arms[sent][record]/(2**.5 if singleton else 2)*((2*click-1)*z*phase)**sent
            totals.append(sum(abs(x)**2 for x in out.values())/prob)
        ports.append(totals)
    return prob,ports
