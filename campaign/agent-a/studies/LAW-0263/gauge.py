"""Inverse gauge couplings with SU(5) normalization, and inverse yt^2."""
from fractions import Fraction as R
from itertools import product
from functools import lru_cache
from math import log,pi,exp
import numpy as np
from scipy.integrate import solve_ivp
groups='DUQLE'
reps=[(3,1,-2),(3,1,4),(3,2,1),(1,2,-3),(1,1,-6)]
X=(59,29.57,8.47,1.)
MZ=91.19; top=2.435e18; low=10**15.5
def indices(rep):
    a,b,y=rep
    c=[R(y*y,60),R(b*b-1,4),R(4,3) if a==3 else R(0)]
    return c,[v*a*b/n for v,n in zip(c,[1,3,8])]
def delta(rep):
    c,t=indices(rep)
    return [R(4,3)*v for v in t],[[v*(4*c[j]+(R(20,3)*[0,2,3][i] if i==j else 0)) for j in range(3)] for i,v in enumerate(t)]
db=[R(41,10),R(-19,6),R(-7)]
dB=[[R(199,50),R(27,10),R(44,5)],[R(9,10),R(35,6),R(12)],[R(11,10),R(9,2),R(-26)]]
cy=[R(17,10),R(3,2),R(2)];tc=[R(17,20),R(9,4),R(8)]
@lru_cache(None)
def exact(tag):
    b=db[:];B=[r[:] for r in dB]
    for a in tag:
        v,A=delta(reps[groups.index(a)])
        for i in range(3):
            b[i]+=v[i]
            for j in range(3):B[i][j]+=A[i][j]
    return b,B
@lru_cache(None)
def terms(tag):
    b,B=exact(tag)
    return np.array(b,float)/(-2*pi),np.array(B,float)/(-8*pi*pi)
yt=np.array(cy,float)/(32*pi**3)
ty=np.array(tc,float)/(2*pi)
def run(tag='',masses=None,x=X,method='DOP853',tol=2e-10,order=2,end=top,cap=5,full=False):
    if masses is None:masses=[60000]*len(tag)
    assert len(masses)==len(tag) and all(MZ<q<=end for q in masses)
    pairs=sorted(zip(masses,tag))
    def meet(t,x):return x[0]-x[1]
    def stop(t,x):return min(x[:3])-cap
    stop.terminal=True
    hits=[]; path=[]
    t=0;active=''
    for mass in sorted(set(masses+[end])):
        b,B=terms(active)
        def fun(t,x):
            if order==1:return np.r_[b,0.]
            y=1/x[:3]
            u=b+B@y
            if order==2:return np.r_[u+yt/x[3],(ty@y)*x[3]-9/(16*pi*pi)]
            return np.r_[u,0.]
        s=solve_ivp(fun,(t,log(mass/MZ)),x,method=method,events=[meet,stop],atol=tol*.02,rtol=tol,dense_output=full)
        assert s.success
        hits.extend((MZ*exp(u),z[2]-z[0],z[0],z[3]) for u,z in zip(s.t_events[0],s.y_events[0]))
        if full:path.append((t,s.t[-1],s.sol))
        if len(s.t_events[1]):break
        x=s.y[:,-1];t=s.t[-1]
        active+=''.join(c for a,c in pairs if a==mass)
    if full:return path
    return hits[0] if hits else (0,999,0,0)
def code(count):
    return ''.join(a*b for a,b in zip(groups,count))
def enum():
    import z3 as z
    n=z.Ints('D U Q L E')
    s=z.Solver();s.add(n[0]>=1,sum(n)<=6,*(v>=0 for v in n))
    found=[]
    while s.check()==z.sat:
        m=s.model()
        a=tuple(m[v].as_long() for v in n)
        found.append(a);s.add(z.Or(*[x!=y for x,y in zip(n,a)]))
    assert s.check()==z.unsat and set(found)=={p for p in product(range(7),repeat=5) if p[0]>0 and sum(p)<=6}
    return sorted(found,key=lambda p:(sum(p),code(p)))
def wind(n):
    # signed total unit-winding multiplicities, spectators allowed, first D positive
    for d,u,q,l,e in product(*[range((2 if i==0 else 0)-v,v+1) for i,v in enumerate(n)]):
        if d+u+2*q!=1:continue
        yield (d,u,q,l,e),3*q+l,(2*d+8*u+q+3*l+6*e)
if __name__=='__main__':
    for rep in reps:
        b,A=delta(rep)
        print(rep,*map(str,b),'B',*[' '.join(map(str,v)) for v in A])
    print('tag one_loop_M gap two_loop_M gap x ytInv2 gaugeOnlyGap')
    for name in ['','D','DL','L','DLL','DLLL','DQ','DQL']:
        a=run(name,order=1);b=run(name);c=run(name,order=3)
        print(name or 'SM',*['%.10g'%v for v in (*a[:2],*b,c[1])])
    rows=[]
    for n in enum():
        name=code(n)
        a=run(name,order=1);b=run(name)
        patterns=list(wind(n))
        exactG=sum(i==1 and j==5 for _,i,j in patterns)
        photon=sum(3*i+j==8 for _,i,j in patterns)
        pos=n[0]+n[1]+2*n[2]==1
        rows.append((name,*a[:2],*b[:3],len(patterns),exactG,photon,int(pos)))
    with open('spectra.tsv','w') as f:
        print('tag M1 gap1 M2 gap2 x2 weightsets commonAnomaly photon83 positiveUnit',file=f)
        for r in rows:
            print(r[0],*['%.10g'%x for x in r[1:]],file=f)
    for j in (1,3):
        good=[r for r in rows if r[j]>=low and abs(r[j+1])<.25]
        print('order',1 if j==1 else 2,len(rows),'no12',sum(r[j]==0 for r in rows),'noWorseSM',sum(abs(r[j+1])<=abs(run(order=1 if j==1 else 2)[1]) for r in rows))
        print('hits',[(r[0],round(r[j+1],5),r[7]) for r in good])
    for r in sorted([r for r in rows if r[3]>=low],key=lambda r:abs(r[4]))[:10]:
        print(r[0],*['%.8g'%x for x in r[1:]])
