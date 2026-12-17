from inverse import *
from math import comb
from scipy.optimize import brentq
def anchor(T,C):
    a,b,c,d=np.polynomial.polynomial.polyval(np.log(T),np.loadtxt('late/inputs.csv',delimiter=',',skiprows=1))
    g=a/b
    return np.pi**2/30*g*(T*1e9)**4/C,2*np.pi**2/45*g/(1+c/d)*(T*1e9)**3
def hull(p):
    n=p.degree()
    z=[]
    for i in range(16):
        a=p(Polynomial([i/16,1/16])).coef
        z.extend(sum(a[j]*comb(k,j)/comb(n,j) for j in range(k+1)) for k in range(n+1))
    return min(z),max(z)
for m in (mfit,20.):
    R=Response(family('base'),m)
    ri,Fi,p0,v0,k,s=R.f
    S=np.sqrt(ri)
    rf,sf=anchor(.4,R.C)
    n=np.log(s/sf)/3
    f0=Fi/ri
    b=n*(R.model(140.)[3]*R.unit/ri+(4-f0)*f0)
    ff=4-3*sf*.4e9/(rf*R.C)
    c,d=np.linalg.solve([[1,1],[1/3,1/4]],[ff-f0-b,(np.log(rf/ri)+4*n)/n-f0-b/2])
    f=Polynomial([f0,b,c,d])
    integ=f.integ()*n
    out('m n f',m,n,*f.coef)
    def diff(P,power=1):return P.deriv()/n+power*(f-4)*P
    g=diff(f)
    u=diff(g)+g
    P=-u-f*g/2
    T=diff(P,2)
    D=diff(T,2)+T
    for name,h,lo,hi in [('f',f,0,.13),('g',g,-.6,0),('u',u,-2,2),('P',P,-2,2),('T',T,-17,17),('D',D,-150,150)]:
        l,hmax=hull(h)
        out(name,l,hmax)
        assert l>lo and hmax<hi
    def path(N):
        x=N/n
        r=ri*np.exp(-4*N+integ(x))
        return r,r*f(x),r*r*P(x),r*(g(x)+r*T(x)),(4-f(x))*r*R.C/(3*s)*np.exp(3*N)*1e-9
    r,F,p,t,temp=path(n)
    assert abs(temp-.4)<1e-9 and abs(r/rf-1)<1e-9
    mid=brentq(lambda z:path(z)[-1]-1,0,n)
    r1,s1=anchor(1.,R.C)
    out('1 GeV predicted over reference rho s',path(mid)[0]/r1,s*np.exp(-3*mid)/s1)
    I=10*S/1.5+8*k/S*(np.exp(3.5)-1)
    J=1.1*160*S**5/(6*k)
    end_shift=np.exp(1.5*n)*(abs(p)+abs(t)*1.01*np.sqrt(r))/k
    late=4.5*np.exp(1.5*n)*r/k
    out('log_bound forcing end_shift late',I,J,end_shift,late)
    z=R.evolve(np.array(R.i[2:4]).reshape(2,1),False,.04)[:,0]
    cases=[('zero',z)]
    if m==20.:
        cases.append(('incoming',R.evolve(R.solve(128)[-1].reshape(2,1),False,.04)[:,0]))
    def norm(N,Y,V):
        r,F,p,T,_=path(N)
        h=hub(r,Y,V)
        w=Y-F-p
        z=V-h*T
        return np.exp(1.5*N)*np.sqrt(w*w+z*z+3*h*w*z)/k
    def rhs(N,x):
        Y,V=x
        r,F,*_=path(N)
        h=hub(r,Y,V)
        return V/h,(F-Y)/h-3*V
    for name,(q,v) in cases:
        x=[q+Fi,v]
        Q=norm(0,*x)
        assert Q<1.1
        lo=max(0.,(Q*np.exp(-I)-J)*.99998-1.001*end_shift-late)
        hi=((Q+J)*np.exp(I))*1.00002+1.001*end_shift+late
        sol=solve_ivp(rhs,(0,.25),x,method='DOP853',rtol=1e-11,atol=1e-20)
        short=norm(.25,*sol.y[:,-1])
        out(name,'start short lower upper',Q,short,lo,hi)
        assert sol.success and lo<=short<=hi
        assert hi<.05 if name=='zero' and m==20 else .9<lo and hi<1.1
