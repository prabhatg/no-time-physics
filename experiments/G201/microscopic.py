"""Microscopic evaluator. Enumerate bit-addressed battery cells and branch coins."""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations
from io45 import decode
def internal(s):return sum(int(s[k]==s[k+1]==1) for k in range(len(s)-1))
def initial_states(case):
    s=decode(case['initial']);K=case['bath_cells']
    bath=list(combinations(range(K),case['initial_bath']))
    return {(s,sum(1<<i for i in occ)):1/len(bath) for occ in bath}
@lru_cache(None)
def micro_edges(s,bits,K):
    merged=defaultdict(float);n=len(s)
    for j in range(n-1):
        p=1/(n-1)
        if s[j]==s[j+1]:merged[s,bits,-1,0,0,0]+=p;continue
        t=(*s[:j],s[j+1],s[j],*s[j+2:]);delta=internal(t)-internal(s);direction=s[j]-s[j+1]
        if not delta:merged[t,bits,j,direction,0,0]+=p;continue
        no_slot=(bits==(1<<K)-1 if delta>0 else bits==0)
        for idx in range(K):
            k=1<<idx
            if delta==1 and not bits&k:
                merged[t,bits|k,j,direction,delta,0]+=p/K
            elif delta==-1 and bits&k:
                for orientation in (0,1):
                    if orientation:merged[s,bits,-1,0,0,0]+=p/(2*K)
                    else:merged[t,bits^k,j,direction,delta,0]+=p/(2*K)
            else:merged[s,bits,-1,0,0,int(no_slot)]+=p/K
    assert abs(sum(merged.values())-1)<5e-14
    return [(*key,p) for key,p in merged.items()]
def population(case):
    current=initial_states(case);K=case['bath_cells'];bl=0.;audit=[]
    baseline=case['initial_bath']-internal(decode(case['initial']))
    for count in range(case['attempts']):
        nextp=defaultdict(float);increment=0.
        for (s,b),mass in current.items():
            for t,bt,j,d,da,block,prob in micro_edges(s,b,K):
                assert bt.bit_count()-internal(t)==baseline
                nextp[t,bt]+=mass*prob
                increment+=mass*prob*block
        bl+=increment;current=nextp
        audit.append((count+1,sum(w*b.bit_count() for (_,b),w in current.items()),increment))
    out=defaultdict(float);occ=defaultdict(float)
    for (s,b),p in current.items():out[s]+=p;occ[b.bit_count()]+=p
    assert abs(sum(out.values())-1)<2e-13
    return dict(out),bl,dict(occ),audit

def equilibrium_states(case):
    """Count explicit reservoir words and internal double orientations. Check stationarity."""
    from itertools import product
    K=case['bath_cells'];s0=decode(case['initial']);baseline=case['initial_bath']-internal(s0)
    w={}
    for s in product((0,1),repeat=len(s0)):
        if sum(s)!=sum(s0):continue
        for b in range(1<<K):
            if b.bit_count()-internal(s)==baseline:
                w[s,b]=sum(1 for _ in product((0,1),repeat=internal(s)))
    z=sum(w.values());w={k:v/z for k,v in w.items()}
    after=defaultdict(float);st=defaultdict(float)
    for (s,b),v in w.items():
        st[s]+=v
        for t,bt,j,d,da,block,p in micro_edges(s,b,K):after[t,bt]+=v*p
    discrepancy=max(abs(after[k]-w.get(k,0)) for k in after)
    assert discrepancy<1e-12
    return dict(st),discrepancy
