from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import factorial, comb
from collections import defaultdict
from flint import arb, ctx
ctx.prec=100
def half(x,axes,dirs):
    p=[]
    for i in axes:
        e=list(x)
        if dirs[i]<0:e[i]-=1
        p.append(((i,*e),dirs[i]))
        x[i]+=dirs[i]
    return p

paths=defaultdict(F)
reads=set()
for n in range(1,4):
    for rem in combinations((1,2),n-1):
        for signs in product((-1,1),repeat=n-1):
            a={0:1,**dict(zip(rem,signs))}
            b={**a,0:-1}
            for p,q in product(permutations(a),repeat=2):
                net=defaultdict(int)
                for e,s in half([0]*3,p,a):net[e]+=s
                for e,s in half([2,0,0],q,b):net[e]-=s
                k=tuple(sorted((e,w) for e,w in net.items() if w))
                reads.update(e for e,w in k)
                paths[k]+=F(1,54*2**n*factorial(n)**2)
z=sum(w*w for w in paths.values())
s=sum(paths.values())
assert s==F(1,27)
def A(t):
    return arb(t.numerator)/t.denominator
d=F(151,100)
k=F(1,108)
c=sum(F(comb(4,n),54*factorial(n)) for n in range(5))
assert z>k*k and z<s*s
print('Rail modes, reads, total, Haar square, self',len(paths),len(reads),s,z,c)
print('Norm floor base',z/(s*s))
for label,t in [('constant',k*k/d**3),('slope',z/(d-c)**2),('straight',k*k/d**2)]:
    r=-A(t).log()/2
    u=int((r*10**6).ceil().unique_fmpz())
    assert A(F(u,10**6))>r>A(F(u-1,10**6))
    print(label,t,u)
for b in range(6):
    for r in range(1,7):
        faces=[]
        for i in range(3):
            for a,j,k1 in product((-1,1),range(-2*r,2*r+1),range(-2*r,2*r+1)):
                p=[2*j,2*k1]
                p.insert(i,a*(4*r+1))
                faces.append(p)
        assert len(faces)==6*(4*r+1)**2
        for x in faces[::max(1,len(faces)//8)]:
            m=sum(all(abs(i-j)<=4*b for i,j in zip(x,y)) for y in faces)
            assert m<=6*(4*b+1)**2
print('Six-face counts and sampled patches pass')
# Hadamard transform of a nonlinear charged phase on cyclic cut variables
def masses(values):
    f=values.copy()
    h=1
    while h<len(f):
        for j in range(0,len(f),2*h):
            for i in range(j,j+h):
                f[i],f[i+h]=f[i]+f[i+h],f[i]-f[i+h]
        h*=2
    return [v*v for v in f]
def check(f,b,expect):
    n=len(f).bit_length()-1
    m=masses(f)
    z=sum(m)
    assert all(k.bit_count()%2 for k,w in enumerate(m) if w)
    counts=[]
    dep=False
    for i in range(n):
        c=sum(w for k,w in enumerate(m) if k>>i&1)
        counts.append(F(c,z))
        p=defaultdict(int)
        mask=sum(1<<j for j in range(n) if abs(i-j)>2*b)
        for k,w in enumerate(m):p[k&mask]+=w*(z*((k>>i)&1)-c)
        dep |= any(p.values())
    print('Odd charge, max marginal, remote dependence',max(counts),dep)
    assert dep==expect
    if not dep:assert max(counts)*4*(4*b+1)>1
n=12
def phase(x):
    y=x^(x>>1)
    return (-1)**((x&1)+(y&(y>>1)&((1<<(n-2))-1)).bit_count())
check([phase(x) for x in range(1<<n)],2,False)
# Signed sum of separated characters
check([sum((-1)**(x>>j&1) for j in range(n)) for x in range(1<<n)],0,True)
# Odd majority is unit modulus but global
n=13
check([1 if x.bit_count()<=n//2 else -1 for x in range(1<<n)],0,True)
# Independent normal form. Delete maximal common transverse suffix.
from collections import Counter
from math import perm
f=Counter()
for j in range(1,4):
    count=comb(2,j-1)*2**(j-1)*(factorial(j)**2-(j-1)*factorial(j-1)**2)
    coeff=sum(F(perm(3-j,h-j)*2**(h-j),54*2**h*factorial(h)**2) for h in range(j,4))
    f[coeff]+=count
assert f==Counter(paths.values())
assert z==F(3443,15116544) and c==F(209,1296) and len(reads)==54
print('Reduced route multiplicities',sorted(f.values()))
assert sum(e[0]==0 and e[1]==0 for e in reads)==9
assert all(-1<=a<=1 for e in reads for a in e[2:])
