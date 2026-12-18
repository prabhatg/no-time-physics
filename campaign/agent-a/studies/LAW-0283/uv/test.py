"""Independent massive TT low-energy bound and high-scale projections."""
from flint import arb as A, acb as C, ctx
import z3
ctx.prec=200
def out(label,x):
    print(label,x.str(13))
pi=A.pi()
m=(6*pi/A(2).log()).sqrt()
z=C(A('-0.20833491927936635233415','1e-12'),A('2.83105858925290957574885','1e-12'))
out('M/M_Pl',m)
out('sqrt(abs(q^2))/M_Pl',m*abs(z).sqrt())
out('first threshold/M_Pl',2*m)
for a in (A(1)/10,A(1)):
    r=(a/m)**2
    # sum_{n=1,2,4} 1/n = 7/4, integral v sqrt(1-4v) dv = 1/60
    eps=3*r*r*(A(7)/4)/(A(2).log()*60*(1-r/4))
    for c in (0,1):
        d=eps+c*r
        print('q/M_Pl',a.str(5),'max abs c',c)
        out('bound on |K/z-1|',d)
        out('bound on |z/K-1|',d/(1-d))
        assert d/(1-d)<(A('0.001') if c==0 else A('0.05'))
    assert 1-100*r+eps<0 if a==1 else 1-100*r-eps>0
ns,nd,nv=12,3,0
g=12*pi/(46-ns-2*nd+4*nv)
lam=3*A(ns-4*nd+2*nv+2)/(4*(31-ns-2*nd+4*nv))
out('minimal count g*',g)
out('minimal count lambda*',lam)
assert (2*g+g*g*(ns+2*nd-4*nv-46)/(6*pi)).contains(0)
assert (-2*lam+g*(ns-4*nd+2*nv+2)/(4*pi)+g*lam*(ns+2*nd-4*nv-16)/(6*pi)).contains(0)
u,x=z3.Reals('u x')
f=2*u-3*u**2+u**4
for name,witness in [('factor',f!=u*(1-u)**2*(2+u)),('positive',f<=0),('bound',f>3*x**2)]:
    s=z3.Solver()
    s.add(x>0,u>0,u<1,1-u<=x,witness)
    a=s.check()
    assert a==z3.unsat
    print('UV',name,a)
