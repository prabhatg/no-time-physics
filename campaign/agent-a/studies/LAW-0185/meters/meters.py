"""Only scorer and state builder see coordinates. All lengths compared as ratios."""
from common import sample,relation,grid
import numpy as np
from math import pi,sqrt,exp,log,cosh,sinh
from itertools import combinations
from pathlib import Path
import sys
def clock(order):
    # Input in a linear extension. Any such extension gives the same height.
    h=np.ones(len(order),np.int64)
    for i in range(len(order)):
        k=np.flatnonzero(order[i])
        h[k]=np.maximum(h[k],h[i]+1)
    return max(h,default=0)
def lens(d,a,b,z):
    if d==2:return z
    return z*z*(z*z-2*z*(a+b)+3*a*b)/(a*b-z*z)
def invert(d,N,x,y,c):
    if not 0<c<min(x,y):return np.nan
    a,b=(x/N)**(2/d),(y/N)**(2/d)
    if d==2:z=c/N
    else:
        lo,hi=0,min(a,b)
        for _ in range(52):
            z=(lo+hi)/2
            if lens(d,a,b,z)<c/N:lo=z
            else:hi=z
    return sqrt((a-z)*(b-z)/z)
def read(d,N,p,q):
    def one(P):
        a,b=P
        return invert(d,N,int(a.sum()),int(b.sum()),int((a&b).sum()))
    z=[one(v) for v in (p,q)]
    v=[i for i in z if np.isfinite(i)]
    return [sum(v)/len(v) if v else np.nan,*z]
def incidence(R,i,j):
    return (R[:,i],R[:,j]),(R[i],R[j])
def truth(x,y):
    d=x-y
    return sqrt(d[1:]@d[1:]-d[0]**2)/2
def orderstats(R):
    return len(R),clock(R),2*R.sum()/(len(R)*(len(R)-1))
def shared(d,n,k,kind):
    X,R=sample(d,n,k,kind)
    rng=np.random.default_rng([d,n,k,185603])
    lab=rng.permutation(len(R))
    rows=[]
    while len(rows)<64:
        i,j=lab[rng.choice(len(R),2,replace=False)]
        if R[i,j] or R[j,i]:continue
        pred=read(d,len(R)-2,*incidence(R,i,j))
        rows.append([i,j,truth(X[i],X[j]),*pred])
    return orderstats(R),np.array(rows)
def envelope(d,n,k,boost):
    # Same lab frame and box for all boosts. V2(2)=2; V4(2)=2π/3.
    rng=np.random.default_rng([d,n,k,boost,185604])
    half=np.ones(d);half[:2]=17/8
    N=rng.poisson(np.prod(2*half)*n/(2 if d==2 else 2*pi/3))
    P=rng.uniform(-half,half,size=(N,d))
    tips=np.zeros((4,d))
    tips[:,:2]=[[-1,0],[1,0],[-.08,-.27],[.06,.23]]
    e=boost*log(2)
    tips[:,:2]=tips[:,:2]@np.array([[cosh(e),sinh(e)],[sinh(e),cosh(e)]])
    a,b,x,y=tips
    def past(v,w):
        u=w-v
        return u[:,0]>np.sqrt((u[:,1:]**2).sum(1))
    S=P[past(a,P)&past(P,b)]
    S=S[S[:,0].argsort()]
    pred=read(d,len(S),(past(S,x),past(S,y)),(past(x,S),past(y,S)))
    return [*orderstats(relation(S)),truth(x,y),*pred]

def fmt(*args):return ' '.join('%.7g'%u for u in args)
def avg(x):
    x=x[np.isfinite(x)]
    return np.mean(x),np.std(x,ddof=1)/sqrt(len(x))
def score(A):
    t,p,u,v=A.T
    valid=np.isfinite(p)
    delta=p[valid]/t[valid]-1
    return [valid.mean(),np.isfinite(u).mean(),np.mean(np.isfinite(u)&np.isfinite(v)),t.mean(),t[valid].mean(),
            delta.mean(),np.median(abs(delta)),sqrt(np.mean(delta**2)),sqrt(np.mean((p[valid]-t[valid])**2))]
def run(dest):
    print('COMMON d kind n E[count] H se H/E[count]^(1/d) ordering se | return past both meanTruth returnedTruth relBias medianAbsRel rmsRel rmsAbs')
    for d in (2,4):
        for kind,ns,reps in [('poisson',(128,512,2048),24),('fixed',(81,256,625),12)]:
            for n in ns:
                stats,rows=map(np.array,zip(*(shared(d,n,k,kind) for k in range(reps))))
                N,H,r=stats.T
                z=rows[:,:,2:].reshape(-1,4)
                print(d,kind,n,fmt(N.mean(),*avg(H),H.mean()/N.mean()**(1/d),*avg(r)), '|',fmt(*score(z)),flush=True)
                with open(dest,'a') as f:
                    for i,(a,t) in enumerate(zip(stats,rows)):
                        print('S',d,kind,n,i,fmt(*a),file=f)
                        for row in t:print('R',fmt(*row),file=f)
    print('AMBIENT d exp(eta) mean N,H,r,L with SE | return past both meanTruth returnedTruth relBias medianAbsRel rmsRel rmsAbs')
    for d in (2,4):
        for boost in [0,1,2]:
            A=np.array([envelope(d,512,k,boost) for k in range(192)])
            with open(dest,'a') as f:
                for k,row in enumerate(A):print('A',d,2**boost,k,fmt(*row),file=f)
            a=np.array([avg(A[:,j]) for j in [0,1,2,4]])
            print(d,2**boost,fmt(*a.ravel()),'|',fmt(*score(A[:,3:])),flush=True)
            if boost==0:ref=a
            else:
                change=a[:,0]/ref[:,0]-1
                test=(a[:,0]-ref[:,0])/np.hypot(a[:,1],ref[:,1])
                print('rel versus zero',fmt(*change),'z',fmt(*test),'pass H,L',*(bool(abs(change[j])<target and abs(test[j])<3) for j,target in [(1,.05),(3,.10)]))
if __name__=='__main__':
    out=Path(sys.argv[1]);out.write_text('')
    run(out)
