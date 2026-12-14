"""Independent Laurent cohomology, graded support and field redefinition checks."""
from itertools import product,combinations,combinations_with_replacement,permutations
from collections import Counter
import sympy as sp
import z3
I="12345"
L=dict(zip(I,[(-1,0,0,1),(-1,-3,2,2),(0,1,-1,0),(1,1,0,-2),(1,1,-1,-1)]))
def deg(word):return tuple(map(sum,zip(*(L[i] for i in word))))
def ambient(v):
    axes=[tuple(range(n+1) if n>=0 else range(n+1,0)) for n in v]
    return sum(n<0 for n in v),list(product(*axes))
def page(w):
    # first-coordinate Laurent powers in P1. Koszul equation is invariant.
    v=deg(w)
    for k in [0,1]:
        u=[t-2*k for t in v]
        q,B=ambient(u)
        if not B:continue
        # character trace by fixed basis words under id, sign, swap, sign*swap
        Tr=[]
        for a,b in product(range(2),repeat=2):
            Tr.append(sum((-1)**((a*sum(m)+b*q)%2) for m in B if not b or all(x==2*y for x,y in zip(u,m))))
        mul=tuple(sum(n*(-1)**(a*c+b*d) for n,(a,b) in zip(Tr,product(range(2),repeat=2)))//4 for c,d in product(range(2),repeat=2))
        assert min(mul)>=0 and sum(mul)==len(B)
        yield q-k,mul
def cohom():
    R=(1,1,1,1)
    for w in ['1','3','5','13','14','23','34','15','35','245']:
        assert not list(page(w)),w
    for w,n in [('2',2),('4',1),('25',1),('45',2)]:
        assert list(page(w))==[(1,tuple(n*i for i in R))]
    assert list(page('24'))==[(1,(0,1,1,1)),(2,(0,1,1,1))]
    print("H1 T(2,4)=(2R,R), F(25,45)=(R,2R), H1 and H2 of det A=R-trivial")
    print("acyclic T1,T3,T5,F13,F14,F23,F34,F15,F35,det W")
    # Generic F12 acyclicity. Multiplication on top powers on factors 1 and 2.
    v=deg("12")
    q,B=ambient(v)
    r,C=ambient([t-2 for t in v])
    assert q==r==2 and len(B)==len(C)==24
    def coefficient(m):
        if min(m)<0 or max(m)>2 or sum(m)%2:return 0
        # One coefficient per sign-even simultaneous swap orbit.
        w=min(m,tuple(2-x for x in m))
        return 1+sum((i+1)*(j+1)**(i+1) for i,j in enumerate(w))%103
    mat=sp.Matrix([[coefficient(tuple(x-y for x,y in zip(e,d))) for d in C] for e in B])
    val=mat.det()
    print("invariant F12 determinant, one exact specialization",val)
    assert val
    # Exploratory local completeness. Screen both jump matrices for End(A)
    # and reverse extension directions, alongside Serre-dual partners.
    A='24';D='135'
    h={}
    for a,b in permutations(I,2):
        w=a+''.join(i for i in I if i!=b)
        v=deg(w)
        q,B=ambient(v)
        r,C=ambient([t-2 for t in v])
        assert all(i in (1,2) for i,_ in page(w))
        rank=0
        if B and C:
            assert q==r==2
            mat=sp.Matrix([[coefficient(tuple(x-y for x,y in zip(e,d))) for d in C] for e in B])
            rank=mat.to_DM().rank()
            assert rank==min(len(B),len(C))
            print('Ext specialization',a+b,len(C),'to',len(B),'rank',rank)
        h[a+b]=sum(sum(mult) for i,mult in page(w) if i==1)-rank
    assert {k:v for k,v in h.items() if v}=={'21':12,'23':20,'25':12,'41':12,'43':4}
    assert all(not v or (a in A and b in D) for (a,b),v in h.items())
    print('all H1 above from Hom(D,A), dimension',sum(h.values()))
cohom()

def wt(w):
    x,y=w.split('-') if '-' in w else (w,'')
    k,r=divmod(len(x)-len(y),5)
    assert r==0
    return tuple(x.count(i)-y.count(i)-k for i in I)
T=['2','2','4']
F=['25','45','45']
S=['2-1','2-3','4-1','4-3','2-5']
X='13-24'
def test(extra,branch):
    # family positions are independent even when their bundle charges coincide
    arrows=S[:4+int(branch)]+extra
    x={a:z3.Int('p'+a) for a in arrows}
    s=z3.Solver();s.add(*(t>=0 for t in x.values()))
    p={};ans=Counter()
    def allowed(w):
        if w not in p:
            s.push()
            for j,k in enumerate(wt(w)):
                s.add(k+sum(x[a]*wt(a)[j] for a in arrows)==0)
            val=s.check()
            assert val in (z3.sat,z3.unsat)
            ans[str(val)]+=1
            p[w]=val==z3.sat;s.pop()
        return p[w]
    def rank(Y):
        return max(sum(Y[i,j] for i,j in enumerate(r)) for r in permutations(range(3)))
    u=rank({(i,j):allowed(t+r+'-24') for i,t in enumerate(T) for j,r in enumerate(T)})
    d=rank({(i,j):allowed(t+g+'24') for i,t in enumerate(T) for j,g in enumerate(F)})
    R=sum(allowed(f+'-24') for f in F)
    B=sum(allowed(t+F[i]+F[j]) for t in T for i,j in combinations(range(3),2))
    P=sum(allowed(T[i]+T[j]+T[k]+g) for i,j,k in combinations_with_replacement(range(3),3) if len({i,j,k})>1 for g in F)
    res=(u,d,R,B,P)
    print("full extension" if branch else "wall",extra,"up,down,R,TFF,TTTF",res,"distinct queries",sorted(ans.items()))
    return res
assert test([],False)==(2,0,0,0,0)
assert test([],True)==(2,0,2,0,0)
# Even allowing every new arrow into slot 1, failure to feed slot 3 is decisive.
for i in '13':
    _,d,_,B,P=test([i+'-'+j for j in I if j!=i],True)
    assert d==B==P==0
for extra in [[X],['1-2','3-4']]:
    u,d,_,B,P=test(extra,True)
    assert u==d==3 and B and P
    u,d,R,B,P=test(extra,False)
    assert u==d==3 and R==B==0 and P
# Hypercharge and color/weak content of a putative quadratic redefinition.
# Enumerate every known nonzero cubic label type, allowing arbitrary flavor.
def products():
    for cubic in ('QUH','NLH','NNN','NHh'):
        for i in set(cubic):
            left=list(cubic);left.remove(i)
            for op in ('QQQL','UUDE'):
                if Counter(left)<=Counter(op):
                    yield (cubic,i,op)
assert list(products())==[]
print('No holomorphic quadratic shift of the listed light cubic terms produces QQQL or UUDE')
