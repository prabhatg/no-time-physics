"""Dimensionless compression transfer. Diagnostic only."""
import numpy as np
from scipy.linalg import expm
from scipy.optimize import minimize_scalar,brentq
from math import pi,log,cos,cosh,sqrt,exp
from flint import arb as A,ctx
ctx.prec=170
def closed(q,j,f,g,red):
    # Propagate initial displacement and its acceleration by the two normal modes.
    q2=q*q
    b=j*g
    t=b*(1+f)-q2
    if isinstance(q,A):
        a=(t*t+4*b*f*q2).sqrt()
        low=(t-a)/2
        high=-b*f*q2/low
        osc=(-low).sqrt().cos()
        grow=high.sqrt().cosh() if b*f else 1
    else:
        a=sqrt(t*t+4*b*f*q2)
        low=(t-a)/2
        high=-b*f*q2/low
        osc=cos(sqrt(-low))
        grow=cosh(sqrt(high))
    weight=(t-low)/(high-low)
    xlow=(1-weight)*osc
    xhigh=weight*grow
    X=xlow+xhigh
    return X-red*((q2+low)*xlow+(q2+high)*xhigh)/(2*q2)
def full(q,j,f,g,red):
    B=np.array([[j*g-q*q,j*g*f],[j*g,j*g*f]])
    M=np.block([[np.zeros((2,2)),np.eye(2)],[B,np.zeros((2,2))]])
    X,Y=(expm(M)@np.array([1.,1.,0.,0.]))[:2]
    return X-red*j*g*(X+f*Y)/(2*q*q)
def peak(n,j,f,g,red,tilt=0):
    mid=n*pi
    span=np.linspace(mid-pi/3,mid+pi/3,401)
    def power(x):return closed(x,j,f,g,red)**2*(x/(2*pi))**tilt
    h=[power(q) for q in span]
    i=np.argmax(h)
    assert 0<i<len(h)-1
    assert sum(h[k]>h[k-1] and h[k]>h[k+1] for k in range(1,len(h)-1))==1
    solve=minimize_scalar(lambda q:-power(q),bounds=(span[i-1],span[i+1]),method='bounded',options={'xatol':1e-13})
    assert solve.success
    q=solve.x
    for a in [q,mid,*span[::40]]:
        assert abs(full(a,j,f,g,red)-closed(a,j,f,g,red))<1e-11
    return q,power(q)
def ratio(j,f,g,red,verbose=False):
    x,p=peak(2,j,f,g,red);y,r=peak(3,j,f,g,red)
    if verbose:
        exact=(closed(3*A.pi(),A(str(j)),A(str(f)),A(str(g)),red)/
               closed(2*A.pi(),A(str(j)),A(str(f)),A(str(g)),red))**2
        assert exact.rad()<A('1e-32')
        print('j,f,g,red,q2,P2,q3,P3,ratio,nominal',j,f,g,red,*(f'{v:.10g}' for v in [x,p,y,r,r/p]),exact.str(11))
    return r/p
def run():
    for red in [0,1]:
        for j in [0,.2,.4,.8]:
            first=ratio(j,2.5,1,red,True)
            second=ratio(j,0,3.5,red,True)
            print('relative discrepancy',f'{second/first-1:.9g}')
            if j==0:assert abs(first-second)<1e-12
            if j==.4:
                assert abs(second/first-1)>.01
                # A free ratio of initial powers can fit the observed peaks.
                x,p=peak(2,j,0,3.5,red)
                y,r=peak(3,j,0,3.5,red)
                tilt=log(first/second)/log(y/x)
                print('matching tilt at fixed sampling points',f'{tilt:.9g}')
                # Real independent Gaussian compression samples of known zero mean.
                # Var(sample mean square) = 2 P²/N exactly.
                for n in [1000,100000,1000000]:
                    d=sqrt(8*log(80)/n)
                    lo=(1-d)/(1+d)
                    hi=1/lo
                    separate=max(first,second)*lo>min(first,second)*hi
                    print('N; relative limits; disjoint',n,f'{lo:.8g}',f'{hi:.8g}',separate)

def challenge():
    import sympy as S
    s,q,j,f=S.symbols('s q j f')
    M=S.Matrix([[j-q*q,j*f],[j,j*f]])
    X,Y=(s*s*S.eye(2)-M).inv()*S.Matrix([s,s])
    drive=j*(s*s*X+f*s)/(s*s-j*f)
    assert S.cancel(drive-j*(X+f*Y))==0
    assert S.cancel((s*s+q*q)*X-s-drive)==0
    print('Laplace transfer and initial source identity verified')
    for red in [0,1]:
        ref=[peak(n,.4,2.5,1,red) for n in [2,3]]
        target=ref[1][1]/ref[0][1]
        def fit(k):
            return [peak(n,.4,0,3.5,red,k) for n in [2,3]]
        def bias(k):
            p,z=fit(k)
            return z[1]/(p[1]*target)-1
        k=brentq(bias,-.5,0)
        assert abs(bias(k))<1e-8
        res=fit(k)
        shifts=[a[0]/b[0]-1 for a,b in zip(res,ref)]
        print('refit red,tilt,peak ratio,relative position shifts',red,*(f'{v:.8g}' for v in [k,res[1][1]/res[0][1],*shifts]))
if __name__=='__main__':
    run()
    challenge()
