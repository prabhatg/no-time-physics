"""Local deterministic gates on directed dependency rails, plus a separate chart evaluator."""
from dataclasses import dataclass
import random

@dataclass(frozen=True)
class Specimen:
    forward: tuple
    backward: tuple
    a_period: int=4
    b_period: int=6
    a_origin: int=3
    b_origin: int=7
    hold_b_ticks: int=0
    hold_a_fronts: int=0

def physical_specimen(name,fixture,rival=False):
    if name in fixture["nominal"]:
        f=fixture["nominal"][name]
    elif name=="standard":
        f=[12]
    elif name=="rate":
        f=[12]*3
    elif name in ("gauge_shift","gauge_uncompensated"):
        f=[13,13,13,13,14]
    elif name in ("dwell","gauge_base"):
        f=[12]*5
    else:
        raise ValueError(name)
    if rival:
        return Specimen(tuple(6 for _ in f),tuple(6 for _ in f),hold_a_fronts=12)
    return Specimen(tuple(f),tuple(fixture["nominal_return_depth_sum"]-v for v in f),
        b_origin=6 if name=="gauge_shift" else 7,b_period=8 if name=="rate" else 6,
        hold_b_ticks=2 if name=="dwell" else 0)


def triggers(case,source,fixture):
    return fixture["dwell_A_emissions"] if case=="dwell" and source=="A" else fixture["emissions"]


def trial(spec,source,request_counts,horizon,mode="fifo",label_seed=0):
    """A gate reads only its named input parents' outputs; node IDs carry no metric."""
    rng=random.Random(label_seed)
    n=len(spec.forward)+1
    size=n*(horizon+1)
    opaque=list(range(size))
    rng.shuffle(opaque)
    def node(i,k):
        return opaque[i*(horizon+1)+k]
    gates=[None]*size
    children=[[] for _ in range(size)]
    need=[0]*size
    ready=[]
    for i in range(n):
        for k in range(horizon+1):
            me=node(i,k)
            prev=node(i,k-1) if k>0 else None
            # The builder supplies affine rail joins; evaluation has no numerical front input.
            left=node(i-1,k-spec.forward[i-1]) if i>0 and k>=spec.forward[i-1] else None
            right=node(i+1,k-spec.backward[i]) if i+1<n and k>=spec.backward[i] else None
            gates[me]=(i,prev,left,right)
            for parent in (prev,left,right):
                if parent is not None:
                    children[parent].append(me)
                    need[me]+=1
            if not need[me]:
                ready.append(me)
    # Output state: (ring stage, register, pending, outgoing right, outgoing left).
    history=[None]*size
    records={}
    labels={v:i+1 for i,v in enumerate(request_counts)}
    source_pos=0 if source=="A" else n-1
    direction=1 if source=="A" else -1
    visited=0
    while ready:
        pick=0 if mode=="fifo" else -1 if mode=="lifo" else rng.randrange(len(ready))
        me=ready.pop(pick)
        visited+=1
        i,prev,left,right=gates[me]
        period=spec.a_period if i==0 else spec.b_period if i==n-1 else 1
        origin=spec.a_origin if i==0 else spec.b_origin if i==n-1 else 0
        if prev is None:
            stage,count,pending=0,origin,()
            tick=False
        else:
            old_stage,count,pending,_,_=history[prev]
            stage=(old_stage+1)%period
            tick=stage==0
            count+=int(tick)
        station="A" if i==0 else "B" if i==n-1 else None
        outbound={1:[],-1:[]}
        queue=[]
        def stamp(nonce,event):
            key=(nonce,event)
            if key in records:
                raise ValueError("Duplicate port event")
            records[key]=(station,count)
        for nonce,remaining,units in pending:
            remaining-=int(tick) if units=="ticks" else 1
            if remaining:
                queue.append((nonce,remaining,units))
            else:
                stamp(nonce,"reflect")
                outbound[-direction].append((nonce,True))
        if i==source_pos and tick and count in labels:
            nonce=labels[count]
            stamp(nonce,"emit")
            outbound[direction].append((nonce,False))
        incoming=(history[left][3] if left is not None else ())+(
                  history[right][4] if right is not None else ())
        for nonce,returning in incoming:
            if station is None:
                outbound[-direction if returning else direction].append((nonce,returning))
            elif i==source_pos and returning:
                stamp(nonce,"return")
            elif i!=source_pos and not returning:
                stamp(nonce,"receive")
                if station=="B" and spec.hold_b_ticks:
                    queue.append((nonce,spec.hold_b_ticks,"ticks"))
                elif station=="A" and spec.hold_a_fronts:
                    queue.append((nonce,spec.hold_a_fronts,"fronts"))
                else:
                    stamp(nonce,"reflect")
                    outbound[-direction].append((nonce,True))
            else:
                raise ValueError("Invalid boundary event")
        history[me]=(stage,count,tuple(queue),tuple(outbound[1]),tuple(outbound[-1]))
        for child in children[me]:
            need[child]-=1
            if need[child]==0:
                ready.append(child)
    assert visited==size and len(records)==4*len(labels)
    return [dict(nonce=x,emitted=records[x,"emit"][1],received_remote=records[x,"receive"][1],
        reflected_remote=records[x,"reflect"][1],returned=records[x,"return"][1])
        for x in range(1,len(labels)+1)]


def affine_benchmark(spec,source,requests):
    """An independent evaluator sums hidden directed depths analytically; never used by reader."""
    f,b=sum(spec.forward),sum(spec.backward)
    if source=="A":
        q,p,origin,remote=spec.a_period,spec.b_period,spec.a_origin,spec.b_origin
        outward,inward=f,b
    else:
        q,p,origin,remote=spec.b_period,spec.a_period,spec.b_origin,spec.a_origin
        outward,inward=b,f
    ans=[]
    for nonce,emitted in enumerate(requests,1):
        start=(emitted-origin)*q
        hit=start+outward
        release=hit
        if source=="A" and spec.hold_b_ticks:
            release=(hit//p+spec.hold_b_ticks)*p
        if source=="B":
            release+=spec.hold_a_fronts
        ans.append(dict(nonce=nonce,emitted=emitted,received_remote=remote+hit//p,
            reflected_remote=remote+release//p,returned=origin+(release+inward)//q))
    return ans
