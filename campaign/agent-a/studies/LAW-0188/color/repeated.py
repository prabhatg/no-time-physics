"""Resolve residual repeated letters using second moments whenever possible."""
from influence import inverse,reduceword
from collections import Counter
import numpy as np
from functools import lru_cache
from flint import arb,ctx
ctx.prec=180
def bessel(j):
    # I_j(2)=sum 1/(k! (k+j)!). Enclose the remaining positive series.
    d=arb(1) if j==1 else arb(2)
    total=1/d
    for k in range(1,60):
        d*=k*(k+j)
        total+=1/d
    return total+arb(0,1/d)
mu=bessel(2)/bessel(1)
def reducecircle(w):
    a=reduceword(w)
    while len(a)>1 and a[0]==-a[-1]:a=a[1:-1]
    return tuple(a)
def integrate(w,sel):
    @lru_cache(None)
    def evalword(traces):
        words=[list(t) for t in traces if t]
        if not words:return arb(1)
        count=Counter(abs(t) for v in words for t in v)
        singles={j for j,n in count.items() if n==1}
        if singles:
            if not all(sel[j-1] for j in singles):return arb(0)
            red=tuple(reducecircle(t for t in v if abs(t) not in singles) for v in words)
            return mu**len(singles)*evalword(red)
        twice=[j for j,v in count.items() if v==2]
        if not twice:raise ValueError('higher moments')
        j=min(twice,key=lambda k:sel[k-1])
        c=mu/2 if sel[j-1] else arb(1)/4
        pieces=[];others=[]
        for idx,v in enumerate(words):
            ids=[k for k,t in enumerate(v) if abs(t)==j]
            if not ids:others.append(tuple(v));continue
            k=ids[0]
            if len(ids)==2:
                h=ids[1]
                A=v[k+1:h];B=v[h+1:]+v[:k]
                sign=1 if v[k]==v[h] else -1
                break
            pieces.append((v[k],v[k+1:]+v[:k]))
        else:
            (r,A),(s,B)=pieces
            sign=1 if r==s else -1
        if pieces:
            alpha=-sign*c;beta=1-3*c+sign*c
        else:
            others.extend(tuple(x) for x in words[idx+1:])
            alpha=1-3*c+sign*c;beta=-4*sign*c
        out=arb(0)
        if alpha!=0:out+=alpha*evalword(tuple(others)+(reducecircle(A+B),))
        if beta!=0:out+=beta*evalword(tuple(others)+(reducecircle(A),reducecircle(B)))
        return out
    result=evalword((reducecircle(w),))
    return result
