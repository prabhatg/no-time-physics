"""Exact checks independent of the parent evaluator."""
import sympy as S
import z3 as Z
import sys

print(sys.version.split()[0], S.__version__, Z.get_version_string())
s,w = S.symbols('s w')
g = sum(c*S.rf(s,k)/S.factorial(k) for k,c in enumerate([1,-9,16,-8]))
print("Mellin multiplier", S.factor(g))
for j in [1,2,3]:
    assert g.subs(s,S.Rational(j,2))==0

# w integral by analytic continuation for the j=1 residue
r = sum(c/(i+1-2*S.Rational(5,4)) for i,c in enumerate([1,-1,-1,1]))
assert r==0
t,d = S.symbols("time2 laplace")
pi=S.pi
c=pi/24
jet2=(1-w)**2*((1+w)**2*t/8+(1-w)**2*d/24)
def pole(x, coeff):
    return S.simplify(-pi*S.gamma(x)*S.diff(g,s).subs(s,x)*coeff/(16*c**x))
r0=pole(1,-2)
r2=pole(S.Rational(3,2),S.expand(jet2).coeff(w,2))
print("linear pole, constant, quadratic",r,r0,r2)
assert r0==1 and S.simplify(r2-S.sqrt(6)*(d-t)/4)==0

# Squared flux contracted by two independent signed Hessian traces
# E_ij names the independent scalar components of an antisymmetric form.
def check(label, query, expect):
    q=Z.Solver()
    q.set(timeout=10000)
    q.add(query)
    result=q.check()
    print(label,result)
    if result==Z.sat:
        print(q.model())
    assert result==expect
m=[-1,1,1,1]
a={(i,j):Z.Real('f%d%d'%(i,j)) for i in range(4) for j in range(i+1,4)}
F=lambda i,j: 0 if i==j else (a[i,j] if i<j else -a[j,i])
# 8 times the value of Box Box H, with H=-F(a,b)^2/8
v=-4*sum(m[i]*m[j]*F(i,j)**2 for i in range(4) for j in range(4))
target=sum((1 if i==0 else -1)*a[i,j]**2 for i,j in a)
check("signed contraction mismatch",v!=8*target,Z.unsat)
for ij,expected in [((0,1),1),((1,2),-1),(None,0)]:
    val=Z.simplify(Z.substitute(v,*[(a[k],Z.RealVal(int(k==ij))) for k in a]))
    assert val.as_long()==8*expected
    print("component",ij,val.as_long()//8)

# Constant connection. Expand actual ordered product through total degree two,
# then use Re tr(U-I)=-tr[(U-I)^*(U-I)]/2 to extract the quartic.
u,v,p,q=S.symbols("u v p q",real=True)
for n in [2,3]:
    X,Y=S.zeros(n),S.zeros(n)
    X[0,1]=X[1,0]=1
    Y[0,1],Y[1,0]=-S.I,S.I
    P,Q=-S.I*(u*X+v*Y),-S.I*(p*X+q*Y)
    R=-P-Q
    W2=(P*P+Q*Q+R*R)/2+P*Q+P*R+Q*R
    H4=-S.trace(W2.adjoint()*W2)/2
    box=lambda expr,x,y:S.diff(expr,x,2)+S.diff(expr,y,2)
    actual=box(box(H4,u,v),p,q)
    print('SU',n,actual)
    assert actual==-8

# Alternative Abelian transport. A -> A + lambda div F, so F -> F + lambda Box F.
l,E,b,k=Z.Reals("lambda E slope quadratic")
field=lambda t:E+b*t+k*t*t
shift=lambda t:field(t)-2*l*k
time=Z.Real("time")
check("affine mismatch", Z.And(k==0,shift(time)!=field(time)),Z.unsat)
check("quadratic witness", Z.And(E==0,b==0,k==1,l==1,shift(0)**2!=field(0)**2),Z.sat)
