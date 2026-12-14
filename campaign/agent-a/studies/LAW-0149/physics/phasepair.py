"""Characters under the two independent missing-coordinate phases."""
from collections import Counter
from ambient import G, Model, add, char, compute, mon

for f,n in [('0111',26),('1110',24)]:
    j = f.index('0')
    M = Model(tuple(map(int,f)))
    def weight(term):
        src,dst,_,powers = term[:4]
        return tuple((powers[i] + G[src][3][i] - G[dst][3][i]) % 3 for i in (j,j+4))
    assert all(weight(t)==(0,0) for t in M.D if t[4])
    assert all(weight((-1,12,0,m))==(0,0) for row in M.eq.values() for m,c in row if c)
    normal = (-1,12,0,mon(j,j+4))
    assert char(normal)==0 and weight(normal)==(1,1)
    reps,_ = compute(M, True)
    weights = []
    for key,rep in reps[1].items():
        if char(key) != 0:
            continue
        lift = {}
        for term,c in rep.items():
            add(lift,M.transfer(term,True),c)
        w, = set(map(weight,lift))
        weights.append(w)
    assert len(weights)==n and weight(normal) not in weights
    print(f,'missing diagonal',weight(normal),'invariant End classes',sorted(Counter(weights).items()))
    print(f,'End indices with matching weight',[i for i,w in enumerate(weights) if w==weight(normal)])
    # Nonzero rows of q'', including the two indices shared between monomials.
    rows = [15,16,17,21,22,23,24,25] if f=='0111' else [14,15,16,19,20,21,22,23]
    phases = [(i,(weights[i][0]-weights[i][1])%3) for i in rows]
    assert all(p for i,p in phases)
    print(f,'inverse phase exponents on active rows',phases)
