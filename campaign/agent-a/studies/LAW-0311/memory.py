"""Rates by two independent routes: character formulas and block transfer."""
from flint import arb as A,ctx
from scipy.linalg import expm
import numpy as np
ctx.prec=165
lam=A(1)/100
nu=10000-1-lam
p=(1-lam)/nu
q=1-p
for rep,sharp,b,d in [(3,q,1,A(0)),(8,(9*q*q-1)/8,0,A(1)/2),(6,(9*q*q-3*q)/6,1,A(1)/12)]:
    a=lam+nu*(1-sharp)
    # independent floating check of normalized jump trace, including the reset law
    def chars(t):
        return np.array([t.real/3,(abs(t)**2-1)/8,(t*t-t.conjugate()).real/6])
    reset=sum(chars(3*np.exp(2j*np.pi*j/3)) for j in range(3))/6+(chars(1)+chars(-1))/4
    idx=[3,8,6].index(rep)
    assert abs(reset[idx]-float(d))<1e-12
    theta=np.arccos(1-1.5*float(p))
    q0=chars(1+2*np.cos(theta))[idx]
    # column state (two-point function, center-frame correlation); one event averaged
    T=(float(nu)*np.diag([q0,1])+float(lam)*np.array([[0,reset[idx]],[0,1]])+np.diag([1,1-b]))/10000
    T=(T-np.eye(2))*10000
    cross=-T[0,1]/(T[0,0]+T[1,1])
    w=lam**2*d**2/(a*a-b*b) if rep!=3 else A(0)
    assert (rep==3 and (a-1).contains(0)) or (rep!=3 and 0<w<1 and a>b)
    def show(*xs):print(*(z.str(12) if isinstance(z,A) else z for z in xs))
    show('rep fast slow slow-weight',rep,a,b,w)
    for x in [0,1,2,5,10,15,20,40]:
        fast=(1-w)*(-a*x).exp();slow=w*A(-b*x).exp()
        h=fast+slow
        force=(a*fast+b*slow)/h
        h2=expm(T*x)@np.array([1.,cross])
        assert abs(h2[0]/float(h)-1)<1e-8
        assert abs(-(T@h2)[0]/h2[0]-float(force))<1e-8
        show('rep x potential force',rep,x,-h.log(),force)
        if x<=2:assert abs(force/[1,2.25,2.5][idx]-1)<A('.05')
        if x>=20:assert abs(force-b)<A('1e-5')
for x in [20,200,1000,2000]:
    show('x coupling failure upper',x,(-A(x)/2).exp()+(-lam*x/2).exp())
