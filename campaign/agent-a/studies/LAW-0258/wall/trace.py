from flint import arb as A,ctx
from z3 import SolverFor,Reals,sat,unsat

def check(name,out,*args):
    s=SolverFor('QF_NRA')
    s.add(*args)
    assert s.check()==out
    print(name,out)
    if out==sat:print(s.model())

d,j,v,x=Reals('d j v x')
check('static',unsat,x==d/2+j,((d-x)**2+x*x)/2-2*j*x!=d*d/4-j*d-j*j)
check('zero_interface',unsat,d==0,x==j,((d-x)**2+x*x)/2-2*j*x!=-j*j)
check('drop_trace',sat,d>0,j>0,j<d/20,v==.5,4*j*j*(2-v*v)>0.01*d*d*v*v)
check('universalnull',unsat,j==0,d==0,(d*v)**2+4*j*j*(2-v*v)>0)
for bits in [128,192]:
    ctx.prec=bits
    def show(name,*r):print(bits,name,*[a.str(11) for a in r])
    M=A('2.435e18');mp=A('.938272');d=A('.005');chi=A('.0755')**4
    f=(M*mp).sqrt();m=(2*chi).sqrt()/f;S=A('6.0100448094e12');l=d.cos().sqrt()
    B=3*f/(M*A(6).sqrt());j=B*S/(2*f*f*m)
    def derivative(a):
        return (a/2).sin()-l*((d-a)/2).sin()-j*(-B*a.sin()).exp()*a.cos()
    lo,hi=A(0),d
    for _ in range(90):
        a=((lo+hi)/2).mid()
        val=derivative(a)
        if val>0:hi=a
        else:
            assert val<0
            lo=a
    a=lo.union(hi)
    assert derivative(lo)<0 and derivative(hi)>0
    E=4*f*f*m*(l*(1-((d-a)/2).cos())+1-(a/2).cos())+S*((-B*a.sin()).exp()-1)
    show('j a staticExcess linearStatic',j,a,E,f*f*m*(d*d/4-d*j-j*j))
    for v in map(A,['.5','.9','.99']):
        g=1/(1-v*v).sqrt();r=g*v
        rest=4/A.pi()*((1+1/(2*r*r))*((r+g).log()/r)-g/(2*r*r))
        rj=2/(A.pi()*(1+g*g))*(g+(r+g).log()/r)
        linear=f*f*m*g*d*d*v*v/2
        direct=f*f*m*2*j*j*(g+1/g)
        F=1+2*j/d
        L=10/v
        e=(A(1)/2+F**2/6)*F*d*d/g.sqrt()*L*((1+(F+1)**2)/2*d*d*L).exp()
        assert e<1
        t=e/(g.sqrt()*v)
        show('v directEnergy fractionalChange combinedEta combinedRest upperRelativeError',v,direct,direct/linear,(direct+linear)/(2*g*S),(direct*rj+linear*rest)/(direct+linear),2*t+t*t)
