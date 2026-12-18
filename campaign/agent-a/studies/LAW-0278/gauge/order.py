import sympy as s
I=s.eye(4)
x=s.symbols('x')
z=s.symbols('h0:4', nonzero=True)
D=s.diag(*z)
g=s.symbols('g0:4')
edges=[(1,0),(2,0),(3,1),(3,2)]
G=s.zeros(4)
for (i,j),a in zip(edges,g):
    G[i,j]=3*a/100
def kernel(Y):
    return (-2*(I+2*Y)*(I+Y).inv()*(I+4*Y).inv()).applyfunc(s.expand)
F=kernel(G)
assert (kernel(D*G*D.inv())-D*F*D.inv()).applyfunc(s.cancel)==s.zeros(4)
for v in range(4):
    dv=sum(((int(i==v)-int(j==v))*a*F.diff(a) for (i,j),a in zip(edges,g)),s.zeros(4))
    P=s.zeros(4);P[v,v]=1
    assert (dv-P*F+F*P).applyfunc(s.expand)==s.zeros(4)
assert s.expand((F-x*I).det()-(2+x)**4)==0
print('covariance, 4 matrix Ward identities, determinant (2+x)^4 pass')
for h in (1,s.I,-1):
    val=F[3,0].subs(dict(zip(g,[1,1,1,h])))
    assert val==-s.Rational(99,5000)*(1+h)
    print('holonomy',h,'outer kernel',val)
