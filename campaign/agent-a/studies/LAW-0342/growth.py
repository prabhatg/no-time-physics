from flint import arb,acb,ctx
from math import factorial
ctx.prec=600
pi=arb.pi();j=1/(2*pi*arb(6).sqrt());alpha=pi/24
ell=arb('1.616255e-35')/3;hc=arb('1.973269804e-16');hb=arb('6.582119569e-25')
age=arb('13.8e9')*31557600
def coeff(b,n):
    x=arb(n+2)/2
    w=pi/2*x.gamma()/(alpha**x*4**n*factorial(n)*factorial(n+1))
    a=(x.digamma()-alpha.log())/4-arb(2).log()-(arb(n+1).digamma()+arb(n+2).digamma())/2
    P=b[0]+b[1]*x+b[2]*x*(x+1)/2
    D=b[1]+b[2]*(2*x+1)/2
    return j*w*(a*P+D/4),j*w*P/2
def fmt(v):return v.str(10,radius=False)
def leading(t,b):
    (a,c),(g,d),(_,e)=[coeff(b,n) for n in range(3)]
    first=pi*c*t/2
    second=-pi*t**2*(3*c*(a+c*t.log())/4+(c*c+d)/2)
    return first,second,pi*e*t**3/2
for name,b in [('J',[1,0,0]),('D',[2,-2,0]),('S',[3,-4,0]),('Q',[3,-7,4])]:
    coeffs=[coeff(b,n) for n in range(14)]
    for t in [arb(10)**(-k) for k in [8,12,20,32,40]]:
        first,second,third=leading(t,b)
        z=acb(-1)
        for _ in range(18):
            log=t.log()+(-z).log()+acb(0,pi)
            p=acb(0)
            for a,c in coeffs[::-1]:p=p*(t*z)+a+c*log
            z=-1-t*z*p
        gain=(-(-z).sqrt().imag)
        estimate=first+second if name!='Q' else third
        assert abs(gain/estimate-1)<arb('1e-5')
        print(name,'eta,Re(q)/m,relative discrepancy',fmt(t),fmt(gain),fmt(gain/estimate-1))
print('critical GeV',fmt((4/arb(6).sqrt()*hb/age*(hc/ell)**2).root(3)))
for mass in ['.000511','.105658','.938272','80.37','125.1','173']:
    m=arb(mass);t=(ell*m/hc)**2
    J=leading(t,[1,0,0]);D=leading(t,[2,-2,0]);Q=leading(t,[3,-7,4]);S=leading(t,[3,-4,0])
    g=m/hb
    print('mass eta J1 J2 D2 Q3 S1 time_seconds',*[fmt(x) for x in [m,t,J[0]*g*age,J[1]*g*age,D[1]*g*age,Q[2]*g*age,S[0]*g*age,1/(J[0]*g)]])
    if mass=='173':
        print('width time, ratio',fmt(hb/arb('1.4')),fmt(arb('1.4')/(m*J[0])))
        assert J[0]*g*age>10**9 and D[1]*g*age<1
# Root enclosures for the full series. Analytic contraction and omitted-tail
# proof in growth.md. Every printed bracket includes the truncation error.
for name,b in [('J',[1,0,0]),('D',[2,-2,0]),('S',[3,-4,0]),('Q',[3,-7,4])]:
    coeffs=[coeff(b,n) for n in range(18)]
    for mass in ['.000511','.105658','.938272','80.37','125.1','173']:
        m=arb(mass); t=(ell*m/hc)**2
        def step(z):
            log=t.log()+(-z).log()+acb(0,pi)
            p=acb(0)
            for a,c in coeffs[::-1]:p=p*(t*z)+a+c*log
            return -1-t*z*p
        z=acb(-1)
        for _ in range(12):z=step(z)
        err=2*(abs(z-step(z))+arb('1e-300'))
        assert err<arb('1e-155')
        rad=arb(0,err.upper()); root=z+acb(rad,rad)
        gain=-(-root).sqrt().imag*age*m/hb
        assert gain<0 if name=='S' else gain>0
        print('enclosed',name,mass,'delta', (root+1).str(12),'e-folds',gain.str(12))
