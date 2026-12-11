"""Independent exact state equations against flux balance, per extension.md."""
from fractions import Fraction as F
import csv

def equations(m,p):
    states=[(x,h) for x in range(1-m,m) for h in [-1,1]]
    M=[]
    for i,(x,h) in enumerate(states):
        a=[F(i==j) for j in range(len(states))]
        q=p[abs(x)]
        for step,weight in [(h,1-q),(-h,q)]:
            if (x+step,step) in states:
                a[states.index((x+step,step))]-=weight
        M.append(a+[q])
    for j in range(len(M)):
        pivot=M[j][j]
        assert pivot
        M[j]=[x/pivot for x in M[j]]
        for i in range(len(M)):
            if i!=j:
                scale=M[i][j]
                M[i]=[x-scale*y for x,y in zip(M[i],M[j])]
    return sum(M[states.index((0,h))][-1] for h in [-1,1])/2

def flux(m,p):
    b=F(0)
    total=F(0)
    for i in range(m-1,0,-1):
        total+=p[i]*(2*b+1/(1-p[i]))
        b+=p[i]/(1-p[i])
    return total+p[0]*(1+b)

with open('layer.csv','w') as f:
    write=csv.writer(f,lineterminator='\n').writerow
    write('material p_inner p_last gain B4 B6 short_prediction_B8 flux_B8 actual_B8'.split())
    for q,t,given in [(F(1,5),F(1,5),F(224,5)),(F(3,8),F(3,8),56),
                      (F(2,3),F(2,3),F(224,3)),(F(4,5),F(4,5),F(416,5)),
                      (F(1,2),F(1,4),F(136,3))]:
        p=[q,q,q,t]
        raw=[equations(m,p) for m in [2,3,4]]
        assert raw==[flux(m,p) for m in [2,3,4]]
        k=16/raw[0]
        b4,b6,b8=[k*x for x in raw]
        est=(8*b6-96)/3
        assert b8==given and (est==b8)==(q==t)
        if t!=q: assert b4==16 and b6==36 and est==64
        write(['uniform' if q==t else 'layer',q,t,k,b4,b6,est,k*flux(4,p),b8])
