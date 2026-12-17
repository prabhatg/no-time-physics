"""Lossless calibration rivals and their restricted recovery."""
from math import prod,pi,ceil,log
import numpy as np
import sympy as s
import z3 as Z
from scipy.special import roots_legendre
R,I=s.Rational,s.I
x,h,k=s.symbols('x h k',real=True)
p=R(1,2)
a,b=[(p,2,2),(R(3,4),R(3,4),3)]
def cell(h,z=x):return (z*z-1-I*h*z)/(z*z-1+I*h*z)
def cascade(v,z=x):return prod(cell(h,z) for h in v)
def re(y):return s.simplify(s.re(s.cancel(y)))
def delay(v,z=x):return sum(2*h*(1+z*z)/((z*z-1)**2+(h*z)**2) for h in v)
def V(v,z=x,m=2):return (1+re(cascade(v,z)*cell(2,z)**m))/2
def check(label,*args,out=Z.unsat):
    solver=Z.SolverFor('QF_NRA')
    solver.add(*args)
    solver.set(timeout=4000)
    assert (r:=solver.check())==out
    print(label,r)
def show(label,*xs):print(label,*['%.10g'%y for y in xs])
assert s.cancel(cell(h)*s.conjugate(cell(h))-1)==0
assert s.cancel(s.diff(cell(h),x)/cell(h)-I*delay([h]))==0
M=s.Matrix([[x,-I],[-I,x]])/(x+I)
assert (M.H*M-s.eye(2)).applyfunc(s.simplify)==s.zeros(2)
print('unitary core and matched phase derivative exact')
for v in a,b:
    A=s.cancel(cascade(v))
    assert s.limit(x*(A-1),x,s.oo)==-9*I
    for z in [0,1,-1]:
        assert s.cancel(A.subs(x,z))==(1 if z==0 else -1)
        assert s.simplify(s.diff(A,x).subs(x,z)/I)==(9 if z==0 else -12)
    assert s.cancel(A-s.conjugate(A.subs(x,-x)))==0
    print('s, A(.5), delay, constructive and second phase, split 1,2',v,s.cancel(A.subs(x,p)),delay(v,p),
          (1+re(A.subs(x,p)))/2,(1+re(-I*A.subs(x,p)))/2,V(v,p,1),V(v,p,2))
    for m in [1,2]:
        # Popov / residue check, no singularity at i or other upper poles
        F=s.cancel(A*cell(2)**m/(1+x*x)**(2*m))
        assert s.cancel(s.denom(F).subs(x,I))!=0
    print('common splitter cancels upper poles of Lorentzian moments 1,4')
def diff(z):return s.cancel((V(a,z)-V(b,z))/(1+z*z))
u,v=diff(R(1,4)),diff(R(2,5))
weight=s.cancel(-v/(u-v))
assert 0<weight<1 and s.cancel(weight*u+(1-weight)*v)==0
print('weight of line pair +/- 1/4',weight)
assert s.integrate(1/(1+x*x)**4,(x,-s.oo,s.oo))==5*s.pi/16
assert s.integrate(1/(1+x*x)**3,(x,-s.oo,s.oo))==3*s.pi/8
c,d,e,f,g,j,y,t,L=Z.Reals('c d e f g j y t L')
check('two cells',c>0,d>0,e>0,f>0,c+d==e+f,c*d==e*f,c!=e,c!=f)
check('three gate distinction',250*c==81,5*d==1,c-d<=Z.Q(1,10))
check('visible split',c*c+d*d==1,4*e==(1+c)**2+d*d,e<0)
check('positive damping excludes upper pole',t>0,d>=0,c*(2*d+t)==0,c*c-d*d-1-t*d==0)
check('phase inversion',y!=0,j>1,(d-e)*y**3*(1-j)==0,d!=e)
check('sum and reciprocal twin',c==Z.Q(1,2),d==2,e==Z.Q(3,4),f==3,
      c+2*d==2*e+f,2*c*d+d*d==3*c*d*d,e*e+2*e*f==3*e*e*f,c*d*d!=e*e*f,out=Z.sat)
check('few calibration records at no power',t==0,t*(c-d)==0,c!=d,out=Z.sat)
def B(v,z):
    return prod((z*z-1-1j*float(h)*z)/(z*z-1+1j*float(h)*z) for h in v)
def panel(v,H,N):
    u,w=roots_legendre(N)
    z=.5+H*u
    q=w*(1-u*u)**2/(1+z*z)
    T=B(v,z)
    tau=sum(2*float(j)*(1+z*z)/((z*z-1)**2+(float(j)*z)**2) for j in v)
    return np.array([np.dot(q,g)/sum(q) for g in ((1+T.real)/2,(1+T.imag)/2,tau)])
def spread(v,N):
    u,w=roots_legendre(N)
    z=np.tan(u*pi/2)
    R=np.sqrt(20**2+z*z)
    p=(8/(3*pi))*(1-z/(R+20))/(1+z*z)**3
    q=w*(pi/2)*(1+z*z)*p
    P=1/(1+z*z)
    T=(1+(B(v,z)*B([2,2],z)).real)/2
    omega=z+R
    return np.array([np.dot(q,g) for g in [1+z*0,omega,P,P*T,P*T*omega]])
for H in (.01,.001):
    expected=[]
    for v in a,b:
        D=panel(v,H,64)
        assert max(abs(D-panel(v,H,32)))<1e-9
        expected.append(D[0])
        show('packet half-width P1 P2 excess delay',H,*D)
    gap=abs(expected[0]-expected[1])
    assert gap>.12
    print('shots per .001 Hoeffding tail',ceil(2*log(1000)/gap**2))
for v in a,b:
    truth=np.array([1.,20.,5/6,5/12,25/3])
    ok=[]
    for n in [32,64,128,256]:
        D=spread(v,n)
        ok.append(bool(max(abs(D-truth))<1e-9))
    print('broad 32/64/128/256 within 1e-9',ok)
    assert ok[-1]
    show('positive input number energy conversion visible count energy',*D)
L0,S0,u0=s.symbols('L0 S0 u0',positive=True)
phi=s.symbols('phi',real=True)
means=[(L0+S0+sign*2*s.sqrt(L0*S0)*s.cos(phi))/2 for sign in [1,-1]]
F=s.cancel(sum((s.diff(v,phi)**2/v).subs(phi,s.pi/2) for v in means))
assert s.cancel(F-4*L0*S0/(L0+S0))==0
assert (F*s.ones(2,2)).det()==0 and F.subs({L0:1,S0:1})==2
check('independent-reference bound',c>0,d>0,f*(c+d)==4*c*d,f>=4*d)
check('unconstrained target phase',c>0,c+d==0,d!=0,out=Z.sat)
print('balanced Poisson phase information and singular offset model exact')
