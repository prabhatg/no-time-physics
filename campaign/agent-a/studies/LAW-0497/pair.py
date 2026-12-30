"""Unconditional two-control amplitudes after eventual capture, including all backtracking."""
from arrival import op,solve,source,generator,phase
from itertools import product
def pulse(i):
    return 1 if 0<=i<3 else -1 if 3<=i<6 else 0
def pair(q,lag,inv,policy):
    n=8+lag
    sites=range(-1,7+lag)
    def energies(a,b):
        for i in sites:
            x=a*q*pulse(i); y=b*q*pulse(i-lag)
            own=.5*(1+inv)*(x*x+y*y)
            yield (own+x*y if policy=='none' else x*y if policy=='private' else 0.)
    ops=[op(list(energies(a,b)),[1]*(n-1),2) for a,b in product((0,1),repeat=2)]
    def overlap(i,j):
        return 2*solve(generator(ops[i],ops[j]),source(n))[-1]
    ca,cb,cc=overlap(2,0),overlap(3,1),overlap(3,0)
    fixed=-q*q*sum(pulse(i)*pulse(i-lag) for i in sites)
    angle=phase(cb*ca.conjugate())
    if policy=='full':assert max(abs(C-1) for C in (ca,cb,cc))<1e-8
    if policy=='private' and lag==6:assert abs(cc-1)<1e-8
    return [fixed,angle,abs(ca),abs(cb),abs(cc)]
print('q lag mass_inverse compensation fixed joint V_A0 V_A1 V_11vs00')
for q,lag,inv in product((.1,.25),(0,1,2,3,4,6),(0,1)):
    for pol in ('none','private','full'):
        vals=pair(q,lag,inv,pol)
        print(q,lag,inv,pol,*['%.9g'%(a if abs(a)>1e-12 else 0) for a in vals])
