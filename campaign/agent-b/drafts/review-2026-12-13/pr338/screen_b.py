"""Agent B independent charge screen for LAW-0152.
Different algorithms from A: feasibility of dressing by integer max-flow
(super source/sink, unbounded edges), texture rank by augmenting-path matching.
Input: A's charges.csv (raw Oxford file unreachable from this machine)."""
import csv,sys,itertools
from collections import Counter,deque
from functools import lru_cache
I='12345'
def vec(fields_plus,fields_minus=()):
    v=[0]*5
    for f in fields_plus:
        for c in f: v[int(c)-1]+=1
    for f in fields_minus:
        for c in f: v[int(c)-1]-=1
    s=sum(v)
    if s%5: return None
    k=s//5
    return tuple(x-k for x in v)
def maxflow(cap,s,t,n):
    flow=0
    while True:
        par=[-1]*n;par[s]=s;q=deque([s])
        while q and par[t]<0:
            u=q.popleft()
            for v in range(n):
                if par[v]<0 and cap[u][v]>0: par[v]=u;q.append(v)
        if par[t]<0: return flow
        b=10**9;v=t
        while v!=s: b=min(b,cap[par[v]][v]);v=par[v]
        v=t
        while v!=s: cap[par[v]][v]-=b;cap[v][par[v]]+=b;v=par[v]
        flow+=b
@lru_cache(None)
def feasible(S,q):
    """Can a nonnegative integer combination of singlets e_i-e_j (S_ij) supply charge -q,
    i.e. dress an operator of charge q to zero?  Operator surplus at site k must be
    carried away: singlet S_ij adds e_i - e_j, moving a unit from i to j... we need
    sum n_ij (e_i-e_j) = -q.  Model: node j with q_j>0 ... flow from i to j along S_ij
    contributes -1 at i? Use: flow f on arc j->i for S_ij; net inflow at i minus outflow
    = sum over singlets of +1 at i, -1 at j. Need net(k) = -q_k."""
    if q is None: return False
    if all(x==0 for x in q): return True
    n=7;s,t=5,6
    cap=[[0]*n for _ in range(n)]
    for sij in S:
        i,j=int(sij[0])-1,int(sij[1])-1
        cap[j][i]=10**6   # unit travels j -> i, giving +1 at i, -1 at j
    need=0
    for k in range(5):
        r=-q[k]  # required net inflow at k
        if r<0: cap[s][k]=-r      # k must send out -r units
        elif r>0: cap[k][t]=r; need+=r
    return maxflow(cap,s,t,n)==need
def mrank(M):
    rows=len(M);cols=len(M[0]) if M else 0
    match=[-1]*cols
    def aug(r,seen):
        for c in range(cols):
            if M[r][c] and not seen[c]:
                seen[c]=True
                if match[c]<0 or aug(match[c],seen): match[c]=r;return True
        return False
    return sum(aug(r,[False]*cols) for r in range(rows))
def evaluate(T,F,H,S):
    up=lambda Hs:[[any(feasible(S,vec((a,b),(h,))) for h in Hs) for b in T] for a in T]
    dn=lambda Hs:[[any(feasible(S,vec((a,b,h))) for h in Hs) for b in F] for a in T]
    ur,dr=mrank(up(H)),mrank(dn(H))
    tff=any(feasible(S,vec((t,f,g))) for t in T for f in F for g in F)
    bare5=any(vec((a,b,c,f))==(0,)*5 for a in T for b in T for c in T for f in F)
    common=[h for h in set(H) if mrank(up([h]))==3 and mrank(dn([h]))==3]
    return ur,dr,tff,bare5,common
def main(path):
    first=Counter();donly=Counter();rows=[]
    for row in csv.DictReader(open(path)):
        if not row['T']: first['nospec']+=1;continue
        T,F,H,S,O=[tuple(row[k].split()) for k in ('T','F','H','S','uncertain')]
        ur,dr,tff,b5,common=evaluate(T,F,H,tuple(sorted(S+O)))
        g='a_up' if ur<3 else 'a_down' if dr<3 else 'b' if tff else 'c' if b5 else 'd' if not common else 'PASS'
        first[g]+=1
        if ur==dr==3:
            donly['pass_d' if common else 'fail_d']+=1
            if common and tff: donly['pass_d_fail_b']+=1
        rows.append((row['row'],row['model'],g,ur,dr,int(tff),int(b5),' '.join(common) or '-'))
    w=csv.writer(open('screen_b.csv','w'));w.writerow('row model first up down TFF bareTTTF common'.split());w.writerows(rows)
    print('first failures',sorted(first.items()))
    left=2012
    for g in ('a_up','a_down','b','c','d'):
        left-=first[g];print(f'after {g}: {left}')
    print('full-rank rows, gate d alone:',sorted(donly.items()))
main(sys.argv[1])
