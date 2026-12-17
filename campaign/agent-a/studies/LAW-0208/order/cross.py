from spectrum import grid
from model import *
import numpy as np
from scipy.optimize import brentq
from z3 import Reals,SolverFor,unsat
a,b,c,d=Reals('a b c d')
s=SolverFor('QF_NRA')
s.add(c*c-d*d==1,(a*c-b*d)**2-(b*c-a*d)**2!=a*a-b*b)
assert s.check()==unsat
print('Lorentz norm violation',unsat)
def law(m,g,L,p):
    x=g*T*dil(m,p);z=p*L
    y=(-x).exp()
    it=x*x*y/(1-y);il=(1-y)*z*z
    h=(y*(-5*x/4).exp()).sqrt()+((1-y)*(1-(-5*x/4).exp())).sqrt()
    v=y+(1-y)*(z/8).cos()
    return it,il,h,v
def bracket(f):
    a=A(1);b=A(6)
    for i in range(38):
        t=(a+b)/2
        if f(t)>0:a=t
        else:
            assert f(t)<0
            b=t
    assert f(a)>0 and f(b)<0
    return a,b
for tag,G in cases:
    m=A(tag)/100
    print('tag',tag)
    for arm in (L,2*L):
        def diff(p):
            a,b,*_=law(m,G,arm,p)
            return a-b
        a,b=bracket(diff)
        assert tick(a)==tick(b)
        print('log Fisher L P P/m eta',float(arm),tick(a),tick(a/m),tick((a/m).asinh()))
    def pair(p):
        _,_,h,v=law(m,G,L,p)
        return v-h
    a,b=bracket(pair)
    print('affinity crossing',tick(a),tick(b))
    for p in map(A,[1,'3.75',4,5,6,8]):
        a,b,h,v=law(m,G,L,p)
        def count(y):return int(((A(3)/5).log()/y.log()).ceil().unique_fmpz())
        print('P norm^2 Nt Nl',float(p),tick(a*a-b*b),count(h),count(v))
    for N in (128,192):
        t=float(T)
        mass=tag/100
        u,w=grid(tag,'.02',N)
        w=w/w.sum()
        def fisher(p):
            f=(u-mass**2)/(np.sqrt(u+p**2)+np.sqrt(mass**2+p**2))
            g=w*np.exp(-1j*t*f)
            r=abs(g.sum())**2
            dr=2*np.real(np.conjugate(g.sum())*np.sum(g*(-1j*t*f)))
            return dr**2/(r*(1-r))-(1-r)*(.24*p)**2
        roots=[brentq(fisher,i/10,(i+1)/10) for i in range(1,80) if fisher(i/10)*fisher((i+1)/10)<0]
        print('prepared',N,'P P/m eta',[(round(p,6),round(p/mass,6),round(float(np.arcsinh(p/mass)),6)) for p in roots])
