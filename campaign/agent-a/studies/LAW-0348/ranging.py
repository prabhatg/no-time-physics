"""Reader has only marginal and common parent counts, plus the rate calibration."""
import numpy as np
def estimate(l,r,c,mu):
    if c==0 or c>=min(l,r):return None
    A,B,H=l/mu,r/mu,c/mu
    z=(np.sqrt(A*B)+np.sqrt((A-H)*(B-H)))/H
    q=np.sqrt(A*B)*(z+1/z)-A-B
    return np.sqrt(q) if q>0 else None
def predict(u,x,v,y):
    a,b=u*u-x*x,v*v-y*y
    d2=(x-y)**2-(u-v)**2
    w=(d2+a+b)/(2*np.sqrt(a*b))
    z=w+np.sqrt(w*w-1)
    return a,b,(2*np.sqrt(a*b)*z-a-b)/(z*z-1),np.sqrt(d2)
a,b,h,d=predict(.44,-.18,.61,.09)
print("A B H d",*("%.8f"%q for q in (a,b,h,d)))
assert abs(estimate(a,b,h,1)-d)<1e-10
print("mu valid lost RMS p10 median p90 fractionWithin15all Ahat Bhat Hhat")
with open("ranging.csv","w") as f:
    print("mu,index,L,R,C",file=f)
    for mu in [96,384,1536,6144]:
        g=np.random.Generator(np.random.PCG64(848000+mu))
        counts=[];answers=[]
        for i in range(4096):
            m=g.poisson(mu)
            t=.5*np.sqrt(g.random(m))
            x=g.uniform(-1,1,m)*t
            L=a-2*(.44*t+.18*x)>0
            R=b-2*(.61*t-.09*x)>0
            l,r,c=int(L.sum()),int(R.sum()),int((L&R).sum())
            print(mu,i,l,r,c,sep=',',file=f)
            counts.append([l,r,c])
            e=estimate(l,r,c,mu)
            if e is not None:answers.append(e/d)
        v=np.array(answers)
        print(mu,len(v),4096-len(v),*("%.6f"%q for q in (np.sqrt(np.mean((v-1)**2)),
            *np.quantile(v,[.1,.5,.9]),np.sum(abs(v-1)<=.15)/4096,*np.mean(counts,axis=0)/mu)))
