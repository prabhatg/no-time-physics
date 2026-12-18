"""D(h,g) closes by final order. All weights and matrix products exact over Q[i]."""
from sympy import QQ_I as C
from fractions import Fraction as F
from itertools import combinations
from collections import defaultdict as dd
from math import comb
zero=C(0);one=C(1);p=C(F(1,2),F(1,2))
def star(a):return C(a.x,-a.y)
def sq(a):return (a*star(a)).x
def orbit(r):
    for i in range(len(r)-1):
        if (r[i+1]>>i)&1:continue
        z=[a^(3<<i) if ((a>>i)^(a>>(i+1)))&1 else a for a in r]
        z[i:i+2]=z[i:i+2][::-1]
        yield tuple(z)
def top(r):
    a=0
    for b in r:a|=b
    return a # all but the maxima
def layered(r):
    return all(bool(r[j]>>i&1)==(r[i].bit_count()<r[j].bit_count())
               and r[i].bit_count()<=r[j].bit_count() for i,j in combinations(range(len(r)),2))
def grow(r):
    n=len(r);D={}
    for a in range(1<<n):
        past=[k for k in range(n) if a>>k&1]
        if any(r[k]&~a for k in past):continue
        deg=[sum(r[y]>>k&1 for y in past) for k in past]
        m=deg.count(0);d=deg.count(1);l=len(past)-m
        signed=C(1,F(3*m-4*d,3))
        sub=sum((comb(l,k)*C(1,k+m) for k in range(l+1)),zero)
        alt=(one-p if a==top(r) else p if a==(1<<n)-1 else zero) if n and layered(r) else C(int(a==(1<<n)-1))
        D[r+(a,)]=[p**m*(one-p)**(n-m-l),signed,sub,alt]
    for j in (1,2):
        den=sum((v[j] for v in D.values()),zero)
        for v in D.values():v[j]=v[j]/den
    return D
def classes(paths):
    # Swaps generate all linear extensions of an abstract order.
    ans={}
    for r in sorted(paths):
        if r in ans:continue
        ans[r]=r;todo=[r]
        while todo:
            for q in orbit(todo.pop()):
                if q not in ans:
                    ans[q]=r;todo.append(q)
    assert set(ans)==set(paths)
    return ans
def twolabs(r):
    edges=[(a,b) for a,b in combinations(range(len(r)),2) if r[b]>>a&1]
    for u,v in combinations(edges,2):
        if len(set(u+v))==4 and all(not(r[max(i,j)]>>min(i,j)&1) for i in u for j in v):return True
    return False
names=['percolation','signed','subset','layers']
labels={():()};hist={():[one]*4};eligible={()}
prob={():F(1)};supported={()}
for n in range(1,7):
    kids={r:grow(r) for r in hist}
    out={x:[a*b for a,b in zip(hist[r],t)] for r in hist for x,t in kids[r].items()}
    new=classes(out)
    orders=sorted(set(new.values()))
    parent=dd(set)
    for r in out:parent[new[r]].add(labels[r[:-1]])
    weak={x for x in orders if layered(x)}
    viable={x for x in orders if len(parent[x])==1 and parent[x]<=eligible}
    assert viable==weak and len(weak)==2**(n-1)
    first=[x for x in orders if x not in weak and parent[x]<=eligible]
    for x in first:
        P=parent[x];assert len(P)==2 and len([y for y in orders if P<=parent[y]])==1
        for r in P:
            opts=[y for y in kids[r] if new[y]==x]
            # A weak parent has a symmetric top layer.
            assert len({(y[-1]&top(r),(y[-1]&~top(r)).bit_count()) for y in opts})==1
    print('size labelled classes layers firstForbidden twoLabs eligibleLabs',n,len(out),len(orders),
          len(weak),len(first),sum(map(twolabs,orders)),sum(map(twolabs,weak)))
    assert not any(map(twolabs,weak))
    if n==5:
        lab=(0,0,3,2,1)
        assert twolabs(lab) and new[lab] not in weak
        print('mask86 amplitudes',*[str(a) for a in out[lab]])
    for j,name in enumerate(names):
        err=sum(out[r][j]!=out[new[r]][j] for r in out)
        end=dd(lambda:zero)
        for r,v in out.items():end[new[r]]+=v[j]
        rank=len({new[r] for r,v in out.items() if v[j]!=zero})
        norm=sum(sq(a) for a in end.values())
        cols={}
        for r in sorted(set(labels.values())):
            w=dd(lambda:zero)
            for y,v in kids[r].items():w[new[y]]+=v[j]
            assert sum(w.values(),zero)==one
            cols[r]=dict(w)
        diag=sum(sum(sq(a) for a in w.values())!=1 for w in cols.values())
        wrong=0;witness=None
        for u,v in combinations(cols,2):
            z=sum((star(x)*cols[v].get(y,zero) for y,x in cols[u].items()),zero)
            if z!=zero:
                wrong+=1
                if witness is None:witness=(u,v,str(z))
        print(name,'rank D mismatched_labels badNorm badOverlap',rank,norm,err,diag,wrong,witness or '-')
        if j==0:
            assert err==0 and rank==len(orders)
            if n<=4:assert F(str(norm))==[0,1,1,F(7,4),3][n]
        if j==3:assert norm==1 and rank==len(weak) and not (err or diag or wrong)
    # Escape: one allowed parent class per child. Equal weight for each retained child.
    pick={x:min(parent[x]) for x in orders}
    den={r:list(pick.values()).count(r) for r in prob}
    assert min(den.values())>=1
    prob={x:prob[r]/den[r] for x,r in pick.items()}
    assert sum(prob.values())==1 and min(prob.values())>0
    supported={r for r in out if r[:-1] in supported and labels[r[:-1]]==pick[new[r]]}
    assert set(map(new.get,supported))==set(orders)
    print('canonical classes nonzeroPaths excluded',len(prob),len(supported),len(out)-len(supported))
    if n==5: print('canonical mask86 mass',prob[new[lab]],'labelling retained',lab in supported)
    hist=out;labels=new;eligible=viable
# exact CHSH for recorded fair alternative bits x,y, predetermined outcomes for both settings
assert max(a*(c+d)+b*(c-d) for a in [-1,1] for b in [-1,1] for c in [-1,1] for d in [-1,1])==2
# Coin outcomes in four successive growth alternatives. Settings first, then independent reports.
v=dd(lambda:F(0))
for r,t in hist.items():
    if t[3]==zero:continue
    bits=[int(a==(1<<k)-1) for k,a in enumerate(r) if k]
    x,y,a,b=bits[:4]
    v[x,y,a,b]+=F(str(sq(t[3])))
assert len(v)==16 and set(v.values())=={F(1,16)}
print('growth fair settings and reports',len(v),'cells x 1/16. S=0. Constant reporting S=2')
# t=(1-exp(i phi))/2=(1-iN)/(1+N^2), t+(1-t)=1
for N in (1,10,100,1000,10000):
    t=C(F(1,N*N+1),F(-N,N*N+1))
    assert sq(t)+sq(one-t)==1
    raw=p*t+(one-p)
    print('support N overlapSquared rawQ totalNorm',N,sq(t),sq(raw),sq(raw)+sq(p*(one-t)))
