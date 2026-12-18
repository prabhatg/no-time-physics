"""Coned D4, external squared-bond metric and order two connected sums."""
from itertools import product,combinations
from functools import lru_cache
from fractions import Fraction as F
from collections import Counter
import numpy as np
from metric.local import delta,mu
from flint import arb as A,ctx
ctx.prec=128
O=(0,0,0,0)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
unit=list(map(tuple,(2*np.eye(4,dtype=int)).tolist()))
ax=unit+[sub(O,a) for a in unit]
half=list(product([-1,1],repeat=4))
short=ax+half
long=[add(a,b) for a,b in combinations(ax,2) if add(a,b)!=O]
assert len(set(long))==24 and len(set(short))==24
frames=[unit]+[[a for a in half if a[0]==1 and sum(a)%4==c] for c in (0,2)]
R=np.array([[np.array(u)*s for u,s in zip(frame,sign)] for frame in frames for sign in product([-1,1],repeat=4)],dtype=np.int64)
assert all(np.array_equal(m@m.T,4*np.eye(4)) for m in R)
def vertex(p):return all(t%2==0 for t in p) and sum(p)%4==2
@lru_cache(None)
def near(p):
    if vertex(p):return frozenset((p,add(p,a)) for a in short)
    ans=frozenset((add(p,a),p) for a in short if vertex(add(p,a)))
    assert len(ans)==8
    return ans
def directions(e,f):
    u,v=sub(*e),sub(*f)
    return (max(u,sub(O,u)),max(v,sub(O,v)),sub(add(*e),add(*f)))
def labels(star,edges):
    inds={star[0]:0}
    low=1;high=len(star)
    for e in edges:
        for a in e:
            if a not in inds:
                if a in star:inds[a]=low;low+=1
                else:inds[a]=high;high+=1
    return tuple(tuple(sorted((inds[u],inds[v]))) for u,v in edges)
def integer(t):
    n=t*900
    assert int(n)==n
    return int(n)
def build(s):
    hist=Counter();mean=0
    if s==0:
        for e in near(unit[0]):
            for f in near(e[0])|near(e[1]):
                hist[directions(e,f)]+=900*(128 if e==f else -256)
        return hist,F(32)
    simplex=[O]+unit
    for root in simplex:
        for leaf in combinations([a for a in simplex if a!=root],s):
            star=(root,)+leaf
            touched=frozenset().union(*(near(a) for a in star))
            for e in touched:
                mean+=mu(s,*labels(star,[e]))
                for f in touched|near(e[0])|near(e[1]):
                    wgt=integer(delta(s,*labels(star,[e,f])))
                    if wgt:
                        hist[directions(e,f)]+=wgt
                        if f not in touched:hist[directions(f,e)]+=wgt
    return hist,mean*F(48,24)
def geometry():
    assert len(near(unit[0]))==24
    # odd lattice D4 coset. Cubes doubled coordinates, length N.
    for N in [4,6]:
        sites=[p for p in product(range(2*N),repeat=4) if len({t%2 for t in p})==1]
        period=lambda a:tuple(x%(2*N) for x in a)
        counts=Counter();edges=set()
        for p in sites:
            if vertex(p):continue
            rays=near(p)
            for e in rays:edges.add(tuple(sorted([period(e[0]),p])))
            for pair in combinations(rays,2):
                a,b=[e[0] for e in pair]
                if sub(a,b) in long:edges.add(tuple(sorted((period(a),period(b)))))
            for e in rays:counts[period(e[0])]+=8
            counts[p]+=16
        assert len(edges)==36*N**4//2 and len(sites)==2*N**4
        assert set(counts.values())=={16,192}
        print('N sites, edges, incidence counts',N,len(sites),len(edges),sorted(Counter(counts.values()).items()))
    assert (1+F(7,5)**4/5000)**192 < F(7,6)
    print('coned tree bound w<=1/10100')
E=np.eye(4,dtype=np.int64)
x,y,z,w=E
P=lambda a:np.outer(a,a)
S=lambda a,b:np.outer(a,b)+np.outer(b,a)
v=x-y
tests=[(w,S(x,y)),(w,P(x)-P(y)),(x+y,S(v,z)),(x+y,P(v)-2*P(z)),
       (w,P(w)),(w,S(x,w)),(w,P(x)),(w,P(x)+P(w)),(x+y,P(x)+S(x,y)),
       (x-y,S(x+y,z)),(x-y,P(x+y)-2*P(z))]
def fourier(hist,s):
    # rotations of one representative cone facet, permuting roots internally
    keys=np.array(list(hist),dtype=np.int64)
    weights=np.array(list(hist.values()),dtype=np.int64)
    assert int(np.abs(weights).sum())*4*256*48*256 < 2**63
    # exploit integer displacement bins
    raw=np.zeros((len(tests),2,41),dtype=np.int64)
    for rot in (R if s else R[-1:]*0+np.eye(4,dtype=np.int64)*2):
        g=keys@rot
        assert not (g%2).any()
        a,b,d=(g//2).transpose(1,0,2)
        for j,(n,h) in enumerate(tests):
            total=weights*((a@h)*a).sum(1)*((b@h)*b).sum(1)
            u=a@n;v=b@n;dl=d@n
            for mode,arr in enumerate([[dl]*4,[dl+u+v,dl+u-v,dl-u+v,dl-u-v]]):
                for V in arr:np.add.at(raw[j,mode],abs(V),total)
    return raw
def evaluate(raw):
    for mode in [0,1]:
        gradients=[];base=[]
        for j,(n,h) in enumerate(tests):
            den=900*16*4*int((h*h).sum())
            g=raw[j,mode]
            base.append(F(int(g.sum()),den))
            gradients.append(-F(sum(int(x)*k*k for k,x in enumerate(g)),32*den*int(n@n)))
        assert gradients[2:4]==gradients[-2:]
        assert len(set(base[:4]))==1
        print(['mid','end'][mode],'uniform',*base)
        print('slopes',*gradients)
        print('long harmonic coefficient',(gradients[1]-gradients[0])/4)
        if mode==1:
            for N in [8,16,32,64,128,256]:
                f=2*A.pi()/N
                D=[((k*f/4).cos()-1)/(f*f) for k in range(41)]
                nums=[]
                for j,(n,h) in enumerate(tests[:9]):
                    val=sum(int(z)*D[k] for k,z in enumerate(raw[j,mode]))/(900*16*4*int((h*h).sum())*int(n@n))
                    nums.append('%.7g'%float(val))
                print(N,*nums)
if __name__=='__main__':
    geometry()
    for s in [0,2,4]:
        hist,mean=build(s)
        print('spokes',s,'mean',mean,'classes',len(hist))
        evaluate(fourier(hist,s))
