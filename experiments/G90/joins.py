"""Compile null-front joins, then execute with only named ports and predecessor counts."""
from collections import deque
from itertools import pairwise
import random


def compile_graph(events,refine=False,boost=False,permutation_seed=0):
    mult=2 if boost else 1
    mapped={(u*mult,v/mult):actions for (u,v),actions in events.items()}
    axes=[]
    for dim in (0,1):
        ticks=sorted({q[dim] for q in mapped})
        if refine:ticks=sorted(set(ticks)|{(a+b)/2 for a,b in pairwise(ticks)})
        axes.append(ticks)
    us,vs=axes;m=len(vs);size=len(us)*m
    order=list(range(size));random.Random(permutation_seed).shuffle(order)
    child=[[] for _ in order];need=[0]*size;op={}
    for i,u in enumerate(us):
        for j,v in enumerate(vs):
            me=order[i*m+j]
            for p in ([order[(i-1)*m+j]] if i else [])+([order[i*m+j-1]] if j else []):
                child[p].append(me);need[me]+=1
            if (u,v) in mapped:op[me]=mapped[u,v]
    return child,need,op


def fire(graph,order,seed=0):
    children,initial,operations=graph;need=initial.copy();rng=random.Random(seed)
    ready=deque(i for i,n in enumerate(need) if n==0);completed=0;latched=None
    counters={k:0 for k in ('home_light','home_matter','mobile_light','mobile_matter')}
    while ready:
        if order=='random':ready.rotate(rng.randrange(len(ready)))
        actor=ready.popleft() if order=='fifo' else ready.pop()
        ops=operations.get(actor,())
        for key in ops:
            if key in counters:counters[key]+=1
        if 'return' in ops:
            assert latched is None;latched=counters.copy()
        completed+=1
        for channel in children[actor]:
            need[channel]-=1
            if need[channel]==0:ready.append(channel)
    assert completed==len(need) and latched is not None
    return latched
