"""Arb checks of both projections, exact decimal inputs, one unit-kick history."""
from flint import arb as R, arb_mat as M, acb, ctx
import numpy as np
from math import factorial
from volume import baseline,methods,simulation
ctx.prec=384
rows=[line.split() for line in open('desi_mean.txt') if not line.startswith('#')]
C=M([[R(s) for s in l.split()] for l in open('desi_cov.txt')])
Q=C.inv()
B=M([[int(k=='DV_over_rs'),(1+R(t)).log() if k=='DM_over_rs' else 1/(1+R(t)) if k=='DH_over_rs' else 0] for t,_,k in rows])
Bt=B.transpose()
W=Q-Q*B*(Bt*Q*B).inv()*Bt*Q
Y=M([[R(y)] for _,y,_ in rows])
om=R('.315')
def pack(d,h):
    return M([[d[t] if k=='DM_over_rs' else h[t] if k=='DH_over_rs'
               else (R(t)*d[t]**2*h[t]).root(3)] for t,_,k in rows])
def check(label,D,ref):
    for A,(score,base,bound) in zip([W,Q],methods):
        n=(D.transpose()*A*D)[0,0].sqrt()
        m=(D.transpose()*A*Y)[0,0]/n**2
        e=Y-D*m
        chi=(e.transpose()*A*e)[0,0]
        l,h=[(x-m)*n/R(2).sqrt() for x in (22,38)]
        area=(l.erfc()-h.erfc() if l>0 else (-h).erfc()-(-l).erfc())/2
        z=(-chi/2).exp()*(2*R.pi()).sqrt()*area/(16*n)
        assert z>0 and z.rel_accuracy_bits()>64
        print(label,'m chi Z',m.str(12),chi.str(12),z.str(12))
        if float(z.log()) < -745: assert score(ref)[0]==0
        else: assert abs(float(z.log())-np.log(score(ref)[0]))<1e-6
tags=sorted({t for t,_,_ in rows},key=float,reverse=True)
def f(x,analytic):return 1/(1+om*((1+x)**3-1)).sqrt(analytic=analytic)
check('constant',pack({t:acb.integral(f,0,R(t)).real for t in tags},{t:f(acb(R(t)),False).real for t in tags}),baseline)
seed=390001
n=32
# Select first survivor by seed for a deterministic numerical audit only
while True:
    ref=simulation(n,seed,1)
    if len(ref):break
    seed+=1
print('single-path seed',seed)
rng=np.random.default_rng(seed)
rng.standard_normal()
a=R(1)/4
i,j,k,p=[a**4*factorial(8)*factorial(d)/factorial(9+d) for d in range(4)]
V=4*R.pi()*p/3
S=X=R(0)
h={};d={}
for idx,t in enumerate(tags+['0']):
    step=((1/(1+R(t)))/a).log()/n
    for it in range(n):
        H=a**(-3)+S/(3*V)
        assert H>0
        inv=1/H.sqrt()
        if idx and not it:
            h[tags[idx-1]]=inv/om.sqrt()
            d[tags[idx-1]]=X
        u=step*inv/a
        w=(a*(step/2).exp())**4*u
        p+=u*(3*k+u*(3*j+u*(i+w/4)))
        k+=u*(2*j+u*(i+w/3))
        j+=u*(i+w/2)
        i+=w
        X+=u
        a*=step.exp()
        new=4*R.pi()*p/3
        S+=(new-V).sqrt()*R(float(rng.standard_normal()))
        V=new
assert 1+S/(3*V)>0
check('unit',pack({t:(X-v)/om.sqrt() for t,v in d.items()},h),ref)
