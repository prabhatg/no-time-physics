"""Conditional sensitivity of a single summary to scalar couplings."""
from math import sqrt,log,log10,log1p,isclose
M,m=2.435e21,2e-8   # MeV
mn,mp,hc=939.56542194,938.27208943,197.32698046
beta=-1/sqrt(6)
sigma=1.e-15*sqrt(2.3**2+1.5**2)
def row(label,*a): print(label,*('%.9g'%x for x in a))
row('beta g_n g_p g_D',beta,*(beta*mass/M for mass in (mn,mp,mn+mp-2.224575)))
row('sigma',sigma)
def q(A,Z):
    return .093-.036*A**(-1/3)-.020*((A-2*Z)/A)**2-1.4e-4*Z*(Z-1)/A**(4/3)
u,v=q(48,22),q(195,78)
row('Q_Ti Q_Pt delta',u,v,u-v)
x=1.e5/(hc*1e-15/m)
logK=(log1p(x)-x)/log(10)
row('range_um x log10K',hc*1e-9/m,x,logK)
assert logK<-4.4e9
def eta(s,a,b):return 2*s*(a-b)/(1+s*(a+b))
def toy(b):return eta(1.008*b,1.009*b,1.008*b)
def partial(d):return eta(beta,beta+u*d,beta+v*d)
db=4*beta*1.008*(.009-.008)/(1+beta**2*1.008*(2+.009+.008))**2
dd=2*beta*(u-v)/(1+2*beta**2)
for f,y,dy in ((partial,0,dd),(toy,beta,db)):
    assert isclose((f(y+1e-5)-f(y-1e-5))/2e-5,dy,rel_tol=1e-7)
assert all(eta(b,b,b)==0 for b in [0,beta,1,-1])
row('universal eta I_gn',eta(beta,beta,beta),0)
row('binding_omission eta slope_beta I_beta I_gn',toy(beta),db,(db/sigma)**2,(db*M/(mn*sigma))**2)
row('additional_direction eta slope_delta I_delta',partial(0),dd,(dd/sigma)**2)
assert 2*logK+2*log10(M/(mn*sigma))<-8.8e9
