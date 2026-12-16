"""Independent Clifford and translation arithmetic on the 2^4 pi-flux lattice."""
from sympy import I, Matrix, eye, zeros, kronecker_product as kron, trace
from flint import arb as A, ctx
ctx.prec=95
X=Matrix([[0,1],[1,0]])
Y=Matrix([[0,-I],[I,0]])
Z=Matrix([[1,0],[0,-1]])
U1=kron(X,eye(2))
U2=kron(Z,X)
assert U1*U2*U1*U2==-eye(4)
g=[kron(X,j) for j in (X,Y,Z)]+[kron(Z,eye(2))]
T=I*(kron(g[0],U1)+kron(g[1],U2))
J=T.H*T
assert J*J==4*J and trace(J)==32
assert sum([J[4*i:4*i+4,4*i:4*i+4] for i in range(4)],zeros(4))==8*eye(4)
def out(x):
    return int((x*10**10).lower().floor().unique_fmpz()),int((x*10**10).upper().ceil().unique_fmpz())
print('vacuum bound',*out(A(2).log()))
for m in [A(1),A(1)/2,A(1)/16,A(1)/4096]:
    ans=A(0)
    for b in [1,3,3,5]:
        low=m*m+(1-m*m/4)*(2+2*b/(A(b*b+4).sqrt()))
        assert 0<low<4
        row=((4+low)**2/(16*low)).log()
        ans+=row/4
    assert ans>0
    print('pi flux',*out(m),*out(ans))
