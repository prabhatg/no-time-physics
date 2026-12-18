"""Exact local profiles, register Gram, signed transfer and unlabelled growth."""
from orders import *
from fractions import Fraction as F
@lru_cache(None)
def shape(P):
    if len(P)<=6:return canon[len(P)][P]
    # Only small induced orders are requested.
    raise ValueError
@lru_cache(None)
def event(P):
    j=len(P)-1
    N=[0]*4;t=Counter()
    for i in range(j):
        if not P[j]>>i&1:continue
        body=[v for v in range(i+1,j) if P[v]>>i&1 and P[j]>>v&1]
        if len(body)>3:continue
        N[len(body)]+=1
        for k in [3,4]:
            for g in combinations([i]+body+[j],k):t[shape(induced(P,g))]+=1
    return (1,*N,tuple(sorted(t.items())))
@lru_cache(None)
def R(P):
    return Counter(event(P[:i]) for i in range(1,len(P)+1))
def key(P):return tuple(sorted(R(P).items()))
def roots(P):return P.count(0)
def gram(P,Q):
    if roots(P)!=roots(Q):return F(0)
    return F(1,2**(sum((R(P)-R(Q)).values())+sum((R(Q)-R(P)).values())))
def layers(P):
    return tuple(sum(k[j]*v for k,v in R(P).items()) for j in range(1,5))
def bd(P):
    a,b,c,d=layers(P)
    return len(P)-a+9*b-16*c+8*d
def dim(P):
    h=[]
    for i,x in enumerate(P):h.append(1+max([h[v] for v in range(i) if x>>v&1] or [0]))
    w=max(len(s) for t in range(len(P)+1) for s in combinations(range(len(P)),t) if not any(induced(P,s)))
    return max(h,default=0),w
def triples(P):
    return tuple(Counter(sum(x.bit_count() for x in induced(P,s)) for s in combinations(range(len(P)),3))[j] for j in range(4))
def arity(P):
    n=len(P)
    return 0 if n<2 else min(roots(P),[1,1,2][(n-2)%3])
def step(P):
    out=Counter()
    for subset in combinations([i for i,v in enumerate(P) if not v],arity(P)):
        Q=P+(sum(1<<v for v in subset),)
        out[shape(Q)]+=1
    return {r:F(m,sum(out.values())) for r,m in out.items()}
def at(P):
    return all((x.bit_count()==arity(P[:i]) and all(P[v]==0 for v in range(i) if x>>v&1)) for i,x in enumerate(P))
def join(P,n):
    return tuple((1<<i)-1 for i in range(n))+tuple(((1+v)<<n)-1 for v in P)
w={():F(1)}
for n in range(1,7):
    M={P:step(P) for P in multiplicity[n-1]}
    # All distinct and identical columns, using no history multiplicities twice.
    for p in M:
        for q in M:
            assert sum(gram(x,y)*a*b for x,a in M[p].items() for y,b in M[q].items())==gram(p,q)
    nw=Counter()
    for p,z in w.items():
        for r,a in M[p].items():nw[r]+=a*z
    w=nw
    assert sum(w.values())==1 and all(gram(p,q)==1 for p in w for q in w)
    allowed=Counter(shape(r) for r in hist[n] if at(r))
    assert set(w)==set(allowed) and all(w[r]==F(v,sum(allowed.values())) for r,v in allowed.items())
    print('growth',n,'columns',len(M),'reached',len(w),'labs',sum(map(twolabs,w)),'histories',sum(allowed.values()),'partly supported',sum(v!=multiplicity[n][r] for r,v in allowed.items()))
    for r,a in sorted(w.items()):print('branch',n,r,a,'cross',a*(1-a),'lab',twolabs(r),'J',triples(r))
    groups=defaultdict(list)
    for r in multiplicity[n]:groups[key(r)].append(r)
    print('ambient',n,len(groups),'ambiguous',sum(len(g)>1 for g in groups.values()))
    for g in groups.values():
        assert len(set(map(bd,g)))==1
        assert len(set(map(layers,g)))==1
        for r in g:print('class',n,r,layers(r),bd(r),dim(r),triples(r),g[0])
    for name,func in [('width',lambda r:dim(r)[1]),('height',lambda r:dim(r)[0]),('triple',triples),('lab',twolabs)]:
        ex=[(g[0],r) for g in groups.values() for r in g if func(r)!=func(g[0])]
        print('alias',n,name,ex[:1])
    if n==5:
        mask=shape(lab);assert mask in w
        print('mask',w[mask],w[mask]**2,w[mask]*(1-w[mask]))
# Equal local registers can hide different linear and inverse responses even on support.
P=(0,0,1,2);Q=(0,0,1,1);S=(0,0,1,7)
for m in [0,1,2,4,8,16,32,64,128]:
    p,q,s=[join(r,m) for r in (P,Q,S)]
    assert gram(p,q)==1 and gram(p,s)<=F(1,4)
    print('past',m,gram(p,s),gram(p,q))
assert twolabs(P) and not twolabs(Q)
# Source response on height-two orders. Each nonzero is a cover.
for r in [P,Q]:
    print('column counts',r,sorted(sum(v>>i&1 for v in r) for i in range(4)),bd(r),triples(r))
# Exact all-branch schedule-sensitive alternative: same/distinct second attachment.
for p in [F(0),F(1,2),F(1)]:
    print('conditional choice',p,'mask diagonal',p*p,'interference',p*(1-p))
# Closed diamonds of size<=5, tested as isolated instruments.
for n in range(2,6):
    D=[r for r in multiplicity[n] if roots(r)==1 and r[-1]==(1<<(n-1))-1]
    for x in D:
        for y in D:
            if event(x)==event(y):assert dim(x)==dim(y) and triples(x)==triples(y)
    print('bounded whole diamonds',n,len(D))
# Compare an expanding closed diamond around the LAW-0308 pair. Count every
# triple in that ONE large diamond in the pooled rival, unlike the local flags.
from math import sqrt
for m in [1,2,4,8,16,32,64,128]:
    rows=[];items=[]
    for T in (P,S):
        r=join(T,m)+((1<<(m+4))-1,);items.append(r)
        N=m+5
        J=list(triples(T));A=sum(x.bit_count() for x in T)
        # triples with two suffix vertices and one outside
        J[2]+=(m+1)*(6-A)
        J[3]+=(m+1)*A+4*comb(m+1,2)+comb(m+1,3)
        assert sum(J)==comb(N,3)
        if m<=8:assert tuple(J)==triples(r)
        rows.append([N,*layers(r),*J])
    def dot(a,b):return sum(x*y for x,y in zip(a,b))
    a,b=rows;g=gram(*items)
    gap=1-F(dot(a,b)**2,dot(a,a)*dot(b,b))
    print('enlarged',N,g,'%.10g'%((1-sqrt(1-g*g))/2),'%.10g'%((1-sqrt(gap))/2),'%.10g'%(N*N*sqrt(gap)/2),a,b)
