"""Three spacelike tips, two nested preparations, one order per draw."""
import numpy as np
from itertools import combinations
import csv
tips=np.array([[.44,-.18,0],[.61,.09,0],[.52,0,.24]])
pairs=list(combinations(range(3),2))
def tau(t,a):
    return np.sqrt((t[0]-a)**2-t[1]**2-t[2]**2)
def dist(j,k):
    t=tips[j]-tips[k]
    return np.sqrt(t[1]**2+t[2]**2-t[0]**2)
def vol(x,y,l):
    return l*l*(3*x*y+l*l-2*l*(x+y))/(x*y-l*l)
def exact(a):
    v=[tau(t,a)**2 for t in tips]
    out=[x*x for x in v]
    for j,k in pairs:
        x,y=v[j],v[k]
        p=x+y+dist(j,k)**2
        l=2*x*y/(p+np.sqrt(p*p-4*x*y))
        out.append(vol(x,y,l))
    return np.array(out)
def solve(A,B,C):
    ok=(C>0)&(C<A)&(C<B)
    x=np.sqrt(A[ok]);y=np.sqrt(B[ok])
    lo=x*0;hi=np.minimum(x,y)
    for _ in range(50):
        m=(lo+hi)/2
        s=vol(x,y,m)<C[ok]
        lo=np.where(s,m,lo);hi=np.where(s,hi,m)
    l=(lo+hi)/2
    out=np.full(len(A),np.nan)
    out[ok]=np.sqrt((x-l)*(y-l)/l)
    return out
def draw(g,nu):
    # Uniform volume in the common bounding diamond, tips (-.2,0) and (1,0).
    n=g.poisson(1.2**4*nu)
    w=g.random((5,n))
    h=.6*w[0]**.25
    t=np.where(w[1]<.5,h-.2,1-h)
    r=h*np.cbrt(w[2])
    ax=r*(2*w[3]-1)
    ay=np.sqrt(np.maximum(0,r*r-ax*ax))*np.cos(2*np.pi*w[4])
    after=t>=r
    prev=[]
    for s,x,y in tips:
        prev.append((t<s)&((s-t)**2>=r*r-2*ax*x-2*ay*y+x*x+y*y))
    events=prev+[prev[j]&prev[k] for j,k in pairs]+[prev[0]&prev[1]&prev[2]]
    return [np.count_nonzero(q&after) for q in events]+[np.count_nonzero(q) for q in events]
def log(name,d):
    v=d[np.isfinite(d)]
    print(name,len(d)-len(v),*('%.6f'%x for x in [np.sqrt(np.mean((v-1)**2)),*np.quantile(v,[.1,.5,.9]),np.mean(abs(d-1)<=.15)]))
if __name__=='__main__':
    print("reference V/alpha X Y Z XY XZ YZ")
    for a in [0,-.2]:
        print(a,*('%.9f'%x for x in exact(a)))
        for j,(k,l) in enumerate(pairs):
            arr=exact(a).reshape(1,-1)
            assert abs(solve(arr[:,k],arr[:,l],arr[:,j+3])[0]-dist(k,l))<1e-10
    print("root channel lost RMSrelative q10 median q90 passFractionAll")
    with open('cones.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow("dose trial X Y Z XY XZ YZ XYZ oldX oldY oldZ oldXY oldXZ oldYZ oldXYZ".split())
        for nu in [384,1536,6144,24576]:
            g=np.random.Generator(np.random.PCG64(349000+nu))
            samples=[]
            for i in range(2048):
                q=draw(g,nu);w.writerow([nu,i]+q);samples.append(q)
            print("dose",nu)
            allq=np.array(samples)/nu
            assert np.all(allq[:,7:]>=allq[:,:7])
            inferred=[]
            for a,q in [(0,allq[:,:7]),(-.2,allq[:,7:])]:
                print("maxAbsMeanZ %.5f"%max(np.abs((q[:,:6].mean(0)-exact(a))*np.sqrt(2048*nu/exact(a)))))
                for i,t in enumerate(tips):log(str(a)+" T"+"XYZ"[i],np.where(q[:,i]>0,q[:,i]**.25/tau(t,a),np.nan))
                vals=[]
                for h,(j,k) in enumerate(pairs):
                    d=solve(q[:,j],q[:,k],q[:,3+h])/dist(j,k)
                    vals.append(d);log(str(a)+" D"+"XYZ"[j]+"XYZ"[k],d)
                inferred.append(np.array(vals))
            delta=inferred[0]-inferred[1]
            print("rootDifference mean RMS",*["%.6f %.6f"%(np.nanmean(v),np.sqrt(np.nanmean(v*v))) for v in delta])
