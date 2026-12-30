"""Direct surface boundary condition versus elimination, packet and design controls."""
from cmath import exp, phase
from math import pi,sin,cos,sqrt,acos,log,ceil,exp as rexp
def reflect(k,a,d):
    # J=1. Endpoint with energy d, coupled to n=1 with hopping sqrt(a).
    # Wave reference plane n=1, incoming exp(ik(n-1)).
    z=exp(1j*k)
    r=-(z.conjugate()*(2*cos(k)-d)-a)/(z*(2*cos(k)-d)-a)
    end=((1+r)*2*cos(k)-z-r/z)/sqrt(a)
    assert abs(end*(2*cos(k)-d)-sqrt(a)*(1+r))<1e-10
    assert abs(abs(r)-1)<1e-12
    return r
def pair(k,a,d):
    z=reflect(k,a,d)/reflect(k,a,-d)
    A=a*a-d*d+4*(1-a)*cos(k)**2
    B=2*a*d*sin(k)
    assert abs(z-(A-1j*B)/(A+1j*B))<1e-11
    return z
def angle(E,p):
    k=acos(E/2)
    return phase(-pair(k,1,sqrt(1+p*p)))
def diff(f,h):
    return (8*(f(h)-f(-h))-f(2*h)+f(-2*h))/(12*h)
def audit():
    n=0
    for i in range(1,100):
        k=pi*i/100
        for a in (.3,.8,1,1.2,1.8):
            for d in (.7,1,a,1.4):
                z=pair(k,a,d)
                if a==1 and d==1:assert abs(z+1)<1e-12
                n+=1
    print('microscopic channels',n)
    for E in (-1.6,-1.,0.,1.,1.6):
        b=sqrt(1-E*E/4)
        # de-embed 1 site from r, so matched reflection plane is site 0.
        h=.0003
        for d in (-1,1):
            def phase0(e):
                k=acos(e/2)
                return reflect(k,1,d)*exp(2j*k)
            assert abs(diff(lambda x:phase(phase0(E+x)/phase0(E)),h)-1/(2*b))<1e-8
        def ratio(p):
            return -angle(E,p)/p**2
        for y in (.005,.003):
            assert abs((4*ratio(y/2)-ratio(y))/3-1/b)<1e-8
        print('E/J %+.2g clock %.8g response %.8g'%(E,1/(2*b),1/b))
    # Box spectral weight |E|<=1. Compare repeated scattering of same vs fresh packets.
    def packets(a,d,n):
        u=[pair(acos((-1+(2*i+1)/n)/2),a,d) for i in range(n)]
        return [sum(u)/n,sum(z**10 for z in u)/n]
    for a,d in [(1.,1.),(.8,.8),(.5,.5),(1.,sqrt(1.25))]:
        x,y=packets(a,d,20000)
        xx,yy=packets(a,d,40000)
        assert max(abs(x-xx),abs(y-yy))<1e-8
        print('a %.5g d %.5g V %.9g bias %.8g Vfresh10 %.9g Vsame10 %.9g'%(a,d,abs(x),phase(-x) if abs(x+1)>1e-13 else 0,abs(x)**10,abs(y)))
    # Detector-time design, single preselected cut; no conditioning.
    p=.0878441362; q=.329679954
    n=ceil(2*log(100)/(q-p)**2)
    print('threshold %.8g launches %d bound %.8g'%((p+q)/2,n,rexp(-n*(q-p)**2/2)))
    # Distinguish visibility with calibrated phase and baseline.
    for v in (.996273874, .9838171388):
        err=.005
        p=err;q=err+(1-2*err)*(1-v)/2
        # Bhattacharyya bound on SUM of both errors, iid with known p,q.
        b=sqrt(p*q)+sqrt((1-p)*(1-q))
        n=ceil(log(.01)/log(b))
        print('V %.9g wrong %.9g N %d sum risk <= %.8g'%(v,q,n,b**n))
if __name__=='__main__':audit()
