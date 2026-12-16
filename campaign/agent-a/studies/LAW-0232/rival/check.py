import sympy as s
import z3 as z
from itertools import product
from math import comb
Q=s.Rational
t,x,y,h,u=s.symbols('t x y z u')
X=(t,x,y,h)
r2=x*x+y*y+h*h
vs=[(1,0,0,0)]+[(1,)+tuple(j*(k==i) for k in range(3)) for i in range(3) for j in (1,-1)]
eta=s.diag(-1,1,1,1)
def tensors(phi):
    H=s.hessian(phi,X)
    box=s.trace(eta*H)
    Rc=-2*H-box*eta
    R=-6*box
    G=Rc-eta*R/2
    assert s.simplify(s.trace(eta*Rc)-R)==0
    for j in range(4):
        assert s.expand(sum(eta[i,i]*G[i,j].diff(X[i]) for i in range(4)))==0
    # Massive field normalized to unit RHS G: Glin(H)=0 by pure Hessian.
    assert (G+2*(H-box*eta)).applyfunc(s.expand)==s.zeros(4)
    C=[s.expand((s.Matrix(v).T*Rc*s.Matrix(v))[0]) for v in vs]
    assert s.expand(sum(C[1:])/2-4*C[0]-R)==0
    return C,R
def jacobi(f,v,T):
    return s.integrate(6*u*(1-u)*f.subs(dict(zip(X,[T*u*a for a in v]))),(u,0,1))
def record(phi,T):
    C,R=tensors(phi)
    a=[jacobi(f,v,T) for f,v in zip(C,vs)]
    return a,jacobi(R,vs[0],T)
def report(name,phi):
    for T in (1,Q(1,2)):
        a,r=record(phi,T)
        print(name,T,'rest rays target inferred',a[0],a[1:],r,sum(a[1:])/2-4*a[0])
a,b,c,d,e=s.symbols('a b c d e')
phi=a*t**2+r2*(1+b*t**2)
A,B=Q(5,7),-Q(20,21)
p=phi.subs({a:A,b:B})
report('zero',s.S.Zero)
report('positive',t**2)
report('null',p)
assert record(p,1)==([0]*7,-Q(120,7))
# Search another stress history with the half gates too
f=phi+c*t**4+r2*d*t**4+e*t**6
gates=[record(f,T)[0][:2] for T in (1,Q(1,2))]
sol=s.solve(sum(gates,[]),[a,b,c,d],dict=True)[0]
print('higher family',*(s.simplify(sol[k]) for k in [a,b,c,d]))
second=f.subs(sol).subs(e,0)
print('second',second)
report('second',second)
assert record(second,1)[0]==record(second,Q(1,2))[0]==[0]*7
assert record(second,1)[1]!=0
def check(name,expect,*eq):
    S=z.SolverFor("QF_LRA")
    S.add(*eq)
    r=S.check()
    print(name,r)
    assert str(r)==expect
    if r==z.sat:
        m=S.model()
        assert all(z.is_true(m.eval(j)) for j in eq)
        print(' '.join(str(k)+'='+str(m[k]) for k in sorted(m,key=str)))
za,zb=z.Reals('a b')
def lin(T):
    m=z.Q(3,10)*T*T
    return 6*(1+zb*m-za),-2*(2*za+2+12*zb*m),12*za-36*(1+zb*m)
m,n,R=lin(1)
mu,nu,_=lin(z.Q(1,2))
check('invisible stress','sat',m==0,n==0,R!=0)
check('half gate in original family','unsat',m==0,n==0,nu==0)
check('rejected missing transverse Hessian','sat',za==1,zb==0,R==12*za-36*(1+z.Q(3,10)*zb),R!=3*(-4*za)-4*m)
check('matched Ricci identity','unsat',R!=3*(-4*za-4*(1+z.Q(3,10)*zb))-4*m)
# Exact translation by moments for all multivariate monomials, proven degree
# by moment equality. Test challenge using differential translation operator.
mt=lambda n: Q(6,(n+2)*(n+3))
def moment(nodes,weights,n):
    return s.expand(sum(w*x**n for w,x in zip(weights,nodes)))
M=[mt(i) for i in range(6)]
Q2=[moment([(1+j*s.sqrt(Q(1,5)))/2 for j in [-1,1]],[Q(1,2)]*2,i) for i in range(6)]
Q3=[moment([(1+j*s.sqrt(Q(3,7)))/2 for j in [-1,0,1]],[Q(7,30),Q(8,15),Q(7,30)],i) for i in range(6)]
assert M[:4]==Q2[:4] and M[4]!=Q2[4] and M==Q3
print('moments',M,Q2,Q3)
def shift(f,v,m):
    g=f
    for i in range(1,len(m)):
        f=s.expand(sum(a*f.diff(q) for a,q in zip(v,X)))
        if f==0:break
        g+=f*m[i]/s.factorial(i)
    return s.expand(g)
def translated(f,m,i=-1):
    for j,v in enumerate(vs):
        f=shift(f,v,M if j==i else m)
    return f.subs(dict.fromkeys(X,0))
for name,f in [('quadratic',p),('quartic',t**4*r2)]:
    C,R=tensors(f)
    target=translated(R,M)
    for m in [Q2,Q3]:
        A=[translated(f,m,i) for i,f in enumerate(C)]
        est=sum(A[1:])/2-4*A[0]
        print(name,'Q',2 if m==Q2 else 3,'star target',target,'read',est,'error',est-target)
        assert (est!=target)==(m==Q2 and name=='quartic')
