"""Finite dissipative nearest-neighbor chip transport. No simultaneous sweep."""
import itertools
from fractions import Fraction as F
from functools import lru_cache

def contacts(h,side,credits):
    n=len(h);cut=(n-1)//2;h=list(h);u=[0]*n;sinks=[0,0];heat=0;crossed=0;trace=[]
    while any(q>=2 for q in h):
        active=[i for i,q in enumerate(h) if q>=2]
        i=active[0] if side=='left' else active[-1]
        h[i]-=2;u[i]+=1
        for j in (i-1,i+1):
            if j<0:sinks[0]+=1
            elif j>=n:sinks[1]+=1
            elif {i,j}=={cut,cut+1} and credits==0:heat+=1
            else:
                if {i,j}=={cut,cut+1}:
                    crossed+=1
                    if credits is not None:credits-=1
                h[j]+=1
        trace.append([i,list(h)])
    return h,u,sinks,heat,crossed,trace,credits

@lru_cache(None)
def solve(h):
    # Green matrix of the grounded path graph. Least action gives the smallest
    # nonnegative integer solution with stable residual heights (0 or 1).
    n=len(h)
    G=[[F((min(i,j)+1)*(n-max(i,j)),n+1) for j in range(n)] for i in range(n)]
    candidates=[]
    for z in itertools.product([0,1],repeat=n):
        u=tuple(sum(G[i][j]*(h[j]-z[j]) for j in range(n)) for i in range(n))
        if all(a>=0 and a.denominator==1 for a in u):candidates.append((sum(u),z,tuple(map(int,u))))
    _,z,u=min(candidates)
    return list(z),list(u)

def prefix(h,side,budget,trigger=None):
    # A transfer-matrix update for each firing of the finite paid prefix;
    # split the graph and solve two grounded integer boundary problems once
    # the bridge credit is exhausted, without scheduling the remaining firings.
    n=len(h);cut=(n-1)//2
    h=list(h);u=[0]*n;seen=0;sent=0
    while max(h)>1 and (budget is None or sent<budget):
        eligible=[s for s in range(n) if h[s]>1]
        s=min(eligible) if side=='left' else max(eligible)
        h=[x-2*int(j==s)+int(abs(j-s)==1) for j,x in enumerate(h)];u[s]+=1
        if s in [cut,cut+1]:sent+=1
        if trigger is not None and s==trigger: return u,h,sent,True
    if trigger is not None:return u,h,sent,False
    if max(h)>1:
        z1,v1=solve(tuple(h[:cut+1]));z2,v2=solve(tuple(h[cut+1:]))
        return [x+y for x,y in zip(u,v1+v2)], z1+z2,sent,False
    return u,h,sent,False

def analyze(k,c,rival):
    h=c['chips'];n=len(h);mid=n//2;side=c['side'];cap=c['capacity']
    if k=='T435':
        z,u=solve(tuple(h))
        return h[mid]//2 if rival else u[mid]
    if k=='T436':
        u,z,s,ret=prefix(h,'left' if rival else side,None,trigger=c['trigger'])
        return u[c['probe']] if ret else 0
    if k=='T437':
        if rival:z,u=solve(tuple(h))
        else:u,z,s,_=prefix(h,side,cap)
        return u[mid]-u[0]
    if k=='G498':
        z,u=solve(tuple(h));L,R=u[0],u[-1];load=F(c['load'])
        if rival:L=R=F(L+R,2)
        return float(3+load/8+(F(12,100)+load/36)*L+(F(9,100)+load/45)*R)
    if k=='G499':
        u,z,s,_=prefix(h,side,cap)
        post=[x+y for x,y in zip(z,c['injection'])]
        if rival:
            end,v=solve(tuple(post));cross=v[(n-1)//2]+v[(n-1)//2+1]
        else:v,end,cross,_=prefix(post,side,(cap-s)+c['repair'])
        return float(2+F(c['load'])/9+cross*(F(3,40)+F(c['load'])/50))
    raise ValueError(k)
def forecast(k,c,rival):return analyze(k,c,rival)
def observe(k,c):
    h=c['chips'];mid=len(h)//2
    z,u,lr,waste,cross,hist,left=contacts(h,c['side'],c['capacity'] if k in ('T437','G499') else None)
    assert sum(h)==sum(z)+sum(lr)+waste
    log={'start':h,'first':hist,'stable':z,'odometer':u,'sinks':lr,'heat':waste,'crossed':cross,'credits':left}
    if k=='T435':v=u[mid]
    elif k=='T436':
        v=0;ctr=0
        for j,_ in hist:
            if j==c['trigger']:v=ctr;break
            if j==c['probe']:ctr+=1
    elif k=='T437':v=u[mid]-u[0]
    elif k=='G498':
        load=float(F(c['load']));v=3+load/8
        for i in range(lr[0]):v+=.12+load/36
        for i in range(lr[1]):v+=.09+load/45
    elif k=='G499':
        inp=[x+y for x,y in zip(z,c['injection'])]
        zz,v2,lr2,h2,c2,hist2,credits=contacts(inp,c['side'],left+c['repair'])
        assert sum(inp)==sum(zz)+sum(lr2)+h2
        load=float(F(c['load']));v=2+load/9
        for i in range(c2):v+=.075+load/50
        log.update(second_start=inp,second=hist2,second_marked_crossings=c2,second_waste=h2,second_sinks=lr2,second_credits=credits)
    return v,[[c['side'],log]]
