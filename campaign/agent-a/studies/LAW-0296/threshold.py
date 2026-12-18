"""One-loop asymptotic matching and collinear threshold search. Numerical."""
import numpy as np
from scipy.special import roots_legendre
from scipy.optimize import minimize_scalar,brentq
from flint import arb as A,ctx
ctx.prec=160
e2=4*np.pi/137
L=1.22e19
M=.000511
scale=np.sqrt(M*L)
def fg(l,m):
    z=np.asarray(l)**4/4
    U=2*x*x*z[...,None]
    V=U*(1-x)**2
    def h(w):
        return (1+w)*np.log1p(w)
    f=.4732782-2*np.log(m)/3+11/9-(h(U)@weight)/(2*z)
    g=.1321576+4*np.log(m)/15+2*((h(V)-V)@weight)/z
    return np.asarray([f,g])/(8*np.pi**2)
def ab(l,m,r):
    f,g=fg(l,m)
    return 1/6+r/2-e2*f,1/6-e2*g
def fun(l,y,r,channel):
    m=M/L
    a,b=ab(l,m,r)
    a1=ab(l*y,m,r)[0]
    a2,b2=ab(l*(1-y),m,r)
    if channel=='conversion':return y*(1-y)*(a1*y**3+a2*(1-y)**3-b)
    return y*(b2*(1-y)**3+a1*y**3-a)/(1-y)
def peak(l,r,channel):
    q=fun(l,Y,r,channel)
    i=np.argmax(q)
    if i==0 or i==len(Y)-1:return Y[i],q[i]
    fit=minimize_scalar(lambda t:-fun(l,t,r,channel),bounds=(Y[i-1],Y[i+1]),method='bounded')
    return fit.x,-fit.fun
for N in (64,128):
    x,weight=roots_legendre(N)
    x=(x+1)/2;weight=weight/2
    Y=np.linspace(1.e-6,1-1.e-6,4*N+1)
    print('Gauss',N)
    for m in (.02,.01,.005):
        print('p=2m',m,*('%.7f'%v for v in fg(2*np.sqrt(m),m)))
    for r in (0,2*e2*np.subtract(*fg(1,M/L))):
        print('r %.8f'%r)
        for l in (1,2,10):
            a,b=ab(l,M/L,r)
            print('lambda a b gap',l,*('%.8f'%v for v in (a,b,b-a)))
        for channel in ('conversion','emission'):
            h=lambda l:l**4*peak(l,r,channel)[1]-1
            points=np.geomspace(.25,60,24)
            for i,l in enumerate(points):
                if h(l)>0:
                    assert i>0
                    t=brentq(h,points[i-1],l)
                    y=peak(t,r,channel)[0]
                    if channel=='conversion':y=min(y,1-y)
                    print(channel,'lambda, fraction, GeV','%.6f %.6f %.6g'%(t,y,scale*t))
                    break
            else:print(channel,'no crossing located through 60')
print('D4 thresholds and scalar static coefficients')
for j in (1,2,3):
    c=A(1)/j
    d=(1-c*c)/240
    stat=-(105*c-63)/72+(-945*c*c+1575*c-540)/180
    print(j,'K4',stat.str(10),'speed correction',(5*d/2).str(10))
    if j>1:
        print('formal fermion emission GeV',((A('.000511')**2*A('1.22e19')**4/(80*d))**(A(1)/6)).str(10))
print('paired range if M>1.4PeV',(A('1.973269804e-16')/1400000).str(10))
print('old Wilson axis conversion GeV',(A(32)*A('.000511')**2*A('1.22e19')**2)**(A(1)/4))
for gap in (.025,.033):
    for common in (0,1/6):
        a=common+gap
        u=gap/(6*a)
        f=gap**2/(12*a)
        b=common+gap
        c=2*b+common
        y=gap/(c+np.sqrt(c*c-3*gap*gap))
        g=y*(gap*(1+y*y)-c*y)
        print('gap common pair share GeV emission share GeV',
              '%.4f %.6f %.7f %.7g %.7f %.7g'%(gap,common,(1-np.sqrt(1-4*u))/2,scale*f**(-.25),y,scale*g**(-.25)))
