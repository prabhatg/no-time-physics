"""Exact leading coefficients. x=Newtonian potential, kappa extra satellite strain."""
import sympy as S
R=S.Rational
x,k=S.symbols('x k')
G=R(4,27)
M2=R(169,81)
# Real symmetric T convention. Check effective diagonal and central tilt.
T=[]
for i in range(3):
    u=S.zeros(7)
    j=2*i+1
    u[0,j]=u[j,0]=u[j,j+1]=u[j+1,j]=S.sqrt(G)
    T.append(u)
C=sum((u*u/4 for u in T),S.zeros(7))
base=S.diag(1,*([M2,2]*3))
corr=2*C+S.diag(0,*([6*k,0]*3))
v=S.Matrix([1]+[0,-G*x/2]*3)
m=1+x/9
assert all(S.expand(t).coeff(x,i)==0 for t in (base+x*corr-m*m*S.eye(7))*v for i in [0,1])
assert C[0,2]==G/4
A=[]; derivatives=[]; B=[]; D=[]
for q in [1,-1]:
    gap=M2+x*corr[1,1]-(m+q*R(2,9)*(1-x))**2
    Gtilt=((1+x)*(T[0]*v)[1])**2
    coeff=(1-Gtilt/gap)/m
    a=coeff.subs(x,0)
    da=S.expand(S.diff(coeff,x).subs(x,0))
    t=gap.subs(x,0)
    b=G*(1-(1+q*R(2,9))*a)/(2*t*t)-a*a/8
    c=-G*G/(2*t*t)
    assert b==-a**3/8
    print('q, gap, slope, derivative, radial and cubic',q,t,a,da,b,c)
    A.append(a);derivatives.append(da);B.append(b);D.append(c)
mu=1/sum(A)
M=sum(1/a for a in A)
red=1-sum(derivatives)/sum(A)
tune=S.solve(red-1,k)[0]
print('mu M redshift tune row margin',mu,M,red,tune,M2-G/2-R(1,81)-3*tune)
assert M2-G/2-R(1,81)-3*tune>0
assert red.subs(k,0)==R(10063,7128)
beta=mu*sum(b/a**2 for a,b in zip(A,B))
chi=mu*sum(c/a**2 for a,c in zip(A,D))
print('beta chi',beta,chi)
def F(eta,rho):return 1+eta+(4+8*eta)*beta+12*chi*rho
Fs=F(R(1,3),R(1,3))
for label,rho in [('out',R(1,5)),('in',R(2,5)),('body',R(1,3))]:
    fp=F(R(1,5),rho)
    print(label,'P, gap',fp,(4*Fs-fp)/3)
assert Fs==R(1873,5346)
print('trace F, inertia/gap, equal-fall minimax',Fs,2*Fs,(1-2*Fs)/(1+2*Fs))
print('acceleration constant and linear in positive binding',R(20,9)/M,2*Fs*R(20,9)/M**2-red.subs(k,0)/M)
# Normalized 1S radial form factor and dipole.
r,t=S.symbols('r t',positive=True)
f=S.simplify(4*S.integrate(r*S.exp(-2*r)*S.sin(t*r),(r,0,S.oo))/t)
assert S.simplify(f-1/(1+t*t/4)**2)==0
d=S.integrate(2*S.exp(-r)*(r*S.exp(-r/2)/(2*S.sqrt(6)))*r**3,(r,0,S.oo))/S.sqrt(3)
print('dipole / a0',d,'E1 coefficient',S.simplify(R(4,3)*R(3,8)**3*d*d))
u=f.subs(t,R(10,11));w=f.subs(t,R(12,11))
print('form factors u v electric passive inertial',u,w,u-w,(u+w)/2,(6*u+5*w)/11)
assert (u+w)/2-(6*u+5*w)/11==-(u-w)/22
# Leading 1S annihilation tensor on a coordinate symmetry ray.
for n in (1,2,3):
    p=S.Matrix([1/S.sqrt(n)]*n+[0]*(3-n))
    lam=S.eye(3)*R(82,27)-G*S.diag(*(t*t for t in p))/3-G*p*p.T/2
    pr=S.eye(3)-p*p.T
    mat=pr*(S.eye(3)-G*lam.inv())*pr
    print('photon direction count',n,'trace',S.trace(mat*mat))
    if n==2:assert mat[2,2]==R(39,41) and mat[0,0]*2==R(58,61)
