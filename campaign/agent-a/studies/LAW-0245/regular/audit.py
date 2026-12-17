from math import sqrt,exp,log,pi,hypot
from scipy.special import jv,jvp,yv,yvp
from scipy.integrate import quad,solve_ivp
from z3 import Reals,Solver,Or
import numpy as np
d=.001
def out(*a):
    print(*(x if isinstance(x,str) else '%.10g'%x for x in a),flush=True)
def basis(x):
    j,y=jv(.25,x),yv(.25,x)
    M=x**(-.25)*np.array([[j,y],[jvp(.25,x)-j*.25/x,yvp(.25,x)-y*.25/x]])
    assert abs(np.linalg.det(M)*pi*x**1.5/2-1)<1e-11
    return M
def ratio(x):return 1/(1+max(0.,-log(x))/4)**2
def pulse(x):return max(0,(x-3)*(5-x))**3
def b(X,profile):
    # square-root coordinate removes the integrable UV power
    def part(z):return jv(.25,z*z)*2/sqrt(z)*profile(z*z)
    return pi/8*quad(part,0,sqrt(X),points=[sqrt(x) for x in (1,3,5) if x<X],
                     epsabs=1e-12,epsrel=1e-12,limit=500)[0]
def direct(X,Y0,s):
    def force(t):return d/(1+max(0.,-t)/4)**2
    w=quad(lambda a:exp(-.5*a)*force(s-a)/4,0,np.inf,epsabs=1e-19)[0]
    v=[Y0+8*d/(4-s)-2*w,w]
    for a,t in [(s,0.),(0.,log(X))]:
        sol=solve_ivp(lambda t,u:[u[1],force(t)/4-.5*u[1]-exp(2*t)*u[0]],(a,t),v,
                      method='DOP853',rtol=2e-12,atol=2e-18)
        assert sol.success
        v=sol.y[:,-1]
    return np.array([v[0],v[1]/X])
for X in [2.,10.,100.]:
    B=b(X,ratio)
    out('X, B/d, constant (formal), x^(.125)',X,B,b(X,lambda x:1),b(X,lambda x:x**.125))
    assert B>.05 and b(X,lambda x:0)==0
    M=basis(X)
    for Y in [0.,-2*d,d]:
        a,t=np.linalg.solve(M,direct(X,Y,-30.))
        c,u=np.linalg.solve(M,direct(X,Y,-50.))
        out('initial, A/d, B/d, refined B/d',Y,a/d,t/d,u/d)
        assert max(abs(t/d-B),abs(u/d-B))<1.e-7
        assert abs(a-c)<1e-8*d
X=100.
q=-b(X,ratio)/b(X,pulse)
cancel=b(X,lambda x:ratio(x)+q*pulse(x))
out('pulse peak multiplier above baseline, B/d',q,cancel)
assert q>0 and abs(cancel)<1e-10
for m,r,F,p0,V0,k in np.loadtxt('section.csv',delimiter=',',skiprows=1):
    X=.5/sqrt(r)
    M=basis(X)
    B=b(X,ratio)*d
    z=np.array([F+p0,V0])
    B0=np.linalg.solve(M,z)[1]
    L=np.linalg.norm(M[:,0])
    floor=abs(B-B0)*np.linalg.det(M)/(L*k)
    simple=(.05*d*2/(pi*.82*X**.75)-np.linalg.norm(z))/k
    out('m, X, B/d, B0/d, linear minimum, conservative minimum',m,X,B/d,B0/d,floor,simple)
    assert floor>simple>10
    # Free velocity at finite start that cancels the transverse quadrature.
    for x in [.01,.1,1.]:
        kick=(B0-B)*np.linalg.det(basis(x))/basis(x)[0,0]
        out('finite x, extra dY/dln x',x,x*kick)
        res=np.linalg.solve(basis(x),np.array([0.,kick]))[1]
        assert abs(res+B-B0)<1e-15
a,b0,c,e,t,w,u=Reals("a b0 c e t w u")
def check(label,cs,result="unsat"):
    z=Solver()
    z.set(timeout=5000)
    z.add(*cs)
    got=str(z.check())
    print(label,got)
    assert got==result
check('first lobe and tail',[a>=.84,b0>=1.414,c>=0,c<=.6,e>=3.14,
    8*t==e*(a*(.46125+1.68*b0-1.92)-c),t<=.05])
check('velocity control',[w>0,a>0,b0>0,a*u==-w*b0],"sat")
check('constant source logarithm',[e>0,a==e/2,w>0,w*a<=0])
check('regular homogeneous freedom',[a!=b0,c>0,c*a==c*b0])
check('nonnegative pulse cancellation',[a>0,b0<0,u>0,a+b0*u==0],"sat")
check('positive asymptotic power fails to cancel',[a>0,b0>0,c>=0,a+b0*c<=0])
for m,r,F,p0,V0,k in np.loadtxt('section.csv',delimiter=',',skiprows=1):
    X=.5/sqrt(r)
    D=F/r
    U=-.5370502151295661
    p=(U+4)*D/(2*(D-d))
    assert p>1.25 and D/d-1<17 and X>67
    def matched(x): return ratio(x)+(D/d-1)*(x/X)**p
    assert abs(d*matched(X)-D)<1.e-13
    M=basis(X)
    z=np.array([F+p0,V0])
    B0=np.linalg.solve(M,z)[1]
    B=d*b(X,matched)
    A=abs(B-B0)*np.linalg.det(M)/(np.linalg.norm(M[:,0])*k)
    rival=(B0-B)/(d*b(X,pulse))
    assert rival>0
    residual=d*b(X,lambda x:matched(x)+rival*pulse(x))-B0
    out('matched m, p, B/d, linear minimum, pulse extra/d, projected residual',m,p,B/d,A,rival,residual)
    assert abs(residual)<1e-13 and A>10 and B>.08*d
