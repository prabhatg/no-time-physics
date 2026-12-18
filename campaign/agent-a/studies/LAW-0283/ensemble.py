"""Exact saturation and four-defect tensor on periodic quotients."""
from graphs import *
import numpy as np
from fractions import Fraction as F
from pathlib import Path
def data(n):
    book={}
    for line in Path('counts.log').read_text().splitlines():
        key,sz,*z=line.split()
        if len(key)==n:book[tuple(int(d,16) for d in key)]=list(map(int,z))
    for base,images in classes(n):
        yield base,images,book[base]
def partition(m):
    if m==4:
        total=comb(12,4)*16**4*2106
        print('Z graph',total,'gauge twist',F(8,3))
        return total
    total=0;twist=0;hist=Counter()
    for base,images,info in data(8):
        wt=info[0]
        for z,p,perm in images:
            for subset,h,mult,chosen in assignments(z):
                total+=wt*mult;hist[len(chosen)]+=wt*mult
                # Uniform phase vector A dotted with each actual displacement.
                # integer rays give 4 per integer row. Half signs averaged
                # without replacement give -1/15 of the off-diagonal sum.
                ids=[perm[t] for t in chosen]
                extra=sum(info[1+8*i+j] for i in ids for j in ids)
                twist+=mult*(wt*(32*15+4*h)-extra)
    assert sum(hist.values())==total
    print('Z graph',total,'integer active counts',sorted(hist.items()))
    print('twist per axis for holonomy 2A',F(twist,15*6*total),float(F(twist,15*6*total)))
    print('local integer,half',F(sum(k*x for k,x in hist.items()),total*6),F(sum((8-k)*x for k,x in hist.items()),total*12))
    return total

def defect(m,states=3):
    # Return D[c,i,d,j], scaled by 1/32 and before 75/Z, and single/free probabilities.
    size=3*m
    mu=np.zeros((size,m),object)
    D=np.zeros((size,m,size,m),object)
    if m==4:
        w=16**3*936
        for c,i in np.ndindex(mu.shape):
            mu[c,i]=comb(11,3)*w
            for d,j in np.ndindex(mu.shape):
                if i!=j:D[c,i,d,j]=w*comb(10+(c==d),3)*(2+F((states-2)*(c==d),3))
        return mu,D
    pool=defaultdict(Counter)
    for base,images,info in data(7):
        for z,p,perm in images:
            holes=tuple(i+4*(sum((b>>i)&1 for b in z)==3) for i in range(4))
            pair=[info[(p[0]^p[j])-1] for j in (1,2,3)]
            for subset,h,mult,_ in assignments(z):
                agg=pool[holes,subset]
                for j,w in enumerate(pair):agg[j]+=mult*w
    for (holes,subset),agg in pool.items():
        wt=sum(agg.values())
        free=[i for i in range(8) if not(subset>>i&1)]
        l=16-(7-subset.bit_count())
        def scale(w,a,b):
            assert w*a%b==0
            return w*a//b
        single=scale(wt,l,16)
        both=scale(wt,l*(l-1),240)
        for i in holes:
            for c in free:mu[c,i]+=wt
            mu[8:,i]+=single
            for j in holes:
                if i==j:continue
                shift=(states-2)*agg[(i^j)%4-1]
                for c in free:
                    for d in free:D[c,i,d,j]+=2*wt+(c==d)*shift
                    D[c,i,8:,j]+=2*single
                    D[8:,i,c,j]+=2*single
                D[8:,i,8:,j]+=2*both
                inc=scale(2*wt+shift,l,16)-2*both
                for c in range(8,24):D[c,i,c,j]+=inc
    return mu,D
def bits(j):return np.array([j>>i&1 for i in range(4)],dtype=int)
def geometry(m):
    X=np.eye(4,dtype=int)
    for c in range(3*m):
        if c<m:
            y=even[c];b=2*bits(y)
            rr=[(oid(y^a)%m,2*s*X[i]) for i,a in enumerate(ax) for s in (-1,1)]
        else:
            b=1+2*bits(c-m)
            rr=[(oid(i)%m,2*bits(i^(c-m))-1) for i in odd]
        assert len(set(i for i,r in rr))==m if c>=m else len(set(i for i,r in rr))==4
        for i,r in rr:yield c,i,b,r
I=np.eye(4,dtype=int)
x,y,z,t=I
P=lambda a:np.outer(a,a)
S=lambda a,b:np.outer(a,b)+np.outer(b,a)
v=x-y
tests=[(t,S(x,y)),(t,P(x)-P(y)),(x+y,S(v,z)),(x+y,P(v)-2*P(z)),(t,P(t)),(t,S(x,t)),(t,P(x)),(t,P(x)+P(t)),(x+y,P(x)+S(x,y)),(x-y,S(x+y,z)),(x-y,P(x+y)-2*P(z))]
def solve(m):
    print('old',m)
    Z=partition(m);mu,D=defect(m)
    D=D.reshape(3*m*m,-1)
    assert np.array_equal(D,D.T)
    edges=list(geometry(m))
    print('means by orbit',sorted(set(F(mu[c,i]*8*75,Z) for c,i,b,r in edges)))
    print('mean averaged',float(F(sum(mu[c,i] for c,i,b,r in edges)*8*75,len(edges)*Z)))
    basis=[P(e) for e in I]+[S(a,b) for a,b in combinations(I,2)]
    def cov(n):
        # Endpoints exp(i pi n.x) in units of 1/2, directions r/2.
        W=np.zeros((2,3*m*m,10),object)
        for c,i,b,r in edges:
            for point in [b,b+r]:
                k=(int(n@point)%4)
                W[k%2,c*m+i]+=np.array([(1-k//2*2)*int(r@h@r) for h in basis],object)
        return sum(w.T@D@w for w in W)*F(32*75,64*m*Z)
    def response(T,h):
        a=np.array([int((h*u).sum()//(u*u).sum()) for u in basis],object)
        return a@T@a/int((h*h).sum())
    zero=cov(0*t)
    four={tuple(n):cov(n) for n,h in tests if m==8 or sum(n)%2==0}
    for k,T in [('zero',zero)]+list(four.items()):
        print('q',tuple(map(int,k)) if k!='zero' else k)
        for a in T:print(*a)
    print('uniform')
    for n,h in tests:print(response(zero,h),'%.9g'%float(response(zero,h)))
    print('first')
    slopes=[]
    for n,h in tests:
        if tuple(n) not in four:
            print('forbidden');slopes.append(None);continue
        val=response(four[tuple(n)],h)
        print(val,'%.9g'%float(val),'difference','%.9g'%float(val-response(zero,h)))
        slopes.append(val)
    assert slopes[2:4]==slopes[-2:]
if __name__=='__main__':
    solve(4);solve(8)
