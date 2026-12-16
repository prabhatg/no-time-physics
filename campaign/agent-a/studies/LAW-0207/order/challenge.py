from model import *
from z3 import Reals,SolverFor,unsat
u,v=Reals('u v')
f=u**2*(1-u)**2
deriv=2*u*(1-u)*(1-2*u)
def check(name,*args):
    z=SolverFor('QF_NRA')
    z.add(*args)
    assert z.check()==unsat
    print(name,unsat)
check('positive incremental hazard',u>=0,u<=1,1+4*deriv<=0)
check('matched slope',u*(1-u)==0,deriv!=0)
check('matched survival',u*(1-u)==0,f!=0)
def H(t):
    u=(t-A('.96'))/(T-A('.96'))
    assert 0<u<1
    return t+4*(T-A('.96'))*(u*(1-u))**2
print('mass p directRatio, rival inverse ratio')
for tag,G in cases:
    m=A(tag)/100
    for p in [m,5,6,8]:
        t=T*dil(m,p)
        l=A('.96');r=9*t/11
        assert H(r)>t>l
        for i in range(65):
            w=(l+r)/2
            if H(w)>t:r=w
            else:
                assert H(w)<t
                l=w
        assert H(l)<t<H(r) and tick(l/t)==tick(r/t)
        print(tag,float(p),tick(H(t)/t),tick(r/t))
    a=(-G*H(T/2)).exp()
    b=(-G*T/2).exp()
    d=(b-a)/2
    n=int((A(40).log()/(2*d*d)).ceil().unique_fmpz())
    print('midpoint low high N',tick(a),tick(b),n)
