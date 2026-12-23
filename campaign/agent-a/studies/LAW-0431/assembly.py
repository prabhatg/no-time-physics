"""Build the graph by local sibling matches. Counts are used for auditing only."""
from itertools import combinations, product
from math import comb, log2
from collections import Counter
import random
rng=random.Random(431)
def build(m,depth):
    # Node handles are opaque. Each sibling pair knows the local link at birth.
    level=1
    siblings=[]
    audit=[(0,)*m]
    total=1
    tagged=0
    for r in range(1,depth+1):
        # Proposals from one parent, one per port. Link only sibling proposals
        # via their inherited grandparent cells, never compare addresses.
        k=level*m
        peers=[[] for _ in range(k)]
        for x,i,y,j in siblings:
            a,b=m*x+j,m*y+i
            peers[a].append(b);peers[b].append(a)
        # Min-color leader is unambiguous because the component is a clique.
        leader=[min([a]+lst,key=lambda b:b%m) for a,lst in enumerate(peers)]
        cells=[i for i in range(k) if leader[i]==i]
        rng.shuffle(cells)
        handle=[None]*k
        for slot,i in enumerate(cells):handle[i]=slot
        dst=[handle[leader[i]] for i in range(k)]
        assert None not in dst
        # Independently tagged incoming bits are kept at separate ports.
        state=[{} for _ in cells]
        sent=[rng.getrandbits(1) for _ in range(k)]
        for i in range(k):
            box=state[dst[i]]
            assert i%m not in box
            box[i%m]=sent[i]
        assert all(state[dst[i]][i%m]==sent[i] for i in range(k))
        assert all(len(state[dst[i]])==1+len(peers[i]) for i in range(k))
        tagged+=k
        # Only the audit below knows vector labels.
        nextaudit=[None]*len(cells)
        for i,d in enumerate(dst):
            v=list(audit[i//m]);v[i%m]+=1;v=tuple(v)
            assert nextaudit[d] in (None,v)
            nextaudit[d]=v
        assert len(set(nextaudit))==len(cells)==comb(r+m-1,m-1)
        audit=nextaudit
        siblings=[(dst[m*x+i],i,dst[m*x+j],j) for x in range(level)
                  for i,j in combinations(range(m),2)]
        level=len(cells)
        total+=level
    assert total==comb(depth+m,m)
    print('ports',m,'depth',depth,'shell',level,'events',total,'tags',tagged,'last fan-in',sorted(Counter(map(len,state)).items()))
for m,depth in [(2,64),(3,60),(4,36),(5,18),(6,12)]:build(m,depth)
# A3 ball via actual neighbor transfer graph, interior center.
def bfs(m,R):
    seen={(0,)*m}
    ring=seen
    for r in range(1,R+1):
        new=set()
        for v in ring:
            for i,j in combinations(range(m),2):
                for s in [1,-1]:
                    w=list(v);w[i]+=s;w[j]-=s;new.add(tuple(w))
        ring=new-seen
        seen=seen|ring
        assert len(seen)==ball(m,r)
        if m==4:assert len(ring)==10*r*r+2
    print('bfs',m,R,len(seen))
def ball(m,r):
    # Choose signs of nonzero coordinates, then positive compositions on both sides.
    return 1+sum(comb(m,a)*comb(m-a,b)*comb(j-1,a-1)*comb(j-1,b-1)
            for j in range(1,r+1) for a in range(1,m) for b in range(1,m-a+1))
for m in [3,4,5]:
    bfs(m,10)
    for r in [16,64,256,1024]:
        B=ball(m,r)
        if m==4:assert B*3==10*r**3+15*r*r+11*r+3
        print('m',m,'radius',r,'ball',B,'D %.9f'%log2(ball(m,2*r)/B))
# One missing commutation. Keep the ordered binary subword and counts of others.
for r in (6,16,64):
    faulty=sum(2**i*(r-i+1) for i in range(r+1))
    assert faulty==2**(r+2)-r-3
    print('layer',r,'ideal',comb(r+3,3),'missing pair',faulty)
# Every path has a unique fresh classical label in the all-orders control.
for r in (4,8,16):
    print('depth',r,'unfused',4**r,'total fused',comb(r+4,4),'balanced diamond',(r//4+1)**4)
