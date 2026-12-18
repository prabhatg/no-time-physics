from exterior import complete,local,sgn,swap,wedge
from collections import Counter,defaultdict
from itertools import product,combinations
from math import comb
from fractions import Fraction as F
from flint import arb,ctx
ctx.prec=140

def incidence():
    # Doubled coordinates, period four with additional simultaneous shift by two.
    unit=[tuple(2*(i==j) for j in range(4)) for i in range(4)]
    def rep(x):return min(tuple((v+d)%4 for v in x) for d in (0,2))
    labels={rep(x):i for i,x in enumerate(unit)}
    old=set(labels)
    centers=sorted({rep(x) for p in [(0,2),(1,3)] for x in product(p,repeat=4)}-old)
    assert len(centers)==12
    rays=unit+[tuple(-a for a in x) for x in unit]+list(product([-1,1],repeat=4))
    table=defaultdict(lambda:defaultdict(set))
    for t,c in enumerate(centers):
        d=defaultdict(list)
        for x in rays:
            w=rep([u+v for u,v in zip(c,x)])
            if w in old:d[labels[w]].append(x)
        assert len(d)==4 and all(len(v)==2 for v in d.values())
        for i,j in combinations(range(4),2):
            for u,v in product(d[i],d[j]):
                key=tuple(a-b for a,b in zip(v,u))
                assert sum(x*x for x in key)==8 and t not in table[i,j][key]
                table[i,j][key].add(t)
    assert all(len(g)==8 and all(len(v)==6 for v in g.values()) for g in table.values())
    return table

def placements():
    table=incidence()
    count=Counter();hist=Counter()
    for i in [1,2,3]:
        L=table[0,i];R=table[tuple(j for j in [1,2,3] if j!=i)]
        for A,B in product(L.values(),R.values()):
            hist[len(A&B)]+=1
            # Each chord is repeated at one center or split over two.
            for a,b in product([1,2],repeat=2):
                for aa,bb in product(combinations(A,a),combinations(B,b)):
                    overlap=len(set(aa)&set(bb))
                    if a!=b and overlap:continue # three radial occurrences at a center
                    name={(1,1,0):'VVVDE',(1,1,1):'VVVZ',(1,2,0):'VVSSD',(2,1,0):'VVSSD',
                          (2,2,0):'VSSTT',(2,2,1):'VVSTX',(2,2,2):'VVVXX'}[a,b,overlap]
                    # A repeated chord leaves four spectator pairs. A shared center fixes both.
                    free=4**(a+b-2*overlap) if (a,b)!=(1,1) or not overlap else 16
                    stars=name.count('V')
                    count[name]+=free*comb(12-a-b+overlap,stars)*16**stars
    print('complementary chord incidences',sorted(hist.items()))
    assert count['VVVDE']==3*12*11*16**2*comb(10,3)*16**3
    assert count['VVVZ']==3*12*16**2*comb(11,3)*16**3
    assert count['VVSSD']==6*8*15*16*10*16*comb(9,2)*16**2
    assert sum(cnt*m for m,cnt in hist.items())==12*16*3
    return count

def localcheck():
    # Independent old-corner path test, compare cross/pairs.py.
    for a,b,w in [((0,1),(2,3),3),((0,2),(1,3),21),((0,3),(1,2),21)]:
        D={0:1}
        for A in [local((),((0,1),(2,3)))]*2+[local(a,()),local(b,())]:
            out=Counter()
            for m,x in D.items():
                for k,y in A.items():
                    if m&k==0:out[m|k]+=x*y*sgn(m,k)
            D=out
        assert D[65535]==256*w
        print('one-lift path',a,b,D[65535]//256)
    assert complete('VV','VV')==2106
    assert complete('VV','VDE')==1326
    # Free spectator check of the single coherent square.
    sq=local((),((0,1),))
    assert sum(u*v*sgn(i,j) for i,u in sq.items() for j,v in sq.items() if not (i&j) and ((i|j)&255)==((i|j)>>8))==-4*4

def run():
    localcheck()
    count=placements()
    G=comb(12,4)*16**4*complete('VV','VV')
    assert G==68319313920
    z0=G/75**4
    z4=F(0); direct=F(0)
    for name in ['VVVDE','VVVZ','VVSSD','VSSTT','VVSTX','VVVXX']:
        r=name.replace('Z','V')
        core=complete(r[:2],r[2:])
        assert core==complete(r[2:][::-1],r[:2][::-1])
        # Every ordinary or split center costs 1/75, direct RR costs 4/75, Z costs (4/75)^2.
        direct_pairs=name.count('D')+name.count('E')+2*name.count('Z')
        assert len(name)+name.count('Z')==5
        term=F(count[name]*4**direct_pairs,75**5)*core
        print(name,'placements',count[name],'core',core,'term',term,'ratio',term/z0)
        z4+=term
        if direct_pairs==2:direct+=term
    print('Z0',z0,'direct',direct,'other',z4-direct,'Z4',z4,'Z4/Z0',z4/z0)
    return z0,z4
if __name__=='__main__':run()
