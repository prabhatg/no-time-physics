"""Beyond the frozen tests. Quotient the fourth obstruction by every second-order tangent."""
import cubic as m
from obstruction import add,mul,Q,Model,Span,basis,char,compute
from witness import U,W,point,s
M=Model((0,1,1,1))
E,dec=compute(M,True)
A=[m.lift(M,v) for u,v in E[1].items() if char(u)==0]
m.T=Span()
for u in basis(True)[1]:
    if char(u)==0:m.T.push(M.transfer(u),{u:-1})
alpha={}
for x,a in zip(U,A):
    if point[x]:add(alpha,a,Q(point[x]))
z=m.solve(M,mul(alpha,alpha))
print('first order',len(alpha),'second order',len(z),flush=True)
rhs=mul(alpha,z);add(rhs,mul(z,alpha))
print('degree three source',len(rhs),flush=True)
w=m.solve(M,rhs)
print('third order correction',len(w),flush=True)
def project(b,u,v):
    return sum(val*v.get(key,0) for key,val in m.dual(b,u).items())
R=s.Matrix([project(b,alpha,w)+project(b,z,z)/Q(2) for b in A])
H=s.hessian(W,U).subs(point)
print('degree four raw',list(R))
print('rank',H.rank(),'augmented',H.row_join(R).rank())
for q in H.nullspace():
    if (q.T*R)[0]:
        print('cokernel witness',list(q),'residual',(q.T*R)[0])
        break
else:
    v=H.gauss_jordan_solve(R)[0]
    v=v.subs({x:0 for x in v.free_symbols})
    assert H*v==R
    print('second order tangent',list(v))
assert not W.has(U[8]) and R[8]==6 and H.rank()==11 and H.row_join(R).rank()==12
# Direct check of the single decisive entry without the precomputed dual tensor.
# Contract the ordered b*A products against their complementary cochain keys.
from ambient import G,sign
def close(left,right):
    value=0
    for (i,j,k,x,a,b),c in left.items():
        if a&(a+1) or b&(b+1):continue
        d=G[j][0]-G[i][0]-k.bit_count()
        r=16-2**(a.bit_length()-1)
        t=16-2**(b.bit_length()-1)
        y=tuple(-1-u for u in x)
        l=7-k
        h=right.get((j,i,l,y,r,t),0)
        if not h:continue
        p=(b.bit_count()-1)*(r.bit_count()-1)+d*(r.bit_count()+t.bit_count()-2+l.bit_count())
        p+=sum((k&(bit-1)).bit_count() for bit in (1,2,4) if l&bit)
        value+=sign(p+G[j][0])*c*h
    return value
def direct(u,v):
    # Keep only the faces that can reach the unique top trace.
    b={k:c for k,c in A[8].items() if all(n&(n+1)==0 for n in k[-2:])}
    return close(mul(b,u),v)
assert direct(alpha,w)+direct(w,alpha)+direct(z,z)==6
print('direct left-associated trace on 8 agrees')
