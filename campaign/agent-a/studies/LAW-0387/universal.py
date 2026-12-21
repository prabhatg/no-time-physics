"""Unfiltered φ³ real two-body discontinuity, resolved AB. S=36, g=1."""
from locus385 import R,pi,B as coeff,D as logs,P
from mixture import ell,norm,K
from cuts import A,B,width,fmt
from functools import lru_cache
def polys():
    t=P([0,1])
    b,e=coeff,logs
    ans=[]
    for j in range(3):
        ans.append((b,e))
        b,e=t*b.derivative()+e,t*e.derivative()
    return ans
terms=polys()
def space(z):
    assert z>0
    a=z.log()
    d,e,f=[p(z)+a*q(z)+R(0,'1e-125') for p,q in terms]
    assert d>0 and d+e/50+3*f/100>0
    return (ell/d,norm/(d+e/50+3*f/100))
def bin_integrals(name):
    if name=='point':return [(R(1),R(1))]
    if name=='ends':return [(R(1),R('.5')),(R('1.1'),R('.5'))]
    du=R(3) if name=='wide' else R('.1')
    n=4096 if name=='wide' else 256
    rows=[]
    for j in range(n):
        l=1+du*j/n
        r=1+du*(j+1)/n
        rows.append((l.union(r),R(1)/n if name=='uniform' else (r/l).log()/(1+du).log()))
    return rows
def timelike(name):
    # Outgoing boundary for exchange. Other two columns are external densities.
    ans=[[0,0,0] for j in range(2)]
    for u,p in bin_integrals(name):
        for i,s in enumerate((A,B,R(36))):
            for j,k in enumerate(K(s*u)):
                g=(1/k).conjugate()
                ans[j][i]+=u*p*(g if i==2 else g.imag/pi)
    return ans
def exchange(x,u):
    lo,hi=space((u*x).lower()),space((u*x).upper())
    return [u*a.union(b) for a,b in zip(lo,hi)]
def calc(name):
    rows=timelike(name)
    D=36-A-B
    W=(D**2-4*A*B).sqrt()
    N=128
    integrals=[0,0]
    nodes=bin_integrals(name) if name in ('point','ends') else []
    if not nodes:
        du=R(3) if name=='wide' else R('.1')
        n=16 if name=='wide' else 4
        for j in range(n):
            l=1+du*j/n
            r=1+du*(j+1)/n
            nodes.append((l.union(r),R(1)/n if name=='uniform' else (r/l).log()/(1+du).log()))
    for j in range(N):
        c=R(j).union(R(j+1))/N
        big=(D+W*c)/2
        small=(4*A*B+W**2*(1-c)*(1+c))/(4*big)
        G=[r[2] for r in rows]
        for u,p in nodes:
            t,v=exchange(small,u),exchange(big,u)
            for k in range(2):
                G[k]+=p*(t[k]+v[k])
        for k in range(2):
            integrals[k]+=abs(G[k])**2/N
    for k,(a,b,g) in enumerate(rows):
        v=width**2*a*b*W/36*integrals[k]/(16*pi)
        print(name,k,'Im S',fmt(g.imag),'AB',fmt(v))
        if k==1 or name!='wide':assert v<0
for name in ['point','ends','uniform','log','wide']:calc(name)
