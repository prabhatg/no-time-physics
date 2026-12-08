"""Inference from only a finite strict relation and the identities of sample events."""
from dataclasses import dataclass
from math import sqrt


@dataclass(frozen=True)
class Order:
    past: tuple
    future: tuple


def indices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length()-1
        mask ^= bit


def read(graph, samples, lo, hi, x, y):
    ordinary = samples & graph.future[lo] & graph.past[hi]
    n = ordinary.bit_count()
    if (graph.future[y] >> x) & 1:
        x,y=y,x
    if (graph.future[x] >> y) & 1:
        inside=(ordinary & graph.future[x] & graph.past[y]).bit_count()
        return dict(kind='timelike',count=inside,n=n,ap=0,bp=0,cp=0,af=0,bf=0,cf=0,
                    value=sqrt(inside/n) if n else None)
    cells=[]
    for sets in (graph.past,graph.future):
        a=sets[x] & ordinary; b=sets[y] & ordinary
        cells.extend(((a & ~b).bit_count(),(b & ~a).bit_count(),(a & b).bit_count()))
    ap,bp,cp,af,bf,cf=cells
    denominator=(n-1)*(cp+cf)
    return dict(kind='unrelated',count=0,n=n,ap=ap,bp=bp,cp=cp,af=af,bf=bf,cf=cf,
                value=sqrt((ap*bp+af*bf)/denominator) if denominator>0 else None)


def enclosing(graph,samples,lo,hi,x,y,prune=True):
    ordinary=samples & graph.future[lo] & graph.past[hi]
    cand_p=(ordinary & graph.past[x] & graph.past[y]) | (1<<lo)
    cand_f=(ordinary & graph.future[x] & graph.future[y]) | (1<<hi)
    def frontier(candidates,advance,retreat):
        possible=candidates
        while possible:
            node=next(indices(possible))
            ahead=advance[node]&possible
            while ahead:
                node=next(indices(ahead));ahead=advance[node]&possible
            yield node
            possible &= ~(retreat[node] | (1<<node))
    if prune:
        starts=list(frontier(cand_p,graph.future,graph.past)); ends=list(frontier(cand_f,graph.past,graph.future))
    else:
        starts=list(indices(cand_p));ends=list(indices(cand_f))
    count=min((ordinary & graph.future[p] & graph.past[f]).bit_count() for p in starts for f in ends)
    return count,len(starts),len(ends)
