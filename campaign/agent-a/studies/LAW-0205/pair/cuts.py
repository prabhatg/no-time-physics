from matching import *
from vertex import integral
import sympy as sym
v,u=sym.symbols('v u',positive=True)
e2=1+v**2
assert sym.cancel((2-1/e2)*e2-(2*e2-1))==0
assert sym.cancel(1-u*v*(1-v)-4*v*v/4 - (1-v)*(1+v-u*v))==0
def check(M,n):
    mu=1/A(M)
    for j in range(n):
        r=2*(A(2*j+1)/(2*n))**2
        e=(1+r*r).sqrt()
        angular=integral(lambda t,a:1/(mu*mu+4*r*r*t))
        born=(2-1/e**2)*e*r*angular/(32*A.pi())
        ask(born,vertex(M,r)[1])
    print("Born cut angular integral",M,n,"OK")
def loop(m,mu):
    def fun(v,a):
        den=1-mu*mu*v*(1-v)-(m*m/4)*v*v
        d=den.sqrt(analytic=a)
        z=m*v/(2*d)
        # atan analytic branch
        return (((1+1j*z)/(1-1j*z)).log(analytic=a))/(d*1j*m)
    return integral(fun)
def width(tag,M):
    m=A(tag)/100
    mu=1/A(M)
    d=sum((8*(r*r+1).sqrt()*r*r*2*b/10/A.pi()**2)/(4*(1+r*r)-m*m)**2
          for i in range(10) for b in [A(2*i+1)/20] for r in [2*b*b])
    C=loop(m,mu)
    # axial singlet two-vector triangle, C(0,0,0)=1/2.
    L=loop(m,A(0))
    ask(2*(m/2).asin()**2/m**2,L)
    coeff=C/(16*A.pi()**2)
    w=coeff**2*m**3*(1-4*mu*mu/(m*m)).sqrt()**3/(64*A.pi()) if m>2*mu else A(0)
    ratio=w/d/(2-m)
    print("decay",M,tag,*ticks(C,d,1/d,coeff,w,w/d,ratio),int(ratio<A('.01')))
for M in (2,4,8,1):
    if M!=1:check(M,10)
    for tag in (150,199):width(tag,M)
