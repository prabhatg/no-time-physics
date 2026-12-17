"""One torsion dataset, two contours. Conditional point odds from an interpolated profile."""
from contact import *
from knots import rows
hc=A('197.32698e-12')
beta=1/A(6).sqrt()
chi=A('.0755')**4
m=chi.sqrt()/f
P=n*chi.sqrt()*M/(8*beta)
S=(A(9)*100000**4+12*30000**4+2*1100**4)/B
N=n**4/(2*B)
def lam(C=0,u=A('.0755')):
    # endpoint small correction held at zero (origin derivative chosen to absorb 2E).
    mm=u*u/f
    r=C/(n*u*u*M/(8*beta))
    L=mm*mm+n*n
    D=mm*mm*n*n*(1-r*r)
    mass=(2*D/(L+(L*L-4*D).sqrt())).sqrt()
    return hc/mass
def interp(t,linear=False):
    a,b=rows[-3:-1]
    assert a[0]==50 and b[0]==56
    x,y=A(50),A(56)
    assert x<t and t<y
    z=(t-x)/(y-x) if linear else (t/x).log()/(y/x).log()
    def item(i):
        u,v=A(a[i]),A(b[i])
        if linear or i==5:return u+(v-u)*z
        return u*(v/u)**z
    return [item(i) for i in range(1,6)]
def profile(t,linear):
    pos,ab,fit,sd,x=interp(t,linear)
    return x+((A(1)/3-fit)/sd)**2
alpha=2*beta**2
report('fa ma_meV alpha lambda P S/P N/P',f,m*10**12,alpha,lam(),P,S/P,N/P)
for C in (A(0),N,S+N):
    t=lam(C)
    for lin in (False,True):
        pos,ab,fit,sd,x=interp(t,lin)
        assert ab>alpha and pos>alpha
        report('linear' if lin else 'log',C,t,pos,ab,ab/alpha,fit,sd,profile(t,lin),((profile(t,lin)-profile(lam(),lin))/2).exp())
    lo,hi=lam(C,A('.076')),lam(C,A('.075'))
    report('susceptibility range and weakest absolute',lo,hi,interp(hi)[1])
    assert interp(hi)[1]>alpha
# Monotonic interpolation alone brackets but does not decide absolute exclusion.
for i in [2,1]:
    a,b=rows[-3:-1]
    if i==1:a,b=rows[-2:]
    z=((A(1)/3)/A(a[i])).log()/(A(b[i])/A(a[i])).log()
    report('range_limit',a[0]*(A(b[0])/a[0])**z)
def theta(J,rho=0):return -(4*J+rho)*beta*f/(M*chi)
rho=A('5.6095886e23')*A('1.9732698e-14')**3
for title,J,r in [('DE',A('2.5e-47'),A(0)),('independent',A('3.205e-6'),A(0)),('lab10',A(0),10*rho),('core5e14',A(0),A('5e14')*rho)]:
    q=theta(J,r)
    report(title+' J trace theta dn_ecm',J,r,q,abs(q)*A('1.52e-16'))
for x in [A('.1'),A(1),A(10)]:
    report('sphere R/lambda center_response',x,1-(1+x)*(-x).exp())
