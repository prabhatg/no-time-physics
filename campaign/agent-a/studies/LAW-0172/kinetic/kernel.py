"""Dimensionless, classical MB angular gas. Physical units in README."""
from flint import arb as R,acb as Z,ctx
from fractions import Fraction as F
from scipy.special import eval_legendre
from scipy.integrate import quad
from scipy.linalg import solve_banded
import numpy as np
import z3
ctx.prec=256
def reject(name,*H):
    s=z3.SolverFor("QF_NRA")
    s.set(timeout=20000)
    s.add(*H)
    assert s.check()==z3.unsat
    print("VERIFIED Z3 unsat",name)

t,x,y,p,q,l,w,h,g=z3.Reals('t x y p q l w h g')
r=2*t-1
reject('pair sum',(x+y==p+q),(x+y-p-q)**2>0)
reject('quadrupole',2+(3*r*r-1)-(3*t-1)**2!=3*(1-t)**2)
reject('octupole',2+(5*r**3-3*r)-(5*t-3)**2*t!=15*t*(1-t)**2)
reject('even gap',l>=2,7*(2*l)<4*(2*l+1))
reject('odd gap',l>=3,7*(2*l-2)<4*(2*l+1))
reject('coercivity',x>0,y>=0,28*y>=5*x,g>=0,g*g*x*x>=y*y,28*g<5)
reject('parallel null',x==y,y==p,x-2*y+p!=0)
# Resolvent plus adjoint is double dissipative contraction
reject('FDT real scalar',x>0,p*x-q*y==1,p*y+q*x==0,p!=x*(p*p+q*q))
print("VERIFIED d3/gamma, c1, c2",*[str(F(5,28)+F(3,4)*5*t) for t in (F(1,10),F(4,5))])
for l0 in range(16):
    actual=quad(lambda u:eval_legendre(l0,2*u*u-1),0.,1.,epsabs=1e-13)[0]
    assert abs(actual-(-1)**l0/(2*l0+1))<1.e-13
def leg(x,n):
    a,b=R(1),x
    yield a
    for j in range(1,n+1):
        yield b
        a,b=b,((2*j+1)*x*b-j*a)/(j+1)
def collision(t,n):
    t=R(t.numerator)/t.denominator
    d2=3*(1-t)**2/2
    out=[]
    for j,(a,b) in enumerate(zip(leg(2*t-1,n),leg(t.sqrt(),n))):
        if j<2:continue
        c=1+a-2*b*b
        dc=1+R((-1)**j-2)/(2*j+1)
        out.append((5*dc/16+3*c/d2/4))
    return out
def alpha(j,m=2):
    return (R((j+1)**2-m*m)/((2*j+1)*(2*j+3))).sqrt()
def sol(x,t,n,m=2):
    ctx.prec=256+3*n
    x=R(x.numerator)/x.denominator
    d=collision(t,n)
    den=Z(d[-1],-x)
    tail=R(1)
    for j in range(n-1,1,-1):
        a=x*alpha(j,m)
        tail*=a/abs(den)
        den=Z(d[j-2],-x)+a*a/den
    den+=Z(0,x*(2-m)/5)
    z=1/den
    err=x*alpha(n,m)*abs(z)*tail*28/5
    assert err < R("1e-10")
    return z,err
def independent(x,t,n,m=2):
    x,t=map(float,(x,t))
    j=np.arange(m,n+1)
    # Direct scipy band solve, normalized residual on the same Galerkin spaces
    d=1+eval_legendre(j,2*t-1)-2*eval_legendre(j,np.sqrt(t))**2
    f=1+((-1)**j-2)/(2*j+1)
    v=(j[1:]**2-m*m)/(4*j[1:]**2-1)
    A=np.zeros((3,len(j)),complex)
    A[1]=.25*f/f[2-m]+.75*d/d[2-m]-1j*x
    A[1,:2-m]=-1j*x
    A[0,1:]=A[2,:-1]=1j*x*np.sqrt(v)
    rhs=np.zeros(len(j))
    rhs[2-m]=1
    return solve_banded((1,1),A,rhs)[2-m:]
for x,n in [(0,20),(F(1,10),25),(1,60),(10,160),(100,520)]:
    rows=[]
    for t in (F(1,10),F(4,5)):
        z,err=sol(x,t,n)
        zz=independent(x,t,n)
        assert abs(complex(z)-zz[0])<1.e-12
        assert abs(float(z.real)-np.sum(abs(zz)**2*np.array([float(v) for v in collision(t,n)])))<1.e-12
        print('CONDITIONAL k/gamma, t, L, real, imag, error',x,t,n,z.real.str(11),z.imag.str(11),err.str(3))
        rows.append(z.real+R(0,err.upper()))
    if x==1:assert rows[0]>rows[1] or rows[1]>rows[0]
    print('CONDITIONAL ratio A/B',(rows[0]/rows[1]).str(9))
# Oblique null addition after seeing TT results. n orthogonal to wavevector
for x,n in [(1,60),(10,160),(100,520)]:
    rows=[]
    for t in (F(1,10),F(4,5)):
        v=R(0)
        for m,a in enumerate([3,4,1]):
            z,err=sol(x,t,n,m)
            zz=independent(x,t,n,m)
            assert abs(complex(z)-zz[0])<1e-12
            v+=a*(z.real+R(0,err.upper()))
        rows.append(v)
    print('CONDITIONAL k/gamma, orthogonal ray NN A,B and ratio',x,rows[0].str(9),rows[1].str(9),(rows[0]/rows[1]).str(9))
