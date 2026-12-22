"""Second check independent of the weight recursion. Exact Dynkin box via monotonicity."""
from fractions import Fraction as Q
from math import prod
from itertools import combinations, product

def cost(v):
    a,b,c,l,r=v
    h=Q(l+r,2)
    w=(h+a+b+c,h+b+c,h+c,h,Q(r-l,2))
    p=(4,3,2,1,0)
    dim=prod(((w[i]+p[i])**2-(w[j]+p[j])**2)/(p[i]**2-p[j]**2)
             for i,j in combinations(range(5),2))
    cas=sum(u*(u+2*t) for u,t in zip(w,p))/2
    index=dim*cas/45
    assert dim.denominator==index.denominator==1
    return int(index)*(1+(l!=r)), int(dim), cas, tuple(map(abs,w)), int(2*sum(w))%4

def scan(prefix=(),limit=151):
    # Nonnegative simple-root coefficients in every positive root imply
    # Weyl dimension is nondecreasing in each Dynkin label. So is C2.
    if len(prefix)==5:
        if cost(prefix)[0]<=limit:
            yield prefix,cost(prefix)
        return
    n=0
    while True:
        v=prefix+(n,)+(0,)*(4-len(prefix))
        if cost(v)[0]>(1+(v[3]!=v[4]))*limit: break
        yield from scan(prefix+(n,),limit)
        n+=1

print("labels (both chiralities), real index, complex irrep dimension, C2, absolute weights, center exponent")
small=list(scan())
for v,(s,D,C,w,z) in small:
    print(''.join(map(str,v)),s,D,C,' '.join(map(str,w)),z)
    if z==0:
        assert sum(w)<10
    assert sum(w)<Q(11,2)  # least shifted absolute sum
print("including trivial",len(small))
for k in (1,2,3,4):
    s,D,C,w,z=cost((0,0,0,0,k))
    old=prod(1+Q(k,j) for j in (1,2,3,3,4,4,5,5,6,7))
    assert D==old
    print("ordinary n",k,"dimension",D,"real cost",s,"z",z)
# Independent finite lower-bound certificate near sharp equality
near=list(scan(limit=3704))
hits=[(v,s) for v,(s,D,C,w,z) in near if z==0 and sum(w)>=10]
print("through 3704",len(near),"root lattice with l1 >= 10",hits)
assert hits==[((0,0,0,0,4),3696),((0,0,0,4,0),3696)]
assert min(s for v,(s,D,C,w,z) in small if z==0 and s)==8
# Stabilizer Lie algebra. Both x and adjoint must retain the root pair.
for d,r in [(1,1),(3,1),(1,-5),(5,7),(11,13)]:
    w=(d,)*3+(-r,)*2
    H=(2*r,)*3+(3*d,)*2
    assert sum(a*b for a,b in zip(w,H))==0
    keep=[(i+1,j+1) for i,j in combinations(range(5),2) if w[i]==w[j]]
    assert keep==[(1,2),(1,3),(2,3),(4,5)]
    u=sorted([2*abs(n) for n in w],reverse=True)
    labels=tuple(x-y for x,y in zip(u,u[1:]))+(u[3]+u[4],)
    assert u[3]==u[4]
    print("d r",d,r,"VEV 4 chi real index",cost(labels)[0],"unbroken dimension",4+2*len(keep))
# Which AF tensors can have x=2 chi or higher? Exclude spinorial bosons.
hits=[(v,s) for v,(s,D,C,w,z) in small if z%2==0 and sum(w)>=5]
print("shared sign candidates l1 >=5",hits)
assert hits==[((0,0,0,0,2),70),((0,0,0,2,0),70)]
