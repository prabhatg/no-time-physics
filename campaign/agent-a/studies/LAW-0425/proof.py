"""Finite consistency checks of the gate argument. Counts are exact, never fitted."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, combinations
from math import comb

# A pulse scheduler independent of the closed formula. Every path has a
# private interior, shared roots (u,v), and a separate unmatched port.
top=[(0,0),(0,1),(1,1),(2,0)]
bot=[(0,0),(0,-1),(1,-1),(2,-1),(2,0)]
for split in [2,1]:
    arms=([top[:2],bot[:split+1],[(0,0),(-1,0)]],
          [top[1:][::-1],bot[split:][::-1],[(2,0),(3,0)]])
    hist=Counter()
    for i,j in product(range(3),repeat=2):
        ways=[arms[0][i],arms[1][j]]
        buf={}
        output=None
        for tick in range(1,4):
            for way in ways:
                if tick<len(way):
                    (x,y),(u,v)=way[tick-1:tick+1]
                    assert (x-u)**2+(x-u)*(y-v)+(y-v)**2==1
                if tick==len(way)-1:
                    w=way[-1]
                    if w in buf:output=(tick,tick+buf[w])
                    buf[w]=tick
        hist[output]+=1
    assert hist==Counter({None:7,(2,3):1,(4-split,4):1})
    print('root index',split,'counts',dict(hist),'strength',Q(9-hist[None],9))

# All subset-size coefficients for an eight-tip prefix, paired by four roots.
# 0..7 are tips, 8..11 the four old roots. Indices are arbitrary tags.
masks=Counter()
exclusive=Counter()
for bits in range(1<<12):
    tips=bits%256
    if tips.bit_count()!=2:continue
    d=bits.bit_count()
    masks[tips,d]+=1
    roots=sum(1<<k for k in range(4) if tips & (3<<(2*k)))
    if (bits>>8)|roots==roots:exclusive[tips,d]+=1
for i,j in combinations(range(8),2):
    tip=(1<<i)|(1<<j)
    for d in range(2,13):
        assert masks[tip,d]==comb(4,d-2)
        assert exclusive[tip,d]==comb(1+(i//2!=j//2),d-2)
print('two chosen tips among eight, subset coefficients', [masks[3,d] for d in range(2,7)])
print('exclusive parents, shared vs disjoint',[exclusive[3,d] for d in range(2,5)],[exclusive[5,d] for d in range(2,5)])

# Two further births at a prefix where tips 0,1 share a root and 2 does not.
# Include future-future order as well as their ancestor masks. Size weights
# stay symbolic by checking every ordered pair of raw subset sizes.
def inherit(choices,tags):
    new=0
    for i,tag in enumerate(tags):
        if choices & (1<<i):new |= tag
    return new
history=Counter()
for i,j in product(range(32),range(64)):
    a=inherit(i,[1,2,4,0,0])
    b=inherit(j,[1,2,4,0,0,a])
    history[i.bit_count(),j.bit_count(),a,b,j>>5]+=1
def flip(x):return (x&1)|((x&2)<<1)|((x&4)>>1)
for (i,j,a,b,order),num in history.items():
    assert num==history[i,j,flip(a),flip(b),order]
print('two-birth choices',sum(history.values()),'distinct summaries',len(history))
def matchings(tags):
    if not tags:yield ();return
    for j in tags[1:]:
        for rest in matchings(tuple(i for i in tags[1:] if i!=j)):
            yield ((tags[0],j),)+rest
M=list(matchings(tuple(range(8))))
assert len(set(M))==len(M)==105
print('matching count',len(M),'conditional chance',Q(1,len(M)))
