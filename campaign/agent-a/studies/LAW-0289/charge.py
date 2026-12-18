"""Static electric sector, parity lower bounds in enlarged open 3-D boxes."""
import z3 as z
from itertools import product
from collections import Counter,defaultdict
from pathlib import Path
import sys

def line(W,x,y,b):
    r=max(abs(i-j) for i,j in zip(x,y))
    d=tuple((j-i)//r for i,j in zip(x,y))
    for k in range(r):
        v=tuple(i+j for i,j in zip(x,d))
        W[tuple(sorted([x,v]))]+=b
        x=v
    assert x==y

def frame(W,i,j,r,b):
    a,c,e,f=(i,j,0),(i+r,j,0),(i,j+r,0),(i+r,j+r,0)
    for x,y in [(a,c),(a,e),(c,f),(e,f)]:line(W,x,y,b)
    for x,y in [(a,f),(c,e)]:line(W,x,y,-b)

def check(r,h):
    W=Counter()
    if h==1:
        for i in range(r):frame(W,i,0,1,(-1)**i)
        target=4*r+2
    else:
        frame(W,0,0,r,1)
        target=6*r
    force=Counter()
    inc=Counter()
    for (x,y),m in W.items():
        for i in range(3):
            force[x,i]+=m*(y[i]-x[i])
            force[y,i]+=m*(x[i]-y[i])
        inc[x]+=m
        inc[y]+=m
    corners={(i,j,0) for i in [0,r] for j in [0,h]}
    assert not any(force.values()) and max(map(abs,W.values()))==1
    assert {i for i,b in inc.items() if b%2}==corners
    assert sum(b*b for b in W.values())==target
    print('witness',r,h,target)
    if r>3:return
    # Relax to mod-2 forces and cost=#odd bonds. Every cheaper integer
    # stress would project to such a cheaper parity assignment.
    P=list(product(range(0,r+1),range(0,h+1),[0,1]))
    projected=Counter()
    for i,x in enumerate(P):
        for y in P[i+1:]:
            d=[abs(a-b) for a,b in zip(x,y)]
            if max(d)>1 or sum(d)>2 or x[:2]==y[:2]:continue
            projected[x[:2],y[:2]]+=2 if sum(d)==1 else 1
    E=[]
    par=defaultdict(list)
    for (x,y),count in projected.items():
        assert count>=2
        m=z.Bool('projected'+str(len(E)))
        E.append(m)
        for v in [x,y]:
            for j in [0,1,2]:
                if j==2 or x[j]!=y[j]:par[v,j].append(m)
    S=z.Solver()
    # Each variable is the XOR of all originals with the same projection.
    for ((i,j),t),bits in par.items():
        p=z.BoolVal(False)
        for q in bits:p=z.Xor(p,q)
        S.add(p==bool(t==2 and (i,j,0) in corners))
    S.add(z.PbLe([(m,1) for m in E],target-1))
    name='charge%d_%d'%(r,h)
    path=Path('smt',name+'.smt2')
    if '--write' in sys.argv:path.write_text(S.to_smt2())
    else:assert path.read_text()==S.to_smt2()
    ans=S.check()
    print(name,ans,flush=True)
    assert ans==z.unsat
for r in [1,2,3,4,8,16,32]:
    check(r,1)
    if r!=1:check(r,r)
