from flint import arb as A,ctx
from z3 import Reals,Solver,Or
def check(label,*args,answer='unsat'):
    s=Solver()
    s.set(timeout=8000)
    s.add(*args)
    v=str(s.check())
    print(label,v)
    assert v==answer
    if v=='sat': print(s.model())
p,b,k,t,x,y,e,z=Reals('p b k t x y e z')
check('bare_coefficient',p>0,25*(p-b)**2<=17*p*p,b<=0)
check('lower_tensor',p>0,25*(p-1+3*z/4)**2<=17*p*p,(1-z)**2*(1+z)<=17*p*p,p<=.05)
check('zero_point_flip',z==0,p==1.024,e==1+25*(p-1)**2,e<.98*p*p,75*(p-1)<2,answer='sat')
check('wall',z==.24,b==1-3*z/4,p>0,(1-z)**2*(1+z)+25*(p-b)**2<=1.0216*p*p)
check('projection',k>=25,t>0,t<=1,x<=4*k,y==192+54*k-x*t,216*k*k*t*2500>216*y*y)
check('attraction',e>=0,2500*e<=216,3*.30*(1+e)>=1)
check('high_curvature_rival',k==100,t==1,x==390,(4*k-x)*(192+192000+54*k-t*x)-216*k*k<0,answer='sat')
for prec in [128,192]:
    ctx.prec=prec
    z=(9-A(57).sqrt())/6
    D=(1-z)**2*(1+z)/(1-3*z/4)**2
    bar=25*D/(25+D)
    print(prec,'saddle barrier excess',z,bar,bar-A(25)/26)
    assert A('1.02164963')<bar<A('1.02164964')
    for H in [A('0.5'),A('1500')**4/(3*A('4.870e18')**2)*A('1e24')]:
        H=H if H==A('0.5') else H.sqrt()
        lo=A('197.3269804')*2/H/(A(128)/9).sqrt()
        hi=A('197.3269804')*2/H/A('11.69').sqrt()
        print('H_meV lambda_um_range',H,lo,hi)
        assert lo>209 and hi<434
    for k,t,beta in [(25,A('.000001'),0),(100,A(1),2000)]:
        U=192+96*beta+54*k
        R=U+4*k*t
        P=4*k*(192+96*beta)
        x=2*P/(R+(R*R-4*P*t).sqrt())
        a=1/(3*(1+216*k*k*t/(U-x*t)**2))
        print('k r2 beta mass_meV alpha',k,t,beta,x.sqrt()/4,a)
