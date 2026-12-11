"""Check Agent B's sitewise ambiguity claim by propagating all feasible partial counts."""
from itertools import product
for n in range(1,10):
    totals=ambig=words=0
    for profile in product([11,12],repeat=n):
        D={(False,0):1}
        for y in profile:
            S={}
            for (dark,k),m in D.items():
                for tag in [True,False]:
                    if (12 if tag and not dark else 11)==y:
                        key=(tag,k+int(not tag))
                        S[key]=S.get(key,0)+m
            D=S
        if not D: continue
        actual={k for dark,k in D}
        r=profile.count(12)
        assert actual==({n} if not r else set(range(profile.index(12)+r-1,n-r+1)))
        totals+=1
        words+=sum(D.values())
        ambig+=len(actual)>1
    assert words==2**n
    print(n,totals,ambig,words)
