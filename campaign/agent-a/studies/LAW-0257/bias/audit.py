from flint import arb as R,ctx
from z3 import Reals,SolverFor,sat,unsat

def check(tag,result,*args):
    s=SolverFor('QF_NRA');s.add(*args)
    assert s.check()==result
    print(tag,result)
    if result==sat: print(s.model())

x,y,z,h,A,C,S,M,t,d,e,p,q=Reals('x y z h A C S M t d e p q')
check('scaling',unsat,h>0,2*t*h==1,x*t==A*S,x!=2*h*A*S)
check('danger',unsat,h>0,M>0,3*M*M*h<=2*A*S,2*A*S*h<3*M*M*h*h)
check('annihilation',unsat,t>0,2*h*t==1,d*t==C*A*S,d!=2*C*h*A*S)
check('tree',unsat,x==0,y==0,d==x*x-y*y,d>0)
check('coefficient_swap',unsat,A>0,S>0,h>0,2*t*h==1,x*t==A*S,x==A*S*h)
check('cancel',sat,p>0,q<0,x==q+p,x==0)
check('cold_reentry',sat,h>1,x>0,100*x<1,x*h>1)
check('tail',sat,x>1,y>1,z==x*y,p>0,p<1,p*z>1)
check('radiation',unsat,x>0,y>0,p>0,q>0,z>0,p==z*x*x,q==z*y*y,p*y*y!=q*x*x)

def compute(bits):
    ctx.prec=bits
    print('bits',bits)
    def show(key,*args):print(key,*[a.str(11) for a in args])
    M=R('2.435e18');G=R(1500)
    a,b,c=map(R,['1.88772118613e-9','.0174897780892','8.70407796426e-5'])
    L=a/(2*M**2);Q=b/(4*M**2);B=c/(8*a**2*M**2)
    v0=(1/B).sqrt().sqrt()
    def F(x):return 1-L*x-Q*x*x-B*x**4
    def P(x):return x-L*x**2/2-Q*x**3/3-B*x**5/5
    def root(sign):
        x=v0
        for _ in range(5):x=(x+F(sign*x)/(sign*L+2*Q*x+4*B*x**3)).mid()
        r=R(2)**(32-bits)
        assert F(sign*(x-r))>0 and F(sign*(x+r))<0
        return sign*(x+R(0,r))
    u,v=root(-1),root(1)
    S=R(2).sqrt()*G**2*(P(v)-P(u))
    S0=R(2).sqrt()*G**2*v0*8/5
    show('sigma, sigma0, relative correction',S,S0,S/S0-1)
    def m2(x):return 2*G**4*(L+2*Q*x+4*B*x**3)**2
    def loop(x,k):
        m=m2(x)
        return m*m*((m/k**2).log()-R(3)/2)/(64*R.pi()**2)
    show('mass minus, plus, relative m2 splitting',m2(u).sqrt(),m2(v).sqrt(),m2(u)/m2(v)-1)
    for k in [R(1),m2(v).sqrt(),G]:
        gap=(loop(u,k)-loop(v,k))/G**4
        show('scalar determinant mu, normalized gap',k,gap)
        assert abs(gap)<R('1e-45')
    A=R('.8');C=R(1);g0=R('10.75')
    def H(T,g):return (R.pi()**2*g/90).sqrt()*(R(T)/1000)**2/M
    def D(h,A,C):return 2*A*C*S*h/G**4
    def dom(A):return 2*A*S/(3*M**2)
    def temp(h):return (h/H(1,g0)).sqrt()
    def mass(d):return G*1000*d.sqrt().sqrt()
    for n in (5,7,9):
        raw=(v**n-u**n)/(M**(n-4)*G**4)
        show('odd insertion n, absolute normalized first-order shift per unit coefficient, required for 10 MeV',R(n),raw,D(H(10,g0),A,C)/raw)
    for a in [R('.4'),R('.5'),A,R(1)]:
        h=dom(a)
        show('A, Hdom, Tdom MeV, minimum gap and MeV scale C1',a,h,temp(h),D(h,a,C),mass(D(h,a,C)))
    for a,c in [(R('.4'),C),(A,C),(R(1),R(5))]:
        show('A,C,dom deadline,10MeV deadline, Tann(.99 to 1.01)e-21 at g10.75 MeV',a,c,D(dom(a),a,c),D(H(10,g0),a,c),
             temp(R('9.9e-22')/D(R(1),a,c)),temp(R('1.01e-21')/D(R(1),a,c)))
    # Conditional bias test. A C and g at deadline, no thermal extrapolation.
    assert D(H(10,g0),R(1),R(5))<R('9.9e-22')
    # Already tested finite deformation h7. 1% incremental shell tadpole at cutoff G.
    var=(G/(4*R.pi()*v))**2
    ceiling=R('.01')*2*L*v/(R('52.5')*var**3)
    lo=D(H(10,g0),R(1),R(5))/R('.99')
    show('h7 ten MeV sufficient floor, incremental ceiling',lo,ceiling)
    assert lo<R('1e-21')<ceiling<R('1e-18') and F(-R('.999')*v)>R('.0039') and -u/v<R('1.001')
    def h7(y):return (1-8*y**7+7*y**8)/16
    assert h7(-R('.999'))>R('.99') and h7(-R('1.001'))<R('1.01')
    # CMB free radiation test and instantaneous visible dilution.
    yr=R('31557600');f=R('3e-9');h100=R(100)/R('3.08567758e19')
    hc=R('2.4e-15')*(f*yr)**(-R(2)/3)
    bg=2*R.pi()**2*f*f*hc**2/(3*h100*h100)
    show('reference strain and Omega h2 at 3nHz',hc,bg)
    hbar=R('6.582119569e-25')
    legacy=hbar/R('.02')
    show('energetic test .01 s, MeV, gap, gap MeV',temp(legacy),D(legacy,A,C),mass(D(legacy,A,C)))
    ratios=[]
    for T,g in [(i,g0) for i in [3,10,30,100]]+[(100,R('17.25'))]:
        h=H(T,g);r=dom(A)/h;gap=D(h,A,C);x=r*(1+C/2)
        omega=R('7.2e-18')*R('.7')*A*A*(g/10)**(-R(4)/3)*(S/10**9)**2*(R(T)/10)**(-4)
        peak=R('1.1e-9')*(g/10)**(R(1)/6)*T/10
        pta=omega*(peak/f if peak<f else (f/peak)**3)
        show('T g, r, gap, MeV, peak Hz, Omega h2 peak, 3nHz, bg/3nHz',R(T),g,r,gap,mass(gap),peak,omega,pta,bg/pta)
        show('B coefficients r and gap MeV',r/2,mass(gap/(2*A)))
        dr=x*g*4/7*(g0/g)**(R(4)/3)
        cold=x*T
        show('t seconds, available energy/entropy GeV',hbar/(2*h),3*x*T/4000)
        if g==g0:
            ratios.append(omega/dr**2)
            assert (omega/dr**2).overlaps(ratios[0])
        show('x, dS/S, dNeff, max dark branch for .1 (no visible feedback), cold/rad at 1MeV, H change cold',x,(1+x)**(R(3)/4)-1,dr,R('.1')/dr,cold,(1+cold).sqrt()-1)
        if T==3: assert dr>1 and pta>bg
        if T==10: assert dr>R('.1') and pta<bg
    threshold=temp(dom(A)*R('1.5')*g0*4/(7*R('.1')))
    show('C=1 A=.8 pure free channel temperature floor MeV for .1',threshold)
    lim=ratios[0]/100
    ceiling3=lim*R('1.1e-9')*(g0/10)**(R(1)/6)*threshold/(10*f)
    show('exploratory ratio, peak cap, 3nHz cap and bg/cap',ratios[0],lim,ceiling3,bg/ceiling3)
for bits in (256,320):compute(bits)
