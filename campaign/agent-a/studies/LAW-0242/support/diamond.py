from math import pi,exp,sqrt
import sympy as s
import z3 as z
def show(label,*arr):print(label,*('%.10g'%v for v in arr))
def check(label,*eqs,expect=z.unsat):
    S=z.SolverFor('QF_NRA')
    S.add(*eqs)
    out=S.check()
    assert out==expect
    print(label,out)
u,v,x,y,r,g,d,a=z.Reals('u v x y r g d a')
check('count and optical inverse',180*d==6*u-r,72*a==-u,g==u+r/2,g!=-288*a-90*d)
check('homogeneous scalar ratio',180*d==6*u-r,72*a==-u,u+r/2==0,16*a!=-5*d)
check('Einstein dust ratio',180*d==6*u-r,72*a==-u,u==r/2,8*a!=-5*d)
check('single volume ambiguity',6*u-r==6*v-g,u!=v,expect=z.sat)
R,U=s.symbols('R U')
def coeff(k):
    return s.Rational(k,3*(4*k+6))*(U-R/(4*k+2))
def chi(k):
    return s.Rational(12**(k-1)*6,k*s.factorial(2*k-1)*s.factorial(2*k+1))
Y=s.Matrix([s.expand(coeff(k)-k*coeff(1)) for k in [2,3]])
A=Y.jacobian([R,U])
print('flat moments',*[chi(k) for k in (1,2,3)])
print('chain transform and inverse',A,A.inv())
assert A.inv()*A==s.eye(2)
print('predicted n and radar',s.Matrix([coeff(1),-U/72]).jacobian([R,U])*A.inv())
def rule(k,r,u):return z.Q(k,3*(4*k+6))*(u-r/(4*k+2))
check('two chain shapes unique',*(rule(k,r,u)-k*rule(1,r,u)==rule(k,g,v)-k*rule(1,g,v) for k in [2,3]),z.Or(r!=g,u!=v))
rho=1e4
P=8*pi*6.67430e-11*rho/299792458**2
Rmax=3.332911873e-10/(1.973269804593025e-7)**4
mu=.02/1.973269804593025e-7
for diam,radius in [(.01,.1),(1e-6,1e-5)]:
    w=mu*radius
    Q=1-(1+w)*exp(-w)
    G=(2+Q)*P/3
    R=Q*P
    U=G-R/2
    n=(6*U-R)*diam**2/180
    a=-U*diam**2/72
    mean=Rmax*pi/24*diam**4
    show('diam radius mR RicciFraction deviation radar ratio flatMean SNR',diam,radius,w,Q,n,a,a/n,mean,n*sqrt(mean))
    show('Einstein comparison n',P*diam**2/90)
    show('clearance fraction',diam/(2*radius))
for C in (1e8,1e10):
    H=1.437722663e-33
    R0=3.332911873e-10
    show('C retention maxH', C,C*H**4/R0, (R0/C)**.25)
