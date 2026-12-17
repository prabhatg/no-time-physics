from flint import arb as A,ctx
from z3 import Reals,SolverFor,sat,unsat

def check(name,out,*args):
    s=SolverFor('QF_NRA')
    s.add(*args)
    assert s.check()==out
    print(name,out)
    if out==sat:print(s.model())
x,y,z,t,a,b,c=Reals('x y z t a b c')
check('core_pressure',unsat,x>=0,y>=0,z>0,x*x-y*y==z,x<=y)
check('convex',unsat,x>0,y>0,t>=0,t<=1,t*x+(1-t)*y<=0)
check('driven',sat,x>0,y>0,z>0,z>x+y)
check('boost',unsat,a>=1,0<b,b<1,a*a*(1-b*b)==1,a*a*b*b>=a*a)
check('bootstrap',unsat,x>=0,y>=0,x<=y/1000,x*x*1_000_000>y*y)
check('switch',unsat,x>0,y>0,x==y,x<y/100)
check('phase_interference',sat,x>0,y>0,z<0,x*x+y*y+2*x*y*z==0,z>=-1)
check('smooth',unsat,x>=0,x<=1,1-x**7>7*(1-x**4)/4)

def calc(bits):
    ctx.prec=bits
    print('bits',bits)
    def out(name,*r): print(name,*[a.str(11) for a in r])
    M=A('2.435e18');mp=A('.938272');d=A('.005')
    mI=A('10.7819495619');G=A(1500)
    f=(M*mp).sqrt();S=A('6.0100448094e12')
    for c in map(A,['.075','.0755','.076']):
        chi=c**4;m=(2*chi).sqrt()/f;l=d.cos().sqrt()
        # θ(0)=-a
        a=(l*(d/2).sin()/(1+l*(d/2).cos())).atan()*2
        assert 0<a<d and (l*((d-a)/2).sin()-(a/2).sin()).contains(0)
        E=4*f*f*m*(l*(1-((d-a)/2).cos())+1-(a/2).cos())
        P=2*chi*(1-d.cos())
        e=14*d*chi/mI
        E0=f*f*m*d*d/4
        out('chiRoot mass a gap dressing dressing/S relativeShift finiteWidth/E',c,m,a,P,E,E/S,E/E0-1,e/E)
        assert (E+e)/S<A('.01') and P>0
        h=P/(A('1.6')*S)
        T=(M*h/(A.pi()**2*A('10.75')/90).sqrt()).sqrt()
        rho=3*M*M*h*h;w=P/rho;target=A('.4374643e-9')
        Y=3*T/4*w/target
        out('T w wallTargets equivalentHalfSwitch',T,w,Y,Y/2)
        for v in map(A,['.5','.9','.99']):
            g=1/(1-v*v).sqrt();r=g*v
            rest=4/A.pi()*((1+1/(2*r*r))*((r+g).log()/r)-g/(2*r*r))
            L=10/v
            e=2*d*d/3/g.sqrt()*L*(5*d*d*L/2).exp()
            assert e<1
            rel=e/(g.sqrt()*v)
            assert 2*rel+rel*rel<A('.01')
            eta=E0/S*v*v
            out('v Elinear Efrac restFraction normError upperEnergyError upperColdTargets',v,2*g*v*v*E0,eta,rest,e,2*rel+rel**2,eta*Y*(1+rel)**2)
        # Shift of the minimum for the even profile, bracket first via its energy.
        t=P.sqrt()/G**2
        shift=7*(1+t)**6*t*d*chi/P
        assert shift < A('1e-6')
        out('even root radius,max relative gap change',t,shift)
for bits in [128,192]:calc(bits)
