from orders import *
from fractions import Fraction as F
from itertools import product
from math import comb
import sympy as sy
def reduce(P):
    C=[]
    for i,s in enumerate(P):
        for j in range(i):
            if s>>j&1:s&=~P[j]
        C.append(s)
    return tuple(C)
def closure(C):
    P=[]
    for i,s in enumerate(C):
        for j in range(i):
            if s>>j&1:s|=P[j]
        P.append(s)
    return tuple(P)
for n in range(1,7):
    for r in hist[n]:assert closure(reduce(r))==r
    print('addressed covers invert',n,len(hist[n]))
# Height two. Every connected interval is an edge or a point.
for n in [4,6,8,12]:
    cycle=sy.Matrix(n,n,lambda i,j:int((i-j)%n in (0,1)))
    squares=sy.Matrix(n,n,lambda i,j:int(i//2==j//2))
    for M in [cycle,squares]:
        assert all(sum(M[i,:])==sum(M[:,i])==2 for i in range(n))
    print('two-sided alias',2*n,'ranks',cycle.rank(),squares.rank(),'BD',2*n-2*n)
    assert cycle.rank()==n-1 and squares.rank()==n//2
# independent arrow records on width-four alternately row/column candidate scaffold.
def distribution(N,p):
    edges=[(i,j) for i in range(4,N) for j in range(4) if (i-4)//2==j//2]
    w=Counter();t=Counter();labs=F(0);tr=comb(N,3)
    for bits in product([0,1],repeat=len(edges)):
        r=[0]*N
        for (i,j),b in zip(edges,bits):r[i]+=b<<j
        q=p**sum(bits)*(1-p)**(len(bits)-sum(bits));r=tuple(r)
        assert closure(r)==r
        w[canon[N][r]]+=q;labs+=q*twolabs(r)
        for s in combinations(range(N),3):
            t[sum(v.bit_count() for v in induced(r,s))]+=q/tr
    assert sum(w.values())==sum(t.values())==1
    print('local',N,p,'classes',len(w),'labs',labs,'mask' if N==5 else 'any',w[canon[5][lab]] if N==5 else '-','J',*[t[i] for i in range(4)])
    for r,q in sorted(w.items()):print('record',p,r,q)
def propagation(p):
    # interchange row/column labels after each layer
    K=[]
    for mask in range(16):
        Q=[1-(1-p)**((mask>>(2*(v%2)))&3).bit_count() for v in range(4)]
        row=[]
        for target in range(16):
            x=F(1)
            for j,q in enumerate(Q):x*=q if target>>j&1 else 1-q
            row.append(x)
        assert sum(row)==1
        K.append(row)
    a=[F(int(i==1)) for i in range(16)]
    for h in range(1,129):
        a=[sum(v*x for v,x in zip(a,col)) for col in zip(*K)]
        assert sum(a)==1 and 1-a[0]<=(2*p)**h and 1-a[0]<=(1-(1-p)**8)**h
        if h in (1,2,4,8,16,32,64,128):
            print('survival',p,h,'%.10g'%float(1-a[0]))
for p in [F(3,11),F(8,11)]:
    for N in [5,6]:distribution(N,p)
    propagation(p)
# Uniform activities only, perfectly correlated coin kept over all gaps.
print('common coin survival forever',F(3,11))
# local setting and response records at five events. Root choices x,y then
# two local response bits, plus one common receiver observing x,y.
def bell():
    result=Counter()
    for a,b,d in product(product([-1,1],repeat=2),product([-1,1],repeat=2),product([-1,1],repeat=4)):
        # No conditioning on common receiver d. Independent fair settings.
        S=sum((-1)**(x*y)*a[x]*b[y] for x,y in product([0,1],repeat=2))
        result[S]+=1
    assert set(result)=={-2,2}
    print('growth responses',sorted(result.items()))
bell()
# p that a route goes via the direct arm at maximal common gain.
for d in [1,2,3,6,16,32]:
    p=F(3,3+4*d)
    print('short',d,p,'offspring',p*d,'blind two-arm norm',p+(1-p))
# Which-path tagging, and alternative unused-arm delay z
for mu in [F(0),F(1,2),F(1)]:
    for phase in [-1,1]:
        a=(25-24*mu*phase)/49;b=24*(1+mu*phase)/49
        assert a+b==1
        print('route',mu,phase,a,b)
print('extra output delay, first residual probability',F(12,49),0)
