from flint import arb as R, acb, ctx
from math import pi, log1p, exp, expm1, sqrt, atanh
from scipy.integrate import quad
ctx.prec=180
hc=R("1.973269804e-16")
M=R("2.435e18")
def stress(m,h2,d):
    # d=12 xi - 2. Fourth-order adiabatic subtraction.
    u=m*m/h2
    nu=acb(R(1)/4-d-u).sqrt()
    z=((R(3)/2+nu).digamma()+(R(3)/2-nu).digamma()).real-u.log()
    return h2*h2*(u*(u+d)*z-u*(d+R(2)/3)-R(d*d)/2+R(1)/15)/(64*R.pi()**2)
def row(q,cut,slope=False):
    A=4*pi/(3*q**4)
    # subtract constant asymptotic measure times derivative of diamond volume.
    def value(x):
        r=exp(-x)
        iz=r/(2-r)
        if iz<.4:
            g=4*pi*(1+iz)*sum(iz**(2*j)/((2*j+1)*(2*j+3)) for j in range(22))
        else:
            z=2*exp(x)-1
            g=2*pi*(z+1)*(z-(z*z-1)*atanh(1/z)) if z>1 else 4*pi
        v=(x+expm1(-x) if x>.01 else x*x*(.5+x*(-1/6+x*(1/24+x*(-1/120+x*(1/720+x*(-1/5040+x/40320)))))))
        y=A*v
        P=1+y*(-9+y*(8-4*y/3))
        Q=P*(1-y)+y*(-9+y*(16-4*y))
        return (g-4*pi/3*(1-r))*exp(-y)*(Q if slope else P)/q**4
    knots=sorted(set([0,cut]+[x for x in (.1,1.,3.,.01, q*q*.1,q*q,q*q*4, q*q*10) if 0<x<cut]))
    terms=[quad(value,a,b,epsabs=1e-12,epsrel=2e-13,limit=200)[0] for a,b in zip(knots,knots[1:])]
    return 4/sqrt(6)*((2*sum(terms)) if slope else 1-sum(terms))/(6*q*q)
def short(x):
    return x.str(11)
def score(name,m,h):
    q=R(6).sqrt()*h/m
    bound=4/R(6).sqrt()*(1+R(35)*8*R.pi()/(q**4))/(6*q*q)
    print(name,'m H q bound',*[short(i) for i in (m,h,q,bound)])
    assert bound<.99
    if q>8:
        radius=233*10*R.pi()/3/q**4
        low=8/R(6).sqrt()/(6*q*q)*(1-radius)
        assert low>R("1e-4")
        print("local_f_source_lower",short(low))
    for d in [0,4]:
        a,b,c=[stress(m,h*h*i,d) for i in (1,2,3)]
        target=3*M*M*h*h
        print('d rho sourceFraction secondDifference normalizedDifference',d,*map(short,(a,a/target,c-2*b+a,(c-2*b+a)/target)))
        assert abs(a/target)<R('1e-16') and not (c-2*b+a).contains(0)
    rows.append(float(q))
rows=[.001,.01,.1,1.]
for k in ['1','7','7.5','8']:
    score('k='+k,R(6).sqrt()*hc/(R(k)*R('1e-25')),R('6e9'))
for m,h in [('6.03e8','6.03e9'),('6.72e8','2.24e9')]:
    score('fit',R(m),R(h))
print('conformal H/M root',short(R(2880).sqrt()*R.pi()))
print('q BD_ratio cutoffShift passes fprime source absFDError')
for q in rows:
    a,b=row(q,36),row(q,50)
    f=row(q,50,True)
    h=1e-5
    fd=b+(row(q*exp(h),50)-row(q*exp(-h),50))/(4*h)
    print('%.10g %.10g %.3g'%(q,b,abs(a-b)),abs(b-1)<=.01,'%.10g %.10g %.3g'%(f,2*b-f,abs(f-fd)))
