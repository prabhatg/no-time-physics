"""Independent exact checks on the flat conformal completion. No fitted physics."""
from fractions import Fraction as Q
from math import sqrt
for p in [1, 2]:
    w=Q(2-p,3*p)
    beta=Q(2*p-2,p)
    I=2*(1-Q(1,2**(p+1)))/(p+1)-(1-Q(1,2**p))/p
    c=Q(p*p*2**p,2)*I
    assert c == {1:Q(1,4),2:Q(5,3)}[p]
    limit=1/(1+c/10)**2
    assert limit<Q(99,100)
    print("p",p,"c",c,"upper for r=.1",limit,"r cap at one percent %.9f"%((sqrt(100/99)-1)/float(c)))
    print("1+z h-constant g-constant",1,2**p)
    print("full phase h-constant g-constant",1,Q(2**(p+1)-1,p+1))
    print("echo phase through half span",Q(1,2),(Q(3,2)**(p+1)-1)/(p+1))
    for r in [Q(0),Q(1,10),Q(1)]:
        f=r*p/(2*(p+1))
        for j in range(33):
            x=1+Q(j,32)
            # tau = p log x. Subscript t means d/dt. Subscript u means d/dtau.
            u_t=p/x
            u_tt=-p/x**2
            F=x**(2*p)
            F_u=2*F
            F_tt=2*p*(2*p-1)*F/x**2
            K=(r-6)*F
            K_u=2*K
            V={1:r/4,2:2*r*x**2}[p]
            V_u=beta*V
            base=3*p**2*x**(2*p-2)
            rho=(1-f)*base
            rho_t=(2*p-2)*rho/x
            P=(1+w)*rho
            trace=(-1+3*w)*rho
            # h frame R_h=0. Matter coupled to g=e^(2tau) h.
            assert rho_t == -trace*u_t
            assert rho+K*u_t**2/2+V == 0
            assert P+F_tt+K*u_t**2 == 0
            assert -K*u_tt-K_u*u_t**2/2-V_u+trace == 0
            Z=K+3*F_u**2/(2*F)
            assert Z==r*F
            y=x**(-p)
            assert 2*p*(p+1)*y/x**2 == (P+Z*u_t**2)*y**3
            assert (1+w)*base+F_tt+K*u_t**2 == r*p**2*x**(2*p-2)
        print("r",r,"fraction replaced",f,"33 exact tests each equation")
