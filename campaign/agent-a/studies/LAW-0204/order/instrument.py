from sprinkle import paired
from geometry import D,member
from panel import zone,choose
from shell import score,controls
import numpy as np,sys,csv
from flint import arb, ctx
ctx.prec=174
def gate(t,x,y,h,j,chain=False):
    if not x*y*h*j:return -1
    a,b=(x**t,y**t) if chain else (x,y)
    return int(9**t*2**(t//2)*b*h<=10**t*a*j<=11**t*2**(t//2)*b*h)
def length(t,u,v,N):
    if u*v==0 or max(u,v)*2**t>2*N:return -1
    def radius(k):
        if k*2**t==2*N:return arb(0)
        return (1-4*(arb(k)/(2*N)).root(t//2)).sqrt()
    x=radius(v)-radius(u)
    a,b=arb(27)/125,arb(33)/125
    if a<x<b:return 1
    if x<a or x>b:return 0
    from sympy import Rational as Q
    def r(k):return (1-4*Q(k,2*N)**Q(2,t))**Q(1,2)
    return int(bool(Q(27,125)<=r(v)-r(u)<=Q(33,125)))
def height(R,ids):
    a=R[np.ix_(ids,ids)]
    H=[]
    for i in range(len(a)):
        H.append(1+max((H[j] for j in np.flatnonzero(a[:,i])),default=0))
    # Independent reachability powers count longest paths.
    b=a.any(axis=1)
    g=int(len(ids)>0)
    while b.any():
        b=a[:,b].any(axis=1)
        g+=1
    assert g==max(H,default=0)
    return g
def boosted(P,R,e):
    a=P[:,0]-1
    x=P[:,1]
    z=np.cosh(e)*a+np.sinh(e)*x
    q=np.sinh(e)*a+np.cosh(e)*x
    mismatch=0
    for i in range(0,len(P),128):
        J=slice(i,i+128)
        dt=z-z[J,None]
        s=dt**2-(q-q[J,None])**2
        for w in P.T[2:]:s-=(w-w[J,None])**2
        mismatch+=np.count_nonzero(((dt>0)&(s>0))!=R[J])
    return mismatch
def rows():
    for row in np.loadtxt('data.log',dtype=int,skiprows=1).tolist():
      d,n,r=row[:3]
      for mode in ('fixed','poisson'):
        P,R,g,perm=paired(d,n,r,mode)
        assert sorted(perm)==list(range(len(P)))
        assert (np.diff(P[:,0])>=0).all()
        A,S,M,C,E,H=[np.flatnonzero(g==i) for i in range(6)]
        cal=perm[g[perm]==0]
        k=sum(int(R[a,b] or R[b,a]) for a,b in zip(cal[::2],cal[1::2]))
        t=choose(k,len(cal)//2)
        X=np.rint(P*D).astype('int64')
        def read(ids,b,echo=False):
            w=[i for i in ids if member(X[i],b,echo)]
            return len(w),height(R,w)
        h,j,l,z=map(len,(S,M,C,E))
        s,hs=read(S,0)
        e,he=read(E,0,True)
        def both(x):
            return sum(int((int(w[0])-D)**2>(int(w[1])-x)**2+sum(int(i)**2 for i in w[2:])) for w in X[E])
        u,v=both(7400000),both(9800000)
        near,far=[int(sum(zone(X[i])==k for i in H)) for k in range(2)]
        th=score(near,far,10**7)
        rec=dict(d=d,n=n,r=r,mode=mode,N=len(P),hA=len(A),hS=h,hM=j,hC=l,hE=z,hH=len(H),k=k,t=t,dim=int(t==d),
                 S=s,E=e,HS=hs,HE=he,inner=u,outer=v,near=near,far=far,
                 temp1=th[0],temp2=th[1],temp3=th[2],wrongBose=th[3],lapse=th[4],agree=th[5])
        for b,name in [(1,''),(-1,'rev')]:
            m,hm=read(M,b)
            c,hc=read(C,b)
            rec.update({name+x:y for x,y in zip(['M','C','HM','HC'],[m,c,hm,hc])})
            for label,i in [('',t),('true',d)]:
                q=dict(countT=gate(i,s,m,h,j),radar=gate(i,c,e,l,z),chainT=gate(i,hs,hm,h,j,True),
                       chainRadar=gate(i,hc,he,l,z,True),spatial=length(i,u,v,z))
                q['strictL']=q['spatial'] if e else -1
                q['both']=min(q['chainT'],q['spatial'])
                q['all']=min(q['both'],*th[-2:],int(t==d) if label=='' else 1)
                rec.update({name+label+x:y for x,y in q.items()})
        if mode=='fixed':
            assert [k,t,s,e,near,far]==row[3:9]
            assert [rec[key] for key in ['M','C','revM','revC']]==row[12:16]
            assert [rec[key+a] for key in ('','true','rev','revtrue') for a in ('countT','radar')]==[row[i] for i in [19,20,23,24,27,28,31,32]]
        for eta in (0,1,2,3):rec['mis'+str(eta)]=boosted(P,R,eta)
        yield rec
if __name__=='__main__':
    for i,q in enumerate(rows()):
        if i==0:
            out=csv.DictWriter(sys.stdout,fieldnames=q,lineterminator='\n')
            out.writeheader()
        out.writerow(q)
