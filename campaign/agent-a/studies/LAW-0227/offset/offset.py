"""Conditional thermometer for a pair of marked geodesic shocks."""
from fractions import Fraction as Q
import math,csv,sys
import numpy as np
from itertools import product
rng=np.random.Generator(np.random.PCG64(2270486))
cap=Q(8,5)
def F(t):return (4-t)/(4-2*t)
def p(t):return (2-t)/(4*(4-t))
def inverse(z):return min(cap,max(Q(0),(2-16*z)/(1-4*z))) if z<Q(1,8) else Q(0)
def interval(a,b,c):
    # a,b = disjoint interior half counts, c = full (overlaps both).
    assert a>=0 and b>=0 and a+b<=c
    if not c:return (Q(0),cap)
    z=Q(a+b,c)
    e=Q(2,math.isqrt(c))
    return inverse(z+e),inverse(z-e)
def shift(m,u):return (u-m)/(u+m)
def signals(l,h,w):
    if not l<h or not l<w:return None
    return l/(w-l),(h-l)/(w-l)
def fmt(v):return ('%.9g'%float(v))
def bound(rows):
    hs=[];vs=[];rs=[];pilot=[];ok=True
    for side in (-1,1):
        lo,high,pil,test=[interval(*rows[side,k]) for k in range(4)]
        e=test[0]-(pil[1]+lo[1])/2,test[1]-(pil[0]+lo[0])/2
        pilot.append(e[0]<=0<=e[1])
        if lo[1]>=min(high[0],pil[0]):ok=False;continue
        hs.append((lo[0]/(pil[1]-lo[0]),lo[1]/(pil[0]-lo[1])))
        ds=[(r-l)/(z-l) for l,r,z in product(lo,high,pil)]
        vs.append((min(ds),max(ds)))
        rs.append((lo[0]/high[1],lo[1]/high[0]))
    if not ok:return None,None,all(pilot)
    def ends(ab):return (shift(ab[0][1],ab[1][0]),shift(ab[0][0],ab[1][1]))
    ts=[(a[0]+b[0],a[1]+b[1]) for a,b in zip(hs,vs)]
    x=ends(vs);z=ends(ts)
    return (z[0]-x[1],z[1]-x[0]),(rs[1][0]-rs[0][1],rs[1][1]-rs[0][0]),all(pilot)
def synthetic():
    raw=[]
    for case in ('null','offset','half-bias'):
        for log in [4,6,8,10,12]:
            obs={}
            for side in [-1,1]:
                H=(Q(1)+side*Q(case!='null',10))/3
                g=Q(16+3*side,20)
                for k in rng.permutation(4):
                    v=[0,Q(2,3),1,Q(1,2)][k]
                    t=g*(H+v)
                    if case=='half-bias' and k==3:t*=Q(21,20)
                    assert 0<t<cap
                    lam=10**log*rng.uniform(.75,1.25)
                    a,b,c=map(int,rng.poisson([lam/16,lam/16,lam*float(F(t)-Q(1,8))]))
                    obs[side,k]=a,b,a+b+c
                    raw.append([case,log,side,k,a,b,a+b+c])
            d,u,fit=bound(obs)
            def show(v):return 'unresolved' if v is None else '..'.join(map(fmt,v))
            if len(sys.argv)==1:print(case,log,show(d),show(u),fit,d is not None and d[0]>Q(1,100))
    return raw
def fisher():
    # Delta variance in the unrestricted three-cell model per side.
    import sympy as S
    z=S.symbols('m0 m1 m2 p0 p1 p2')
    m0,m1,m2,p0,p1,p2=z
    m=(m1-m0)/(m2-m0);u=(p1-p0)/(p2-p0)
    d=shift(m1/(m2-m0),p1/(p2-p0))-shift(m,u)
    for prob in [Q(0),Q(1,10)]:
        c=[Q(16+3*i,20)*((1+i*prob)/3+v) for i in [-1,1] for v in [0,Q(2,3),1]]
        val=dict(zip(z,c))
        vv=0
        for t,x in zip(c,z):
            rate=F(t)/(4*(4-t)**4*p(t)*(1-p(t)))
            slope=S.diff(d,x).subs(val)
            vv+=slope**2/rate
        print('offset, correct, raw on centroid, CR sd times sqrt(lambda) equal rates',prob,d.subs(val),shift(c[1],c[4]),fmt(math.sqrt(float(vv))))
def checks():
    import z3 as Z
    a,b,c,d,e,f,v=Z.Reals('a b c d e f v')
    def check(name,*clauses):
        s=Z.SolverFor('QF_NRA');s.add(*clauses)
        ans=s.check()
        print(name,ans)
        assert ans==Z.unsat
    check('co-centered gain tracking',a>0,b>0,c>0,v>=0,d*(b+v)==c*(a+v),d*(b+v)!=c*a+c*v)
    check('ratio ordering',a>0,b>0,c>0,d>0,a*(c+d)>c*(a+b),a*d<=b*c)
    check('gain cancellation',a>0,b>0,c>0,d>0,e==d*a,f==d*(a+b),e*b!=a*(f-e))
    check('inverse',a>=0,a<=Q(8,5),4*b*(4-a)==2-a,a*(1-4*b)!=2-16*b)
    for i in [-1,1]:
        h=(1+Q(i,10))/3
        g=Q(16+3*i,20)
        for v in [0,Q(2,3),1,Q(1,2)]:
            y=g*(h+v);o=g*(Q(1,3)+v)
            alt=g*(h+v)/(Q(1,3)+v)
            assert alt*(Q(1,3)+v)==y
            r=(F(y)-Q(1,8))/(F(o)-Q(1,8))
            assert 0<Q(4,5)*r<=1
            print('side,v,true t,alternate gain,remainder efficiency',i,v,y,alt,fmt(Q(4,5)*r))
    print('empty',interval(0,0,0))
if __name__=="__main__":
    raw=synthetic()
    if len(sys.argv)>1:
        w=csv.writer(sys.stdout,lineterminator='\n')
        w.writerow(['case','log10','side','dose','first_half','second_half','full'])
        w.writerows(raw)
    else:
        fisher()
        checks()
