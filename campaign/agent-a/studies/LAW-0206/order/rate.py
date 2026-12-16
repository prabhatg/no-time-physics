from flint import acb,arb as A,ctx
from scipy.integrate import quad
import math
ctx.prec=210
def tick(x,n=10**12):return int((x*n).floor().unique_fmpz())
spec=[(2,64,0),(4,0,64),(8,84,0),(16,0,11),(32,2,0)]
def rate(modes,kind):
    result=A(0)
    ref=0
    for t0,s,d in modes:
        def rho(b):
            if kind=='T':return (s*b**5+d*b**3*(5-2*b*b))/30
            return (s*b**3+2*d*b*(3-b*b))/3
        def kernel(u,analytic):
            t=t0+u*u
            return 2*u*t*(-t/16).exp()*rho(u/t.sqrt(analytic=analytic))
        main=acb.integral(kernel,0,40)
        # total cut upper bound at b=1
        end=A(t0+1600)
        tail=16*(end+16)*(-end/16).exp()*rho(A(1))
        assert main.imag.contains(0) and main.real>0 and 0<tail<A('1e-20')
        result+=main.real+A(0,tail.upper())
        f=lambda t: t*math.exp(-t/16)*rho(math.sqrt(1-t0/t))
        alt,_=quad(f,t0,math.inf,epsabs=1e-10,epsrel=1e-12)
        ref+=alt
    assert abs(float(result)-ref)<1e-8
    return result
def probe(name,Q,volume):
    assert Q>2
    # Midpoint between worst-case Poisson means with independent
    # calibration uncertainty [0.9,1.1] relative to fixed field rate.
    low=volume*rate([(4,1,0)],'T')*11/10
    high=low*Q*9/11
    mid=(low+high)/2
    def kl(x):return mid*(mid/x).log()-mid+x
    a,b=kl(low),kl(high)
    assert a>0 and b>0
    m=int((A(40).log()/min(a,b)).ceil().unique_fmpz())
    assert (-m*a).exp()+(-m*b).exp()<A(1)/20
    print(name,'volume ratio, low and high means ticks',tick(Q),tick(low),tick(high),'copies threshold',m,(m*mid).ceil().unique_fmpz())
if __name__=='__main__':
    for v in ['T','J']:
        intensity=rate(spec,v)
        print(v,'lambda and diamond mean ticks',tick(intensity),tick(2*A.pi()/3*intensity))
    one=rate([(4,1,0)],'T')
    print('probe intensity ticks',tick(one))
    from sympy import symbols,integrate,Rational as R
    x=symbols('x')
    u=x*x/R(72,625)
    V=A(1)/10000
    Q=10*integrate((1+8*u*(1-u)**3)**4,(x,R(15,100),R(25,100)))
    probe('moving',A(int(Q.p))/int(Q.q),V)
    probe('arm',(A(4)/3)**4,V)
