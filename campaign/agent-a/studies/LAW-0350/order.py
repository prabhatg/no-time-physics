"""Coordinates generate the sample, only integer order summaries enter infer()."""
import numpy as np
from scipy.spatial.distance import pdist
from scipy.optimize import brentq
from scipy.integrate import quad
from bounds import coeff,branches
from math import sqrt,atanh,asin,log,log1p
import csv
A=5.76
C=.0078073320020915394864511226
coef=np.array(list(coeff(160)),dtype=float).T
def P(z):
    a,b=np.polynomial.polynomial.polyval(z,coef.T)
    return a/b
def U(z):
    if z<.005:return sum(2*z**n/(n+2) for n in range(10))
    return 2*(-log1p(-z)-z)/z**2
def G(x,K):return x*x*U(K*x)
def inv(v,K):
    if K==0:return sqrt(v)
    return brentq(lambda x:G(x,K)-v,0,min(.999999/K,1.01*sqrt(v)),xtol=1e-15)
def measure(a,b,c,K):
    x,y=inv(a,K),inv(b,K)
    def area(l):
        if l>=min(x,y):return min(a,b)
        return G(l,K)+2*l*l*(x-l)*(y-l)/((x*y-l*l)*(1-K*l))
    l=brentq(lambda l:area(l)-c,0,min(x,y),xtol=1e-15)
    q=(x-l)*(y-l)/(l*(1-K*x)*(1-K*y))
    return q,x,y
def duration(x,K):return atanh(sqrt(K*x))/sqrt(K) if K else sqrt(x)
def distance(q,K):return asin(sqrt(K*q))/sqrt(K) if K else sqrt(q)
def draw(g,n,z):
    out=[];m=n
    while m:
        w=g.random((6,round(m*1.4/(1-z)**4)+12))
        r=.5*w[0]**.25
        t=np.where(w[1]<.5,r,1-r)
        d=r*np.cbrt(w[2])
        use=w[3]<((1-z)/(1-z*(t*t-d*d)))**4
        h=2*w[4]-1;phi=2*np.pi*w[5];l=d*np.sqrt(1-h*h)
        out.append(np.column_stack((t,d*h,l*np.cos(phi),l*np.sin(phi)))[use][:m])
        m-=len(out[-1])
    return np.concatenate(out)
def infer(p,n,xcount,overlap):
    if p<.1 or p>=P(.85):return None,None
    z=brentq(lambda z:P(z)-p,0,.85)
    y=sqrt(A/U(z));K=z/y
    t=duration(y,K)
    if not 0<overlap<min(n,xcount):return t,None
    q,_,_=measure(A*xcount/n,A,A*overlap/n,K)
    return t,distance(q,K) if K*q<1 else None
def score(a):
    a=np.array([v for v in a if v is not None])
    return (512-len(a),*['%.6f'%t for t in [sqrt(np.mean((a-1)**2)),np.sum(abs(a-1)<=.15)/512]])
def wilson(p,n=512):
    z=1.96
    a=p+z*z/(2*n);b=z*sqrt((p*(1-p)+z*z/(4*n))/n)
    return (a-b)/(1+z*z/n),(a+b)/(1+z*z/n)
def main():
    K=[(float(a)+float(b))/2 for a,b in branches]
    pp=[P(k*inv(A,k)) for k in K]
    print('P',*['%.10f'%p for p in pp])
    with open('order.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('branch n trial comparable X XY class tau D'.split())
        for j,k in enumerate(K+[0.]):
            q,x,y=measure(.01,A,C,k)
            d0=distance(q,k);t0=duration(y,k)
            z=k*y
            val=quad(lambda t:24*((1-t*t)/2+t*log(t))*t*t*U(z*t)/(1-z*t)**4,0,1,epsabs=1e-13)[0]/U(z)**2
            assert abs(val-P(z))<1e-9
            a,b=infer(P(z),A,.01,C)
            assert abs(a/t0-1)<1e-7 and abs(b/d0-1)<1e-7
            print('branch',j,'P tau D %.9f %.9f %.9f'%(val,t0,d0))
            # Y at (1,0) in coordinates divided by sqrt(y)
            t=(x+y+q*(1-k*x)*(1-k*y))/(2*y)
            r=sqrt(t*t-x/y)
            for n in [64,256,1024] if j<2 else [256]:
                g=np.random.default_rng(350000+10000*j+n)
                readings=[];times=[];ds=[];ok=[]
                for it in range(512):
                    u=draw(g,n,z)
                    count=int(np.sum(pdist(u[:,:1],'sqeuclidean')>pdist(u[:,1:],'sqeuclidean')))
                    inside=int(np.sum((t>u[:,0])&((t-u[:,0])**2>np.sum((u[:,1:]-[r,0,0])**2,axis=1))))
                    nx=inside+g.poisson(n*(.01-C)/A)
                    p=count*2/(n*(n-1));readings.append(p)
                    guess=int(p>sum(pp)/2)
                    ok.append(guess==j)
                    a,b=infer(p,n,nx,inside)
                    times.append(a/t0 if a else None);ds.append(b/d0 if b else None)
                    w.writerow([j,n,it,count,nx,inside,guess,*['%.7f'%v if v else '' for v in [a,b]]])
                print(n,'mean sd %.7f %.7f'%(np.mean(readings),np.std(readings,ddof=1)), 'correct',sum(ok) if j<2 else 'NA',
                      'Wilson',('%.4f %.4f'%wilson(np.mean(ok))) if j<2 else 'NA','lost rms passAll T',*score(times),'D',*score(ds) if any(ds) else [512,'NA',0])
if __name__=='__main__':main()
