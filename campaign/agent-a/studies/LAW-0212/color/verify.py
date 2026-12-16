from itertools import product,combinations
from z3 import SolverFor, Reals, unsat
from sympy import Matrix,eye,zeros,kronecker_product as kron
from collections import Counter
# 2M_ij = i gamma_i gamma_j, with gamma acting on bits.
# Encode Gaussian units as exponents of i.
def gamma(i,n):
    q=i//2
    a=2*(n%2**q).bit_count()
    if i%2:a+=1+2*((n>>q)&1)
    return a,n^(1<<q)
def gen(i,j,n):
    a,p=gamma(j,n)
    b,m=gamma(i,p)
    return (a+b+1)%4,m
w=[i for i in range(32) if i.bit_count()%2==0]
for i,j in combinations(range(10),2):
    for n in w:
        a,p=gen(i,j,n)
        b,m=gen(i,j,p)
        assert m==n and (a+b)%4==0 and p in w
for n,m in product(w,repeat=2):
    terms=Counter()
    for i,j in combinations(range(10),2):
        a,u=gen(i,j,n)
        b,v=gen(i,j,m)
        c=(a+b)%4
        terms[u,v,c%2]+=1-c//2*2
    assert all(c%2==int((u,v,r)==(n,m,0)) for (u,v,r),c in terms.items())
    assert terms[n,m,0]%2==1
for n in range(33):
    assert (45*(n//2)+n*(n-1)//2)%2==0
print('Casimir 45 involutions, 256 tensor inputs, all 33 onsite occupations pass')
X=Matrix([[0,1],[1,0]])
I=eye(2)
G=[(kron(X,I)+kron(I,s))%2 for s in (X,X,I)]
for a,b,c in product(G,repeat=3):
    assert (a*b*c)%2==zeros(4)
print('all 27 ordered products vanish mod 2')
print('kinetic alone fails', (kron(I,X)**2)%2==eye(4))
# Magnetic eigenvalues before multiplying by B.
p=[2,-1,-1]+24*[0]
assert set(u%2 for u in p)=={0,1}
def check(title,*conds):
    s=SolverFor('QF_NRA')
    s.add(*conds)
    assert s.check()==unsat
    print(title,'unsat')
k,w,r,c,l,d,g,t,a,b,z=Reals('k w r c l d g t a b z')
check('visible bound',k>0,k*k*(1-c)<=w*w,k*k*r<=4*w*w,l>=c-r,k*k*l<k*k-5*w*w)
check('mirror lower',w>0,l>0,d>=0,g>0,w*w*d>=g*g*l,w<1,l>0.8,d<=0.8*g*g)
check('octant',a>=0,b>=0,z>=0,a+b+z>0,t>0,
      k*k==a*a+b*b+z*z, k>0, w<=t*(a+b+z), w>=0,100*t<=10,
      100*w*w>3*k*k)
check('free pole',k>0,w>0,5*w*w<k*k,g>=0,g*g==k*k+w*w,
      (g<=k)|(2*g>=3*k))
from sympy import symbols,factor
K,W,M,T=symbols('K W M T')
A=Matrix([[K,W,0],[W,-K,M],[0,M,K]])
u=Matrix([M,0,-W])
assert A*u==K*u
assert factor(A.charpoly(T).as_expr()-((T-K)*(T**2-K**2-W**2-M**2)))==0
assert (A**2)[0,0]==K**2+W**2
print('invisible three-orbital control passes')
