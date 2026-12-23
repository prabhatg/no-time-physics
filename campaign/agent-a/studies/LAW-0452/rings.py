"""H15. Arc-length constraint, dimensionless R=1. No fitted parameters."""
import numpy as np
from scipy.special import ndtr
from scipy.integrate import quad
from math import pi,sqrt,sin,cos,log
def thin(m,b,p):
    h=sum(1/(2*j-1) for j in range(1,m+1))
    return (1-b*b)*((m*m-.25)*h-.75*m*m-p*(h-1)/2)+b*b*((2*m*m-1)*h-m*m)
def second(m,b,p,d):
    # Coefficient after averaging over the central angle (reviewer's formula).
    K=b*b
    def coeff(t):
        c=cos(t)
        u=4*sin(t/2)**2
        D=u+d*d
        F=cos(m*t)
        S=sin(t)*sin(m*t)
        A=1-K*c
        P=p*F/2-K*(-m*m*c/2+m*m*F*(p*c+1-p)/2+p*(c*F/2-m*S))
        W=1-F*(p*c+1-p)-m*m*u/2
        U=p*u*(A*(1+F)+K*m*S)/2
        V=p*u*u*(1+F)/4
        return (P-(U+W*A/2)/D+1.5*V*A/D**2)/sqrt(D)
    return 2*quad(coeff,0,pi,points=[d,10*d],epsabs=2e-9,limit=150)[0]
def raw(m,p,e,d,n):
    # Direct two-angle quadrature. Normalize entire curve to length 2π.
    # At given separation, the average needs only a few phases at small e.
    def curve(t):
        c,s=np.cos(t),np.sin(t)
        f,g=e*np.cos(m*t),-m*e*np.sin(m*t)
        r=1+p*f
        x=np.stack((r*c,r*s,(1-p)*f),axis=-1)
        v=np.stack((p*g*c-r*s,p*g*s+r*c,(1-p)*g),axis=-1)
        return x,v,np.linalg.norm(v,axis=-1)
    u=2*pi*np.arange(32)[:,None]/(32*m)
    x,v,l=curve(u)
    y,w,h=curve(u+np.arange(n)*2*pi/n)
    a=1/l.mean()
    factor=2*pi*a*a/np.sqrt(a*a*np.sum((x-y)**2,axis=-1)+d*d)
    return np.array([(l*h*factor).mean(),((v*w).sum(axis=-1)*factor).mean()])
def estimate(m,p,d,n):
    q=raw(m,p,0,d,n)
    h=.002
    return (16*raw(m,p,h,d,n)-raw(m,p,2*h,d,n)-15*q)/(12*h*h)
def test():
    print('m plane b thin finite at d=.1 .05 .025 .001 .0001 direct512 direct1024')
    for m in range(1,5):
        for p in (0,1):
            raw2=[estimate(m,p,.05,n) for n in (512,1024)]
            for b in (0,.8,1):
                target=thin(m,b,p)
                if m==2:assert abs(target-(11/6+7*b*b/2 if p else 2+10*b*b/3))<1e-10
                vals=[second(m,b,p,d) for d in (.1,.05,.025,.001,.0001)]
                nums=[s-b*b*t for s,t in raw2]
                assert max(abs(x-vals[1]) for x in nums)<2e-5,(m,p,b,vals,nums)
                assert abs(target-vals[-1])<1e-4
                if m==1:assert max(abs(x) for x in vals)<1e-7
                print(m,p,b,*['%.7f'%(x if abs(x)>5e-7 else 0) for x in [target,*vals,*nums]])
    # Independent large-amplitude test of reflection bound for b=1, analytic diagonal 0.
    for p in (0,1):
        for e in (.05,.1,.2):
            a,v=raw(2,p,e,1e-7,4096)
            assert a-v>4
            print('I/L plane amplitude ratio',p,e,'%.6f'%(a-v))
    # Lab. Current-only coefficient inferred from differences at fixed length
    mag=lambda m,d:second(m,1,0,d)-second(m,0,0,d)
    for d in [0,.001,.005,.01,.05]:
        a,c=[mag(m,d) if d else thin(m,1,0)-thin(m,0,0) for m in [2,3]]
        print('d C2mag C3mag ratio shifts_nH',d,*['%.9g'%z for z in [a,c,c/a,*[-1e9*4*pi*1e-7*.2*x*.05**2/2 for x in (a,c)]]])
    for m in (2,3):
        # Illustrative extrapolation from two amplitudes using a finite core
        coeff=lambda e:(raw(m,0,0,.005,8192)[1]-raw(m,0,e,.005,8192)[1])/e**2
        x,y=coeff(.025),coeff(.05)
        print('finite-amplitude m .025 .05 extrapolated',m,*['%.7f'%a for a in [x,y,(4*x-y)/3]])
        assert abs((4*x-y)/3-mag(m,.005))<.002
    x=78/25
    y=16
    z=((y-x)/2-.3)*sqrt(32)
    print('midpoint z Gaussian_tail logBF_at_closest_means',*(f'{v:.7g}' for v in ((x+y)/2,z,ndtr(-z),2*z*z)))
    # Secondary cross-ring force
    for d in [1.,2.]:
        A,B=[quad(lambda t:cos(n*t)/(d*d+2-2*cos(t))**1.5,0,2*pi)[0] for n in (0,1)]
        print('gap A0 A1 force_contrast mean_uN odd_uN',d,*['%.9g'%v for v in (A,B,.64*B/A,.2*pi*d*A/.64,.2*pi*d*B)])
if __name__=='__main__':test()
