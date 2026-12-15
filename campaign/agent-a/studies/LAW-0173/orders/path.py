"""Dimensionless 3+1 embeddings restricted to the (t,x) plane."""
from fractions import Fraction as Q
from flint import arb as A,ctx
import sympy as s
ctx.prec=152
# Unit 1/20. For all integers a>=20, compare signed distances to light-cone boundaries.
a=s.Symbol('a', real=True)
tx=[(-18,0),(-6,-9),(11,-1),(28,0),(-a,a+20),(-a-6,a+23)]
def positive(y):
    y=s.expand(s.sympify(y))
    return y.subs(a,20)>0 and s.diff(y,a)>=0 and s.diff(y,a,2)==0
D=s.zeros(6)
for i,(t,x) in enumerate(tx):
    for j,(u,y) in enumerate(tx[:i]):
        if i<=3:
            assert positive(t-u+x-y) and positive(t-u-x+y)
            if i==j+1:D[i,j]=1
        elif j==3 or j==4:
            assert positive(u-t+x-y) and positive(u-t-x+y)
            D[j,i]=1
        else:
            assert positive(x-y+t-u) and positive(x-y-t+u)
D=D-D.T
assert tx[0][0]<0 and tx[0][1]>tx[0][0] and tx[1][1]<tx[1][0]<0
for i,(t,x) in enumerate(tx):
    if i<4:assert abs(t)+abs(x)<40
    else:assert positive(x-t-40) and positive(2*a+30-(x-t))
def entropy(nu):
    z=((nu+A('.5'))/(nu-A('.5'))).log()
    return (nu+A('.5')).log()+(nu-A('.5'))*z
def witness(n):
    assert D[:n,:n].det()==1
    def diag(j):
        return 2*sum((A.pi()*k*j/(n+1)).sin()**2*abs(2*(A.pi()*k/(n+1)).cos()) for k in range(1,n+1))/(n+1)
    nu=(diag(1)*diag(2)).sqrt()/2
    val=entropy(nu)
    print(n,'nu',nu.str(14),'S',val.str(14))
    return val
delta=witness(6)-witness(4)
print('change',delta.str(14))
assert abs(delta)>A('1e-7')
