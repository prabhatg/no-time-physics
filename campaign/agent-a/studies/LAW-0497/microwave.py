"""Elastic one-photon scattering. Frequencies MHz and times microseconds."""
from math import pi,sqrt,exp,log,sin,cos,tan,erfc
from cmath import exp as cexp
from statistics import NormalDist
def integrate(fun,a,b,n):
    dx=(b-a)/n
    for i in range(n+1):
        val=fun(a+dx*i)
        if i==0: acc=[0]*len(val)
        for j,u in enumerate(val):
            acc[j]+=u*(1 if i in (0,n) else 2 if i%2==0 else 4)
    return [x*(dx/3) for x in acc]
def converge(f,n):
    a,b=f(n),f(2*n)
    assert max(abs(i-j) for i,j in zip(a,b))<1e-8,(a,b)
    return b
chi=1.50
ke,ki=3.32,.25
gam=(ke+ki)/2
sig=sqrt(log(2))/(pi*.5)
delay=gam/(pi*(gam**2+chi**2))
def kono(n):
    def row(x):
        wt=exp(-x*x/2)/sqrt(2*pi)
        w=x*sig
        r,l=[],[]
        for d in (chi,-chi):
            z=gam-1j*(w-d)
            r.append(1-ke/z)
            l.append(-sqrt(ke*ki)/z)
        ov=r[0]*r[1].conjugate()+l[0]*l[1].conjugate()
        u=w*w+gam**2-chi**2
        b=2*gam*chi
        assert abs(ov-(ki+ke*(u-1j*b)/(u+1j*b))/(ki+ke))<1e-12
        return [wt*y for y in (ov,abs(r[0])**2,r[0],r[0]*cexp(-2j*pi*w*delay),
                                    r[0]*r[1].conjugate())]
    return integrate(row,-10,10,n)
def finite(n,T,pre=False):
    # Two cavity responses and both outgoing fields until the second rotation.
    # ODE for +chi intracavity field. Opposite branch sees its conjugate.
    rate=2*pi*gam+2j*pi*chi
    drive=sqrt(2*pi*ke)
    def xi(t): return (8*log(2)/(pi*.5**2))**.25*exp(-4*log(2)*(t/.5)**2)
    a=0j
    z=0
    h=T/n
    for i in range(n):
        t=h*i-T/2
        e1,e2,e3=[drive*xi(t+y*h) for y in (0,.5,1)]
        k1=e1-rate*a
        a2=a+k1*h/2
        k2=e2-rate*a2
        a3=a+k2*h/2
        k3=e2-rate*a3
        a4=a+k3*h
        k4=e3-rate*a4
        z+=h*(a.imag**2+2*a2.imag**2+2*a3.imag**2+a4.imag**2)/6
        a+=h*(k1+2*k2+2*k3+k4)/6
    return [4*pi*gam*z+a.imag**2]
def besse(n):
    # Lorentzian spectral probability for intensity exp(-Gamma t).
    # Bare resonator versus cavity coupled to e-f resonance. No decoherence.
    def row(a):
        x=.5*1.77*tan(a)
        d=19/2
        G=40*sqrt(2)
        r=(x-1j*d)/(x+1j*d)
        y=x*x-G*G
        s=(y-1j*d*x)/(y+1j*d*x)
        return [r.conjugate()*s/pi]
    return integrate(row,-pi/2,pi/2,n)
if __name__=="__main__":
    C,R,u,v,ref=converge(kono,2048)
    print('Kono sigma MHz %.8g one pole delay ns %.8g'%(sig,1000*delay))
    print('C %+.9g %+.9gi |C| %.9g path trace distance %.9g'%(C.real,C.imag,abs(C),sqrt(1-abs(C)**2)))
    print('reflected-only modulus %.8g R %.8g no shift mode %.8g delayed mode %.8g'%(abs(ref)/R,R,abs(u)**2,abs(v)**2))
    P=(1-C.real)/2
    print('infinite ideal inversion %.9g monochromatic including loss %.9g'%(P,ke/(ke+ki)*(2*gam*chi/(gam*gam+chi*chi))**2))
    for T in (.8,1.1,6):
        B=converge(lambda n:finite(n,T),4096)[0]
        print('Ramsey window %.3g us ideal inversion %.9g'%(T,B))
        if T==6: assert abs(P-B)<1e-8
        if T==.8:
            eff=B*exp(-T/26-.1/32)
            print('efficiency after coherence, assignment factor 1 to .976: %.8g %.8g'%(eff,.976*eff))
            print('dark from 26 us simple exponential %.7g'%((1-exp(-T/26))/2))
            for label,s in [('null',0),('ideal',1),('clean finite',B),('dephasing',eff),('with assignment',eff*.976)]:
                a=(.84-s)/.02
                print('%s predicted %.8g z %+.6g logL rel saturated %.6g'%(label,s,a,-a*a/2))
    for label,s in [('ideal',1),('external total',R),('delayed',abs(v)**2)]:
        print('%s conditional survival residual %+.6g'%(label,(.87-s)/.03))
    print('nominal threshold %.7g'%(NormalDist().inv_cdf(1-.025/2)))
    D=converge(besse,65536)[0]
    B=(1-D.real)/2
    print('Besse C %.9g |C| %.9g ideal inversion %.9g'%(D.real,abs(D),B))
    print('bare vs dressed delay ns %.7g %.7g'%(1000*4/(2*pi*19),1000*19/(2*pi*2*40**2)))
    print('infinite signal with .75 transmission %.8g; approximate finite race %.8g vs .599'%(.75*B,.75*B*exp(-.25/1.8)*(1-exp(-250/90))))
