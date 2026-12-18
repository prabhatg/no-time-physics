"""Haar characters, independent exact finite Dirac determinants and winding counts."""
from collections import Counter, defaultdict
from itertools import product
from fractions import Fraction as F
from math import isqrt,gcd
from flint import fmpz_mat,arb,ctx
import z3
ctx.prec=155

# Laurent coefficients in exp(i phi)
def add(*ps):
    z=Counter()
    for p in ps:z.update(p)
    return z
def mul(p,q):
    z=Counter()
    for a,b in p.items():
        for c,d in q.items():z[a+c]+=b*d
    return z
def cos(q,y):return add({q:y/2},{-q:y/2})
def chars(x,q):
    return add({0:1+x*x+x**4},cos(2*q,2*x*x)),cos(q,-2*x*(1+x*x)),{0:x*x}
def ring(x,y,q=1,r=0):
    p=add(*(mul(a,b) for a,b in zip(chars(x,q),chars(y,r))))
    return mul(p,p)
def coeff(p,k):return p[k]*2 if k else p[k]
def arbq(x):return arb(x.numerator)/int(x.denominator)
def norm(p,k):return arbq(coeff(p,k)/p[0])
def check(tag,expected,*conditions):
    s=z3.Solver();s.add(*conditions)
    assert s.check()==expected
    print(tag,expected)
w,t,u,v=z3.Ints('w t u v')
check('odd charges cannot',z3.unsat,(w+t)%2==0,(w+3*t)%2==1)
check('opposite parity can',z3.sat,w==1,t==-1,(w+t)%2==0,w+2*t==-1)
check('neutral can',z3.sat,w==1,t==-1,(w+t)%2==0)
check('6 and 9 selection',z3.unsat,(w+t)%2==0,(6*w+9*t)%3!=0)
check('neutral odd needed',z3.unsat,w%2==1,(w+t)%2==0,t%2==0)
for q,r in [(1,0),(1,1),(1,2),(1,3),(3,0),(6,9)]:
    p=ring(F(1,16),F(1,81),q,r)
    supp=sorted(k for k,c in p.items() if k>0 and c)
    print('charges',q,r,'support',*supp)
    assert gcd(*supp)==gcd(2*q,r-q)
p=ring(F(1,16),F(1,81))
print('N=4 a=1/2 b=1/3 cos coefficients',*(str(coeff(p,k)) for k in range(5)))
for n in [4,8,16,32]:
    a=F(1,2**n);p=ring(a,a)
    baseline=ring(a,F(0))
    assert coeff(baseline,1)==0 and coeff(p,1)>0 and coeff(p,2)>0
    assert all(coeff(ring(a,-a),k)==(-1)**k*coeff(p,k) for k in range(5))
    print('N',n,'normalized baseline 2, mixed 1, mixed 2, rate',*(z.str(11) for z in [norm(baseline,2),norm(p,1),norm(p,2),-(norm(p,1)/8).log()/n]))
    assert norm(p,1)<8*arbq(a*a)
# Character quadrature for degree four. Entries below are twice the quaternion.
nodes=[((2,0,0,0),1),((-2,0,0,0),1),((0,2,0,0),6),((1,1,1,1),8),((-1,1,1,1),8)]
assert [sum(w*a[0]**j for a,w in nodes) for j in range(5)]==[24,0,24,0,48]
def U(q):
    a,b,c,d=q
    return [[complex(a,b),complex(c,d)],[complex(-c,d),complex(a,-b)]]
def finite(g,k,p,q,cliff):
    # M times 2*k²*5. a=1/k. Use integer realification of entire complex site matrix.
    size=16
    M=[[0j]*size for _ in range(size)]
    for i in range(size):M[i][i]=10*(k*k+(-1 if cliff else 1))
    for i in range(4):
        for b in range(2):
            W=U(g[b] if i==3 else (2,0,0,0))
            for t,s in product(range(2),repeat=2):
                x=4*i+2*(b^int(cliff))+t
                y=4*((i+1)%4)+2*b+s
                z=W[t][s]*k*(complex(p,q) if i==3 else 5)
                M[x][y]+=z if cliff else -z
                M[y][x]-=z.conjugate()
    # All intermediate entries are small Gaussian integers. The real determinant
    # is |det M|². M itself has positive determinant for even N and k>1.
    parts=[[[int(z.real),int(z.imag)] for z in row] for row in M]
    assert all(complex(*parts[i][j])==M[i][j] for i,j in product(range(size),repeat=2))
    A=[[x for x,y in row]+[-y for x,y in row] for row in parts]
    B=[[y for x,y in row]+[x for x,y in row] for row in parts]
    det2=int(fmpz_mat(A+B).det())
    d=isqrt(det2);assert d*d==det2
    return F(d,(10*k*k)**size)
for cliff in [True,False]:
    for a,b in [(5,0),(-5,0),(0,5),(3,4)]:
        v=sum(i*j*finite([g,h],2,a,b,cliff)*finite([g,h],3,5,0,cliff) for (g,i),(h,j) in product(nodes,repeat=2))/576
        cosines=[F(1),F(a,5)]
        for k in range(3):cosines.append(2*cosines[-1]*cosines[1]-cosines[-2])
        poly=ring(F(1,16),F(1,81))
        assert v==sum(coeff(poly,k)*c for k,c in enumerate(cosines))
        print('exact ring',cliff,a,b,v)
# Bulk walk count. Transverse Lucas recursion by powers of B=sum(y_j+y_j^-1).
def lucas(n):
    a=[2];b=[0,1]
    for _ in range(2,n+1):
        a,b=b,[v+(a[j] if j<len(a) else 0) for j,v in enumerate([0]+b)]
    trans=Counter({(0,0,0):1})
    s=0
    for k,c in enumerate(b):
        s+=c*trans[(0,0,0)]
        nxt=Counter()
        for p,w in trans.items():
            for j,t in product(range(3),(-1,1)):
                q=list(p);q[j]=(q[j]+t)%n
                nxt[tuple(q)]+=w
        trans=nxt
    return s*n**3//2
def direct(n):
    def one(p):
        cnt={p:1}
        for _ in range(n):
            d=Counter()
            for v,w in cnt.items():
                r=((v[0]+1)%n,*v[1:])
                d[r]+=w
                if sum(v)%2:
                    for j,t in product(range(1,4),(-1,1)):
                        u=list(r);u[j]=(u[j]+t)%n
                        d[tuple(u)]+=w
            cnt=d
        return cnt[p]
    x=one((0,0,0,0))
    y=one((0,1,0,0))
    print('return counts center and old',x,y)
    return (x+y)*n**3//2
for n in (4,6,8,10,12):
    a=lucas(n)
    assert a==direct(n)
    print('bulk size, cycles, coefficient',n,a,8*a)
# Opposite parity of charges indeed does not suffice when the transports differ.
for n in (4,8,16,32):
    mask=[int(j<2) for j in range(n)]
    assert sum(mask)%2==0 and all(sum(mask[k::2])%2==1 for k in (0,1))
    # Parities of powers of chiral traces selecting a scalar or Clifford holonomy
    a,b,c,d=z3.Ints('a b c d')
    check('mixed transports N='+str(n),z3.unsat,(a+b)%2==1,
          *[(s+t)%2==0 for k in range(n) for s,t in [(a,c),(b,d)] if k%2==0],
          *[(s+t)%2==0 for k in range(n) for s,t in [(a,d),(b,c)] if k%2==1])
