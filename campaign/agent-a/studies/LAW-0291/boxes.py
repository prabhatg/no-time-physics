"""Direct recurrence for fourth order in bounded boxes, without pair cancellation."""
from magnetic import moves,move,cost,combo,Q,coeff
from collections import Counter,defaultdict

def direct(S,m):
    steps=[{e:t*w for e,w in v.items()} for v in S for t in (-1,1)]
    second=norm=Q(0)
    two=defaultdict(Q)
    E={}
    for w in steps:
        a=cost(w,m)
        if not a:continue
        second-=Q(1,a)
        norm+=Q(1,a*a)
        for u in steps:
            b=combo(w,u,m)
            if not b:continue
            state=Counter(w)
            state.update(u)
            key=frozenset((e,v) for e,v in state.items() if v)
            E[key]=b
            two[key]+=Q(1,a)
    return second,-second*norm-sum(a*a/E[k] for k,a in two.items())

last=None
for extra in (0,1):
    for R in [6,7,8]:
        # R cells along the string. First two or all nine templates per origin.
        S=[move(w,(i,0,0)) for i in range(R) for w in moves[:9 if extra else 2]]
        m=Counter()
        for i in range(R):
            for e,v in move(moves[0],(i,0,0)).items():m[e]+=(-1)**i*v
        m={e:v for e,v in m.items() if v}
        a,b=direct(S,m)
        c,d=direct(S,{})
        assert (a-c,b-d)==coeff(S,m)[:2]
        print('moves',len(S)//R,'R',R,'excess',a-c,b-d)
        if R>6 and not extra:
            assert b-d-last==-Q(168689,13824000)
        last=b-d
