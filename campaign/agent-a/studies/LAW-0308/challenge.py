"""Exploratory attacks after the stem runs. Exact counts, Arb enclosures."""
from certificate import *
from math import sqrt
def sim(r,s,k):
    x=stems(r,k);y=stems(s,k)
    return F(len(x&y)**2,len(x)*len(y))
two=(0,0,1,2);other=(0,0,1,7)
for n in range(4,7):
    def prefix(r):
        t=n-4
        return tuple((1<<i)-1 for i in range(t))+tuple(((i+1)<<t)-1 for i in r)
    r,s=map(prefix,[two,other])
    assert twolabs(r) and not twolabs(s)
    assert stems(r,n-1)==stems(s,n-1) and len(stems(r,n-1))==n
    assert sim(r,s,n)==F(n*n,(n+1)**2)
    M=step(n-1)
    assert (M.max(axis=0)>0).all() and (M.min(axis=0)==0).all()
    print('proper parent supports',n,len(M.T))
for k in [2,3,4]:
    t=max(sim(lab,r,k) for r in multiplicity[5] if not twolabs(r))
    assert t==[1,1,F(6,7)][k-2]
    print('nearest overlap squared, mask',k,t)
    Y=certify(k);d=max(3,k)
    amp={r:y.x*A(len(stems(r,k))).sqrt()/Y[0][0].x for r,y in zip(multiplicity[d],Y[d])}
    mx=max(len(stems(r,k)) for r in amp)
    if k>=3:
        w={r:(multiplicity[d][r]*x)**2/mx for r,x in amp.items()}
        prob=sum(w.values());assert 0<prob<1
        print('uniform flag probability',k,prob.str(10),'conditional triple bins')
        for j in range(4):
            print(j,(sum(w[r]*sum(sum(m.bit_count() for m in induced(r,s))==j for s in combinations(range(d),3)) for r in w)/(comb(d,3)*prob)).str(9))
    if k==2:base=amp
    reachable=list(multiplicity[4]) if k==4 else [two]+[p+(7,) for p in multiplicity[3] if p!=triple]
    t=max(sim(two,r,k) for r in reachable if not twolabs(r))
    print('nearest reachable overlap squared',k,t,'one copy error',round((1-sqrt(1-float(t)))/2,8))
assert F(6,7)**20>F(99,2500)>=F(6,7)**21
v=stems(lab,2)
z=sum(x*multiplicity[3][r]*len(stems(r,2)&v)/A(len(stems(r,2))*len(v)).sqrt() for r,x in base.items())
assert 0<z*z<1
prefixes={n:{canon[n][r[:n]] for r in hist[5] if canon[5][r]==canon[5][lab]} for n in (3,4,5)}
assert multiplicity[5][canon[5][lab]]==8
for n,s in prefixes.items():
    print('ancestors',n,sorted(s))
    if n>=4:assert all(stems(r,2)==v for r in s)
assert any(stems(r,2)!=v for r in prefixes[3]) # original identity proposal failed
# Instead reflect around v: nonmixed X -> -X + 2 sqrt(2/3) v, mixed -> v.
four={two:A('0.01')}
for p,w in base.items():
    if p==triple:continue
    hits=[canon[4][u] for u in children(p) if stems(u,2)==v]
    assert len(set(hits))==1 and hits[0] not in four
    four[hits[0]]=2*(A(2)/3).sqrt()*w/len(hits)
    four[p+(7,)]=-w
four[triple+(7,)]=base[triple]-sum(four.get(canon[4][u],A(0)) for u in children(triple))
assert all(not x.contains(0) for x in four.values())
assert prefixes[4]<=set(four)
for p,w in base.items():
    for x in v:
        feat=lambda r:A(int(x in stems(r,2)))/A(len(stems(r,2))).sqrt()
        y=sum(four.get(canon[4][u],A(0))*feat(u) for u in children(p))
        assert abs(y-w*(2*A(len(stems(p,2))).sqrt()/3-feat(p)))<A('1e-6')
print('reflected',len(four),sum(map(twolabs,four)))
for tune in [False,True]:
    weights=four.copy()
    for n in [5,6]:
        target=prefixes.get(n,set())
        a=z/8 if tune else A(0)
        nxt={r:a for r in target} if tune else {}
        for r,w in weights.items():
            hits=sum(canon[n][s] in target for s in children(r))
            u=r+((1<<(n-1))-1,)
            assert u not in target and stems(u,2)==stems(r,2)
            if hits:assert stems(r,2)==v
            nxt[u]=w-a*hits
            assert not nxt[u].contains(0)
        for r in hist[n]:
            if canon[n][r] in nxt:
                assert canon[n-1][r[:-1]] in weights
                assert (canon[n][r] in target or r[-1]==(1<<(n-1))-1)
        weights=nxt
        print('alternative',tune,n,len(weights),sum(map(twolabs,weights)))
    print('binary mask weight',tune,(z*z if tune else A(0)).str(10))
# Independent certified stem-coordinate triple readout and reachability table.
for k in (2,3,4):
    Y=certify(k);d=max(k,3);tot={}
    for r,y in zip(multiplicity[d],Y[d]):
        for x in stems(r,k):tot[x]=tot.get(x,A(0))+multiplicity[d][r]*y.x/Y[0][0].x
        print('reachable',k,r,'per history',(y.x*A(len(stems(r,k))).sqrt()/Y[0][0].x).str(9))
    for j in range(3,k+1):
        group={s:v*v for s,v in tot.items() if len(s)==j}
        w=sum(group.values());assert 0<w<1
        print('size acceptance',k,j,w.str(10))
        for b in range(4):
            a=sum(z*sum(sum(x.bit_count() for x in induced(s,g))==b for g in combinations(range(j),3)) for s,z in group.items())
            print('bin',b,(a/(w*comb(j,3))).str(9))
        if j==4:print('lab flag',group[two].str(9))
# Direct complex percolation, largest first failing norm and real cross.
for k in [2,3,4]:
    P=(1+1j)/2
    X=norm(arrays(3,k))
    H=norm(arrays(2,k))
    T=np.array([[P.conjugate()**2,1,P**2,0,0],[0,P.conjugate()**2,0,.5,P]])@X
    err=T.conj()@T.T-H@H.T
    print('direct defect',k,*[round(i,8) for i in [err[0,0].real,err[1,1].real,err[0,1].real,err[0,1].imag]])
    assert abs(err).max()>.01
