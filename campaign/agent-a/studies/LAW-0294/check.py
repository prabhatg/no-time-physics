"""Independent Euclidean gamma contraction, contour integration and two regulator check."""
import sympy as S
from flint import arb as A,ctx
ctx.prec=156
I=S.I; X=S.Matrix([[0,1],[1,0]]);Y=S.Matrix([[0,-I],[I,0]]);Z=S.diag(1,-1)
E=S.eye(2); U=S.eye(4)
G=[S.kronecker_product(X,E)]+[S.kronecker_product(Y,P) for P in (X,Y,Z)]
assert all(G[i]*G[j]+G[j]*G[i]==(2 if i==j else 0)*U for i in range(4) for j in range(4))
t=S.symbols('t',real=True)
R=S.Rational
p,q=R(17,13),R(7,13)
def G0(v):
    return (t*G[0]+v*G[3])/(t*t+v*v)
def vertex(j,v):
    return G[j]*(v if j else 1)
def kernel(j,c):
    return [1,1/(t*t+c*c),1/(t*t+c*c),0][j]
def coeff(v,c):
    S0=G0(v)
    vals=[]
    for k in range(4):
        # Derivative of -slash(l)/l² with respect to external l_k
        derivative=S0*vertex(k,v)*S0
        term=sum((kernel(j,c)*vertex(j,v)*derivative*vertex(j,v) for j in range(3)),S.zeros(4))
        vals.append(S.cancel(S.trace(G[k]*term)/4))
    return vals[0],S.cancel(sum(vals[1:])/3)
def mass(v,u,c):
    term=sum((kernel(j,c)*vertex(j,v)*G0(v)*G0(u)*vertex(j,u) for j in range(3)),S.zeros(4))
    return S.cancel(S.trace(term)/4)
def intR(f):
    # Imaginary-axis poles; the denominator factors are known on this rational benchmark.
    num,den=S.fraction(S.cancel(f))
    roots=S.roots(den,t)
    assert sum(roots.values())==S.degree(den,t)
    total=0
    for pole,n in roots.items():
        if S.im(pole)>0:
            reduced=S.cancel(num/S.div(den,(t-pole)**n,t)[0])
            total+=S.diff(reduced,t,n-1).subs(t,pole)/S.factorial(n-1)
    return S.cancel(total*2*I)
for v in [p,q,-q]:
    for c in (p,q):
        a,b=map(intR,coeff(v,c))
        assert a==2*v*v/(c*(abs(v)+c)**2)
        assert b==R(2,3)*S.sign(v)-v*a/3
        for u in [p,q,-q]:
            h=intR(mass(v,u,c))
            x,y=abs(v),abs(u);e=S.sign(v*u)
            assert h==(1+e)/(x+y)+2*e*x*y*(c+e*(x+y+c))/(c*(x+y)*(x+c)*(y+c))
        print('v c time space h(v,p)',v,c,a,b,intR(mass(v,p,c)))
# Independent rational smooth regulator, r²/(1+r²) - r²/(100+r²)
y=S.symbols('y',positive=True)
prim=(S.log(1+y)-S.log(100+y))/2
assert S.simplify(S.diff(prim,y)-(1/(1+y)-1/(100+y))/2)==0
assert S.limit(prim,y,S.oo)-prim.subs(y,0)==S.log(100)/2
print('hard log',A(10).log().str(13),'smooth log',(A(100).log()/2).str(13))
# Photon determinant: rescaled Euclidean loop spatial Jacobian and field factors.
v=S.symbols('v',positive=True)
assert S.simplify((v**2/v**3-1/v))==0 and S.simplify(v**4/v**3-v)==0
print('electric, magnetic log weights',v**2/v**3,v**4/v**3)
