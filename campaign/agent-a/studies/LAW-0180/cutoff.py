"""Reproduce the single face register with static unit compensator at 0."""
from itertools import product
for M in (1,2,4,8):
    sector={(x,e) for x in range(4) for e in product(range(-M,M+1),repeat=4)
        if all((v==x)-(e[v]-e[v-1])==(v==0) for v in range(4))}
    counts=[0,0]
    for x,e in sector:
        for s in (1,-1):
            y=(x+s)%4
            a=x if s==1 else y
            f=list(e)
            f[a]-=s
            blocked=abs(f[a])>M
            assert blocked==((y,tuple(f)) not in sector)
            counts[int(blocked)]+=1
    print('M',M,'states',len(sector),'allowed',counts[0],'blocked',counts[1])
    assert counts==[16*M,2]
