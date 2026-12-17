from flint import arb as A,ctx
from z3 import Reals,Solver,sat,unsat,RealVal
ctx.prec=180
def line(tag,*v):print(tag,*[A(x).str(11) for x in v])
M=A('2.435e18');f=(M*A('.938272')).sqrt();C=3*M/(6**A('.5')*f)
d0=A.pi()/2-A('1.5641040270572002')
print('entropy screens: g visible, coefficient, radiation per thermal scalar')
for g in map(A,['106.75','187.25']):
    c=A(43)/7*(A('10.75')/g).root(3)
    line('g Cg Cg/g',g,c,c/g)
    for limit in map(A,['.1','.226']):
        cap=limit/(limit+c)
        line('limit xmax Nlimit',limit,cap,limit*g/c)
        assert cap<A('.088')
        for N in [1,3,4,7,8,10,17,18,100]:
            Fstar=g/(g+N)
            if 1-Fstar<cap:
                depth=-(1-(1-cap)/Fstar).log()
                line('N optical gamma_min_d1e-3 gammaUV_D1',N,depth,depth*1000,3*depth/(1-A(-3).exp()))
            else:
                assert 1-Fstar>cap
                print('thermal test fails',N)
    line('Delta at r=.955 .978 and .985',*[c*x/(1-x) for x in map(A,['.955','.978','.985'])])
line('C offset and gradient in sigma',C,d0,d0/A('.000002158'))
d1=A('.00668')
assert d0>d1
for xi in map(A,['.0004','.001','.01','.03']):
    # Lower growth comparison: δ'' + 1.015 δ' ≥ w² δ until δ=1.
    w2=C*xi*A('.42')*A('.999')*A(1).sin()
    r=((A('1.015')**2+4*w2).sqrt()-A('1.015'))/2
    t=(2/d1).log()/r
    line('trace w2 growth upper_time',xi,w2,r,t)
    assert t<A('.011')
    line('threshold constant Fxi over one e-fold', ((2/d1).log()**2 + A('1.015')*(2/d1).log())/(C*A('.999')*A(1).sin()))
    # Starting at rest, a late pulse cannot depart any faster for the positive sign.
    tmin=(A(1)/d0).acosh()/(C*xi).sqrt()
    line('lower_time_rest',tmin)
    assert tmin>A('.0007')
def check(name,expected,*args):
    s=Solver()
    s.add(*args)
    assert s.check()==expected
    print(name,expected)
r,g,x,K,y,p,q,D=Reals('r g x K y p q D')
check('hidden_dominance',unsat,r>=.955,r<1,g>2.36,g*r<=.226*(1-r))
check('kinetic_barrier',unsat,K==.001,y>=0,y*y==K,x<=.03,x>=0,x*y>2*K)
check('visible_midpoint',unsat,x<=.03,x>=0,D>=0,D<=4.61,p>=.912,q>=(p-x*D/2)/2,q<.42)
check('delayed_depth',sat,D==.0001,p==4,q*D==p,q>10000)
check('blind_constant_record',sat,x==0,p>=.912,p<1,q==0)
# Idealized rate-to-relic test for early equilibrium. In the high-g case N=17 is below threshold.
check('multiplicity_at_106',unsat,x>=9,x*.0267<=.226)
