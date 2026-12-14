"""Independent integer-span certificates and low energy adversarial controls."""
from partial import *
import z3 as z
from sympy import eye, diag

num=0
for rows,A,both,B,R,w in data:
    # Every rank witness and any choice of <=2 charged arrows at 243,
    # arbitrary charged arrows everywhere else.
    for support in (combinations(A,2) if w else [A]):
        for rel in sorted(both):
            basis=relation(rel+tuple(excess(a,b) for a,b in A if a+b not in support))
            # Search integer coefficients generating a forbidden difference.
            s=z.Solver()
            c=[z.Int('c%d'%i) for i in range(len(basis))]
            s.add(z.Or([z.And([sum(x*r[i] for x,r in zip(c,basis))==b[i]
                               for i in range(5)]) for b in B]))
            assert s.check()==z.sat
            val=[s.model().eval(x,model_completion=True).as_long() for x in c]
            assert tuple(sum(x*r[i] for x,r in zip(val,basis)) for i in range(5)) in B
            num+=1
print('Z3 integral span certificates checked',num)
def charge(name,N,s,values,expected):
    q,u,d,l,e,hu,hd=values
    ws=[q+u+hu,q+d+hd,l+e+hd,2*(l+hu),hu+hd,l+hu,l+q+d,l+l+e,u+d+d,3*q+l,2*u+d+e]
    result=''.join('+' if (v-2*s)%N==0 else '-' for v in ws)
    assert result==expected
    a3=6*s+3*(2*q+u+d-4*s)
    a2=4*s+3*(3*q+l-4*s)+hu+hd-2*s
    print(name,result,'instanton residues',(a3%N,a2%N))
charge('matter parity',2,0,(1,1,1,1,1,0,0),'+++++----++')
charge('Z4R',4,1,(1,1,1,1,1,0,0),'++++-------')
charge('P6',6,0,(0,1,5,4,1,5,1),'+++++------')
# Kernel of Schouten projection on the D index
def projected(U,D):
    return Matrix([[U[i,j]*D[k,l]-U[i,k]*D[j,l] for l in I]
                   for i,j,k in product(I,repeat=3)]).rank()
for U,D,n in [(eye(3),eye(3),3),(diag(1,0,0),eye(3),2),(diag(1,0,0),diag(1,0,0),0)]:
    print('U,D and projected ranks',U.rank(),D.rank(),projected(U,D))
    assert projected(U,D)==n
