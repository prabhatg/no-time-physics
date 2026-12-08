"""Local two-message collision rule. Geometry construction and executor are separate."""
import cmath
import math
import random
from collections import deque
from dataclasses import dataclass
from network import CASES,sites,successor,material

ANGLES={"A":.1,"B":.2,"blank":0.,"H":math.pi/4,"M":math.pi/2}


@dataclass(frozen=True)
class Vertex:
    angle: float | None
    next_ids: tuple


def build(case,relabel=False):
    depth,ring=CASES[case]
    coords=[(d,x) for d in range(depth+1) for x in sites(d,ring)]
    ids=list(range(len(coords)))
    if relabel:
        random.Random(314159).shuffle(ids)
    label=dict(zip(coords,ids))
    graph={}
    claimed=set()
    for (d,x),node in label.items():
        if d==depth:
            graph[node]=Vertex(None,())
        else:
            targets=tuple(label[d+1,successor(x,j,ring)] for j in (0,1))
            graph[node]=Vertex(ANGLES[material(case,d,x)],targets)
            for j,target in enumerate(targets):
                assert (target,j) not in claimed
                claimed.add((target,j))
    seeds=[]
    for (d,x),node in label.items():
        for mode in (0,1):
            if (node,mode) not in claimed:
                value=1/math.sqrt(5) if ring else 1.
                seeds.append((node,mode,complex(value if d==0 and mode==0 else 0.)))
    return graph,seeds,label


def execute(graph,seeds,order):
    """Messages carry destination, rail and amplitude. No layer, time or spatial coordinate."""
    queue=deque(seeds)
    rng=random.Random(271828 if order=="random" else 161803)
    inboxes={}
    fired=[]
    records={}
    while queue:
        if order=="fifo":
            node,j,v=queue.popleft()
        elif order=="lifo":
            node,j,v=queue.pop()
        else:
            index=rng.randrange(len(queue))
            node,j,v=queue[index]
            del queue[index]
        box=inboxes.setdefault(node,{})
        if j in box:
            raise RuntimeError("Rail received twice")
        box[j]=v
        if len(box)==2:
            vertex=graph[node]
            fired.append(node)
            if vertex.angle is None:
                records[node]=(box[0],box[1])
            else:
                # Use the two eigenphases of the local rail-swap generator.
                z=cmath.exp(-1j*vertex.angle)
                plus=z*(box[0]+box[1])
                minus=z.conjugate()*(box[0]-box[1])
                queue.append((vertex.next_ids[0],0,(plus+minus)/2))
                queue.append((vertex.next_ids[1],1,(plus-minus)/2))
    if len(fired)!=len(graph) or any(len(box)!=2 for box in inboxes.values()):
        raise RuntimeError("Unresolved local dependencies")
    return records,fired
